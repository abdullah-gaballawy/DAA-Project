"""Python API mirror of Amr's C++ greedy solver (PR #8)."""


def removeCoins(n: int, coins: list[str]) -> tuple[bool, list[int]]:
    if n < 1 or n != len(coins) or any(c not in ('H', 'T') for c in coins):
        raise ValueError('expected a nonempty row of n H/T coins')
    if coins.count('H') % 2 == 0:
        return False, []
    row = list(coins)
    order = []
    left = 0
    while left < n:
        j = left
        while j < n and row[j] != 'H':
            j += 1
        if j == n:
            raise AssertionError('odd-head suffix invariant violated')
        for i in range(j, left - 1, -1):
            order.append(i)
            row[i] = 'X'
            for neighbor in (i - 1, i + 1):
                if 0 <= neighbor < n and row[neighbor] != 'X':
                    row[neighbor] = 'T' if row[neighbor] == 'H' else 'H'
        left = j + 1
    return True, order
