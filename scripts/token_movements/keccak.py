"""Keccak-256 (Ethereum pre-SHA3 padding), used only to check event signatures."""

_ROT = (
    (0, 36, 3, 41, 18),
    (1, 44, 10, 45, 2),
    (62, 6, 43, 15, 61),
    (28, 55, 25, 21, 56),
    (27, 20, 39, 8, 14),
)
_RC = (
    0x0000000000000001, 0x0000000000008082, 0x800000000000808A, 0x8000000080008000,
    0x000000000000808B, 0x0000000080000001, 0x8000000080008081, 0x8000000000008009,
    0x000000000000008A, 0x0000000000000088, 0x0000000080008009, 0x000000008000000A,
    0x000000008000808B, 0x800000000000008B, 0x8000000000008089, 0x8000000000008003,
    0x8000000000008002, 0x8000000000000080, 0x000000000000800A, 0x800000008000000A,
    0x8000000080008081, 0x8000000000008080, 0x0000000080000001, 0x8000000080008008,
)
_MASK = (1 << 64) - 1


def _rot(value, shift):
    shift %= 64
    return ((value << shift) | (value >> (64 - shift))) & _MASK


def keccak256(data):
    if isinstance(data, str):
        data = data.encode()
    state = [[0] * 5 for _ in range(5)]
    rate = 136
    payload = bytearray(data)
    payload.append(0x01)
    while (len(payload) % rate) != (rate - 1):
        payload.append(0x00)
    payload.append(0x80)
    for offset in range(0, len(payload), rate):
        block = payload[offset:offset + rate]
        for index in range(rate // 8):
            lane = int.from_bytes(block[index * 8:(index + 1) * 8], "little")
            x, y = index % 5, index // 5
            state[x][y] ^= lane
        _permute(state)
    out = bytearray()
    while len(out) < 32:
        for index in range(rate // 8):
            x, y = index % 5, index // 5
            out.extend(state[x][y].to_bytes(8, "little"))
        _permute(state)
    return bytes(out[:32])


def _permute(state):
    for round_index, constant in enumerate(_RC):
        column = [state[x][0] ^ state[x][1] ^ state[x][2] ^ state[x][3] ^ state[x][4] for x in range(5)]
        for x in range(5):
            mixed = column[(x - 1) % 5] ^ _rot(column[(x + 1) % 5], 1)
            for y in range(5):
                state[x][y] ^= mixed
        rotated = [[0] * 5 for _ in range(5)]
        for x in range(5):
            for y in range(5):
                rotated[y][(2 * x + 3 * y) % 5] = _rot(state[x][y], _ROT[x][y])
        for x in range(5):
            for y in range(5):
                state[x][y] = rotated[x][y] ^ ((~rotated[(x + 1) % 5][y]) & rotated[(x + 2) % 5][y])
                state[x][y] &= _MASK
        state[0][0] ^= constant
        del round_index


def topic(signature):
    return "0x" + keccak256(signature).hex()
