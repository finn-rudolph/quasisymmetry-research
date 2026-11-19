import sys, os, ast
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from m40_engine import Model
import m40_red
from qslib import msolve
p = 32003
M = Model(p, 9, verbose=False)
RUNS = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'runs')
B = M.build(1, 6, 1, verbose=False)
Rd = m40_red.reduce_even(B, verbose=False)
info = msolve.write_input(os.path.join(RUNS, 't2b.ms'), list(Rd['inv']), p, variables=Rd['ev'])
run = msolve.run_msolve(info.path, info.path + '.sol', timeout=300, mode='solve', threads=4)
txt = open(info.path + '.sol').read().strip()
data = ast.literal_eval(txt[:-1])
def shape(x, depth=0, maxd=7):
    if isinstance(x, list):
        if depth >= maxd or (len(x) > 8 and all(not isinstance(y, list) for y in x)):
            return 'list[%d]' % len(x)
        return [shape(y, depth + 1, maxd) for y in x]
    return x
print(shape(data))
