from spin_series import *
from contextlib import redirect_stdout
import io
def begin(source=None,depth=5,case=2):
    with redirect_stdout(io.StringIO()):a,y=make(case,source,depth)
    y=a.solve(y,'M','I4',0)
    if y['C43']:
        y=a.solve(y,'C43','e13',0)
    assert not any(y.values()),list(y)
    return a
def step(a,i):
    a.extend()
    y=a.evaluate(i)
    for k,j in [('Ric','X'),('Q','V'),('C','U')]:
        y=a.solve(y,k,j,0,False)
    return y
def main(depth=5,case=2):
    a=begin(None,depth,case)
    for i in range(3,depth+1):
        y=step(a,i)
        for k,v in y.items():
            if not v:continue
            print(i,k,len(v),[(z,x) for z,x in zip(a.names,v.degrees()) if x>0],flush=True)
            if len(v)<56:print(a.show(v),flush=True)
if __name__=='__main__':
    import sys
    main(*map(int,sys.argv[1:]))
