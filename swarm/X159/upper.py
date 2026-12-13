"""Investigate the remaining two equations through degree five."""
import sys
sys.path.insert(0,'swarm/X152')
from transfer import *
def extra():
    r,rows=raw()
    f=reduced(r,rows)
    out={}
    for name,tag in [('C42','drop42'),('Q4','dropQ4')]:
        t=lower(r,f,rows[name],tag)
        out[name]=r.sub(t,a=r.z,b=r.z)
    return r,out
def main():
    r,out=extra()
    W=dict(X=1)
    for k in ('P','T'):W.update({k+str(i):i for i in range(10)})
    for key,h in out.items():
        print(key,len(h))
        f=delta(r,h)
        base=h-f
        for w in [0,1]:
            wt=W.copy()
            for k in ('P','T'):wt.update({k+str(i):i+w for i in range(10)})
            p=group(r,base,wt)
            print('order',w,max(p),len(p[max(p)]),flush=True)
            if w==0:print(str(p[max(p)])[:850])
        print('transport',len(f),flush=True)
        p=group(r,f,W)
        for i in sorted(p,reverse=True):
            print(i,len(p[i]),str(p[i])[:550])
if __name__=='__main__':
    try:main()
    except Exception:
        import traceback;traceback.print_exc();raise SystemExit(3)

