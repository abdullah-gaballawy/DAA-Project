# Test evidence matrix

The [consolidated report](../report/Final_Report.pdf) contains captured examples from the earlier source review. The executable tests in this integrated tree should be run separately; no results are asserted until execution.

| Task | Main test coverage | Executable evidence |
|---|---|---|
| 01 | H, T, HTHHT, HH; exhaustive binary rows through length 9 | `tests/test_task_01.py`; original C++ smoke checks |
| 02 | 2x2, 4x4, impossible 3x3 | `tests/test_task_02.py` |
| 03 | 1, 3 and 4 switches; legal replay | `tests/test_task_03.py` |
| 04 | Line/grid/cycle cases, 200 seeded random inputs, invalid input | `tests/test_task_04.py` |
| 05 | Three C++ demo matrices; impossible path graph | `tests/test_task_05.py`; original C++ demo checks |
| 06 | n=1..4, all squares broken, small brute-force oracle | `tests/test_task_06.py` |
| 07 | Exhaustive abstract simulation, invalid and impossible inputs | `tests/test_task_07.py`; `docs/task07/` |
| 08 | 4x4, 8x8, 16x16; all holes on 4x4; geometry and color | `tests/test_task_08.py` |

Run `python -m pytest -q` and `python scripts/check_cpp.py`. GitHub Actions runs both. The original report's review notes remain historical; full mathematical correctness, recording access, and presentation timing require independent review.
