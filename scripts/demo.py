"""Small smoke demonstration of the integrated Python APIs."""
from eed461.tasks.task_01_coin_removal import removeCoins
from eed461.tasks.task_02_domino_tiling import tileDominoes
from eed461.tasks.task_03_security_switches import turnOffSwitches
from eed461.tasks.task_04_point_coloring import colorPoints
from eed461.tasks.task_05_knights import seatKnights
from eed461.tasks.task_06_killing_squares import breakAllSquares
from eed461.tasks.task_07_poisoned_wine import designWineTests, simulate
from eed461.tasks.task_08_colored_tromino import tileTromino

if __name__ == '__main__':
    print('01:',removeCoins(5,list('HTHHT')))
    print('02:',tileDominoes(2,(0,0),(0,1)))
    print('03:',turnOffSwitches(3))
    print('04:',colorPoints(4,[(0,0),(1,0),(0,1),(1,1)]))
    print('05:',seatKnights(3,[[False,True,True],[True,False,True],[True,True,False]]))
    print('06:',breakAllSquares(2))
    print('07: abstract simulation; feasible, decoded candidate: ',end='')
    possible,schedule,decoder=designWineTests(8)
    print(possible,decoder[simulate(schedule,1000)])
    print('08:',tileTromino(2,0,0))
