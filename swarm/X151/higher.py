from at8 import *
def report(r,f,maxd=7):
    hist=group(r,f,**WT(1))
    for d,u in hist.items():
        if d<maxd:continue
        power=group(r,u,k=1,ki=-1)
        print(d,len(u),end=": ")
        for j,w in power.items():
            t=max([i for i in range(12) if w.degrees()[r.idx[f'T{i}']]>0]+[-1])
            p=max([i for i in range(12) if w.degrees()[r.idx[f'P{i}']]>0]+[-1])
            v=w.derivative(r.idx[f'P{p}']) if p>=0 else None
            print(j,len(w),p,t,v if p>=0 and len(v)<4 else '',end=" / ")
        print(flush=True)
def main():
    r,ps,F=cached()
    for nm in ["C42","Q4"]:
        print(nm)
        report(r,ps[nm],8)
if __name__=='__main__':main()
