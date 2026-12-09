"""Decode Ethereum token logs and Solana token instructions from raw inputs.

The SQL decoders do not call this module. Amounts stay decimal strings.
"""

from collections import Counter

from amounts import UINT64_MAX, UINT256_MAX, display_amount, transfer_fee

TRANSFER = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
SINGLE = "0xc3d58168c5ae7397731d063d5bbf3d657854427343f4c083240f7aacaa2d0f62"
BATCH = "0x4a39dc06d4c0dbc64b70af90fd698a233a518aa5d07e595d983b8c0526c8f7fb"
ZERO = "0x" + "00" * 20
TOKEN_PROGRAM = "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
TOKEN_2022 = "TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb"
MAX_BATCH = 4

LAYOUTS = {
    1: ("InitializeAccount", ("token_account", "mint", "owner"), None),
    3: ("Transfer", ("source", "destination", "authority"), "u64"),
    7: ("MintTo", ("mint", "destination", "authority"), "u64"),
    8: ("Burn", ("account", "mint", "authority"), "u64"),
    9: ("CloseAccount", ("token_account", "lamport_destination", "authority"), None),
    12: ("TransferChecked", ("source", "mint", "destination", "authority"), "u64u8"),
    14: ("MintToChecked", ("mint", "destination", "authority"), "u64u8"),
    15: ("BurnChecked", ("account", "mint", "authority"), "u64u8"),
    17: ("SyncNative", ("token_account",), None),
}

COLUMNS = (
    "case_id", "blockchain", "network", "transaction_id", "block_reference", "block_hash",
    "event_reference", "asset_standard", "candidate_standard", "asset_id", "token_id",
    "source_account", "destination_account", "source_owner", "destination_owner",
    "authority", "operator", "movement_type", "amount_raw", "amount_unit", "decimals",
    "amount_display", "origin_amount_raw", "recipient_amount_raw", "fee_raw",
    "evidence_type", "verification_status", "execution_status", "batch_item_index",
    "instruction_index", "inner_instruction_index", "parent_instruction_index",
    "program_id", "instruction_type", "diagnostic",
)


def movement_sort_key(row):
    return (
        row["blockchain"], row["case_id"], row["event_reference"] or "",
        -1 if row["batch_item_index"] is None else row["batch_item_index"],
        row["block_reference"] or "", row["transaction_id"] or "",
    )


def blank(**values):
    row = dict.fromkeys(COLUMNS)
    row.update(values)
    return row


def hex_body(value):
    if not isinstance(value, str):
        return None
    text = value.lower()
    if text.startswith("0x"):
        text = text[2:]
    if text == "" or any(char not in "0123456789abcdef" for char in text):
        return None
    return text


def clean_topics(topics):
    if not isinstance(topics, list) or not topics:
        return None
    cleaned = []
    for topic in topics:
        body = hex_body(topic)
        if body is None or len(body) != 64:
            return None
        cleaned.append("0x" + body)
    return cleaned


def topic_address(topic):
    body = topic[2:]
    return "0x" + body[-40:], body[:24] == "0" * 24


def execution_of(status, removed):
    if removed:
        return "removed"
    if status == "success":
        return "success"
    if status == "reverted":
        return "reverted"
    return "failed"


def flow_type(source, destination, amount):
    if amount == 0:
        return "ZERO_AMOUNT"
    if source == ZERO and destination != ZERO:
        return "MINT_CANDIDATE"
    if destination == ZERO and source != ZERO:
        return "BURN_CANDIDATE"
    if source == destination:
        return "SELF_TRANSFER"
    return "TRANSFER"


def usable_decimals(record):
    if record.get("decimals_scope") not in {"synthetic_defined", "historical_block"}:
        return None
    decimals = record.get("decimals")
    if decimals is None:
        return None
    if isinstance(decimals, bool) or not isinstance(decimals, int) or not 0 <= decimals <= 255:
        return None
    return decimals


def standard_for(layout, interfaces):
    declared = set(interfaces or [])
    if layout == "ERC20":
        conflicting = declared & {"ERC721", "ERC1155"}
        if conflicting and "ERC20" not in declared:
            return "AMBIGUOUS", "ERC20", "CONFLICTING_INTERFACE"
        return "ERC20", "ERC20", "INTERFACE_CONFIRMED" if "ERC20" in declared else "LAYOUT_ONLY"
    if layout == "ERC721":
        conflicting = declared & {"ERC20", "ERC1155"}
        if conflicting and "ERC721" not in declared:
            return "AMBIGUOUS", "ERC721", "CONFLICTING_INTERFACE"
        return "ERC721", "ERC721", "INTERFACE_CONFIRMED" if "ERC721" in declared else "LAYOUT_ONLY"
    if layout == "ERC1155":
        conflicting = declared & {"ERC20", "ERC721"}
        if conflicting and "ERC1155" not in declared:
            return "AMBIGUOUS", "ERC1155", "CONFLICTING_INTERFACE"
        return "ERC1155", "ERC1155", "INTERFACE_CONFIRMED" if "ERC1155" in declared else "LAYOUT_ONLY"
    return "UNKNOWN", None, "NO_RECOGNIZED_LAYOUT"


def base_log(log, execution):
    return blank(
        case_id=log["case_id"], blockchain="ethereum", network=log.get("network", "mainnet"),
        transaction_id=log["transaction_hash"].lower(), block_reference=str(log["block_number"]),
        block_hash=log["block_hash"].lower(), evidence_type="event", execution_status=execution,
        instruction_index=None,
    )


def gate(status, execution, canonical=True):
    if execution != "success":
        return "NOT_EXECUTED"
    if not canonical:
        return "NON_CANONICAL_ADDRESS"
    return status


def ethereum_rows(log):
    execution = execution_of(log.get("transaction_status"), log.get("removed") is True)
    topics = clean_topics(log.get("topics"))
    data = hex_body(log.get("data") if log.get("data") not in (None, "0x") else "0x")
    if log.get("data") in (None, "0x"):
        data = ""
    if topics is None or data is None or len(data) % 2:
        row = base_log(log, execution)
        row.update(event_reference=str(log.get("log_index")), asset_standard="UNKNOWN",
                   verification_status="INVALID_ABI", diagnostic="MALFORMED_LOG", evidence_type="event")
        return [row]
    topic0 = topics[0]
    layout = None
    if topic0 == TRANSFER and len(topics) == 3 and len(data) == 64:
        layout = "ERC20"
    elif topic0 == TRANSFER and len(topics) == 4 and data == "":
        layout = "ERC721"
    elif topic0 == SINGLE and len(topics) == 4 and len(data) == 128:
        layout = "ERC1155_SINGLE"
    elif topic0 == BATCH and len(topics) == 4:
        layout = "ERC1155_BATCH"
    standard_layout = {"ERC1155_SINGLE": "ERC1155", "ERC1155_BATCH": "ERC1155"}.get(layout, layout)
    asset_standard, candidate, evidence = standard_for(standard_layout, log.get("interfaces"))
    decimals = usable_decimals(log)
    contract = hex_body(log.get("address"))
    asset_id = "0x" + contract if contract and len(contract) == 40 else None
    common = base_log(log, execution)
    common.update(asset_standard=asset_standard, candidate_standard=candidate, asset_id=asset_id,
                  event_reference=str(log["log_index"]), decimals=decimals)

    def finish(row, status, canonical=True):
        if not canonical:
            row["diagnostic"] = "NON_CANONICAL_INDEXED_ADDRESS"
        row["verification_status"] = gate(status, execution, canonical)
        row["decimals"] = decimals if row.get("candidate_standard") == "ERC20" else None
        if row["amount_raw"] is not None and row["amount_unit"] == "token_base_units" and row["decimals"] is not None:
            row["amount_display"] = display_amount(row["amount_raw"], row["decimals"])
        else:
            row["amount_display"] = None
        return row

    if layout == "ERC20":
        source, source_ok = topic_address(topics[1])
        destination, destination_ok = topic_address(topics[2])
        amount = int(data, 16)
        if amount > UINT256_MAX:
            amount = None
        row = finish(common | dict(
            source_account=source, destination_account=destination,
            movement_type=flow_type(source, destination, amount) if amount is not None else "INVALID",
            amount_raw=str(amount) if amount is not None else None, amount_unit="token_base_units",
        ), evidence if asset_standard != "AMBIGUOUS" else "AMBIGUOUS", source_ok and destination_ok)
        return [row]
    if layout == "ERC721":
        source, source_ok = topic_address(topics[1])
        destination, destination_ok = topic_address(topics[2])
        token_id = str(int(topics[3], 16))
        row = finish(common | dict(
            source_account=source, destination_account=destination, token_id=token_id,
            movement_type=flow_type(source, destination, 1), amount_raw="1", amount_unit="nft_unit",
            decimals=None, diagnostic="TOKEN_ID_IS_NOT_AN_AMOUNT",
        ), evidence if asset_standard != "AMBIGUOUS" else "AMBIGUOUS", source_ok and destination_ok)
        row["amount_display"] = None
        return [row]
    if layout == "ERC1155_SINGLE":
        operator, operator_ok = topic_address(topics[1])
        source, source_ok = topic_address(topics[2])
        destination, destination_ok = topic_address(topics[3])
        token_id = str(int(data[:64], 16))
        amount = int(data[64:], 16)
        row = finish(common | dict(
            operator=operator, source_account=source, destination_account=destination, token_id=token_id,
            movement_type=flow_type(source, destination, amount), amount_raw=str(amount),
            amount_unit="token_base_units", batch_item_index=0,
        ), evidence if asset_standard != "AMBIGUOUS" else "AMBIGUOUS", operator_ok and source_ok and destination_ok)
        row["event_reference"] = f"{log['log_index']}:0"
        return [row]
    if layout == "ERC1155_BATCH":
        operator, operator_ok = topic_address(topics[1])
        source, source_ok = topic_address(topics[2])
        destination, destination_ok = topic_address(topics[3])
        canonical = operator_ok and source_ok and destination_ok
        try:
            ids, amounts = uint_arrays(data)
        except ValueError as exc:
            row = common | dict(
                operator=operator, source_account=source, destination_account=destination,
                verification_status=gate("INVALID_ABI", execution, canonical), diagnostic=str(exc),
                event_reference=str(log["log_index"]),
            )
            return [row]
        if not ids:
            row = common | dict(
                operator=operator, source_account=source, destination_account=destination,
                movement_type="EMPTY_BATCH", verification_status=gate("EMPTY_BATCH", execution, canonical),
                event_reference=str(log["log_index"]), diagnostic="EMPTY_BATCH",
            )
            return [row]
        duplicate_ids = {token_id for token_id, count in Counter(ids).items() if count > 1}
        rows = []
        status = evidence if asset_standard != "AMBIGUOUS" else "AMBIGUOUS"
        for index, (token_id, amount) in enumerate(zip(ids, amounts, strict=True)):
            row = finish(dict(common) | dict(
                operator=operator, source_account=source, destination_account=destination,
                token_id=str(token_id), batch_item_index=index,
                movement_type=flow_type(source, destination, amount), amount_raw=str(amount),
                amount_unit="token_base_units", event_reference=f"{log['log_index']}:{index}",
                diagnostic="DUPLICATE_TOKEN_ID_IN_BATCH" if token_id in duplicate_ids else None,
            ), status, canonical)
            rows.append(row)
        return rows
    if topic0 in {TRANSFER, SINGLE, BATCH}:
        row = common | dict(
            asset_standard="UNKNOWN", verification_status=gate("INVALID_ABI", execution),
            diagnostic="RECOGNIZED_SIGNATURE_BAD_LAYOUT",
        )
        return [row]
    row = common | dict(asset_standard="UNKNOWN", verification_status=gate("UNKNOWN_STANDARD", execution),
                        diagnostic="NO_RECOGNIZED_LAYOUT")
    return [row]


def uint_arrays(data):
    if len(data) < 128 or len(data) % 64:
        raise ValueError("MALFORMED_DYNAMIC_ARRAY")

    def word(byte_offset):
        start = byte_offset * 2
        if start < 0 or start + 64 > len(data):
            raise ValueError("MALFORMED_DYNAMIC_ARRAY")
        return int(data[start:start + 64], 16)

    def array(offset):
        length = word(offset)
        if length > MAX_BATCH:
            raise ValueError("ARRAY_LENGTH_UNSUPPORTED")
        values = []
        for index in range(length):
            values.append(word(offset + 32 + index * 32))
        return values

    ids = array(word(0))
    amounts = array(word(32))
    if len(ids) != len(amounts):
        raise ValueError("ARRAY_LENGTH_MISMATCH")
    return ids, amounts


def resolve_indexes(instruction):
    static = list(instruction.get("account_keys") or [])
    loaded = list(instruction.get("loaded_writable") or []) + list(instruction.get("loaded_readonly") or [])
    table = static + loaded
    resolved = []
    missing = False
    for index in instruction.get("account_indexes") or []:
        if not isinstance(index, int) or index < 0 or index >= len(table):
            resolved.append(None)
            missing = True
        else:
            resolved.append(table[index])
    program = instruction.get("program_id")
    program_index = instruction.get("program_id_index")
    if program_index is not None:
        if program_index < 0 or program_index >= len(table):
            program = None
            missing = True
        else:
            program = table[program_index]
    return resolved, program, missing


def solana_rows(instruction):
    execution = "failed" if instruction.get("transaction_status") != "success" else "success"
    accounts, program, missing = resolve_indexes(instruction)
    data = hex_body(instruction.get("data_hex"))
    inner = instruction.get("inner_instruction_index")
    path = f"{instruction['instruction_index']}.{inner if inner is not None else -1}"
    common = blank(
        case_id=instruction["case_id"], blockchain="solana", network=instruction.get("network", "mainnet"),
        transaction_id=instruction["signature"], block_reference=str(instruction["slot"]),
        block_hash=instruction["block_hash"], event_reference=path, evidence_type="instruction",
        execution_status=execution, program_id=program, instruction_index=instruction["instruction_index"],
        inner_instruction_index=inner, parent_instruction_index=instruction.get("parent_instruction_index"),
    )
    if data is None or len(data) < 2 or len(data) % 2:
        common.update(verification_status="INVALID_INSTRUCTION", diagnostic="MALFORMED_INSTRUCTION")
        return [common]
    if missing:
        common.update(verification_status="UNRESOLVED_ADDRESS", diagnostic="ADDRESS_LOOKUP_MISS")
        return [common]
    if program not in {TOKEN_PROGRAM, TOKEN_2022}:
        common.update(asset_standard="UNKNOWN", verification_status="UNKNOWN_PROGRAM", diagnostic="NOT_TOKEN_PROGRAM")
        return [common]
    asset_standard = "SPL_TOKEN" if program == TOKEN_PROGRAM else "TOKEN2022"
    discriminator = int(data[:2], 16)
    layout = LAYOUTS.get(discriminator)
    if layout is None:
        common.update(asset_standard=asset_standard, verification_status="UNSUPPORTED_INSTRUCTION",
                      diagnostic=f"DISCRIMINATOR_{discriminator}")
        return [common]
    name, roles, amount_layout = layout
    payload = bytes.fromhex(data[2:])
    expected = {None: 0, "u64": 8, "u64u8": 9}[amount_layout]
    if len(payload) != expected or len(accounts) < len(roles):
        common.update(asset_standard=asset_standard, instruction_type=name,
                      verification_status="INVALID_INSTRUCTION", diagnostic="ACCOUNT_OR_DATA_LAYOUT")
        return [common]
    extra_accounts = len(accounts) > len(roles)
    named = dict(zip(roles, accounts, strict=False))
    owners = instruction.get("owners") or {}
    extensions = instruction.get("extensions") or []
    extension_kinds = {item["kind"] for item in extensions}
    amount = int.from_bytes(payload[:8], "little") if amount_layout else None
    checked_decimals = payload[8] if amount_layout == "u64u8" else None
    decimals = usable_decimals(instruction)
    if checked_decimals is not None and decimals is not None and checked_decimals != decimals:
        common.update(asset_standard=asset_standard, instruction_type=name, verification_status="INVALID_INSTRUCTION",
                      diagnostic="CHECKED_DECIMALS_MISMATCH")
        return [common]
    if decimals is None and checked_decimals is not None and instruction.get("decimals_scope") in {"synthetic_defined", "historical_block"}:
        decimals = checked_decimals
    status = "INSTRUCTION_OBSERVED"
    diagnostic = None
    origin = recipient = fee = None
    movement = None
    source = destination = authority = mint = token_account = None
    if name in {"Transfer", "TransferChecked"}:
        source, destination, authority = named["source"], named["destination"], named["authority"]
        mint = named.get("mint")
        movement = "ZERO_AMOUNT" if amount == 0 else "TRANSFER"
        origin = str(amount)
        recipient = str(amount)
        fee = "0"
    elif name in {"MintTo", "MintToChecked"}:
        mint, destination, authority = named["mint"], named["destination"], named["authority"]
        movement = "MINT"
        origin = recipient = str(amount)
        fee = "0"
    elif name in {"Burn", "BurnChecked"}:
        token_account, mint, authority = named["account"], named["mint"], named["authority"]
        source = token_account
        movement = "BURN"
        origin = str(amount)
        recipient = "0"
        fee = "0"
    elif name == "CloseAccount":
        movement = "ACCOUNT_CLOSE"
        source = named["token_account"]
        destination = named["lamport_destination"]
        authority = named["authority"]
        diagnostic = "LAMPORT_DESTINATION_IS_NOT_A_TOKEN_TRANSFER"
        status = "NOT_A_TOKEN_AMOUNT"
    elif name == "SyncNative":
        movement = "SYNC_NATIVE"
        source = named["token_account"]
        diagnostic = "NATIVE_BALANCE_SYNC_NOT_A_PEER_TRANSFER"
        status = "NOT_A_TOKEN_AMOUNT"
    elif name == "InitializeAccount":
        movement = "ACCOUNT_INIT"
        token_account = named["token_account"]
        mint = named["mint"]
        diagnostic = "INITIALIZATION_IS_NOT_A_TRANSFER"
        status = "NOT_A_TOKEN_AMOUNT"
        destination = None
        source = token_account
    if asset_standard == "TOKEN2022":
        if "confidential_transfer" in extension_kinds:
            status = "UNSUPPORTED_CONFIDENTIAL_TRANSFER"
            origin = recipient = fee = amount = None
            movement = "UNSUPPORTED_EXTENSION"
            diagnostic = "CONFIDENTIAL_AMOUNT_UNOBSERVED"
        elif "transfer_hook" in extension_kinds or (extra_accounts and name.startswith("Transfer")):
            status = "UNSUPPORTED_TRANSFER_HOOK"
            diagnostic = "EXTRA_ACCOUNTS_OR_HOOK"
            recipient = fee = None
        elif name.startswith("Transfer"):
            fee_config = next((item for item in extensions if item["kind"] == "transfer_fee"), None)
            if fee_config is None:
                status = "TOKEN2022_EXTENSIONS_UNVERIFIED"
                recipient = None
                fee = None
                diagnostic = "RECIPIENT_AMOUNT_NOT_ASSUMED"
            elif fee_config.get("scope") not in {"synthetic_defined", "historical_slot"}:
                status = "FEE_CONFIG_NOT_HISTORICAL"
                recipient = None
                fee = None
            else:
                charged = transfer_fee(amount, fee_config["basis_points"], fee_config["maximum_fee"])
                fee = str(charged)
                recipient = str(amount - charged)
                status = "FEE_MODEL_APPLIED"
                diagnostic = "FEE_WITHHELD_FROM_TRANSFER_AMOUNT"
        elif extra_accounts:
            status = "UNSUPPORTED_EXTENSION"
            diagnostic = "EXTRA_ACCOUNTS"
    elif extra_accounts:
        status = "INVALID_INSTRUCTION"
        diagnostic = "UNEXPECTED_EXTRA_ACCOUNT"
    if asset_standard == "TOKEN2022" and status == "INSTRUCTION_OBSERVED":
        status = "TOKEN2022_EXTENSIONS_UNVERIFIED"
        diagnostic = "EXTENSIONS_NOT_VERIFIED"
    if amount is not None and amount > UINT64_MAX:
        status = "INVALID_INSTRUCTION"
        diagnostic = "AMOUNT_OUT_OF_RANGE"
    if execution != "success" and status not in {"INVALID_INSTRUCTION"}:
        status = "NOT_EXECUTED"
        diagnostic = (diagnostic + ";" if diagnostic else "") + "FAILED_TRANSACTION_IS_INTENT_ONLY"
    token_movement = movement in {"TRANSFER", "ZERO_AMOUNT", "MINT", "BURN"}
    source_owner = owners.get(source) if token_movement and source else None
    destination_owner = owners.get(destination) if token_movement and destination else None
    amount_raw = origin if token_movement else None
    row = common | dict(
        asset_standard=asset_standard, candidate_standard=asset_standard, asset_id=mint,
        source_account=source, destination_account=destination, source_owner=source_owner,
        destination_owner=destination_owner, authority=authority, movement_type=movement,
        amount_raw=amount_raw, amount_unit="token_base_units" if amount_raw is not None else None,
        decimals=decimals if amount_raw is not None else None,
        amount_display=display_amount(amount_raw, decimals) if amount_raw is not None else None,
        origin_amount_raw=origin, recipient_amount_raw=recipient, fee_raw=fee,
        verification_status=status, instruction_type=name, diagnostic=diagnostic,
    )
    if name == "InitializeAccount":
        row["source_owner"] = named.get("owner")
        row["destination_owner"] = None
    return [row]


OBSERVED = {"INTERFACE_CONFIRMED", "LAYOUT_ONLY", "INSTRUCTION_OBSERVED", "FEE_MODEL_APPLIED"}


def decode_bundle(bundle):
    log_counts = Counter(
        (log["transaction_hash"].lower(), log["log_index"]) for log in bundle.get("logs", [])
    )
    instruction_counts = Counter(
        (instruction["signature"], instruction["instruction_index"], instruction.get("inner_instruction_index"))
        for instruction in bundle.get("instructions", [])
    )
    flat = []
    for log in bundle.get("logs", []):
        rows = ethereum_rows(log)
        if log_counts[(log["transaction_hash"].lower(), log["log_index"])] > 1:
            for row in rows:
                if row["verification_status"] in OBSERVED:
                    row["verification_status"] = "DUPLICATE_EVENT"
                    row["diagnostic"] = "DUPLICATE_EVENT_IDENTITY"
        flat.extend(rows)
    for instruction in bundle.get("instructions", []):
        rows = solana_rows(instruction)
        identity = (instruction["signature"], instruction["instruction_index"], instruction.get("inner_instruction_index"))
        if instruction_counts[identity] > 1:
            for row in rows:
                if row["verification_status"] in OBSERVED:
                    row["verification_status"] = "DUPLICATE_EVENT"
                    row["diagnostic"] = "DUPLICATE_EVENT_IDENTITY"
        flat.extend(rows)
    flat.sort(key=movement_sort_key)
    return flat
