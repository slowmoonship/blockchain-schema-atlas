"""Collect a few historical Ethereum and Solana token samples from public RPC.

Raw responses stay in the ignored internal directory. The public evidence file
records block identity, decoded fields, and whether a second endpoint agreed.
"""

import json
import sys
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "scripts/token_movements"))

from decode import decode_bundle

INTERNAL = ROOT / "data/token_movements/internal/rpc"
PUBLIC = ROOT / "data/token_movements/rpc_evidence.json"
ETH = ["https://ethereum.publicnode.com", "https://eth.drpc.org"]
SOL = ["https://solana-rpc.publicnode.com", "https://api.mainnet-beta.solana.com"]
TRANSFER = "0xddf252ad1be2c89b69c2b068fc378daa952ba7f163c4a11628f55a4df523b3ef"
SINGLE = "0xc3d58168c5ae7397731d063d5bbf3d657854427343f4c083240f7aacaa2d0f62"
BATCH = "0x4a39dc06d4c0dbc64b70af90fd698a233a518aa5d07e595d983b8c0526c8f7fb"
USDC = "0xA0b86991c6218b36c1d19D4a2e9Eb0cE3606eB48"
BAYC = "0xBC4CA0EdA7647A8aB7C2061c2E118A18a936f13D"
ERC1155 = "0x495f947276749Ce646f68AC8c248420045cb7b5e"
TOKEN_PROGRAM = "TokenkegQfeZyiNwAJbNbGKPFXCWuBvf9Ss623VQ5DA"
TOKEN_2022 = "TokenzQdBNbLqP5VEhdkAS6EPFLC1PHnBqCXEpPxuEb"
PROXIES = {"http": "http://127.0.0.1:7891", "https": "http://127.0.0.1:7891"}


def write_json(path, value, private=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(json.dumps(value, indent=2, ensure_ascii=False) + "\n")
    if private:
        temporary.chmod(0o600)
    temporary.replace(path)


def rpc(url, method, params):
    response = requests.post(
        url, json={"jsonrpc": "2.0", "id": 1, "method": method, "params": params},
        timeout=40, proxies=PROXIES,
    )
    response.raise_for_status()
    body = response.json()
    if body.get("error"):
        message = body["error"].get("message", "rpc error") if isinstance(body.get("error"), dict) else "rpc error"
        raise RuntimeError(message[:180])
    return body["result"]


def first(calls):
    errors = []
    for url, method, params in calls:
        try:
            return url, rpc(url, method, params)
        except (requests.RequestException, RuntimeError, KeyError) as exc:
            errors.append(str(exc)[:160])
    raise RuntimeError("all endpoints failed: " + ",".join(errors))


def word(data):
    body = data[2:] if data.startswith("0x") else data
    return str(int(body[-64:], 16))


def eth_logs(address, topics, start, end):
    params = [{"fromBlock": hex(start), "toBlock": hex(end), "address": address, "topics": topics}]
    calls = [(url, "eth_getLogs", params) for url in ETH]
    return first(calls)


def find_eth(address, topics, origin, width, attempts):
    for step in range(attempts):
        end = origin - step * width
        start = end - width + 1
        url, logs = eth_logs(address, topics, start, end)
        if logs:
            return url, logs[0], start, end, len(logs)
    return None, None, None, None, 0


def ethereum(origin):
    samples = []
    specs = [
        ("erc20-transfer", USDC, [TRANSFER], "ERC-20 Transfer"),
        ("erc721-transfer", BAYC, [TRANSFER], "ERC-721 Transfer"),
        ("erc1155-single", ERC1155, [SINGLE], "ERC-1155 TransferSingle"),
        ("erc1155-batch", ERC1155, [BATCH], "ERC-1155 TransferBatch"),
    ]
    for case_id, address, topics, reason in specs:
        try:
            url, log, start, end, count = find_eth(address, topics, origin, 40, 8)
        except RuntimeError as exc:
            samples.append({"case_id": case_id, "status": "RPC_REQUEST_FAILED", "reason": reason, "error": str(exc)})
            continue
        if log is None:
            samples.append({"case_id": case_id, "status": "NOT_FOUND_IN_SAMPLED_WINDOW", "reason": reason})
            continue
        try:
            receipt_url, receipt = first([
                (endpoint, "eth_getTransactionReceipt", [log["transactionHash"]])
                for endpoint in ETH if endpoint != url
            ])
        except RuntimeError as exc:
            samples.append({"case_id": case_id, "status": "PRIMARY_ONLY", "reason": reason, "error": str(exc),
                            "block_number": int(log["blockNumber"], 16), "transaction_hash": log["transactionHash"]})
            continue
        match = next(item for item in receipt["logs"] if item["logIndex"] == log["logIndex"])
        same = all(match[key].lower() == log[key].lower() for key in ("address", "data", "transactionHash"))
        same = same and [topic.lower() for topic in match["topics"]] == [topic.lower() for topic in log["topics"]]
        block_url, block = first([(ETH[0], "eth_getBlockByNumber", [log["blockNumber"], False])])
        hand = None
        if case_id == "erc20-transfer" and len(log["topics"]) == 3 and len(log["data"]) == 66:
            hand = word(log["data"])
        samples.append({
            "case_id": case_id, "status": "RPC_OBSERVED", "reason": reason,
            "block_number": int(log["blockNumber"], 16),
            "block_hash": log["blockHash"],
            "block_time": int(block["timestamp"], 16),
            "transaction_hash": log["transactionHash"],
            "log_index": int(log["logIndex"], 16),
            "address": log["address"],
            "topics": len(log["topics"]),
            "data_bytes": (len(log["data"]) - 2) // 2,
            "removed": log.get("removed") is True,
            "search_window": [start, end],
            "logs_in_window": count,
            "primary_endpoint_host": url.split("/")[2],
            "receipt_endpoint_host": receipt_url.split("/")[2],
            "receipt_fields_agree": same,
            "independent_hex_amount": hand,
            "log": log,
            "receipt_status": receipt["status"],
        })
    return samples


def solana():
    samples = []
    wanted = {"transfer", "transferChecked", "mintTo", "burn"}
    found = {}
    before = None
    for page in range(3):
        params = [TOKEN_PROGRAM, {"limit": 25}]
        if before:
            params[1]["before"] = before
        url, signatures = first([(endpoint, "getSignaturesForAddress", params) for endpoint in SOL])
        if not signatures:
            break
        before = signatures[-1]["signature"]
        for item in signatures:
            if item.get("err"):
                continue
            try:
                tx_url, tx = first([(endpoint, "getTransaction", [item["signature"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}]) for endpoint in SOL])
            except RuntimeError:
                continue
            if not tx:
                continue
            message = tx["transaction"]["message"]
            for index, instruction in enumerate(message.get("instructions") or []):
                parsed = instruction.get("parsed")
                if not isinstance(parsed, dict) or instruction.get("programId") != TOKEN_PROGRAM:
                    continue
                kind = parsed.get("type")
                info = parsed.get("info") or {}
                if kind == "transfer" and "amount" not in info:
                    continue
                if kind in wanted and kind not in found:
                    found[kind] = (url, tx_url, item, tx, index, None, instruction)
            for group in tx.get("meta", {}).get("innerInstructions") or []:
                for inner_index, instruction in enumerate(group.get("instructions") or []):
                    parsed = instruction.get("parsed")
                    info = parsed.get("info") if isinstance(parsed, dict) else {}
                    if isinstance(parsed, dict) and instruction.get("programId") == TOKEN_PROGRAM and parsed.get("type") == "transfer" and "amount" in info and "inner-transfer" not in found:
                        found["inner-transfer"] = (url, tx_url, item, tx, group["index"], inner_index, instruction)
            if wanted.issubset(found) and "inner-transfer" in found:
                break
        if wanted.issubset(found) and "inner-transfer" in found:
            break
    for kind, payload in found.items():
        url, tx_url, item, tx, index, inner, instruction = payload
        info = instruction["parsed"]["info"]
        amount = info.get("amount") or (info.get("tokenAmount") or {}).get("amount")
        samples.append({
            "case_id": "spl-" + kind,
            "status": "RPC_OBSERVED",
            "reason": "SPL Token parsed instruction",
            "slot": tx["slot"],
            "block_time": tx.get("blockTime"),
            "signature": item["signature"],
            "instruction_index": index,
            "inner_instruction_index": inner,
            "instruction_type": instruction["parsed"]["type"],
            "program_id": instruction.get("programId"),
            "amount": amount,
            "decimals": (info.get("tokenAmount") or {}).get("decimals"),
            "mint": info.get("mint"),
            "source": info.get("source") or info.get("account"),
            "destination": info.get("destination"),
            "authority": info.get("authority") or info.get("mintAuthority"),
            "primary_endpoint_host": url.split("/")[2],
            "transaction_endpoint_host": tx_url.split("/")[2],
            "bigquery_instruction_verification": "NOT_RUN",
        })
    for kind in wanted:
        if kind not in found:
            samples.append({"case_id": "spl-" + kind, "status": "NOT_FOUND_IN_SAMPLED_WINDOW", "reason": "SPL Token parsed instruction"})
    hook_url, hook_sigs = first([(SOL[0], "getSignaturesForAddress", [TOKEN_2022, {"limit": 30}])])
    token2022 = {"case_id": "token2022-sample", "status": "NOT_FOUND_IN_SAMPLED_WINDOW", "signatures_seen": len(hook_sigs or []), "endpoint_host": hook_url.split("/")[2]}
    for item in hook_sigs or []:
        if item.get("err"):
            continue
        try:
            tx_url, tx = first([(SOL[1], "getTransaction", [item["signature"], {"encoding": "jsonParsed", "maxSupportedTransactionVersion": 0}])])
        except RuntimeError:
            continue
        if not tx:
            continue
        instructions = list(tx["transaction"]["message"].get("instructions") or [])
        for group in tx.get("meta", {}).get("innerInstructions") or []:
            instructions.extend(group.get("instructions") or [])
        for instruction in instructions:
            parsed = instruction.get("parsed")
            if instruction.get("programId") == TOKEN_2022 and isinstance(parsed, dict) and parsed.get("type") in {"transfer", "transferChecked"}:
                info = parsed["info"]
                token2022 = {
                    "case_id": "token2022-transfer",
                    "status": "RPC_OBSERVED_EXTENSIONS_UNVERIFIED",
                    "reason": "Token-2022 parsed transfer without a historical fee configuration in the transaction",
                    "slot": tx["slot"],
                    "block_time": tx.get("blockTime"),
                    "signature": item["signature"],
                    "instruction_type": parsed["type"],
                    "amount": info.get("amount") or info.get("tokenAmount", {}).get("amount"),
                    "endpoint_host": tx_url.split("/")[2],
                    "fee_observed": False,
                    "confidential_transfer": "UNSUPPORTED",
                    "transfer_hook": "UNSUPPORTED",
                }
                break
        if token2022["status"] != "NOT_FOUND_IN_SAMPLED_WINDOW":
            break
    samples.append(token2022)
    return samples


def main():
    _, origin_hex = first([(ETH[0], "eth_blockNumber", [])])
    origin = int(origin_hex, 16) - 80
    eth = ethereum(origin)
    sol = solana()
    write_json(INTERNAL / "ethereum.json", eth, private=True)
    write_json(INTERNAL / "solana.json", sol, private=True)
    public_eth = []
    for row in eth:
        if row["status"] != "RPC_OBSERVED":
            public_eth.append(row)
            continue
        log = row["log"]
        source = {"logs": [{
            "case_id": row["case_id"], "block_number": row["block_number"], "block_hash": row["block_hash"],
            "transaction_hash": row["transaction_hash"], "log_index": row["log_index"], "removed": row["removed"],
            "transaction_status": "success" if row["receipt_status"] == "0x1" else "reverted",
            "address": log["address"], "topics": log["topics"], "data": log["data"],
            "interfaces": [], "decimals": None, "decimals_scope": None,
        }], "instructions": [], "balances": [], "boundaries": []}
        decoded = decode_bundle(source)
        sql = sql_rows_for(source)
        amount = decoded[0]["amount_raw"] if decoded else None
        public_eth.append({
            key: row[key] for key in (
                "case_id", "status", "reason", "block_number", "block_time", "transaction_hash", "log_index",
                "topics", "data_bytes", "removed", "receipt_fields_agree", "independent_hex_amount",
            )
        } | {
            "decoded_amount_raw": amount,
            "decoded_standard": decoded[0]["asset_standard"] if decoded else None,
            "decoded_movement": decoded[0]["movement_type"] if decoded else None,
            "sql_amount_agrees": bool(sql) and sql[0]["amount_raw"] == amount,
            "hand_amount_agrees": row["independent_hex_amount"] is None or row["independent_hex_amount"] == amount,
            "bigquery_log_verification": "NOT_RUN",
        })
    public = {
        "ethereum": public_eth,
        "solana": sol,
        "note": "RPC observations are not BigQuery public-table verification. Raw responses are not published.",
    }
    write_json(PUBLIC, public)
    print(json.dumps({
        "ethereum": [(row["case_id"], row["status"]) for row in public_eth],
        "solana": [(row["case_id"], row["status"]) for row in sol],
    }))


def sql_rows_for(source):
    from sql_runner import connection
    from decode import COLUMNS, movement_sort_key
    con = connection(source)
    result = con.execute("SELECT * FROM movements").fetchall()
    names = [item[0] for item in con.description]
    rows = []
    for record in result:
        row = dict(zip(names, record, strict=True))
        for key in ("batch_item_index", "instruction_index", "inner_instruction_index", "parent_instruction_index", "decimals"):
            row[key] = None if row[key] is None else int(row[key])
        rows.append({key: row.get(key) for key in COLUMNS})
    rows.sort(key=movement_sort_key)
    return rows


if __name__ == "__main__":
    main()
