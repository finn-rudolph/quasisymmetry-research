# Last updated 2026-11-27 14:27 by X49
"""Eliminate affine columns from the h=0 specialization of partial6."""
import argparse
from pathlib import Path

from qslib import singular,msolve
from raw49 import load_raw,j48,P
from lower49 import level
from scaled49 import load_partial


def charts(C,G,F):
    g,z=G["g1"],G["k3v3"]
    names=list(G); si=names.index("s")
    # Replace s by (2z-16z²)/g, multiplying each row by g^degree_s.
    data=[]
    for f in F:
        f=f.subs({"h":0})
        if not f:
            continue
        parts=j48.split_var(f,si,C)
        d=max(parts)
        row=sum((q*(2*z-16*z*z)**i*g**(d-i) for i,q in parts.items()),C.constant(0))
        if row:
            data.append(row)
    return data


def strip(f,G):
    z,g=G["k3v3"],G["g1"]
    ii=list(G).index("g1")
    jj=list(G).index("k3v3")
    m=f.term_content().monoms()[0]
    f=f/(g**m[ii]*z**m[jj])
    for a in (8*z-1,24*z-1,32*z-1,g*g+4*z*(8*z-1)**2):
        while not divmod(f,a)[1]:
            f=f/a
    c=f.leading_coefficient()
    assert int(c.q)%P
    return f/c if int(c.p)%P else f


def elim(C,G,fs):
    names=list(G)
    protect={"g1","k3v3"}
    fs=j48.dedupe([strip(f,G) for f in fs])
    while True:
        opts=[]
        for n in j48.active(fs,names):
            if n in protect:
                continue
            j=names.index(n)
            for i,f in enumerate(fs):
                if f.degrees()[j]!=1:
                    continue
                a=f.derivative(n)
                if set(j48.active([a],names))<=protect:
                    opts.append((len(f),len(a),i,j,n,a))
        if not opts:
            break
        _,_,i,j,n,a=min(opts,key=lambda t:t[:5])
        pivot=fs.pop(i)
        print("pivot",n,"coefficient",str(a.factor())[:250],flush=True)
        b=a*G[n]-pivot
        out=[]
        for f in fs:
            if not f.derivative(n):
                out.append(f)
                continue
            parts=j48.split_var(f,j,C)
            d=max(parts)
            r=sum((q*b**i*a**(d-i) for i,q in parts.items()),C.constant(0))
            if r:
                out.append(strip(r,G))
        fs=j48.dedupe(out)
        size=sum(map(len,fs))
        print("remaining rows",len(fs),"terms",size,flush=True)
        if size>250000:
            raise SystemExit(3)
    return fs


def eliminate_last(C,G,F):
    nm="k4v1"
    k=list(G).index(nm)
    a=min((q for q in F if q.degrees()[k]==1),key=len)
    b=a.derivative(nm)
    print("last affine pivot factor sizes",[(len(f),e) for f,e in b.factor()[1]],flush=True)
    print("pivot at z=1/8",str(b.subs({"k3v3":__import__("flint").fmpq(1,8)}).factor())[:700],flush=True)
    v=G[nm]*b-a
    out=[]
    for f in F:
        if f==a:
            continue
        S=j48.split_var(f,k,C)
        d=max(S)
        T=sum((q*v**e*b**(d-e) for e,q in S.items()),C.constant(0))
        T=strip(T,G)
        B=b.gcd(T)
        while B and not B.is_constant():
            T=T/B
            B=b.gcd(T)
        out.append(T)
    R=out[0].resultant(out[1],list(G).index("k3v0"))
    print("q-resultant",len(R),[(len(f),tuple(f.degrees()),e) for f,e in R.factor()[1]],flush=True)
    return out

if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("--test",action="store_true")
    p.add_argument("--last",action="store_true")
    a=p.parse_args()
    C,G,_=load_raw()
    F=elim(C,G,charts(C,G,load_partial(C,G,6)))
    if a.last:
        F=eliminate_last(C,G,F)
    names=j48.active(F,list(G))
    print("remaining variables",names, "row sizes",sorted(map(len,F))[:15],flush=True)
    if a.test:
        names+=["iv"]
        ids=[list(G).index(n) for n in names if n!="iv"]
        R=[{tuple(m[i] for i in ids)+(0,):int(c.p)*pow(int(c.q),-1,P)%P
            for m,c in f.terms()} for f in F]
        k=[0]*len(names)
        k[names.index("g1")]=k[names.index("k3v3")]=k[-1]=1
        mono1=tuple(k)
        k[names.index("k3v3")]=2
        R.append({tuple(k):8,mono1:-1,(0,)*len(names):-1})
        out="swarm/X49/scratch/z8wall_elim.ms"
        info=msolve.write_input(out,R,P,names,keep_unused=True)
        ans=msolve.run_msolve(out,mode="g2",linalg=2,threads=4,timeout=90,max_rss_gb=2.7,max_pairs=300)
        print("modular h=0",info.sha256,ans.summary(),flush=True)
        if not ans.answer.ok:
            raise SystemExit(3)
        print("vdim",ans.answer.vdim(),flush=True)
