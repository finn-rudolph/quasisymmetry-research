"""M112 forward check of the astra-AX jet recursion against STATEMENT.md's definitions.

Builds a jet with the experiment's own recursion (its Singular procedures JET_PROCS, read from the copy
swarm/M112/astra/verify.py) at a rational parameter point, with symbolic line/plane data; solves every coefficient of
Delta P_k = 0 for k = 4..K linearly (constant pivots only) and puts random rationals into the data left free; then
computes B, F, G, H, N, W, T, D, u = N/W and s directly from the polynomial chi (exact rational arithmetic on
truncated power series written here, independent of the experiment's code) and checks:
  chi harmonic and odd under sigma, (N1), (N2), h0 = -b, W(0) = 4g, u(0) = e_y, s0 = -a/2,
  T and D vanish through degree K - 3 (nominal stage L = K + 1),
  the line data of u (n_k = r_k + i i_k, k <= K - 2), B_z on the line (b_k), [u_x] on y = 0 (t_{k,l}).
Negative control: chi plus a harmonic odd quintic must break T or D (the checker has teeth).

Usage: swarm/sw run M112 swarm/M112/review/forward.py K b g a seed
(K: the last step of the recursion; chi has degree L = K + 1, and T, D must vanish through degree K - 3.)
"""
import importlib.util
import random
import re
import sys
from fractions import Fraction
from itertools import product
from pathlib import Path

import sympy

from qslib import singular

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("astra_verify", HERE.parent / "astra" / "verify.py")
astra = importlib.util.module_from_spec(spec)
spec.loader.exec_module(astra)


def data_names(kmax):
    names = []
    for k in range(2, kmax + 1):
        names += [f"b{k}", f"r{k}", f"i{k}"] + [f"t{k}j{l}" for l in range(1, k + 1, 2)]
    return names


def build(kmax, b, g, a, seed):
    names = data_names(kmax)
    rng = random.Random(seed)
    lines = [f"ring R=0,(x,y,z,{','.join(names)}),dp;", "option(noredefine);", "short=0;",
             "intvec wt=2,1,2; wt[nvars(R)]=0;", "int bound=100000;",
             f"poly b={b}; poly g={g}; poly a={a};", astra.JET_PROCS, """
proc allcoef(poly f)
{
    list out; if(f==0){return(out);}
    matrix M=coef(f,x*y*z);
    for(int i=1;i<=ncols(M);i++){ if(M[2,i]!=0){ out[size(out)+1]=M[2,i]; } }
    return(out);
}
list Bx,By,Bz,Ux,Uy,Uz,st,CHI,eqs;
poly c=b+g;
Bx[1]=y+b*z; By[1]=x; Bz[1]=b*x;
Ux[1]=y+c*z; Uy[1]=-x; Uz[1]=(a-c)*x;
CHI[1]=y; CHI[2]=x*(y+b*z);
poly f,v,pv,repl,Q,A,Ex,Ez,P,chi,ux0,uz0;
int j,l,m,changed,unresolved;
"""]
    lines.append("ideal FREE=" + ",".join(reversed(names)) + ";")
    lines.append("ideal EXPR=" + ",".join(names) + ";")
    lines.append('string SOLVED="";')
    for k in range(2, kmax + 1):
        lines.append(f"st=stage({k});")
        if k >= 4:
            lines.append(f"""
eqs=allcoef(lap(st[5]));
changed=1;
while(changed)
{{
  changed=0;
  for(j=1;j<=size(eqs) && !changed;j++)
  {{
    f=eqs[j];
    for(l=1;l<=ncols(FREE) && !changed;l++)
    {{
      v=FREE[l];
      if(v!=0)
      {{
        pv=diff(f,v);
        if(pv!=0 && deg(pv)==0)
        {{
          repl=v-f/pv;
          for(m=1;m<{k};m++)
          {{
            Bx[m]=subst(Bx[m],v,repl); By[m]=subst(By[m],v,repl); Bz[m]=subst(Bz[m],v,repl);
            Ux[m]=subst(Ux[m],v,repl); Uy[m]=subst(Uy[m],v,repl); Uz[m]=subst(Uz[m],v,repl);
          }}
          for(m=1;m<=size(CHI);m++){{ CHI[m]=subst(CHI[m],v,repl); }}
          for(m=1;m<=size(eqs);m++){{ eqs[m]=subst(eqs[m],v,repl); }}
          EXPR=subst(EXPR,v,repl);
          FREE[l]=0;
          SOLVED=SOLVED+" "+string(v)+"@{k}";
          eqs=delete(eqs,j);
          changed=1;
        }}
      }}
    }}
  }}
}}
st=stage({k});
if(size(allcoef(lap(st[5])))!=0){{ERROR("M112: Delta P_{k} not solved linearly");}}
""")
        ux0 = "+".join(f"t{k}j{l}*x^{k - l}*z^{l}" for l in range(1, k + 1, 2))
        lines.append(f"""
Q=st[1]; A=st[2]; Ex=st[3]; Ez=st[4]; P=st[5];
chi=prim(prim(P,y),y)+plane(subst(P,y,0),b{k}*x^{k}*z)
    +y*plane(subst(diff(P,y),y,0),-r{k}*x^{k}-lineval(Q));
CHI[{k + 1}]=chi;
Bx[{k}]=diff(chi,x); By[{k}]=diff(chi,y); Bz[{k}]=diff(chi,z);
Uy[{k}]=-By[{k}]-Q;
ux0={ux0};
uz0=i{k}*x^{k}-prim(subst(A,y,0)+diff(ux0,x),z);
Ux[{k}]=ux0+prim(Ex-diff(Uy[{k}],x),y);
Uz[{k}]=uz0+prim(Ez-diff(Uy[{k}],z),y);
""")
    # put random rationals into the data left free
    lines.append("ideal VAL=EXPR;")
    for n in names:
        val = Fraction(rng.randint(-9, 9), rng.randint(1, 9))
        lines.append(f"for(m=1;m<=size(CHI);m++){{CHI[m]=subst(CHI[m],{n},{val});}} VAL=subst(VAL,{n},{val});")
    for d in range(1, kmax + 2):
        lines.append(singular.emit(f"chi{d}", f"CHI[{d}]"))
    for i, n in enumerate(names):
        lines.append(singular.emit(f"val_{n}", f"VAL[{i + 1}]"))
    lines.append(singular.emit("solved", "SOLVED"))
    run = singular.run("\n".join(lines), timeout=3000, max_rss_gb=2.5)
    print(run.summary(), flush=True)
    vals = run.values
    return vals


# ---- truncated polynomial arithmetic on dicts {(i,j,k): Fraction}, independent of the experiment's code ----
def trunc(p, d):
    return {e: c for e, c in p.items() if sum(e) <= d and c != 0}


def add(*ps):
    out = {}
    for p in ps:
        for e, c in p.items():
            out[e] = out.get(e, 0) + c
    return {e: c for e, c in out.items() if c != 0}


def scale(p, s):
    return {e: c * s for e, c in p.items() if c * s != 0}


def mul(p, q, d):
    out = {}
    for e1, c1 in p.items():
        s1 = sum(e1)
        if s1 > d:
            continue
        for e2, c2 in q.items():
            if s1 + sum(e2) > d:
                continue
            e = (e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2])
            out[e] = out.get(e, 0) + c1 * c2
    return {e: c for e, c in out.items() if c != 0}


def diff(p, i):
    out = {}
    for e, c in p.items():
        if e[i]:
            f = list(e)
            f[i] -= 1
            out[tuple(f)] = out.get(tuple(f), 0) + c * e[i]
    return out


def grad(p):
    return [diff(p, 0), diff(p, 1), diff(p, 2)]


def dot(u, v, d):
    return add(*(mul(a, b, d) for a, b in zip(u, v)))


def cross(u, v, d):
    return [add(mul(u[1], v[2], d), scale(mul(u[2], v[1], d), -1)),
            add(mul(u[2], v[0], d), scale(mul(u[0], v[2], d), -1)),
            add(mul(u[0], v[1], d), scale(mul(u[1], v[0], d), -1))]


def inverse(w, d):
    """Power series inverse of w (w(0) != 0) through degree d."""
    w0 = w.get((0, 0, 0), 0)
    assert w0 != 0
    rest = scale(add(w, {(0, 0, 0): -w0}), Fraction(-1) / w0)  # w = w0 (1 - rest)
    inv, power = {(0, 0, 0): Fraction(1)}, {(0, 0, 0): Fraction(1)}
    for _ in range(d):
        power = mul(power, rest, d)
        inv = add(inv, power)
    return scale(inv, Fraction(1) / w0)


def to_dict(text):
    x, y, z = sympy.symbols("x y z")
    poly = sympy.Poly(sympy.sympify(text), x, y, z, domain="QQ")
    return {e: Fraction(int(c.p), int(c.q)) for e, c in zip(poly.monoms(), poly.coeffs())}


def check(chi, L, b, g, a, vals, label):
    """chi: the polynomial (degree <= L); vals: the recursion's data (None: skip the data checks)."""
    ok = True

    def report(name, cond, detail=""):
        nonlocal ok
        ok &= bool(cond)
        print(f"  [{label}] {name}: {'ok' if cond else 'FAIL'} {detail}", flush=True)

    lap = add(diff(diff(chi, 0), 0), diff(diff(chi, 1), 1), diff(diff(chi, 2), 2))
    report("harmonic", not lap)
    report("odd under sigma", all((e[1] + e[2]) % 2 == 1 for e in chi))
    B = grad(chi)
    report("(N1) B(0) = e_y", [Bc.get((0, 0, 0), 0) for Bc in B] == [0, 1, 0])
    report("(N2) d_x d_y chi(0) = 1", chi.get((1, 1, 0), 0) == 1)
    report("h0 = -b", -chi.get((1, 0, 1), 0) == -b)
    F = dot(B, B, L - 1)
    G = dot(B, grad(F), L - 2)
    H = dot(B, grad(G), L - 3)
    N = cross(grad(F), grad(G), L - 3)
    W = dot(B, N, L - 3)
    T = dot(grad(H), N, L - 4)
    D = dot(grad(W), N, L - 4)
    report("W(0) = 4 g (g0 = 2 g)", W.get((0, 0, 0), 0) == 4 * g, f"W(0) = {W.get((0, 0, 0), 0)}")
    for name, P in (("T", T), ("D", D)):
        low = {e: c for e, c in P.items() if sum(e) <= L - 4}
        report(f"{name} vanishes through degree {L - 4} (stage {L})", not low,
               f"({len(low)} nonzero coefficients)" if low else "")
    Winv = inverse(W, L - 3)
    u = [mul(Nc, Winv, L - 3) for Nc in N]
    report("u(0) = e_y", [uc.get((0, 0, 0), 0) for uc in u] == [0, 1, 0])
    # strain entries at 0 and on the line; s = B_z S_xy - B_y S_xz
    Sxy = scale(add(diff(u[0], 1), diff(u[1], 0)), Fraction(1, 2))
    Sxz = scale(add(diff(u[0], 2), diff(u[2], 0)), Fraction(1, 2))
    s = add(mul(B[2], Sxy, L - 4), scale(mul(B[1], Sxz, L - 4), -1))
    s_line = {e[0]: c for e, c in s.items() if e[1] == 0 and e[2] == 0}
    report("s0 = -a/2", s_line.get(0, 0) == -Fraction(a) / 2, f"s0 = {s_line.get(0, 0)}")
    if vals is None:
        return ok
    kline = L - 3                    # u's Taylor coefficients are those of the recursion through degree L - 3
    for k in range(2, kline + 1):
        uy = u[1].get((k, 0, 0), 0)
        uz = u[2].get((k, 0, 0), 0)
        report(f"n{k} = r{k} + i i{k}", (uy, uz) == (vals[f"r{k}"], vals[f"i{k}"]), f"(u_y, u_z) = ({uy}, {uz})")
        for l in range(1, k + 1, 2):
            report(f"t{k}j{l}", u[0].get((k - l, 0, l), 0) == vals[f"t{k}j{l}"])
    for k in range(2, L):
        report(f"b{k}", B[2].get((k, 0, 0), 0) == vals[f"b{k}"])
    return ok


def main():
    kmax, b, g, a, seed = int(sys.argv[1]), Fraction(sys.argv[2]), Fraction(sys.argv[3]), Fraction(sys.argv[4]), \
        int(sys.argv[5])
    print(f"forward check: recursion through k = {kmax}, Delta P_k = 0 solved for 4 <= k <= {kmax}; "
          f"chi of degree {kmax + 1}; (b, g, a) = ({b}, {g}, {a}), seed {seed}", flush=True)
    vals = build(kmax, b, g, a, seed)
    print("  solved (variable@step):", vals["solved"], flush=True)
    chi = add(*(to_dict(vals[f"chi{d}"]) for d in range(1, kmax + 2)))
    data = {n: Fraction(str(sympy.Rational(vals[f"val_{n}"]))) for n in data_names(kmax)}
    ok = check(chi, kmax + 1, b, g, a, data, "jet")
    # negative control: add a harmonic, sigma-odd quintic (Im (x+iy)^5 + 2 Im (x+iz)^5)
    q = "5*x^4*y-10*x^2*y^3+y^5 + 2*(5*x^4*z-10*x^2*z^3+z^5)"
    bad = add(chi, to_dict(q.replace("^", "**")))
    bad_ok = check(bad, kmax + 1, b, g, a, None, "control")
    print("RESULT", "PASS" if ok and not bad_ok else "FAIL", flush=True)
    sys.exit(0 if ok and not bad_ok else 3)


if __name__ == "__main__":
    main()
