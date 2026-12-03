"""Uniform subprincipal t-support for a center pole faster than 1/t."""
from pathlib import Path
from collections import defaultdict
from fractions import Fraction
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X75"))
from velocity_ends import RAW,FLOW,LEVEL_FIVE

def support(terms,variable_omega=False):
    data=defaultdict(Fraction)
    for n,d,mon in terms:
        m=dict(mon)
        i=(m.pop("I",0)-m.get("J",0))%4
        co=Fraction(n,d)*(-1)**(i//2)
        if not variable_omega:co*=4**m.pop("omF",0)
        if i%2:i="i"
        else:i=""
        for pref,base in (("u0","K0"),("ub0","Kb0"),("q0","Q0"),("qb0","Qb0")):
            m[base]=m.get(base,0)-m.pop(pref,0)
        k=m.pop("K0",0); kb=m.pop("Kb0",0)
        g=m.pop("g0",0); gb=m.pop("gb0",0);j=m.pop("J",0)
        c=d=j; w=2*j
        for key,ex in list(m.items()):
            if key.startswith("Q"):
                barred=key.startswith("Qb")
                if barred:d+=ex
                else:c+=ex
                idx=int(key.lstrip("Qb"))
                if idx:w+=idx*ex
                else:del m[key]
        for h in range(gb+1):
            # All four Q_j/Q factors are independent formal jets, with fixed initial positions.
            power=-kb-gb+c-d+h
            data[(w+g+gb-h,power,c,d,g+gb-h,j,h,tuple(sorted(m.items())),i)]+=co*comb(gb,h)
    return {(e[0],e[1],e[4]) for e,c0 in data.items() if c0}

def main():
    for name in ("Q2","Qb2","ImQQ3","Xi","L4_H03",*LEVEL_FIVE):
        P={(d,q) for d,q,a_degree in support((FLOW|RAW)[name])}
        degree=max(d for d,q in P)
        base=min(q for d,q in P if d==degree)
        levels=sorted((d,min(q for dd,q in P if dd==d)) for d in {d for d,q in P})
        print(name, "top",degree,base,"relative",[(degree-d,q-base) for d,q in levels],flush=True)
        print("top powers",sorted(q for d,q in P if d==degree),flush=True)
        if name in ("Q2","Qb2","ImQQ3","L5_W12","L5_W21"):
            assert {q for d,q in P if d==degree}=={base}
            assert all(q-base>=d-degree for d,q in P)
            Q=support((FLOW|RAW)[name],True)
            failures=[(d1,q1,ad) for d1,q1,ad in Q if 2*(q1-base+degree-d1)+ad<0]
            print("general omega, p-m>1/2, failed inequalities",failures,flush=True)
            assert not failures and max(d1 for d1,q1,ad in Q)==degree
    from velocity_ends_finite import normalized_rows
    from qslib import singular
    (ys,zs,b,gg),E,polys=normalized_rows()
    W=polys[1:3]
    prolong=[]
    for j in range(4):
        prolong.extend(w.as_expr().subs(gg,0) for w in W)
        W=[E(w) for w in W]
        src=singular.ring(0,["y","z","b"])+"\n"+singular.ideal(prolong,variables=["y","z","b"],char=0)+"\n"
        src+="ideal G=std(I); option(redSB); ideal L=interred(G);\n"
        src+=singular.emit("dim","dim(G)")+"\n"+singular.emit("basis","L")+"\n"
        ret=singular.run(src,timeout=120,max_rss_gb=2)
        if not ret.ok:print(ret.error_lines);raise SystemExit(3)
        print("order",j,"dimension",ret.values["dim"],flush=True)
        if ret.values["dim"]=="0":
            print("basis",ret.values["basis"],flush=True)
            assert ret.values["basis"]=="z-2*b,y,b^2"
            break
    else:
        raise SystemExit(3)
    print("EXIT 0")

if __name__=="__main__":main()
