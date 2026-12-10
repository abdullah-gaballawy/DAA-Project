# The Art of Algorithms | EED461

**Ain Shams University — Faculty of Engineering**  
Computer Engineering and Software Systems — 2026/2027

Eight algorithmic problems solved using the assigned design techniques. The [consolidated final report](report/Final_Report.pdf) contains the team roster, assumptions, algorithm explanations, complexity analysis, test evidence and recording link. See [team responsibilities](TEAM.md).

| Task | Problem | Technique | Implementation |
|---|---|---|---|
| 01 | Coin Removal | Greedy | [C++ original](src/eed461/tasks/task1_coin_removal.cpp), Python API mirror |
| 02 | Domino Tiling | Brute Force | [Python](src/eed461/tasks/task_02_domino_tiling.py) |
| 03 | Security Switches | Decrease and Conquer | [Python](src/eed461/tasks/task_03_security_switches.py) |
| 04 | Point Coloring | Iterative Improvement | [Python](src/eed461/tasks/task_04_point_coloring.py) |
| 05 | King Arthur's Round Table | Dynamic Programming | [C++ original](src/eed461/tasks/task_05_knights.cpp), Python API mirror |
| 06 | Killing Squares | Dynamic Programming | [Python](src/eed461/tasks/task_06_killing_squares.py) |
| 07 | Poisoned Wine | Divide and Conquer | [Python](src/eed461/tasks/task_07_poisoned_wine.py), [simulation demo](docs/task07/demo.html) |
| 08 | Colored Tromino Tiling | Divide and Conquer | [Python](src/eed461/tasks/task_08_colored_tromino.py) |

## Run the project

Python 3.11+ and pytest; a C++17 compiler (`g++` or `clang++`) is needed to test the original C++ programs.

```sh
python -m pip install -e '.[dev]'
python -m pytest -q
python scripts/check_cpp.py
python scripts/check_submission.py --strict
```

`examples/inputs/` contains repeatable inputs for all eight tasks. `tests/` contains executable solver checks. `src/eed461/validators.py` checks output constraints; tests alone are not a general correctness proof. C++ implementations for Tasks 1 and 5 remain intact. The Python mirrors make the common Python API and tests executable.

## Repository layout

- `src/eed461/tasks/` — algorithm implementations
- `tests/` — task-specific regression and acceptance tests
- `examples/inputs/` — reproducible examples
- `docs/` — assumptions, evidence and integration notes
- `report/Final_Report.pdf` — consolidated group report; raw screenshot evidence remains in assets
- `presentation/` — group presentation work, maintained separately by the team
- `scripts/` — validation and demo utilities

## Submission

The LMS submission is the consolidated PDF, not a ZIP or the individual task reports. The report's screenshots describe the earlier source review; integration checks are separate. Verify the recording's public access, every speaker, demo and duration before submission. See [submission checklist](docs/SUBMISSION_CHECKLIST.md). Do not treat a green CI run as proof of every mathematical claim or of recording accessibility.
