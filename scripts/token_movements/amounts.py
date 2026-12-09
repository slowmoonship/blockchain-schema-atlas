"""Exact decimal-string amounts. Raw chain values never pass through binary floats."""

INT64_MAX = 2**63 - 1
UINT64_MAX = 2**64 - 1
UINT256_MAX = 2**256 - 1


def parse_dec(value):
    if value is None or isinstance(value, bool):
        raise ValueError("Amount is missing")
    if isinstance(value, int):
        return value
    text = str(value)
    if not text or text[0] == "+" or any(char in text for char in ".eE"):
        raise ValueError("Amount must be a base-10 integer string")
    try:
        return int(text, 10)
    except ValueError as exc:
        raise ValueError("Amount must be a base-10 integer string") from exc


def dec(value):
    return str(parse_dec(value))


def dec_add(left, right):
    return str(parse_dec(left) + parse_dec(right))


def dec_sub(left, right):
    return str(parse_dec(left) - parse_dec(right))


def display_amount(raw, decimals):
    """Scale a base-unit integer for display. Missing decimals stay empty."""
    if raw is None:
        return None
    if decimals is None:
        return None
    if isinstance(decimals, bool) or not isinstance(decimals, int) or not 0 <= decimals <= 255:
        raise ValueError("Decimals must be an integer from 0 through 255 or null")
    number = parse_dec(raw)
    sign = "-" if number < 0 else ""
    number = abs(number)
    scale = 10**decimals
    whole, fraction = divmod(number, scale)
    if fraction == 0:
        return sign + str(whole)
    digits = f"{fraction:0{decimals}d}".rstrip("0")
    return f"{sign}{whole}.{digits}"


def int64_sum(values):
    """Return an exact total only when every input and the total fit in signed INT64."""
    total = 0
    for value in values:
        number = parse_dec(value)
        if number < 0 or number > INT64_MAX or total > INT64_MAX - number:
            return None, "EXCEEDS_INT64"
        total += number
    return str(total), "EXACT"


def exact_sum(values):
    total = 0
    for value in values:
        total += parse_dec(value)
    return str(total), "EXACT"


def transfer_fee(amount, basis_points, maximum_fee):
    """Token-2022 ceiling fee: min(ceil(amount * bps / 10000), maximum_fee)."""
    amount = parse_dec(amount)
    basis_points = parse_dec(basis_points)
    maximum_fee = parse_dec(maximum_fee)
    if amount < 0 or not 0 <= basis_points <= 10_000 or maximum_fee < 0:
        raise ValueError("Transfer fee inputs are outside the Token-2022 domain")
    if basis_points == 0 or amount == 0:
        return 0
    raw = (amount * basis_points + 10_000 - 1) // 10_000
    return min(raw, maximum_fee)
