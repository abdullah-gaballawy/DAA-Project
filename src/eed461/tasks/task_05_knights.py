"""Python API mirror of Khaled's C++ bitmask dynamic programming solver."""
from functools import lru_cache


def seatKnights(n: int, friends: list[list[bool]]) -> list[int]:
    if n <= 2 or len(friends) != n or any(len(row) != n for row in friends):
        return []
    if any(bool(friends[i][j]) != bool(friends[j][i]) for i in range(n) for j in range(i)):
        raise ValueError('friendship must be mutual')
    full = (1 << n) - 1
    choice = {}

    @lru_cache(None)
    def possible(mask, last):
        if mask == full:
            return bool(friends[last][0])
        for nxt in range(n):
            if not mask & (1 << nxt) and friends[last][nxt]:
                if possible(mask | (1 << nxt), nxt):
                    choice[mask, last] = nxt
                    return True
        return False

    if not possible(1, 0):
        return []
    mask, last = 1, 0
    path = [0]
    while mask != full:
        last = choice[mask, last]
        mask |= 1 << last
        path.append(last)
    return path
