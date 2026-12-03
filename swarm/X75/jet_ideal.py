"""Build the pole jet ideal with free profile coefficients.

The chart X=1 keeps beta nonzero and measures spin in units of beta.
The complementary X=0 chart has beta=1. Specializations use spatial
dilation. An indeterminate B is the nonzero square of the normalized beta.
"""
import argparse
import sys
from pathlib import Path
from flint import fmpq
from reduce_pole import rows
from pole_series import Expansion
from qslib import singular

def chart(x, constraints=()):
    def subs(g):
        zero = 0*g['X']
        one = 1+zero
        X=zero+x
        b=g['b'] if x else one
        fix=dict(X=X,b=b,v1=zero,z1=zero,hF=2*X**2,
                 hFF=X**2*(fmpq(29,2)-g["omF"]-4*X*g["omG"]))
        for name,val in constraints: fix[name]=zero+fmpq(val)
        for name in g:
            if name.startswith('z') and name not in fix: fix[name]=b*g[name]
        return fix
    return subs

def compress_beta(f,odd,bi):
    # For odd equations beta is a unit. The reduced exponents count beta^2.
    terms={}
    for mon,c in f.terms():
        mon=list(mon)
        if mon[bi]%2!=odd: raise ValueError((mon,odd))
        mon[bi]//=2
        terms[tuple(mon)]=c
    return f.context().from_dict(terms)

def equations(n,x,names, constraints=()):
    e=Expansion(n,chart(x,constraints))
    result=[]
    for row,series in rows(e,names):
        for i,value in series.items():
            if not value: continue
            if x:
                # Reflection exchanges the barred harmonics, beta and spin change
                # sign, and the normalized z_j do not. In H03's reflected partner
                # the frame scaling is a nonzero constant. Both members vanish,
                # so both the even and odd pieces must vanish.
                if row=="L4_H03":
                    if i == next((power for power, f in series.items() if f), None):
                        reflected = e.row("L4_H30")
                    conjugate_value = e.ring.from_dict({
                        ex:(-c if ex[0]%2 else c) for ex,c in value.terms()})
                    assert reflected[i] == -64*conjugate_value
                    for parity in (0,1):
                        part=e.ring.from_dict({ex:c for ex,c in value.terms() if ex[0]%2==parity})
                        if part:
                            result.append((row+("o" if parity else "e")+str(i),compress_beta(part,parity,0)))
                    continue
                value=compress_beta(value, int(row in ("L4_W11","W_common")),0)
            result.append((row+str(i),value))
        print(row, "coefficients",len(result),flush=True)
    return e,result

def trim_polys(e,eq):
    used=sorted(set(j for _,f in eq for j,n in enumerate(f.degrees()) if n>0))
    names=[str(list(e.vars)[j]) for j in used]
    return names, [(name,singular.poly({tuple(ex[i] for i in used):c for ex,c in f.terms()},names)) for name,f in eq]

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("order",type=int)
    p.add_argument("x",type=int,choices=(0,1))
    p.add_argument("--rows",nargs="+",default=["C3","L4_W11","W","L4_H03","L5_H22"])
    p.add_argument("--set",nargs="*",default=[])
    p.add_argument("--char",type=int,default=0)
    p.add_argument("--time",type=int,default=90)
    p.add_argument("--save",type=Path)
    p.add_argument("--reduce",action="store_true")
    args=p.parse_args()
    e,eq=equations(args.order,args.x,args.rows,[item.split("=") for item in args.set])
    if args.reduce:
        from triangular import eliminate
        eq=eliminate(e,eq)
    variables,eq=trim_polys(e,eq)
    exprs=[q for _,q in eq]
    if args.x and 'b' in variables:
        variables.append("ib")
        exprs+=["b*ib-1"]
    print("vars",variables,"equations", len(exprs),flush=True)
    script=singular.ring(args.char,variables) + "\nideal I = "+",\n".join(exprs)+";\n"
    if args.save:
        args.save.write_text(script)
    if args.time:
        run=singular.run(script+"option(redSB); ideal G=std(I);\n"+singular.emit("dim","dim(G)")+"\n"+singular.emit("basis","G"),timeout=args.time)
        print(run.summary(),flush=True)
        if not run.ok: print(run.errors,run.error_lines,flush=True);sys.exit(3)
        print('dimension',run.value('dim'),flush=True)
        output=run.value('basis')
        print(output if len(output)<8000 else output[:3000]+" ... basis text length "+str(len(output)),flush=True)
if __name__=="__main__":
    main()
