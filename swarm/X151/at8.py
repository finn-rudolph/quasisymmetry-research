from rowsolve import *
from c43 import info
def kill_pi(r,f):
    e=r.g
    sub=dict(e)
    sub["c03"]=e["c21"]+e["b11"]*(10*e["b02"]-8*e["b20"]+e["pp"])/4
    return r.red(f.compose(*[sub[j] for j in r.names]))
def to8(keep=False):
    r,F,f=read_10()
    jets=generators(r,F,4)
    for d in (10,9):
        g=filtered(r,jets,"QC")
        u,h=solve(r,cut(r,f,d),g,(2,4),1)
        assert not h
        f=apply(r,f,jets,u)
        assert max(group(r,f,**WT()))<d
    if not keep:
        f=kill_pi(r,f)
        jets={j:kill_pi(r,w) for j,w in jets.items()}
    return r,F,jets,f
def main(keep=0):
    r,F,jets,f=to8(keep)
    t=cut(r,f,8)
    inspect(r,t,1)
    g=filtered(r,jets,"QCM")
    u,h=solve(r,t,g,(2,4),2)
    if h:
        print("failed",len(h),str(h)[:300],flush=True)
        print("p reduction",val(r,t,1,1),flush=True)
        return
    f=apply(r,f,jets,u)
    print("after",len(f),flush=True)
    info(r,f,'reduced',0)
if __name__=='__main__':main(*map(int,sys.argv[1:]))
