"""Compile and independently check the original C++ solutions, not the Python mirrors."""
import shutil
import subprocess
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main():
    compiler = shutil.which('g++') or shutil.which('clang++')
    if not compiler:
        raise SystemExit('C++ compiler unavailable: install g++ or clang++ (required for original-program checks).')
    with tempfile.TemporaryDirectory() as td:
        folder = Path(td)
        for name in ('task1_coin_removal','task_05_knights'):
            source = ROOT/'src/eed461/tasks'/f'{name}.cpp'
            exe = folder/f'{name}.exe'
            subprocess.run([compiler,'-std=c++17','-O2',str(source),'-o',str(exe)],check=True,timeout=60)
            if name.startswith('task1_'):
                for row in ['H','T','HTHHT','HH']:
                    out = subprocess.check_output([str(exe)],input=f'{len(row)} {row}\n',text=True,timeout=5)
                    possible = 'Possible: Yes' in out
                    assert possible == (row.count('H') % 2 == 1), out
                    if possible:
                        order = list(map(int,out.split('Removal order: ')[1].split()))
                        state = list(row)
                        assert len(order) == len(row) and set(order) == set(range(len(row)))
                        for i in order:
                            assert state[i] == 'H', out
                            state[i] = 'X'
                            for j in (i-1,i+1):
                                if 0<=j<len(state) and state[j]!='X':
                                    state[j]='T' if state[j]=='H' else 'H'
                    print('C++ coin row',row,': PASS')
            else:
                out = subprocess.check_output([str(exe)],text=True,timeout=5)
                rows = [line.split('Valid seating: ',1)[1] for line in out.splitlines() if 'Valid seating: ' in line]
                matrices = [['011','101','110'],['0110','1011','1101','0110'],['01111','10110','11011','11101','10110']]
                assert len(rows)==len(matrices),out
                for row,m in zip(rows,matrices):
                    path=list(map(int,row.split()))
                    assert len(path)==len(m) and set(path)==set(range(len(m))),out
                    assert all(m[a][b]==m[b][a]=='1' for a,b in zip(path,path[1:]+path[:1])),out
                    print('C++ knights n=',len(m),': PASS')

if __name__ == '__main__':
    main()
