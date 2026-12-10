# Algorithm design reference

The consolidated [final report](../report/Final_Report.pdf) is the detailed design, proof, complexity and test-evidence reference. This index reflects the reviewed implementations.

| Task | Core algorithm | Key invariant / output contract |
|---|---|---|
| 01 | Count heads; find leftmost head and sweep left | Odd initial heads; zero-based removal order; fixed original adjacency |
| 02 | Backtrack from first uncovered cell | All remaining cells covered once by adjacent pairs |
| 03 | Recursive smaller switch sequences and reversal | Legal one-based toggles; minimum-move recurrence |
| 04 | Pair sorted points along lines; improve alternating chains | Each paired edge eventually joins opposite colors |
| 05 | Memoized visited-mask/last-knight DP | Reconstructed cycle returns to knight zero |
| 06 | Row-layer bitmask DP over unbroken squares | Every closing square is broken; minimum cost over transitions |
| 07 | Recursive radix partition (academic simulation) | Unique abstract outcome signatures, conservative deadline |
| 08 | Divide into quadrants; central L; backtracking coloring | Three cells per tile; no edge-sharing equal colors; explicit failure guard |

Task 08 retains its integer-color namedtuple contract. The tests adapt it to the shared verifier's A/B/C dataclass contract. No proof of unrestricted three-color success is claimed by the test suite. See the report for mathematical discussion and the original C++ and Python files for exact implementation details.
