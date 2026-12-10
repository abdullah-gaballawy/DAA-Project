"""Structural preflight only; not an algorithm or recording certification."""
from pathlib import Path
import argparse

ROOT = Path(__file__).resolve().parents[1]


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--strict', action='store_true')
    args = p.parse_args()
    problems = []
    for path in ['README.md','TEAM.md','docs/ALGORITHM_DESIGNS.md','docs/TEST_MATRIX.md',
                 'docs/SUBMISSION_CHECKLIST.md','report/Final_Report.pdf']:
        if not (ROOT / path).is_file():
            problems.append('Missing: ' + path)
    report = ROOT / 'report/Final_Report.pdf'
    if report.exists() and not report.read_bytes().startswith(b'%PDF-'):
        problems.append('Final_Report.pdf has no PDF header')
    other_reports = [str(p.relative_to(ROOT)) for p in (ROOT/'report').rglob('*')
                     if p.is_file() and p.suffix.lower() in ('.pdf','.docx','.doc') and p != report
                     and 'assets' not in p.relative_to(ROOT/'report').parts]
    problems.extend('Obsolete report: '+x for x in other_reports)
    for n in range(1, 9):
        paths = list((ROOT/'src/eed461/tasks').glob(f'task_{n:02d}_*.py'))
        if len(paths) != 1 or 'raise NotImplementedError' in paths[0].read_text(encoding='utf-8'):
            problems.append(f'Task {n:02d}: missing or unfinished Python API')
        test = ROOT/f'tests/test_task_{n:02d}.py'
        if not test.is_file() or 'pytest.mark.skip' in test.read_text(encoding='utf-8'):
            problems.append(f'Task {n:02d}: missing or explicitly skipped test')
        if not (ROOT/f'examples/inputs/task_{n:02d}.json').is_file():
            problems.append(f'Task {n:02d}: missing example input')
    print(f'Structural checks: {len(problems)} issue(s)')
    for issue in problems:
        print(' -', issue)
    print('Manual gates: actual PDF evidence, public links, speaker participation, demo, duration <=20 minutes.')
    return int(args.strict and bool(problems))

if __name__ == '__main__':
    raise SystemExit(main())
