"""Hand-built raw fixtures. This module packs bytes; it does not classify movements."""

from decode import BATCH, SINGLE, TOKEN_2022, TOKEN_PROGRAM, TRANSFER, ZERO

A = "0x" + "11" * 20
B = "0x" + "22" * 20
OPERATOR = "0x" + "33" * 20
TOKEN = "0x" + "ab" * 20
GAP = "0x" + "44" * 20
GAP_TOKEN = "0x" + "55" * 20
NFT = "0x" + "cd" * 20
MULTI = "0x" + "ef" * 20
SRC = "syn_source_token_account"
DEST = "syn_destination_token_account"
OWNER_SRC = "syn_source_owner"
OWNER_DEST = "syn_destination_owner"
AUTHORITY = "syn_authority"
MINT = "syn_mint"
LAMPORT_DEST = "syn_lamport_destination"


def indexed(address):
    return "0x" + "00" * 12 + address[2:]


def word(number):
    if not 0 <= number < 2**256:
        raise ValueError("word out of range")
    return f"{number:064x}"


def data_hex(*numbers):
    return "0x" + "".join(word(number) for number in numbers)


def batch_data(ids, values):
    ids_offset = 64
    values_offset = 64 + 32 + 32 * len(ids)
    return data_hex(ids_offset, values_offset, len(ids), *ids, len(values), *values)


def u64(number):
    return number.to_bytes(8, "little").hex()


def log(case_id, address, topics, data, **extra):
    number = extra.pop("n", 1)
    row = {
        "case_id": case_id,
        "network": "mainnet",
        "block_number": extra.pop("block_number", 1_000 + number),
        "block_hash": extra.pop("block_hash", "0x" + word(number)),
        "transaction_hash": extra.pop("transaction_hash", "0x" + word(10_000 + number)),
        "transaction_index": 0,
        "transaction_status": extra.pop("transaction_status", "success"),
        "log_index": extra.pop("log_index", 0),
        "removed": extra.pop("removed", False),
        "address": address,
        "topics": topics,
        "data": data,
        "interfaces": extra.pop("interfaces", []),
        "decimals": extra.pop("decimals", None),
        "decimals_scope": extra.pop("decimals_scope", None),
    }
    if extra:
        raise ValueError(f"unused log fields: {sorted(extra)}")
    return row


def instruction(case_id, program, keys, indexes, data, **extra):
    row = {
        "case_id": case_id,
        "network": "mainnet",
        "slot": extra.pop("slot", 50_000),
        "block_height": 40_000,
        "block_hash": "syn_" + case_id,
        "signature": extra.pop("signature", "sig_" + case_id),
        "transaction_status": extra.pop("transaction_status", "success"),
        "instruction_index": extra.pop("instruction_index", 0),
        "inner_instruction_index": extra.pop("inner_instruction_index", None),
        "parent_instruction_index": extra.pop("parent_instruction_index", None),
        "program_id": program,
        "program_id_index": extra.pop("program_id_index", None),
        "account_keys": keys,
        "account_indexes": indexes,
        "loaded_writable": extra.pop("loaded_writable", []),
        "loaded_readonly": extra.pop("loaded_readonly", []),
        "data_hex": data,
        "owners": extra.pop("owners", {}),
        "extensions": extra.pop("extensions", []),
        "decimals": extra.pop("decimals", None),
        "decimals_scope": extra.pop("decimals_scope", None),
    }
    if extra:
        raise ValueError(f"unused instruction fields: {sorted(extra)}")
    return row


def bundle():
    transfer_topics = [TRANSFER, indexed(A), indexed(B)]
    logs = [
        log("erc20-transfer", TOKEN, transfer_topics, data_hex(1_500_000), n=1, interfaces=["ERC20"], decimals=6, decimals_scope="synthetic_defined"),
        log("erc20-mint", TOKEN, [TRANSFER, indexed(ZERO), indexed(B)], data_hex(1000), n=2, interfaces=["ERC20"], decimals=18, decimals_scope="synthetic_defined"),
        log("erc20-burn", TOKEN, [TRANSFER, indexed(A), indexed(ZERO)], data_hex(5), n=3, interfaces=["ERC20"], decimals=18, decimals_scope="synthetic_defined"),
        log("erc20-zero", TOKEN, transfer_topics, data_hex(0), n=4, interfaces=["ERC20"], decimals=6, decimals_scope="synthetic_defined"),
        log("erc20-self", TOKEN, [TRANSFER, indexed(A), indexed(A)], data_hex(7), n=5, interfaces=["ERC20"], decimals=6, decimals_scope="synthetic_defined"),
        log("erc20-uint256", TOKEN, transfer_topics, "0x" + "ff" * 32, n=6, interfaces=["ERC20"], decimals_scope="synthetic_defined"),
        log("erc20-78digit", TOKEN, transfer_topics, data_hex(10**77), n=7, interfaces=["ERC20"], decimals_scope="synthetic_defined"),
        log("erc20-display-18", TOKEN, transfer_topics, data_hex(1), n=8, interfaces=["ERC20"], decimals=18, decimals_scope="synthetic_defined"),
        log("erc20-missing-decimals", TOKEN, transfer_topics, data_hex(5), n=9, interfaces=["ERC20"]),
        log("erc721-transfer", NFT, [TRANSFER, indexed(A), indexed(B), "0x" + word(42)], "0x", n=10, interfaces=["ERC721"]),
        log("ambiguous-erc20-layout", TOKEN, transfer_topics, data_hex(9), n=11, interfaces=["ERC721"], decimals=6, decimals_scope="synthetic_defined"),
        log("ambiguous-erc721-layout", NFT, [TRANSFER, indexed(A), indexed(B), "0x" + word(42)], "0x", n=12, interfaces=["ERC20"]),
        log("erc721-layout-only", NFT, [TRANSFER, indexed(A), indexed(B), "0x" + word(7)], "0x", n=13),
        log("erc1155-single", MULTI, [SINGLE, indexed(OPERATOR), indexed(A), indexed(B)], data_hex(7, 3), n=14, interfaces=["ERC1155"]),
        log("erc1155-batch", MULTI, [BATCH, indexed(OPERATOR), indexed(A), indexed(B)], batch_data([1, 2], [5, 9]), n=15, interfaces=["ERC1155"]),
        log("erc1155-mismatch", MULTI, [BATCH, indexed(OPERATOR), indexed(A), indexed(B)], batch_data([1, 2], [5])[:-64], n=16, interfaces=["ERC1155"]),
        log("erc1155-empty", MULTI, [BATCH, indexed(OPERATOR), indexed(A), indexed(B)], batch_data([], []), n=17, interfaces=["ERC1155"]),
        log("erc1155-duplicate-id", MULTI, [BATCH, indexed(OPERATOR), indexed(A), indexed(B)], batch_data([4, 4], [1, 2]), n=18, interfaces=["ERC1155"]),
        log("erc20-truncated", TOKEN, transfer_topics, "0x1234", n=19, interfaces=["ERC20"]),
        log("erc20-duplicate", TOKEN, transfer_topics, data_hex(4), n=20, interfaces=["ERC20"], decimals=6, decimals_scope="synthetic_defined", transaction_hash="0x" + "44" * 32, log_index=3),
        log("erc20-duplicate", TOKEN, transfer_topics, data_hex(4), n=21, interfaces=["ERC20"], decimals=6, decimals_scope="synthetic_defined", transaction_hash="0x" + "44" * 32, log_index=3),
        log("erc20-reverted", TOKEN, transfer_topics, data_hex(8), n=22, interfaces=["ERC20"], transaction_status="reverted"),
        log("erc20-removed", TOKEN, transfer_topics, data_hex(8), n=23, interfaces=["ERC20"], removed=True),
        log("unknown-topic", TOKEN, ["0x" + "12" * 32], "0x", n=24),
        log("erc20-noncanonical", TOKEN, [TRANSFER, "0x" + "ff" * 12 + A[2:], indexed(B)], data_hex(2), n=25, interfaces=["ERC20"]),
        log("erc20-balance-gap", GAP_TOKEN, [TRANSFER, indexed(GAP), indexed(B)], data_hex(10), n=26, interfaces=["ERC20"], decimals=0, decimals_scope="synthetic_defined"),
    ]
    # The mismatch fixture above sliced one word off a well-formed two-and-one array.
    # Rebuild it explicitly so the length header says 2 and 1.
    logs[15]["data"] = data_hex(64, 64 + 32 + 64, 2, 1, 2, 1, 5)
    owners = {SRC: OWNER_SRC, DEST: OWNER_DEST}
    instructions = [
        instruction("spl-transfer", TOKEN_PROGRAM, [SRC, DEST, AUTHORITY], [0, 1, 2], "03" + u64(100), owners=owners),
        instruction("spl-transfer-checked", TOKEN_PROGRAM, [SRC, MINT, DEST, AUTHORITY], [0, 1, 2, 3], "0c" + u64(250) + "09", owners=owners, decimals=9, decimals_scope="synthetic_defined"),
        instruction("spl-mint", TOKEN_PROGRAM, [MINT, DEST, AUTHORITY], [0, 1, 2], "07" + u64(1000), owners={DEST: OWNER_DEST}),
        instruction("spl-burn", TOKEN_PROGRAM, [SRC, MINT, AUTHORITY], [0, 1, 2], "08" + u64(40), owners={SRC: OWNER_SRC}),
        instruction("spl-inner", TOKEN_PROGRAM, [SRC, DEST, AUTHORITY], [0, 1, 2], "03" + u64(15), owners=owners, instruction_index=2, inner_instruction_index=0, parent_instruction_index=2),
        instruction("spl-versioned", None, [AUTHORITY, DEST, TOKEN_PROGRAM], [3, 1, 0], "03" + u64(60), owners=owners, loaded_writable=[SRC], program_id_index=2),
        instruction("spl-failed", TOKEN_PROGRAM, [SRC, DEST, AUTHORITY], [0, 1, 2], "03" + u64(12), owners=owners, transaction_status="failed"),
        instruction("spl-close", TOKEN_PROGRAM, [SRC, LAMPORT_DEST, AUTHORITY], [0, 1, 2], "09"),
        instruction("spl-sync", TOKEN_PROGRAM, [SRC], [0], "11"),
        instruction("spl-init", TOKEN_PROGRAM, [SRC, MINT, OWNER_SRC], [0, 1, 2], "01"),
        instruction("token2022-fee", TOKEN_2022, [SRC, MINT, DEST, AUTHORITY], [0, 1, 2, 3], "0c" + u64(10_000) + "06", owners=owners, decimals=6, decimals_scope="synthetic_defined", extensions=[{"kind": "transfer_fee", "basis_points": 100, "maximum_fee": 1_000_000, "scope": "synthetic_defined"}]),
        instruction("token2022-fee-ceil", TOKEN_2022, [SRC, MINT, DEST, AUTHORITY], [0, 1, 2, 3], "0c" + u64(1) + "06", owners=owners, decimals=6, decimals_scope="synthetic_defined", extensions=[{"kind": "transfer_fee", "basis_points": 1, "maximum_fee": 50, "scope": "synthetic_defined"}]),
        instruction("token2022-unverified", TOKEN_2022, [SRC, DEST, AUTHORITY], [0, 1, 2], "03" + u64(70), owners=owners),
        instruction("token2022-confidential", TOKEN_2022, [SRC, DEST, AUTHORITY], [0, 1, 2], "03" + u64(70), extensions=[{"kind": "confidential_transfer"}]),
        instruction("token2022-hook", TOKEN_2022, [SRC, DEST, AUTHORITY, "syn_hook_program"], [0, 1, 2, 3], "03" + u64(80), extensions=[{"kind": "transfer_hook"}]),
        instruction("spl-u64-max", TOKEN_PROGRAM, [SRC, DEST, AUTHORITY], [0, 1, 2], "03" + u64(2**64 - 1), owners=owners),
        instruction("spl-zero", TOKEN_PROGRAM, [SRC, DEST, AUTHORITY], [0, 1, 2], "03" + u64(0), owners=owners),
        instruction("spl-missing-decimals", TOKEN_PROGRAM, [SRC, DEST, AUTHORITY], [0, 1, 2], "03" + u64(11), owners=owners),
        instruction("spl-unresolved", TOKEN_PROGRAM, [SRC, DEST, AUTHORITY], [0, 1, 9], "03" + u64(1)),
        instruction("unknown-program", "11111111111111111111111111111111", [SRC, DEST, AUTHORITY], [0, 1, 2], "03" + u64(1)),
    ]
    return {
        "logs": logs,
        "instructions": instructions,
        "balances": [{
            "case_id": "erc20-balance-gap",
            "blockchain": "ethereum",
            "level": "address",
            "account": GAP,
            "asset_id": GAP_TOKEN,
            "pre_raw": "100",
            "post_raw": "50",
        }],
        "boundaries": [
            {"case_id": "native-eth", "asset_standard": "NATIVE_ETH", "disposition": "DEFERRED_TO_V0_3_NATIVE_MOVEMENT"},
            {"case_id": "native-sol", "asset_standard": "NATIVE_SOL", "disposition": "DEFERRED_TO_V0_3_NATIVE_MOVEMENT"},
            {"case_id": "fee-on-transfer", "asset_standard": "ERC20", "disposition": "UNSUPPORTED_MECHANISM"},
            {"case_id": "rebasing", "asset_standard": "ERC20", "disposition": "UNSUPPORTED_MECHANISM"},
            {"case_id": "proxy-upgrade", "asset_standard": "UNKNOWN", "disposition": "UNSUPPORTED_MECHANISM"},
            {"case_id": "balance-without-transfer-event", "asset_standard": "ERC20", "disposition": "UNSUPPORTED_MECHANISM"},
        ],
    }
