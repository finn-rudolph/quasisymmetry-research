"""M158: the D-regular block at the generic prime over t = 0 of the (t, x) projection of a surface (TANGENT prime),
on the same cones as the curve fan: the w-line (z == 0, w < 0, w = 0, 0 < w < 1, w = 1, 1 < w < 2), m = d = 0.

Engine 1's exact rows (rows_exact.pkl).  Residue rules at a D-regular tangent prime (clause R, Lemma 0):
x -> X transcendental over C (so X != 0 and dX = h - X^2 != 0 for w < 2), l_k = D^k l -> L_k (free elements of the
residue field, L_k = d^k L), Z_k = D^k Z = Z * zeta_k with zeta_k in O (shift 0), zeta_k -> S_k (S_0 = 1; S_1 = P the
residue of DZ/Z, S_{k+1} = dS_k + S_k S_1: a triangular change of the free derivatives of P, so S_k are free).
A monomial T^k x^a prod l^b prod Z_j^c_j has pole order -k + (w-1) sum c_j; the face of a row is the sum of its
groups of maximal pole order with these residues (A = residue of T^(w-1) Z).  h = 1 (dilation).
Decision WITHOUT the derivation ("finite algebra of the initial forms"): eliminate L_k, S_k, A; X is transcendental
over C and the constants are numbers, so every element of the elimination ideal must vanish identically in X: the
X-coefficients of its generators, with b != 0, must have a common zero.  If not, the cone is excluded for surfaces by
finite algebra alone; otherwise it needs the derivation (the ACCEPTED hand closings).
Usage: surface_wline.py [rows]   (default C3,L4_W11,W30,W31)
"""
import sys
import time
from fractions import Fraction as Fr

sys.path.insert(0, "swarm/M158/fan")
sys.path.insert(0, ".")
import fanlib as FL
from qslib import singular as SG
import sympy as sp

rows = sys.argv[1].split(",") if len(sys.argv) > 1 else ["C3", "L4_W11", "W30", "W31"]
names, raw = FL.load_rows()
ix = names.index("x")
lidx = [names.index(f"l{i}") for i in range(9)]
zidx = [names.index(f"Z{j}") for j in range(9)]
PROF = FL.PROF
LS = [sp.Symbol(f"L{i}") for i in range(9)]
SS = [sp.Integer(1)] + [sp.Symbol(f"S{j}") for j in range(1, 9)]
X, A, b, w = sp.symbols("X A b w")
other = {names.index(n): (b if n == "b" else (sp.Integer(1) if n == "h" else sp.Symbol(n))) for n in ["b", "h"] + PROF}

groups = {}
for r in rows:
    G = {}
    for (k, ex), co in raw[r].items():
        ex = [int(e) for e in ex]
        cs = [ex[j] for j in zidx]
        bs = [ex[i] for i in lidx]
        j = sum(cs)
        key = (-int(k), int(j))      # pole order = -k + j (w - 1)
        mon = sp.Rational(co.numerator, co.denominator) * X ** ex[ix] * A ** j
        for i in range(9):
            if bs[i]:
                mon *= LS[i] ** bs[i]
        for jj in range(9):
            if cs[jj]:
                mon *= SS[jj] ** cs[jj]
        for idx, s in other.items():
            if ex[idx]:
                mon *= s ** ex[idx]
        G[key] = G.get(key, 0) + mon
    groups[r] = {k: sp.expand(v) for k, v in G.items()}


def order(key, wv):
    return key[0] + key[1] * (wv - 1)


cones = [("z == 0", None), ("w < 0", Fr(-1)), ("w = 0", Fr(0)), ("0 < w < 1", Fr(1, 2)), ("w = 1", Fr(1)),
         ("1 < w < 2", Fr(3, 2))]
VARS = ["y"] + [f"L{i}" for i in range(7)] + [f"S{j}" for j in range(1, 7)] + ["A"] + PROF + ["b", "X", "w"]
for name, wv in cones:
    faces = []
    for r in rows:
        G = groups[r] if wv is not None else {k: v for k, v in groups[r].items() if k[1] == 0}
        wt = wv if wv is not None else Fr(-10)
        mo = max(order(k, wt) for k in G)
        top = [k for k in G if order(k, wt) == mo]
        f = sp.expand(sum(G[k] for k in top))
        jmin = min(k[1] for k in top)
        if jmin and f != 0:
            f = sp.expand(sp.cancel(f / A ** jmin))
        if wv is not None and name.count("<") == 2:
            pass
        faces.append(f)
    # presolve: a face of degree 1 in a jet variable v (L_k, S_k, k >= 1) whose coefficient is a nonzero number only
    # determines v: substitute v into the other faces (cleared by the coefficient) and drop the face.
    JETS = [s_ for s_ in LS[1:] + SS[1:]]
    faces = [f for f in faces if f != 0]
    solved = []
    generic = []
    changed = True
    while changed:
        changed = False
        for i, f in enumerate(faces):
            for v in sorted(f.free_symbols & set(JETS), key=lambda s_: -int(str(s_)[1:])):
                P = sp.Poly(f, v)
                if P.degree() != 1:
                    continue
                co = sp.factor(P.coeff_monomial(v))
                # the coefficient must be nonzero: a nonzero number times a monomial in the guarded A, b, X
                num, mono = co.as_coeff_Mul()
                sure = num != 0 and (mono == 1 or (mono.free_symbols <= {A, b, X}
                                                   and sp.Poly(mono, A, b, X).is_monomial))
                # second tier (for SURVIVAL only): a nonzero polynomial in A alone; A (the residue of T^(w-1) Z) is
                # then taken off its zeros, recorded in `generic`
                if not sure:
                    if co != 0 and co.free_symbols == {A}:
                        generic.append(str(co))
                    else:
                        continue
                rest = P.coeff_monomial(1)
                new = []
                for j, g in enumerate(faces):
                    if j == i:
                        continue
                    if v not in g.free_symbols:
                        new.append(g)
                        continue
                    k = sp.Poly(g, v).degree()
                    new.append(sp.expand(sp.cancel(g.subs(v, -rest / co) * co ** k)))
                faces = new
                faces = [g for g in faces if g != 0]
                solved.append(str(v))
                changed = True
                break
            if changed:
                break
    if generic:
        print(f"-- {name}: (for A off the zeros of {generic}: an exclusion below would hold only there)")
    print(f"-- {name}: solved linearly for {solved}; {len(faces)} faces left, unknowns "
          f"{sorted(map(str, set().union(*[g.free_symbols for g in faces]) & set(JETS + [LS[0], A])))}", flush=True)

    if not faces:
        print(f"== {name}: every face determines a free jet: survives at the face level (finite algebra cannot exclude)")
        continue
    def sing(f):
        P = sp.Poly(f, *sorted(f.free_symbols, key=str))
        terms = []
        for mon, c in zip(P.monoms(), P.coeffs()):
            mm = "*".join(f"{g}^{e}" for g, e in zip(P.gens, mon) if e)
            terms.append(f"({c})" + ("*" + mm if mm else ""))
        return "+".join(terms)
    gens = [sing(f) for f in faces if f != 0]
    guard = "y*A*b*X*(X^2-1)-1" if wv is not None else "y*b*X*(X^2-1)-1"
    elim = "*".join(["y"] + [f"L{i}" for i in range(7)] + [f"S{j}" for j in range(1, 7)] + ["A"])
    script = (SG.ring(0, VARS, "dp") + "\nideal I = " + ",\n".join(gens + [guard]) + ";\n"
              + "ideal S = std(I);\n" + SG.emit("unit", "(size(S)==1) && (S[1]==1)") + "\n"
              + "ideal E = eliminate(I, " + elim + ");\n" + SG.emit("E", "E") + "\n")
    t0 = time.time()
    run = SG.run(script, timeout=300)
    if not run.ok:
        print(f"== {name}: Singular failed: {run.reason}")
        continue
    unit = run.values["unit"].strip() == "1"
    E = run.values["E"].strip()
    verdict = ""
    if unit:
        verdict = "excluded (unit ideal)"
    elif E in ("0", ""):
        verdict = "survives at the face level (elimination ideal 0)"
    else:
        # X-coefficients of the generators must vanish at the constants
        Xs = sp.Symbol("X")
        coefs = []
        degs = []
        for g in E.split(","):
            p = sp.Poly(sp.sympify(g.replace("^", "**")), Xs)
            degs.append(p.degree())
            coefs += [sing(c) if c.free_symbols else f"({c})" for c in p.coeffs()]
        print(f"   elimination ideal: {len(degs)} generator(s) of X-degree {degs}; {len(coefs)} X-coefficients")
        V2 = ["y2"] + PROF + ["b", "w"]
        s2 = (SG.ring(0, V2, "dp") + "\nideal C = " + ",\n".join(coefs + ["y2*b-1"]) + ";\nideal S = std(C);\n"
              + SG.emit("unit", "(size(S)==1) && (S[1]==1)") + "\n" + SG.emit("S", "S") + "\n"
              + SG.emit("dim", "dim(S)") + "\n")
        r2 = SG.run(s2, timeout=300)
        if r2.ok and r2.values["unit"].strip() == "1":
            verdict = "excluded: X algebraic over the constants (X-coefficients have no common zero with b != 0)"
        else:
            verdict = (f"survives only on a constants locus of dimension {r2.values.get('dim', '?').strip()} (in the "
                       f"{len(V2) - 1} constants b, profiles; std: " + (r2.values.get("S", "?")[:300] if r2.ok else "?") + ")")
    print(f"== {name}: faces {len(gens)}; {verdict}  [{time.time()-t0:.1f} s]")
    if not unit:
        print(f"   elimination ideal in (profiles, b, X, w): {E[:400]}")
