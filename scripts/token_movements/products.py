"""Business products over decoded movement rows.

Completed products keep executed, unambiguous rows. Diagnostics stay in the
movement fact and are not deleted.
"""

from amounts import dec_add, dec_sub

FUNGIBLE = {"ERC20", "SPL_TOKEN", "TOKEN2022"}
FUNGIBLE_STATUS = {"INTERFACE_CONFIRMED", "LAYOUT_ONLY", "INSTRUCTION_OBSERVED", "FEE_MODEL_APPLIED"}
NFT_STATUS = {"INTERFACE_CONFIRMED", "LAYOUT_ONLY"}
FLOW_TYPES = {"TRANSFER", "SELF_TRANSFER", "ZERO_AMOUNT", "MINT_CANDIDATE", "BURN_CANDIDATE", "MINT", "BURN"}
SUPPLY_TYPES = {"MINT_CANDIDATE", "BURN_CANDIDATE", "MINT", "BURN"}


def completed(row):
    if row["execution_status"] != "success":
        return False
    if row["asset_standard"] in FUNGIBLE and row["verification_status"] in FUNGIBLE_STATUS:
        return row["movement_type"] in FLOW_TYPES and row["amount_raw"] is not None
    if row["asset_standard"] in {"ERC721", "ERC1155"} and row["verification_status"] in NFT_STATUS:
        return row["movement_type"] in FLOW_TYPES and row["amount_raw"] is not None
    return False


def fungible_transfers(rows):
    return [row for row in rows if completed(row) and row["asset_standard"] in FUNGIBLE]


def nft_movements(rows):
    return [row for row in rows if completed(row) and row["asset_standard"] in {"ERC721", "ERC1155"}]


def mint_burn(rows):
    return [row for row in rows if completed(row) and row["movement_type"] in SUPPLY_TYPES]


def account_flow(rows, balances):
    totals = {}

    def slot(level, account, asset, unit):
        key = (level, account, asset, unit)
        totals.setdefault(key, {"inflow": "0", "outflow": "0"})
        return key

    for row in rows:
        if not completed(row) or row["amount_raw"] is None:
            continue
        asset = row["asset_id"]
        unit = row["amount_unit"]
        if row["blockchain"] == "ethereum":
            level = "address"
            if row["source_account"]:
                totals[slot(level, row["source_account"], asset, unit)]["outflow"] = dec_add(
                    totals[slot(level, row["source_account"], asset, unit)]["outflow"], row["amount_raw"])
            if row["destination_account"]:
                totals[slot(level, row["destination_account"], asset, unit)]["inflow"] = dec_add(
                    totals[slot(level, row["destination_account"], asset, unit)]["inflow"], row["amount_raw"])
        else:
            if row["source_account"]:
                key = slot("token_account", row["source_account"], asset, unit)
                totals[key]["outflow"] = dec_add(totals[key]["outflow"], row["amount_raw"])
            if row["destination_account"] and row["movement_type"] != "ACCOUNT_CLOSE":
                key = slot("token_account", row["destination_account"], asset, unit)
                totals[key]["inflow"] = dec_add(totals[key]["inflow"], row["amount_raw"])
            if row["source_owner"]:
                key = slot("owner", row["source_owner"], asset, unit)
                totals[key]["outflow"] = dec_add(totals[key]["outflow"], row["amount_raw"])
            if row["destination_owner"]:
                key = slot("owner", row["destination_owner"], asset, unit)
                totals[key]["inflow"] = dec_add(totals[key]["inflow"], row["amount_raw"])
    balance_index = {(item["level"], item["account"], item["asset_id"]): item for item in balances}
    result = []
    for (level, account, asset, unit), sums in sorted(totals.items(), key=lambda item: tuple(part or "" for part in item[0])):
        balance = balance_index.get((level, account, asset))
        net = dec_sub(sums["inflow"], sums["outflow"])
        if balance is None:
            delta, unexplained, balance_status = None, None, "NO_BALANCE_OBSERVATION"
        else:
            delta = dec_sub(balance["post_raw"], balance["pre_raw"])
            unexplained = dec_sub(delta, net)
            balance_status = "BALANCE_OBSERVED"
        result.append({
            "level": level, "account": account, "asset_id": asset, "amount_unit": unit,
            "inflow_raw": sums["inflow"], "outflow_raw": sums["outflow"], "net_raw": net,
            "balance_delta_raw": delta, "unexplained_raw": unexplained,
            "balance_status": balance_status,
        })
    return result
