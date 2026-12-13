from higher import *
from zero_norm import coeff
def full(r,ps,F,name,pi=False,verbose=1):
    d0,drop={"C42":(14,8),"C43":(13,7),"Q4":(16,10)}[name]
    f=top_div(r,ps[name],F["Q"],d0,d0-2)
    jets=generators(r,F,5)
    if pi:
        f=kill_pi(r,f)
        jets={j:kill_pi(r,p) for j,p in jets.items()}
    for d,y in list(group(r,f,**WT()).items()):
        if d>d0-3:print("retained higher weight",d,flush=True)
    g=filtered(r,jets,"QCM")
    for d in range(d0-3,drop,-1):
        h=cut(r,f,d)
        if not h:continue
        print("degree",d,len(h),flush=True)
        gens={j:y for j,y in g.items() if d==drop+1 or j[0] in "QC"}
        u,bad=solve(r,h,gens,(2,4),2,verbose=verbose)
        if bad:
            print("extra",len(bad),str(bad)[:440],flush=True)
            report(r,h,d)
            raise SystemExit(3)
        f=apply(r,f,jets,u)
        assert max(group(r,f,**WT()))<d
    print("result",name,len(f),flush=True)
    report(r,f,drop-2)
    return f
def main(j=0,pi=0):
    r,ps,F=cached()
    name=["C42","C43","Q4"][j]
    out=full(r,ps,F,name,pi)
    save=Path(__file__).resolve().parent/"scratch"/(name+str(pi)+".txt")
    save.write_text(str(out))
if __name__=='__main__':main(*map(int,sys.argv[1:]))
