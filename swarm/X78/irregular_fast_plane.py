"""The two mixed rows on a dominant tangential velocity face."""
from pathlib import Path
import sys
import sympy as sp
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"X75"))
from velocity_ends import RAW,SECTION,top_raw,u,v,j,t,c,d

def main():
    gamma=sp.Symbol("G")
    tie="--tie" in sys.argv
    force=gamma if tie else 0
    eq={u:force+j-u*(u+v),v:force-j-v*(u+v),j:-j*(u+v),gamma:-gamma*(u+v)}
    def E(f):return sp.expand(sum(val*sp.diff(f,z) for z,val in eq.items()))
    env=dict(SECTION,g0=0,gb0=0)
    for base,coef,vel in (("Q",t*c,u),("Qb",d/t,v)):
        f=sp.Integer(1)
        for n in range(7):
            env[base+str(n)]=coef*f
            f=sp.expand(E(f)+vel*f)
    rows=[]
    for name in ("L5_W12","L5_W21","L4_H03"):
        deg,f=top_raw(RAW[name],env)
        print(name,deg,f,flush=True)
        if name.startswith("L5"):
            unit=sp.I*c*d*(t if name.endswith("12") else 1)
            rows.append(sp.cancel(f/unit))
    if tie:
        from qslib import singular
        A,B,C,L=sp.symbols("A B C L")
        q=L*L+A
        chart={u:((1+C)*L+B)/q,v:((1-C)*L-B)/q,j:C/q,gamma:1/q}
        for variable in (u,v,j,gamma):
            assert sp.cancel(sp.diff(chart[variable],L)-eq[variable].subs(chart,simultaneous=True))==0
        eq0=[]
        for row in rows:
            num=sp.cancel(row.subs(chart,simultaneous=True)).as_numer_denom()[0]
            cs=sp.Poly(num,L).all_coeffs()
            for coeff in cs:
                if coeff and coeff not in eq0:eq0.append(coeff)
        basis=sp.groebner(eq0,B,C,A,order="lex")
        print("translation parameter L, coefficient basis",basis.polys,flush=True)
        print("EXIT 0")
        return
        names=["u","v","j","G","I0"];guard=sp.Symbol("I0")*gamma-1
        allrows=[guard]; yy=rows
        for n in range(4):
            allrows.extend(yy);yy=[E(h) for h in yy]
            src=singular.ring(0,names)+"\n"+singular.ideal(allrows,variables=names,char=0)+"\n"
            src+="option(redSB); ideal K=std(I);\n"+singular.emit("basis","K")+"\n"+singular.emit("dim","dim(K)")
            ret=singular.run(src,timeout=100,max_rss_gb=2)
            if not ret.ok:print(ret.error_lines);raise SystemExit(3)
            print("order",n,"dimension",ret.values["dim"],flush=True)
            if n>=2 or ret.values["dim"]=="-1":print("basis",ret.values["basis"][:1200],flush=True)
            if ret.values["dim"]=="-1":break
    print("EXIT 0")
if __name__=="__main__":main()
