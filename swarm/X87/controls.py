"""Exact checks of the direct class rows using read-only inputs from earlier lanes."""
import argparse
import ast
import json
from pathlib import Path

import sympy as sp
from flint import arb, ctx, fmpq, fmpq_mpoly, fmpq_mpoly_ctx

from boozer import AxisRing, Geometry, PROFILES, STRENGTH, Sources, UPPER, ellipse

RUNS = Path("swarm/X31/runs")


def collect(r,p):
    """Normal form in k^power w^epsilon, w=k' and epsilon=0,1."""
    ix = [r.idx[s] for s in ("k","L","w")]
    blocks = {}
    for mon,c in p.to_dict().items():
        k,L,w = (mon[j] for j in ix)
        assert min(k,L) == 0 and w <= 1
        key = int(k-L), int(w)
        exp = list(mon)
        for j in ix:
            exp[j] = 0
        blocks.setdefault(key,{})[tuple(exp)] = c
    return {key:r.ctx.from_dict(terms) for key,terms in blocks.items()}


def build(r,levels=5,constants=None):
    field = Geometry(r,Sources(r,constants))
    field.first()
    rows = {}
    for m in range(2,levels+1):
        rows.update(field.level(m))
        print(f"level {m+1} direct row sizes", {s:len(p) for s,p in rows.items() if s.startswith((f"Q{m}",f"C{m}"))},flush=True)
    return field,rows


def g0_profiles():
    """Lower input from the printed M23 Theorem 6, then X31's four pivot solutions."""
    A,I,n = sp.symbols("A I2 nu")
    b02 = -(2*A**2*I**2*n**2+2*A*I**2-A*n**2-2*I**2*n**2+4*I*n-1)/4
    c12 = (8*A**3*I**4*n+6*A**3*I**2*n**3-8*A**2*I**3*n**2-8*A**2*I**2*n-3*A**2*n**3
           -8*A*I**4*n-6*A*I**2*n**3+12*A*I*n**2+2*A*n+8*I**3*n**2-8*I**2*n+8*I+2*n**3)/(16*A*n)
    I4 = (4*A**3*I**4*n-2*A**2*I**3*n**2-4*A**2*I**2*n-4*A*I**4*n-4*A*I**3
          +A*I*n**2+A*n+2*I**3*n**2-4*I**2*n+6*I)/8
    vals = dict(b11=0,b02=b02,b20=b02+sp.Rational(1,2),pp=n**2*(A**2-1)*I**2+2*n*I-A*n**2/2,
                j2=-n*(2*A*I**2-1)/4,c12=c12,c30=c12+sp.Rational(1,6),I4=I4,c21=0,c03=0,e31=0,e13=0)
    vals.update(json.loads((RUNS/"fifth_sol4.json").read_text()))
    return vals


def localized(expr,rc,inv):
    """Read a rational polynomial with a monomial denominator on this chart."""
    num,den = sp.fraction(sp.cancel(sp.sympify(expr)))
    unit,fac = sp.factor_list(den)
    for base,power in fac:
        num *= sp.Symbol(inv[str(base)])**power
    syms = sp.symbols(" ".join(rc.names()))
    terms = sp.Poly(num/unit,*syms).terms()
    return rc.from_dict({m:fmpq(int(c.p),int(c.q)) for m,c in terms})


def g0():
    r = ellipse(1)
    _,rows = build(r)
    model = json.loads((RUNS/"fifth_model.json").read_text())
    rc = fmpq_mpoly_ctx.get(model["names"])
    g = dict(zip(rc.names(),rc.gens()))
    rules = [g["Ai"]*g["A"]-1,g["nui"]*g["nu"]-1]
    def red(p):
        for rule in rules:
            p = divmod(p,rule)[1]
        return p
    expected = {ast.literal_eval(key):fmpq_mpoly(v,rc) for key,v in model["rows"].items()}
    env = {k:localized(v,rc,{"A":"Ai","nu":"nui"}) for k,v in g0_profiles().items()}
    env.update(g)
    env.update(om=g["nu"],omi=g["nui"])
    sub = [env.get(key,rc.constant(0)) for key in r.names]
    n_all, comp, lower = 0, {}, {}
    for name,p in rows.items():
        for (k,w),co in collect(r,p).items():
            after = red(co.compose(*sub,ctx=rc))
            if name in ("C52","C53","C54","Q5"):
                n_all += 1
                if after:
                    old = "c"+name[-1] if name.startswith("C") else name
                    comp[old,k,w] = after
            elif after:
                lower[name,k,w] = after
    assert set(comp) == set(expected),(set(comp)-set(expected),set(expected)-set(comp))
    for key in comp:
        assert comp[key] == expected[key],key

    # Check the undivided level-five rows on the entire lower locus, including all inverse factors.
    syms = A,I,n = sp.symbols("A I2 nu")
    F = (A*A-1)*(12*A*I**4*n+4*A*I**2*n**3-8*I**3*n**2+8*I**2*n-2*n**3)-3*A*n+8*I
    D = (72*A**5*I**6*n-72*A**4*I**5*n**2-36*A**4*I**4*n+48*A**4*I**2*n**3
         -144*A**3*I**6*n-10*A**3*I**2*n-24*A**3*n**3+144*A**2*I**5*n**2-60*A**2*I**4*n
         +144*A**2*I**3-6*A**2*I**2*n**3+114*A**2*I*n**2+5*A**2*n+72*A*I**6*n
         -72*A*I**3*n**2+10*A*I**2*n-56*A*I-21*A*n**3-72*I**5*n**2+72*I**4*n-72*I**3-18*I**2*n**3)
    seen = set()
    for key,p in lower.items():
        assert key[0] in ("C42","C43","Q4"),key
        val = sp.sympify(str(p).replace("^","**")).subs({"Ai":1/A,"nui":1/n})
        for label,curve in [("F4",F),("D4",D)]:
            fac = sp.cancel(val/curve)
            if sp.rem(sp.fraction(sp.cancel(val))[0],curve,*syms) == 0:
                print("surviving lower row",key,"=",fac,"*",label)
                seen.add(label)
                break
        else:
            raise AssertionError(key)
    assert seen == {"F4","D4"} and len(lower) == 3
    print(f"All {n_all} raw Laurent coefficients compared after the lower substitution: {len(comp)} nonzero, identical in Q[A,+/- inverses of A and nu,I2,upper].")
    print("G0_FULL_ROW_MATCH")


def evaluate(expr,variables,values):
    num,den = sp.fraction(sp.cancel(sp.sympify(expr)))
    def val(p):
        out = arb(0)
        for powers,c in sp.Poly(p,*variables).terms():
            term = arb(int(c.p))/int(c.q)
            for v,power in zip(values,powers):
                term *= v**power
            out += term
        return out
    return val(num)/val(den)


def doubled():
    r = ellipse(2)
    _,rows = build(r)
    chosen = {"C52_k4":("C52",(4,0)), "C53_k3w":("C53",(3,1)),
              "C54_k4":("C54",(4,0)), "Q5_k4":("Q5",(4,0))}
    expected = json.loads((RUNS/"pressure_fifth_exact_coefficients.json").read_text())
    point = json.loads((RUNS/"pressure_fourth_candidate_cert.json").read_text())
    ctx.dps = 100
    rad = arb(point["radius"])
    A,rho,x = [arb(point["center"][s])+arb(0,rad) for s in ("A","r","x")]
    om = x.sqrt()
    J = rho*om
    vals = dict(A=A,om=om,omi=1/om,I2=J+om*A,c21=arb(0),c03=arb(0))
    p3 = json.loads((RUNS/"pressure_frequency_solutions.json").read_text())
    p4 = json.loads((RUNS/"pressure_frequency_double.json").read_text())
    symbols = sp.symbols("A J om nu")
    for group in ["Q2","Q3"]:
        for nm,expr in p3[group].items():
            vals[nm] = evaluate(expr,symbols,(A,J,om,2*om))
    for nm,expr in p4["solutions"].items():
        vals[nm] = evaluate(expr,symbols[:3],(A,J,om))
    for key,(name,place) in chosen.items():
        co = collect(r,rows[name])[place]
        assert co == fmpq_mpoly(expected[key],r.ctx),key
        assert all(co.degrees()[r.idx[nm]] <= 0 for nm in UPPER)
        ball = arb(0)
        for mon,c in co.to_dict().items():
            term = arb(int(c.p))/int(c.q)
            for nm,power in zip(r.names,mon):
                if power:
                    term *= vals[nm]**int(power)
            ball += term
        assert not ball.contains(0)
        print(key, len(co), "terms, exact polynomial match; certified value",ball)
    print("DOUBLE_FOUR_COEFFICIENTS_MATCH")


def helix():
    r = AxisRing([])
    r.k=r.ki=r.nu=r.ni=r.tau=r.one
    r.sigma = r.zero
    # Determine once a simple rational pressure germ on the fixed orbit.
    vals = {"I2":2, "pp":1}
    upper_by_level = {2:STRENGTH[2],3:STRENGTH[3]+["j2","I4"],4:STRENGTH[4]+["pp2"],5:UPPER}
    for m,free in upper_by_level.items():
        _,rows = build(r,m,vals)
        eq = [sp.sympify(str(v).replace("^","**")) for nm,v in rows.items() if nm.startswith((f"Q{m}",f"C{m}"))]
        variables = list(sp.symbols(" ".join(free)))
        A,b = sp.linear_eq_to_matrix(eq,variables)
        _,piv = A.rref()
        assert len(piv) == m-1
        solved = A[:,list(piv)].inv()*b
        vals.update({key:0 for key in free})
        for j,value in zip(piv,solved):
            vals[free[j]] = fmpq(int(value.p),int(value.q))
    field,rows = build(r,constants=vals)
    assert all(p == 0 for p in rows.values())
    field.shape(6)
    for d in range(1,7):
        assert field.E1(d) == field.E2(d) == field.E3(d) == field.E4(d-1) == 0
    print("kappa=tau=nu=1, sigma=0, I2=2, pp=1; nonzero profile coefficients",
          {nm:str(value) for nm,value in vals.items() if value})
    print("All ten terminal rows vanish; direct E1--E3 through degree 6, E4 through degree 5, E5 through degree 4 vanish.")
    print("HELICAL_PRESSURE_CONTROL_PASS")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("control",choices=["helix","g0","double"])
    args = parser.parse_args()
    {"helix":helix,"g0":g0,"double":doubled}[args.control]()
