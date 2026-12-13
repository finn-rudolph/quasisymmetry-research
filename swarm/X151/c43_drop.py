from c43 import *
from finite import weights
from pathlib import Path
import json
from flint import fmpq_mpoly
def cached():
    file=Path(__file__).resolve().parent/"scratch"/"free4.json"
    if file.exists():
        r,ps=raw(3)
        ps.update({n:fmpq_mpoly(v,r.ctx) for n,v in json.loads(file.read_text()).items()})
    else:
        r,ps=raw(4)
        file.write_text(json.dumps({n:str(ps[n]) for n in ["C42","C43","Q4"]}))
    F=reduce(r,ps)
    F['M']=step(r,F)
    return r,ps,F
def WT(c=1):return dict(k=1,ki=-1,**weights(c))
def cut(r,f,h,c=1):return group(r,f,**WT(c)).get(h,r.zero)
def jetval(r,f):
    return [(z,int(d)) for z,d in zip(r.names,f.degrees()) if d>0]
def inspect(r,f,c=1):
    for h,v in group(r,f,**WT(c)).items():
        if h<6:continue
        print("degree",h,"terms",len(v))
        for j,z in group(r,v,k=1,ki=-1).items():
            hi=max((q for q in range(10) if z.degrees()[r.idx[f'P{q}']]>0),default=-1)
            t=max((q for q in range(10) if z.degrees()[r.idx[f'T{q}']]>0),default=-1)
            print("power",j,len(z),"P",hi,"T",t,jetval(r,z),flush=True)
            if hi>0:
                y=z.derivative(r.idx[f"P{hi}"])
                print("pcoeff",y if len(y)<14 else "...",flush=True)
def main(c=1):
    r,rows,F=cached()
    inspect(r,rows["C43"],c)
if __name__=='__main__':main(*map(int,sys.argv[1:]))

def top_div(r,f,Q,d0=13,dmin=10,c=1):
    jets=[Q]
    for i in range(6):jets.append(r.D(jets[-1]))
    e=r.g
    for d in range(d0,dmin-1,-1):
        print("eliminate",d,flush=True)
        for j in range(6,-1,-1):
            h=cut(r,f,d,c)
            if not h:break
            W=r.red(h.derivative(r.idx["T"+str(j+2)]))
            # Group terms at k=4 independent of T jets except T0
            V=group(r,W,k=1,ki=-1).get(4,r.zero)
            V=V.derivative(r.idx["T0"])*3/8
            if not V:continue
            if c==0 and any(V.degrees()[r.idx["T"+str(i)]]>0 for i in range(11)):continue
            print('jet',j,V if len(V)<16 else len(V),flush=True)
            f=r.red(f-V*jets[j])
        h=cut(r,f,d,c)
        if h:
            print("remaining",len(h),flush=True)
            inspect(r,h,c)
            if len(h)<20:print(h,flush=True)
            break
    return f
