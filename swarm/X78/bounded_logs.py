"""Finite polynomial-log jets of the nonconstant-x-resonance branch in bounded spin."""
import argparse
from pathlib import Path
import sys

from flint import fmpq, fmpq_mpoly_ctx

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "X75"))
from alt1_jets import Jets, PARAMS
from jet_ideal import compress_beta, trim_polys
from qslib import singular
from triangular import eliminate


class LogJets(Jets):
    def __init__(self, order, speed, affine_zero=False):
        self.n = order
        resonance = 2 // speed
        names = ["b", "xa", "L", "z0"]
        if affine_zero:
            names.append("zlin")
        def degree(stem,i):
            return 2*i+(stem=="z") if affine_zero else i//resonance
        for i in range(1, order + 1):
            for stem in ("v", "z"):
                names.extend(f"{stem}{i}{d}" for d in range(degree(stem,i)+1))
        names.extend(sorted(PARAMS))
        self.ring = ring = fmpq_mpoly_ctx.get(tuple(names))
        self.vars = gen = dict(zip(names, ring.gens()))
        zero, one = ring.constant(0), ring.constant(1)
        b, L = gen["b"], gen["L"]
        log_idx = names.index("L")
        def deriv(p):
            return p.derivative(log_idx)
        def coeff(stem, i):
            return sum((gen[f"{stem}{i}{d}"]*L**d for d in range(degree(stem,i)+1)), zero)
        v = [ring.constant(speed)] + [coeff("v", i) for i in range(1, order+1)]
        z = [b*gen["z0"]] + [b*coeff("z", i) for i in range(1, order+1)]
        if affine_zero:
            assert speed==2
            z[0]+=b*gen["zlin"]*L
        x = [one]
        for i in range(1, order + 1):
            source = b*z[i-1] + sum(
                (v[j] * ((i-j)*x[i-j] + deriv(x[i-j])) - x[j]*x[i-j]
                 for j in range(1,i)), zero)
            pivot = 2-speed*i
            if pivot:
                val = source/pivot
                term = val
                while deriv(term):
                    term = deriv(term)*fmpq(speed,pivot)
                    val += term
            else:
                assert not deriv(deriv(source))
                val = gen["xa"] - (source*L-deriv(source)*L**2/2)/speed
                self.log_force = gen["zlin"] if affine_zero else source
            assert pivot*val - speed*deriv(val) == source
            x.append(val)
        env = self.env = {"x": x, **{k:[gen[k]] for k in PARAMS}}
        env["hF"] = [one]
        for stem,sgn in (("Q",1),("Qb",-1)):
            q = [(2*x[j]-v[j]+sgn*(z[j]+(b if j==1 else zero)))*fmpq(1,4)
                 for j in range(order+1)]
            twist = [sgn*((b if j==1 else zero)-z[j]) for j in range(order+1)]
            for i in range(7):
                env[f"{stem}{i}"] = q
                dq = self.mul(v, [-j*p-deriv(p) for j,p in enumerate(q)])
                q = [p+q_ for p,q_ in zip(dq,self.mul(twist,q))]
        self.log_idx = log_idx

    def split(self,p):
        parts = {}
        for ex,c in p.terms():
            e = list(ex)
            degree = e[self.log_idx]
            e[self.log_idx] = 0
            parts.setdefault(degree,{})[tuple(e)] = c
        return {j:self.ring.from_dict(v) for j,v in parts.items()}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("speed",type=int,choices=(1,2))
    parser.add_argument("order",type=int)
    parser.add_argument("--rows",nargs="+",default=("C3","L4_W11","W30","W31","H30","H31","H40","H41"))
    parser.add_argument("--time",type=int,default=90)
    parser.add_argument("--char",type=int,default=0)
    parser.add_argument("--affine-zero",action="store_true")
    args = parser.parse_args()
    jets = LogJets(args.order,args.speed,args.affine_zero)
    if not hasattr(jets,"log_force"):
        raise SystemExit("reach the resonance before testing the log-force branch")
    eq=[]
    for row in args.rows:
        for i,poly in enumerate(jets.row(row)):
            for j,p in sorted(jets.split(poly).items()):
                parity = next(iter(p.terms()))[0][0] % 2
                eq.append((f"{row}_{i}_{j}",compress_beta(p,parity,0)))
    force = compress_beta(jets.log_force,0,0)
    # Add one auxiliary generator using the unused symbol L after taking all
    # coefficients. Its inverse simultaneously guards the nonzero log force
    # and beta^2, including when simplification removes b from the other rows.
    eq.append(("force", force*jets.vars["b"]*jets.vars["L"]-1))
    eq = eliminate(jets,eq)
    if any(poly.is_constant() and poly for _,poly in eq):
        print("UNIT by constant after exact linear substitutions")
        return
    names, reduced = trim_polys(jets,eq)
    polynomials=[p for _,p in reduced]
    command = singular.ring(args.char,names)+"\nideal I="+",\n".join(polynomials)+";\n"
    command += "ideal G=std(I);\n"+singular.emit("unit","reduce(1,G)==0")
    command += "if(reduce(1,G)==0){ideal one=1; matrix A=lift(I,one); matrix product=matrix(I)*A;\n"
    command += singular.emit("multiply","product[1,1]==1")+"}\n"
    outcome = singular.run(command,timeout=args.time)
    print(outcome.summary(),flush=True)
    if not outcome.ok:
        print(outcome.error_lines,flush=True)
        raise SystemExit(3)
    if outcome.value("unit")!="1" or outcome.value("multiply")!="1":
        print("No verified unit certificate",flush=True)
        raise SystemExit(3)
    print("Verified I*A=1",flush=True)


if __name__ == "__main__":
    main()
