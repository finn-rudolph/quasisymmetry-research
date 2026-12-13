from linear_spin import system
from infty_series import *
from contextlib import redirect_stdout
import io
def lin2(source=None,echo=False):
    with redirect_stdout(io.StringIO()):r,eq=system(source)
    y=r.evaluate(1)
    def solve(y,key,var):
        z=r.pivot(y[key],var)
        if echo:print("solved",var,r.show(z),flush=True)
        sub={var:z}
        r.replace(sub)
        return r.plug(y,sub)
    y=solve(y,'M','R')
    y=solve(y,'C43','b20')
    assert not any(y.values())
    return r
def test(depth=4,src=None):
    r=lin2(src,True)
    for i in range(1,depth+1):
        if i>1:
            y=r.step(i,0)
            if i==2:
                # Pivots: one M row for I4
                v=r.pivot(y['M'],'I4')
                print('I4',r.show(v),flush=True)
                r.replace(dict(I4=v))
                y=r.plug(y,dict(I4=v))
            for k,z in y.items():
                if z:print('row',i,k,len(z),r.show(z) if len(z)<20 else [(t,int(a)) for t,a in zip(r.names,z.degrees()) if a>0],flush=True)
        for x in ('X','V','U'):
            h=getattr(r,x)[-1]
            print("jet",i,x,len(h),r.show(h) if len(h)<16 else '...',flush=True)
    return r
if __name__=='__main__':
    import sys
    test(*map(int,sys.argv[1:]))
