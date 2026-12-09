"""Task 06 - Killing Squares. REQUIRED TECHNIQUE: Dynamic Programming.

Remove the fewest toothpicks from an n x n board so that every square of every
size loses at least one side. The DP sweeps the board top to bottom in 2n+1
layers (H0, V0, H1, ..., Hn). State = (layer, set of started but unbroken squares).
"""
from functools import lru_cache

from eed461.models import Toothpick


def breakAllSquares(n: int) -> list[Toothpick]:
    if n <= 0:
        return []

    squares = [(t, c, k)
               for k in range(1, n + 1)
               for t in range(n - k + 1)
               for c in range(n - k + 1)]

    top_hit = [[0] * n for _ in range(n + 1)]
    bot_hit = [[0] * n for _ in range(n + 1)]
    side_hit = [[0] * (n + 1) for _ in range(n)]
    opens_at = [0] * (n + 1)
    closes_at = [0] * (n + 1)

    for idx, (t, c, k) in enumerate(squares):
        b = 1 << idx
        opens_at[t] |= b
        closes_at[t + k] |= b
        for j in range(c, c + k):
            top_hit[t][j] |= b
            bot_hit[t + k][j] |= b
        for i in range(t, t + k):
            side_hit[i][c] |= b
            side_hit[i][c + k] |= b

    def masks(row, width):
        out = [0] * (1 << width)
        for s in range(1, 1 << width):
            low = s & -s
            out[s] = out[s ^ low] | row[low.bit_length() - 1]
        return out

    H_top = [masks(top_hit[i], n) for i in range(n + 1)]
    H_bot = [masks(bot_hit[i], n) for i in range(n + 1)]
    V_side = [masks(side_hit[i], n + 1) for i in range(n)]
    H_subsets = sorted(range(1 << n), key=int.bit_count)
    V_subsets = sorted(range(1 << (n + 1)), key=int.bit_count)
    layers = 2 * n + 1

    def step(layer, unbroken, s):
        i = layer // 2
        if layer % 2 == 0:
            return (unbroken & ~closes_at[i]) | (opens_at[i] & ~H_top[i][s])
        return unbroken & ~V_side[i][s]

    @lru_cache(maxsize=None)
    def dp(layer, unbroken):
        if layer == layers:
            return (0, None) if unbroken == 0 else (float("inf"), None)
        i = layer // 2
        horizontal = layer % 2 == 0
        must = unbroken & closes_at[i] if horizontal else 0
        best, best_s = float("inf"), None
        for s in (H_subsets if horizontal else V_subsets):
            cost = s.bit_count()
            if cost >= best:
                break
            if horizontal and H_bot[i][s] & must != must:
                continue
            total = cost + dp(layer + 1, step(layer, unbroken, s))[0]
            if total < best:
                best, best_s = total, s
        return best, best_s

    removed = []
    unbroken = 0
    for layer in range(layers):
        s = dp(layer, unbroken)[1]
        i = layer // 2
        if layer % 2 == 0:
            removed += [Toothpick('H', i, j) for j in range(n) if s >> j & 1]
        else:
            removed += [Toothpick('V', i, p) for p in range(n + 1) if s >> p & 1]
        unbroken = step(layer, unbroken, s)
    return removed


if __name__ == '__main__':
    for n in (1, 2, 3, 4):
        result = breakAllSquares(n)
        print(f'n={n}: removed {len(result)} toothpicks')
        for t in result:
            print('   ', t)
