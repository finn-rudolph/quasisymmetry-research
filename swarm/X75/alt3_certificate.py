"""Exact alternative-3 pole tests. Run from the repository root with swarm/sw run X75."""
from collections import defaultdict
from fractions import Fraction as F
from functools import lru_cache
from math import comb, factorial
from pathlib import Path
import sys

import sympy as s
from flint import fmpq, fmpq_mpoly_ctx

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "swarm/X73"))
from coincident import collected, top_coefficient

SPIN_T = F(-57904,3711)
SPIN_S = (64-29*SPIN_T)/16
SPIN_OMF = F(-145,8)
SPIN_OFFSET = -(-15*SPIN_T*(57*SPIN_T+1864))/(8*SPIN_T**2)


def mixed_sum():
    spin, T, S = s.symbols("z T S")
    k, beta = s.symbols("k beta", nonzero=True)
    m, l, o = s.symbols("mGGG lGG omG")
    rows = [top_coefficient(name, -2, -2, spin) for name in ("L5_W12", "L5_W21")]
    assert all(degree == 6 for degree, _ in rows)
    actual = 2*k*(rows[0][1]+rows[1][1])/s.I
    P = -855*T**2 + 1160*T*S+170*T+640*S**2+12960*S-62080
    expect = 8*beta*T**2*(m+3*l*o+o**3) + spin*P
    assert s.expand(actual-expect.subs({T:k**2, S:spin**2})) == 0
    on_spin = s.factor(P.subs(S, (64-29*T)/16))
    assert on_spin == -15*T*(57*T+1864)
    T0 = -s.Rational(57904,3711)
    assert on_spin.subs(T,T0) != 0 and ((64-29*T0)/16) > 0
    print("mixed cubic sum verified; P on spinning branch =", on_spin, flush=True)


def polarize(n, j, v):
    """[u^(n-v) v^v] (u+v)^j (u-v)^(n-j), in a pointwise Frenet frame."""
    return sum(comb(j, a)*comb(n-j, v-a)*(-1)**(v-a)
               for a in range(max(0, v-(n-j)), min(j, v)+1))


def no_spin_profiles(monomial, offset=F(0)):
    """Insert all three universal mixed profile relations, before taking a weight."""
    mon = dict(monomial)
    count = mon.pop("lFG", 0)
    mon["omF"] = mon.get("omF", 0) + count
    mon["omG"] = mon.get("omG", 0) + count
    scalar = (-F(1,2))**count
    count = mon.pop("mFGG", 0)
    mon["lGG"] = mon.get("lGG", 0) + count
    mon["omF"] += count
    scalar *= (-1)**count
    count = mon.pop("mGGG", 0)
    for b in range(count+1 if offset else 1):
        for a in range(count-b+1):
            m = mon.copy()
            m["lGG"] += a
            m["omG"] += a + 3*(count-a-b)
            coeff = scalar*comb(count,b)*comb(count-b,a)*offset**b*(-3)**a*(-1)**(count-a-b)
            yield tuple(sorted((key,e) for key,e in m.items() if e)), coeff


def contraction(n, v, T):
    """Take the top face only after polynomial contraction and exact substitutions."""
    terms = defaultdict(F)
    for j in range(n+1):
        scalar = polarize(n, j, v)
        if not scalar:
            continue
        for (kp, xp, bp, mono), coeff in collected(f"L{n+1}_H{j}{n-j}"):
            for monomial, c in no_spin_profiles(mono):
                # k is the leading curvature, not the varying function. Do not
                # specialize its coefficient, or jet values, before selecting the face.
                terms[kp,xp,bp,monomial] += scalar*coeff*c
    terms = {key: c for key,c in terms.items() if c}
    def degree(key):
        kp, xp, bp, monomial = key
        return kp + xp + sum((1+int(var.lstrip("Qb")))*e for var,e in monomial if var.startswith("Q"))
    top = max(map(degree, terms))
    beta, k = s.symbols("beta k", nonzero=True)
    result = defaultdict(F)
    for key, c in terms.items():
        if degree(key) != top:
            continue
        kp, xp, bp, monomial = key
        rem = []
        c *= T**(kp//2)
        for var, e in monomial:
            if var == "omF":
                c *= (-40/T)**e
            elif var.startswith("Q"):
                order = int(var.lstrip("Qb"))
                c *= ((-1)**order*factorial(order))**e
            else:
                rem.append((var,e))
        result[kp%2,bp,tuple(rem)] += c
    expr = 0
    for (kp,bp,mon), c in result.items():
        prod = c*k**kp*beta**bp
        for var,e in mon:
            prod *= (s.I if var=="I" else s.Symbol(var))**e
        expr += prod
    return top, s.factor(expr)


@lru_cache(None)
def row_terms(name, offset=F(0)):
    rows = {"P": [("L5_W12",1), ("L5_W21",1)],
            "N": [("L5_W12",-1), ("L5_W21",1)]}.get(name, [(name,1)])
    if name in ("rad3","rad4"):
        n = int(name[-1])
        rows = [(f"L{n+1}_H{j}{n-j}",1) for j in range(n+1)]
    terms = defaultdict(F)
    for raw, scale in rows:
        for (kp,xp,bp,mono), coeff in collected(raw):
            for met, c in no_spin_profiles(mono,offset):
                terms[kp,xp,bp,met] += scale*c*coeff
    return {key:c for key,c in terms.items() if c}


def term_weight(key):
    kp,xp,bp,mon = key
    return kp+xp+sum((1+int(v.lstrip("Qb")))*e for v,e in mon if v.startswith("Q"))


def indicial(T):
    lam,A,B = s.symbols("lambda A B")
    beta,k = s.symbols("beta k")
    perturb = {}
    for base,sign in (("Q",1),("Qb",-1)):
        jvar = (-lam*A-sign*B)/2
        for j in range(7):
            perturb[base+str(j)] = jvar
            jvar = s.expand((lam-j-1)*jvar + 2*sign*B*(-1)**j*factorial(j))
    rows = {}
    for name in ("C3","L4_W11","P","N"):
        raw = row_terms(name)
        top = max(map(term_weight,raw))
        result = 0
        for key,c in raw.items():
            if term_weight(key) != top:
                continue
            kp,xp,bp,mon = key
            # Row frame parity and optional factor i are harmless nonzero units.
            c *= T**(kp//2)
            c *= beta**bp
            drift = kp*A
            for v,e in mon:
                if v.startswith("Q"):
                    j = int(v.lstrip("Qb"))
                    val = (-1)**j*factorial(j)
                    drift += e*perturb[v]/val
                    c *= val**e
                elif v == "omF":
                    c *= (-40/T)**e
                elif v != "I":
                    c *= s.Symbol(v)**e
            result += c*drift
        result = s.factor(result)
        rows[name] = [s.factor(result.diff(a)) for a in (A,B)]
        print(f"indicial {T} {name}: {result}", flush=True)
    minors = []
    for i, row in enumerate(rows.values()):
        for other in list(rows.values())[i+1:]:
            minors.append(row[0]*other[1]-row[1]*other[0])
    gcd = s.factor(s.polys.polytools.terms_gcd(s.gcd_list(minors)))
    print(f"indicial {T} minor gcd: {gcd}", flush=True)
    assert gcd == (lam-5 if T == -9 else 1)
    return rows


def spinning_indicial():
    """beta=z, v=z*V, V(0)=1. Normalized equations then have rational coefficients."""
    lam,A,B,z = s.symbols("lambda A B z")
    S = s.Rational(SPIN_S)
    def red(f):
        return s.rem(f, z**2-S, z)
    jets,derivs = {},{}
    for base,sgn in (("Q",1),("Qb",-1)):
        c = 1-sgn*z/2
        dc = (-lam*A-sgn*z*B)/2
        for j in range(7):
            jets[base+str(j)] = c
            derivs[base+str(j)] = dc
            c,dc = red((2*sgn*z-j-1)*c), red((2*sgn*z+lam-j-1)*dc+2*sgn*z*B*c)
    @lru_cache(None)
    def jet(mon):
        if not mon:
            return 1,0
        head,*tail=mon
        c,dc = jet(tuple(tail))
        return red(c*jets[head]), red(dc*jets[head]+c*derivs[head])
    rows,limits = {},{}
    for name in ("C3","L4_W11","P","N","rad3","rad4"):
        terms = row_terms(name,SPIN_OFFSET)
        degree = max(map(term_weight,terms))
        value = diff = 0
        for (kp,xp,bp,mono),c in terms.items():
            if term_weight((kp,xp,bp,mono)) != degree:
                continue
            js = []
            c *= SPIN_T**(kp//2)
            for v,e in mono:
                if v.startswith("Q"):
                    js += [v]*e
                elif v=="omF":
                    c *= SPIN_OMF**e
                elif v!="I":
                    c *= s.Symbol(v)**e
            f,df = jet(tuple(js))
            value += c*red(z**bp*f)
            if name not in ("rad3","rad4"):
                diff += c*red(z**bp*(df+kp*A*f))
        if name in ("P","L4_W11"):
            value = red(value*z/S)
            diff = red(diff*z/S)
        value,diff = s.factor(value),s.factor(diff)
        assert not s.sympify(value).has(z) and not s.sympify(diff).has(z)
        limits[name] = value
        if name in ("rad3","rad4"):
            print(f"spinning {name} degree {degree}: {value}",flush=True)
        else:
            assert value==0
            rows[name] = [s.factor(diff.diff(a)) for a in (A,B)]
            print(f"spinning indicial {name}: {diff}",flush=True)
    minors = [s.expand(a[0]*b[1]-a[1]*b[0]) for i,a in enumerate(rows.values()) for b in list(rows.values())[i+1:]]
    gcd = s.factor(s.gcd_list(minors))
    print(f"spinning indicial minor gcd: {gcd}",flush=True)
    assert gcd==1
    return rows,limits


def asq(coeff):
    value = F(coeff)
    return fmpq(value.numerator, value.denominator)


def raw_control(T, u3, v3, mstar, expected):
    """Specialized cross-check without collecting g with gbar, using pole_series' raw-row evaluator."""
    from pole_series import Expansion
    e = Expansion.__new__(Expansion)
    e.n = n = 12
    e.ring = ring = fmpq_mpoly_ctx.get(("Kroot","spinroot"))
    K,z = ring.gens()
    zero,one = ring.constant(0),ring.constant(1)
    spinning = T==SPIN_T
    beta = z if spinning else one
    Z = SPIN_S if spinning else F(1)
    def red(p):
        return (p%(K*K-asq(T)))%(z*z-asq(Z))
    def pad(a):
        return list(a)+[zero]*(n+1-len(a))
    def shift(a,nshift):
        return ([zero]*nshift+a)[:n+1]
    def add(*args):
        return [red(sum((k*v[i] for k,v in args),zero)) for i in range(n+1)]
    def mul(a,b):
        return [red(sum((a[j]*b[i-j] for j in range(i+1)),zero)) for i in range(n+1)]
    def E(a):
        return [i*p for i,p in enumerate(a)]
    unit=pad([one])
    u=pad([one,zero,zero,ring.constant(asq(u3))])
    iu=pad([one])
    for j in range(3,n+1,3):
        iu[j]=-u[3]*iu[j-3]
    V=pad([beta if spinning else zero,zero,zero,beta*asq(v3)])
    Y=add((beta*asq(1/T),shift(mul(iu,iu),3)))  # t*beta/k
    q=add((1,unit),(2,mul(Y,V)),(-1,mul(Y,Y)))  # hF=0 on this control
    env=e.env={}
    for sgn,base,KK,gg,inv in ((1,"Q","K0","g0","u0"),(-1,"Qb","Kb0","gb0","ub0")):
        env[KK]=(-1,add((K,u)))
        slope=add((1,unit),(sgn,Y))
        env[gg]=(-2,add((K,mul(u,slope))))
        env[inv]=(1,add((K*asq(1/T),iu)))
        # Q=(g-DK)/(2 Kbar) in the pointwise Frenet frame.
        logK=add((1,mul(q,add((1,mul(E(u),iu)),(-1,unit)))),(sgn,V))
        c=add((asq(F(1,2)),slope),(-asq(F(1,2)),logK))
        for j in range(7):
            env[base+str(j)]=(-1-j,c)
            c=add((1,mul(q,add((1,E(c)),(-j-1,c)))),(2*sgn,mul(V,c)))
    from pole_symbols import PARAMS
    for p in PARAMS:
        env[p]=(0,[zero])
    env["omF"]=(0,[ring.constant(asq(SPIN_OMF if spinning else -40/T))])
    lff = F(-18122007,231616) if spinning else (F(-352,81) if T==-9 else F(-628008,339889))
    env["lFF"]=(0,[ring.constant(asq(lff))])
    env["mGGG"]=(0,[ring.constant(asq(SPIN_OFFSET if spinning else 0))])
    env["mFFF"]=(0,[ring.constant(asq(mstar))])
    C,W,F1,F2=[e.row(name) for name in ("C3","L4_W11","L5_W12","L5_W21")]
    assert not red(C[-3]) and not red(W[-2])
    p3=red(F1[-3]+F2[-3])
    # Both raw W harmonics carry one common square-root frame factor,
    # and on the spinning branch also the spinroot.
    assert p3==red(K*beta*asq(expected)),(p3,expected)
    print(f"raw-row control T={T}: C3[-3]=W11[-2]=0, mixed sum[-3] agrees",flush=True)


def recurrence(T, order, matrix, eliminate=False, limits=None, concise=False):
    """Series in t=1/x, with k=T*u(t)^2/t^2, i*tau=beta*v(t)/t."""
    spinning = T == SPIN_T
    params = ("hF","hFF","hFFF","hFFFF","omG","lGG","mFFF","v5")
    if spinning:
        params += ("spin",)
    R = fmpq_mpoly_ctx.get(params)
    env = dict(zip(params, R.gens()))
    zero, one = R.constant(0), R.constant(1)
    beta = env["spin"] if spinning else one
    def red(f):
        return f % modulus if spinning else f
    if spinning:
        modulus = beta**2-asq(SPIN_S)
        env.update(omF=R.constant(asq(SPIN_OMF)),I=one)
        def convert(expr):
            poly = s.Poly(expr,*s.symbols(" ".join(params)))
            return R.from_dict({tuple(ex):asq(c) for ex,c in poly.terms()})
        lff,mffg = s.symbols("lFF mFFG")
        first = s.solve(limits["rad3"],lff)
        assert len(first)==1 and not s.fraction(s.cancel(first[0]))[1].free_symbols
        env["lFF"] = convert(first[0])
        second = s.solve(limits["rad4"].subs(lff, first[0]),mffg)
        assert len(second)==1 and not s.fraction(s.cancel(second[0]))[1].free_symbols
        env["mFFG"] = convert(second[0])
    else:
        env.update(omF=R.constant(asq(-40/T)), I=one)
        constant = F(352,81) if T == -9 else F(628008,339889)
        env["lFF"] = -asq(constant)-env["hF"]*(env["lGG"]+env["omG"]**2)
        env["mFFG"] = (env["omF"]**2*asq(F(1,2))-env["lFF"])*env["omG"]*asq(F(1,2))
    # Strip the common frame factor k0^(kp mod 2) and common factor i from W rows.
    # kp mod 2 is constant on each row. Powers of i in the input are only 0 or 1.
    rows = {}
    for name in ("C3","L4_W11","P","N","rad3","rad4"):
        terms = row_terms(name, SPIN_OFFSET if spinning else F(0))
        top = max(map(term_weight,terms))
        assert len({kp%2 for kp,xp,bp,mon in terms})==1
        row = defaultdict(lambda:zero)
        for key,c in terms.items():
            kp,xp,bp,mon = key
            jet = []
            val = R.constant(asq(c*T**(kp//2)))*beta**bp
            if spinning and name in ("P","L4_W11"):
                val *= beta*asq(1/SPIN_S)
            for v,e in mon:
                if v.startswith("Q"):
                    jet.append((v,e))
                else:
                    assert v != "I" or e==1
                    val *= env[v]**e
            row[(top-term_weight(key),kp,tuple(jet))] += red(val)
        rows[name] = [(shift,kp,mon,c) for (shift,kp,mon),c in row.items() if c and shift<=order]
    def evaluate(u, v, n, names):
        def mul(a,b):
            out = [zero]*(n+1)
            for i,x in enumerate(a):
                if x:
                    for j,y in enumerate(b[:n+1-i]):
                        if y:
                            out[i+j] = out[i+j] + x*y
            return [red(x) for x in out] if spinning else out
        def euler(a):
            return [x*i for i,x in enumerate(a)]
        def plus(*terms):
            return [sum((a[i]*c for c,a in terms),zero) for i in range(n+1)]
        def shift(a,m):
            return ([zero]*m + a)[:n+1]
        unit = [one]+[zero]*n
        invu = [one]+[zero]*n
        for i in range(1,n+1):
            invu[i] = -sum((u[j]*invu[i-j] for j in range(1,i+1)),zero)
        v = [c*beta for c in v]
        tau_y = [c*beta*asq(1/T) for c in shift(mul(invu,invu),3)]
        speed = plus((one,unit),(-env["hF"],shift(unit,2)),(2,mul(tau_y,v)),(-1,mul(tau_y,tau_y)))
        center = plus((1,unit),(1,speed),(-1,mul(speed,mul(euler(u),invu))))
        jets = {}
        for label,sgn in (("Q",1),("Qb",-1)):
            val = plus((asq(F(1,2)),center),(asq(F(sgn,2)),tau_y),(asq(F(-sgn,2)),v))
            for j in range(7):
                jets[label+str(j)] = val
                val = plus((1,mul(speed,plus((1,euler(val)),(-j-1,val)))),(2*sgn,mul(v,val)))
        @lru_cache(None)
        def use_u(kp):
            if kp == 0:
                return unit
            return mul(u if kp>0 else invu, use_u(kp-1 if kp>0 else kp+1))
        @lru_cache(None)
        def jet_mono(mon):
            if not mon:
                return unit
            (v,e), *rest = mon
            rest = tuple(rest)
            smaller = (((v,e-1),) if e>1 else ()) + rest
            return mul(jets[v],jet_mono(smaller))
        def last(kp,mon,d):
            a,b = use_u(kp),jet_mono(mon)
            return sum((a[j]*b[d-j] for j in range(d+1)),zero)
        result = {name:red(sum((c*last(kp,mon,n-shift) for shift,kp,mon,c in rows[name] if shift<=n),zero))
                  for name in names}
        if spinning:
            assert all(not f or f.degrees()[-1]==0 for f in result.values())
        return result
    def sym(x):
        return s.factor(s.sympify(str(x).replace("^", "**")))
    lam = s.Symbol("lambda")
    u,v = [one],[one if spinning else zero]
    constraints = []
    for n in range(1,order+1):
        u.append(zero)
        v.append(zero)
        forcing = evaluate(u,v,n,["C3","L4_W11"])
        a,b = [p.subs(lam,n) for p in matrix["C3"]]
        c,d = [p.subs(lam,n) for p in matrix["L4_W11"]]
        det = a*d-b*c
        if det:
            u[n] = -forcing["C3"]*asq(d/det)+forcing["L4_W11"]*asq(b/det)
            v[n] = forcing["C3"]*asq(c/det)-forcing["L4_W11"]*asq(a/det)
        else:
            assert T == -9 and n == 5
            u[n] = -forcing["C3"]*asq(1/a)
            v[n] = env["v5"]
        residual = evaluate(u,v,n,rows)
        assert not residual["C3"] and (not det or not residual["L4_W11"])
        if not concise:
            print(f"T {T}, n {n}: u={sym(u[n])}, v={sym(v[n])}",flush=True)
        for name,value in residual.items():
            if value:
                if not concise:
                    print(f"  {name}: {sym(value)}",flush=True)
                constraints.append((f"{name}.{n}",value))
    if order>=3:
        lookup=dict(constraints)
        H,H2,o,L,m=s.symbols("hF hFF omG lGG mFFF")
        p,n=sym(lookup["P.1"]),sym(lookup["N.1"])
        mat=s.Matrix([[row.diff(L),row.diff(H).diff(o)] for row in (p,n)])
        assert s.simplify(s.Matrix([p,n])-mat*s.Matrix([L+o**2,H*o]))==s.zeros(2,1)
        assert mat.det()!=0 and not mat.det().free_symbols
        cub=sym(lookup["rad3.1"]).subs(L,-o**2).expand()
        hphi=cub.diff(H2).diff(o)
        assert hphi!=0 and s.expand(cub-(cub.diff(H).diff(o)*H+hphi*H2)*o)==0
        quart=sym(lookup["rad4.1"]).subs(L,-o**2).expand()
        mstar=s.solve(quart,m)
        assert len(mstar)==1 and not mstar[0].free_symbols
        p3=sym(lookup["P.3"]).subs({L:-o**2,m:mstar[0]}).expand()
        rest=s.reduced(p3,[H*o,H2*o],H,H2,o)[1]
        print(f"T={T}: det1={mat.det()}, hFF*omG pivot={hphi}, mFFF={mstar[0]}, P.3 remainder={rest}",flush=True)
        assert rest!=0 and not rest.free_symbols
        def at_origin(f):
            c=f.to_dict().get((0,)*len(params),fmpq(0))
            return F(int(c.p),int(c.q))
        raw_control(T,at_origin(u[3]),at_origin(v[3]),mstar[0],rest)
    if eliminate:
        from triangular import eliminate as unit_pivots
        from types import SimpleNamespace
        constraints = unit_pivots(SimpleNamespace(ring=R,vars=params),constraints)
        for name,value in constraints:
            print(f"reduced {name}: {sym(value)}",flush=True)


if __name__ == "__main__":
    import argparse
    ap = argparse.ArgumentParser()
    ap.add_argument("--order",type=int,default=0)
    ap.add_argument("--row",choices=("both","negative","positive","spinning","all"),default="both")
    ap.add_argument("--eliminate",action="store_true")
    ap.add_argument("--concise",action="store_true")
    opts = ap.parse_args()
    mixed_sum()
    if opts.row in ("all","spinning"):
        matrix,limits = spinning_indicial()
        if opts.order:
            recurrence(SPIN_T,opts.order,matrix,opts.eliminate,limits=limits,concise=opts.concise)
    for T in (F(-9), F(583,5)):
        if opts.row=="spinning" or (opts.row=="negative" and T>0) or (opts.row=="positive" and T<0):
            continue
        print(f"zero-spin T = {T}", flush=True)
        matrix = indicial(T)
        for n in (3,4):
            for v in range(n+1):
                top, value = contraction(n, v, T)
                print(f"  H{n}, transverse power {v}, degree {top}: {value}", flush=True)
        if opts.order:
            recurrence(T,opts.order,matrix,opts.eliminate,concise=opts.concise)
