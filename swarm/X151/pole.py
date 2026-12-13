"""Raw and reduced k=infinity faces for x~aYk^a, l~Yk^a, T~Bk^c."""
from speed import raw,group,prepare,basic_reduce
from finite import sub
from collections import defaultdict
import sympy as s
from fractions import Fraction as Fr

a,c,Y,B,n,d=s.symbols("a c Y B n d")
def blocks(r,f):
    by=defaultdict(dict)
    for mon,coef in f.to_dict().items():
        u=mon[r.idx["k"]]-mon[r.idx["ki"]]
        v=mon[r.idx["x"]]+sum((i+1)*mon[r.idx[f"P{i}"]]+i*mon[r.idx[f"T{i}"]] for i in range(13))
        w=sum(mon[r.idx[f"T{i}"]] for i in range(13))
        by[(int(u),int(v),int(w))][mon]=coef
    return {triple:r.ctx.from_dict(part) for triple,part in by.items()}

def val(r,f,ar=a,cr=c):
    env=dict(x=ar*Y,nu=n,ni=1/n,k=1,ki=1,pp=2-4*s.Symbol("b20")+2*s.Symbol("b02")-d)
    t=B
    for i in range(13):
        env[f'P{i}']=s.factorial(i)*(ar*Y)**i*(ar+1)*Y
        env[f'T{i}']=t
        t=t*(cr+i*ar)*Y
    total=0
    for mon,h in f.to_dict().items():
        z=s.Rational(int(h.p),int(h.q))
        for i,e in enumerate(mon):
            if e:z*=env.get(r.names[i],s.Symbol(r.names[i]))**e
        total+=z
    return s.factor(total)

def faces(b,ac,cc):
    mx=max(x+u*ac+v*cc for (x,u,v) in b)
    use=[t for t in b if t[0]+t[1]*ac+t[2]*cc==mx]
    return mx,use

def scan(r,f,cc=0):
    b=blocks(r,f)
    for ac,ar in [(0,0),(Fr(1,2),a),(1,1)]:
        mx,use=faces(b,ac,cc)
        ans=val(r,sum(b[t] for t in use),ar,cc)
        print(ac,cc,mx,use,ans,flush=True)
        if ac==Fr(1,2):
            print("edge stable?",all(set(use)<=set(faces(b,j,cc)[1]) for j in (0,1)),flush=True)
    for ac in (0,1):
        mx,use=faces(b,ac,1)
        print(ac,1,mx,use,val(r,sum(b[t] for t in use),ac,1),flush=True)
def main(mmax=3,reduced=0):
    r,rows=raw(mmax=mmax)
    if reduced:
        needs=max(i for i in range(1,13) if any(f.degrees()[r.idx[f'P{i}']]>0 for f in rows.values()))
        forms=prepare(r,rows,needs)
    for name,f in rows.items():
        print(name,len(f),flush=True)
        if reduced and name!="Q2":
            # use first two k powers after k-leading division of Q2
            f=basic_reduce(r,f,forms,f.degrees()[r.idx['k']]-2*reduced,verbosity=1)
        scan(r,f)
if __name__=="__main__":
    import sys
    main(*map(int,sys.argv[1:]))
