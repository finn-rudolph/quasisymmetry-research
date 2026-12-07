"""M153: the target proof of (N) as a dependency graph for formalization scoping.

Writes graph.json (machine-readable), graph.dot (Graphviz; no renderer on the workstation) and prints a summary
(graph.txt): totals of the size estimates by part and status, the counts of machine steps by class, a topological
order, and the critical path (longest chain of estimated Lean lines, upper estimates, through 'uses' and 'lib').
All sizes are ESTIMATES (Lean 4 lines, low-high); their basis is in scoping.tex Sec. 2. Run:
  swarm/sw run M153 swarm/M153/graph.py > swarm/M153/graph.txt
"""
import json, os, sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))

# kind: goal | definition | statement | library ; status (statements): reach (library present or small),
#   lib (waits for library work), redesign (should change before formalizing), cond (conditional on an open choice)
# status (library): present | partial | missing
# machine classes: I identity with stored data; Rev deterministic recomputation without search (evaluation of
#   rows, series, leading forms); Rel elimination recomputation without stored certificate (GB/unit ideal, resultant,
#   gcd, rank, factorization); M modular or sample step; H hand step inside a certificate.
N = []


def node(id, label, kind, part, status, lean, diff, src="", fact="", uses=(), lib=(), machine=(), note=""):
    N.append(dict(id=id, label=label, kind=kind, part=part, status=status, lean_lines=list(lean), difficulty=diff,
                  source=src, fact=fact, uses=list(uses), lib=list(lib),
                  machine=[dict(zip(("step", "cls", "size", "route"), m)) for m in machine], note=note))


# ---------------------------------------------------------------- goal and definitions
node("N", "Theorem (N): no pair along a closed loop has an elliptic axis", "goal", "top", "reach", (50, 100), 1,
     "statements/N_proof_nodes.md Sec. 1; M147 Cor. 2", "2f15dd88", uses=["THM"])
node("DEF", "Sec. 1 definitions: pair along Gamma, F, G, H, W, psi, ellipticity (ellipticity restated via the "
     "derivative of B x u on the normal plane, no psi)", "definition", "top", "reach", (150, 350), 2,
     "statements/N_proof_nodes.md Sec. 1", lib=["L-CALC"],
     note="translation trust: the only place where a wrong formal statement could prove the wrong theorem")
# ---------------------------------------------------------------- top layer (M147)
node("F1", "(F1) field step: u(F)=u(G)=u(H)=0, W u = grad F x grad G, W constant on Gamma, kappa>0; elliptic => W!=0",
     "statement", "top", "reach", (400, 900), 2, "swarm/M147/composition.tex Prop. 3 (field)", "",
     uses=["DEF"], lib=["L-CALC"])
node("F2", "(F2) flow box: H=h(F,G), W=w(F,G) near compact arcs, germ independent of the arc, d psi, h_G=0, "
     "elliptic iff h_F<0; every level holds", "statement", "top", "reach", (800, 1600), 3,
     "M147 Prop. box", uses=["F1"], lib=["L-CALC", "L-IFT"])
node("RIC", "Riccati identity y=omega t, tau=Im(a-2c), h_F=x'+|a|^2-2 omega tau t", "statement", "top", "reach",
     (40, 120), 1, "M147 Lemma riccati", uses=["C2"])
node("ORB", "orbit lemma: P=(t,c,d,a,u,v,eta) solves P'=D(P), rows vanish, on arcs with Q!=0", "statement", "top",
     "reach", (150, 400), 2, "M147 Lemma orbit", uses=["F2", "C2", "C3"])
node("TRI", "trichotomy: an arc with kappa, tau, x, c constant (prime I by subarc stabilization, Nullstellensatz, "
     "trdeg cases 0 / 1 / >=2)", "statement", "top", "reach", (400, 900), 3, "M147 Prop. tri",
     uses=["ORB", "C4", "C5", "C6"], lib=["L-NULL", "L-DIM"],
     note="restated without analyticity: I_{A'} maximal among subarcs is prime (Noetherian)")
node("END", "endgame: constant data on an arc of a closed axis => circle, tau=0, h_F=x^2+omega^2 t^2>0 "
     "(global constancy by ODE uniqueness at the zero P* of D, not by analytic continuation)", "statement", "top",
     "lib", (500, 1100), 3, "M147 Prop. end", uses=["RIC", "ORB", "C6"], lib=["L-CURVE", "L-ODE"])
node("THM", "Theorem 1 (i),(ii) and Cor. 2 = (N)", "statement", "top", "reach", (100, 250), 1, "M147 Thm 1, Cor 2",
     uses=["F1", "F2", "TRI", "END"])
# ---------------------------------------------------------------- hierarchy (C1)-(C3)
node("HAN", "hierarchy, analytic part: tube metric (5)-(7), Laplace recursion (8), degree decomposition (9), Lemma B, "
     "Lemma M, induction of Sec. 4: level n iff c_j=c_j^* and the rows vanish", "statement", "hier", "lib",
     (4000, 9000), 4, "swarm/M145/hierarchy.md Secs. 1-4 (Theorem (H))", "64f35a61",
     uses=["F2"], lib=["L-TUBE", "L-CURVE", "L-CALC"])
node("C2", "(C2)=(L1) level 2: K'=g-2Kb Q, g'=h_F K-2gb Q, w0=2i(K gb-Kb g), D w0=0", "statement", "hier", "reach",
     (150, 400), 2, "M145 (11); M126 Thm 3(a)", uses=["HAN"])
node("HROW", "rows from the PDE: the genuine sigma-classes C3, W11, H03, W12, H22 (3795 terms) as coefficients (13) "
     "of the expanded jets (F,G,H,W: 1521-12639 terms through degree 4; c3*, c4*, P5: 14, 159, 356 terms)",
     "statement", "hier", "lib", (3000, 8000), 3, "M145 (13), (17); hierarchy_check.py", "c0286807",
     uses=["HAN"], lib=["L-CERT"],
     machine=[("symbolic expansion of the jets and coefficient extraction", "Rev",
               "about 10^4-10^5-term intermediate polynomials over Q(i)[K^{+-1},...]",
               "reflective expansion in the kernel (pilot P1); or native evaluation")])
node("HGEN", "genuine rows suffice: Lemmas L, K, relations (16) (Lambda_3: 282 terms); 8 rows in C(S) iff 4 genuine",
     "statement", "hier", "reach", (1000, 2700), 3, "M145 Sec. 5, Corollary", uses=["HROW"], lib=["L-CERT"],
     machine=[("identity (16) at degrees 2, 3 on the rows", "Rev", "Lambda_2 12, Lambda_3 282 terms",
               "polynomial identity, kernel")])
node("C3", "(C3) chart: t,c,d,a,u,v,eta; field D from C3 (pivot 16cd/t) and W11 (32cd); rows R0..R7 in Lambda; "
     "frame invariance; dictionary raw gauge -> canonical rows (true jets)", "statement", "hier", "reach",
     (600, 1500), 3, "X88 proof.md Sec. 1; M146 attach/rows; M152 result Sec. 3.6", uses=["HGEN", "C2"],
     lib=["L-CERT"],
     machine=[("field identities: substituting A (34 terms), D_e (142) makes C3, W11 vanish", "Rev", "small",
               "kernel identity"),
              ("rows_chart = rows_jet with jets substituted; R_j in Lambda", "Rev", "768-9443 terms per row, 1.3 MB",
               "kernel identity (pilot P1)"),
              ("raw-gauge rows (X73 res_L45.json, polarizations W30,W31,H3v,H4v) = canonical rows", "Rev",
               "940 KB raw", "kernel identity; needed to reuse X73/X75/X78/X83/X84 proofs")])
# ---------------------------------------------------------------- (C4) = (T) at h_F != 0
node("C4", "(C4) (T) at h_F!=0: no irreducible D-invariant S, dim>=2, rows in C(S), D!=0", "statement", "T",
     "reach", (150, 300), 2, "a282cf5c; M147 (C4)", "a282cf5c",
     uses=["X88I", "X88III", "DOM", "X89", "SURF"])
node("VB", "velocity boundary: D_v (3); the two conics (5) and their invariance; chart ideal (6) at a!=0",
     "statement", "T", "reach", (800, 2000), 2, "X88 proof.md Sec. 3", "beca9ab9", uses=["C3"], lib=["L-CERT"],
     machine=[("D_v formulas (3): coefficient comparison on the universal field", "Rev", "small", "kernel"),
              ("first row / t^2 cd = 16(us-eta)(eta+vs) on a=0; roots kill all 8 order-0 forms", "Rev", "small",
               "kernel identity"),
              ("one inclusion of (6): 3(U1+V1)-4G, 2E-(U1-V1), U1V1 in the ideal of the 8 order-0 top forms "
               "(the only part (III) and M148 use)", "Rel", "Singular std/reduce, 2.5 s, no cofactors stored",
               "store three lift vectors -> I (small)")],
     note="not needed for (III)/M148: reverse inclusion, tangency, 24 prolonged forms, reducedness minors, Hilbert "
          "polynomials (they served X88 (IV), (V), superseded by X89)")
node("X88I", "(I) trdeg_{K_B} C(S) <= dim B, so dim S <= 2 dim B", "statement", "T", "lib", (600, 1500), 3,
     "X88 proof.md Sec. 5", "bd5c8b3e", uses=["C3"], lib=["L-DIM", "L-DER"],
     note="needs: velocities in the tangent space of B after base change; Kaehler differentials rank = trdeg")
node("X88III", "(III) no fourfold over a position surface (projected boundary; at most two images with a!=0)",
     "statement", "T", "lib", (800, 2000), 4, "X88 proof.md Sec. 5", "bd5c8b3e", uses=["X88I", "VB"],
     lib=["L-PROJ", "L-DIM"], note="restate valuatively: places at infinity of the generic fibre")
node("DOM", "dominance: an invariant threefold with t varying dominates (t,c,d) (M148 main line, Secs. 1-7)",
     "statement", "T", "lib", (4000, 12000), 4, "swarm/M148/lane/result.md Secs. 1-7", "5d4db2d5",
     uses=["VB", "X88I", "C3"], lib=["L-VAL", "L-CURVEF", "L-PROJ", "L-CERT"],
     machine=[("Props. 2, 3: static leading-form identities (7 M152 certificates, PASS)", "I", "2.9-3.6 KB each",
               "kernel identity"),
              ("Lemmas 5, 6, Prop. 6: coefficient identities of the field on the line bundle", "Rev", "small",
               "kernel identity"),
              ("C4 of fam_bc (irreducibility by factorize)", "Rel", "small", "not certified; store factor "
               "certificate or a hand argument"),
              ("Prop. 1, Prop. 4, the indicial exponents at t=infinity", "H", "-", "hand")])
node("X89", "N=0: the generic affine velocity fibre is empty at every profile (X89)", "statement", "T", "reach",
     (300, 600), 3, "swarm/X89/proof.md Sec. 6", "866bc8b6",
     uses=["X89a", "X89b", "X89c", "X89d", "X89e", "X89f", "X89g"])
node("X89a", "radial family, regularity at z=0, five lifted boundary syzygies in I:h", "statement", "T", "reach",
     (400, 900), 3, "X89 Sec. 1", uses=["VB", "C3"], lib=["L-CERT"],
     machine=[("five homogeneous syzygies sum A_i b_i = 0", "I", "27-79 terms", "kernel identity"),
              ("24 rows regenerated from the raw inputs", "Rev", "768-70443 terms per row", "kernel (pilot P1)")])
node("X89b", "closed fibre at (3,5), (2,3): length <= 42 (Macaulay minors), >= 42 (local ranks at p_v, p_u, q)",
     "statement", "T", "reach", (500, 1200), 2, "X89 Sec. 2", uses=["X89a"], lib=["L-CERT"],
     machine=[("nonzero integer minors of orders 399, 161, 203 (from 614x420, 555x161, 869x203)", "Rel",
               "about 6300, 2100, 2600 bits", "minor indices + determinant mod one prime (sound: nonzero mod p)"),
              ("exact ranks of truncated local multiplication matrices (70, 126 columns)", "Rel", "small",
               "rank lower bound: minor mod p; upper bound: stored left-kernel vectors (I)")])
node("X89c", "finiteness of the corrected family over A=C[[C-C0,D-D0,z]], splitting by idempotents, Nakayama",
     "statement", "T", "lib", (1000, 2500), 4, "X89 Sec. 2 end", uses=["X89b"], lib=["L-CLR", "L-PROJ"],
     note="mathlib has IsFinite.of_isProper_of_locallyQuasiFinite and Proj proper; or restate by graded Nakayama")
node("X89d", "conic branch points: four-jet ranks 18, 25, 19, 18 symbolic in positions and 13 profiles; sections",
     "statement", "T", "reach", (500, 1200), 3, "X89 Sec. 3", uses=["X89c"], lib=["L-CERT"],
     machine=[("fraction-free echelon over Q(t,c,d, 13 profiles), 35 columns", "Rel",
               "unknown certificate size", "rank upper bound: stored syzygies over Q[t,c,d,profiles] (pilot P5); "
               "rank lower bound: minor at the closed fibre mod p")])
node("X89e", "collision point q: free quadratic algebra from rows 0, 3, 6 (3x3 det -90720; formal IFT; Weierstrass)",
     "statement", "T", "reach", (600, 1400), 3, "X89 Sec. 4", uses=["X89c"], lib=["L-CLR"],
     machine=[("3x3 matrix over the dual numbers, det -90720", "Rev", "tiny", "kernel")])
node("X89f", "Newton faces at q: weights (4,5) if k!=0, (2,3) if k=0; F, D_1j, D_*; guards gcd = g^2; valuation "
     "argument over the algebraic closure of C((z))", "statement", "T", "lib", (800, 2000), 4, "X89 Sec. 5",
     uses=["X89e"], lib=["L-PUIS", "L-CERT"],
     machine=[("Newton iteration in the quadratic algebra, symbolic in profiles, weights to 45/27", "Rev",
               "6 series <= 75 bivariate monomials", "store the series, verify by substitution (I)"),
              ("two resultants of degree 12 (Sylvester order 7), monic gcd = g^2", "Rel", "tiny",
               "kernel determinant + Bezout (I)")])
node("X89g", "g=k=0: first-layer identities A_i(z,0)=0, d_h s_0=0; residual one reduced point", "statement", "T",
     "reach", (300, 700), 3, "X89 Sec. 5 end", uses=["X89e"], lib=["L-CERT"],
     machine=[("24 polynomial identities in t,c,d and 11 profiles", "Rev", "3x3 solve", "kernel identity")])
# surfaces
node("SURF", "no invariant surface at h_F!=0 (X84): (i) x algebraic over C(t); (ii) place over s=infinity; "
     "(iii) first transverse layer", "statement", "surf", "redesign", (300, 700), 4,
     "X84 slope_projection.md, algebraic_centre.md", "0e11e0c0",
     uses=["LR", "PE", "OS", "KIL", "PL", "C3"], lib=["L-VAL", "L-CERT"],
     machine=[("(i) (I,K)-layers and weighted forms (spin_certificate)", "Rev", "rows up to 2417 terms", "kernel"),
              ("(ii) leading field at s=infinity; factorizations at constant r", "Rev", "small", "kernel"),
              ("(ii) census: Singular std at r=j, j=2..2199 (2198 fibres) vs refined Bezout bound 2197", "Rel+M",
               "185 s; nothing stored; generic Q(r) basis timed out", "REDESIGN: elimination over Q(r) in M152 style"),
              ("(iii) Taylor series to degree 12, 3x3 determinant nonzero at a point", "Rev", "29-digit det",
               "kernel; evaluation at a point is sound for nonvanishing")],
     note="hand: refined Bezout with points at infinity; graph text error: r=+-i is excluded by (iii), not by the "
          "one-slope theorem")
node("LR", "no D-regular polar place at h_F!=0 (X83): determinant -B(B-1)(B-4), resultants, 9x9 minor",
     "statement", "surf", "reach", (1200, 3500), 3, "X83 wall.md", "1acb4528", uses=["SW5b", "PL"],
     lib=["L-VAL", "L-CERT"],
     machine=[("13 faces (vwall_faces)", "Rev", "8.2 KB", "kernel"),
              ("resultants of degrees up to (151,18), gcds over Q(B)", "Rel", "1-9 s", "guarded modular route "
               "with exact extreme coefficients, or stored eliminants verified by evaluation"),
              ("gcd over Q(X)[L], profile ideal", "Rel", "small", "Bezout cofactors (I)"),
              ("9x9 minor at x=2: -4940587520/9", "Rev", "tiny", "kernel")])
node("SW5b", "D-regular polar places lie on the square-root wall with moving centre (X78 5(b))", "statement", "surf",
     "redesign", (3000, 6000), 4, "X78 logarithmic_unbounded.md", "0d12eb98", uses=["SW5a", "CC", "PL"],
     lib=["L-VAL", "L-FUCHS"],
     machine=[("faces, small resultants and gcds (logarithmic_faces)", "Rev+Rel", "702 B", "kernel")],
     note="(b3), varying centre: analytic continuation, regular-singular (Fuchs) theory, countable embedding into C "
          "-- the one non-algebraic step of the chain; the algebraic replacement (lines 72-74) is only CLAIM")
node("SW5a", "bounded c, d at h_F!=0 force a nonconstant centre residue (X78 5(a), Taylor flow, polynomial-log jets)",
     "statement", "surf", "reach", (2500, 7500), 4, "X78 bounded_speed_divisor.md", "0d12eb98",
     uses=["PL", "ALT1"], lib=["L-VAL", "L-CERT"],
     machine=[("bounded_logs: 3 unit ideals after 15/15/12 pivots (28/29/17 equations, up to 750 terms)", "Rel",
               "lift verified in Singular, not stored", "store cofactors or M152-style elimination"),
              ("X75 alt1_jets complement: Singular basis [1]", "Rel+M",
               "second engine mod 65521, 65519 only; exact rerun > 1.5 GB", "REDESIGN: stored eliminations")])
node("CC", "constant centre at a D-regular polar place with c,d in O (X78 regular_center + X75 position prime)",
     "statement", "surf", "reach", (1500, 4000), 3, "X78 regular_center.md; X75 regular_position_prime.md",
     "a5f03b8f", uses=["PL"], lib=["L-VAL", "L-CURVEF"],
     machine=[("leading pair, cubic, first transverse coefficients", "Rev", "< 1 KB transcripts", "kernel"),
              ("M152 pilot dreg_a5f03b8f_first.json (first display)", "I", "4.9 KB", "kernel")])
node("PE", "transverse places over t=0 are invariant (X75): reduction to the curve leaves", "statement", "surf",
     "redesign", (800, 1600), 3, "X75 orbit_closure.md l. 191-197", "b400eeac", uses=["ALG", "POLE", "PL"],
     lib=["L-SURF"],
     note="as written: smooth proper model, saturated foliation, holomorphic leaf disc, convergent Puiseux "
          "(L-SURF); restated: formal leaf (Taylor map at a general centre point) + clause C, then lib L-VAL only")
node("OS", "one-slope theorem (X73): a or b constant is impossible", "statement", "surf", "reach", (800, 2500), 3,
     "X73 one_slope.md", "d5aef20e", uses=["C3", "PL"], lib=["L-CURVEF", "L-PUIS"],
     machine=[("top parts, resultant 1357824, resultant 81684, breakpoints", "Rev+Rel", "tiny", "kernel")],
     note="unwritten translation 'solution' -> 'invariant variety' (trdeg <= 1)")
node("KIL", "(R5) for constant curvature (X73): t constant => Killing / D=0 on S", "statement", "curve", "reach",
     (1000, 2200), 3, "X73 constant_curvature.md", "90f798f4", uses=["C3", "PL"], lib=["L-CURVEF"],
     machine=[("top forms W11, H03; resultant 398856092112", "Rel", "tiny", "kernel"),
              ("faces at x=infinity on weight intervals (symbolic exponent e); W12 coefficient 2880/k; "
               "augmented determinant -167650560", "Rev", "small", "parametric-exponent certificate")])
# curves (C5), (C6)
node("C5", "(C5) algebraic orbits at h_F!=0 are Killing: a nonconstant k has a pole; the three pole types are "
     "excluded at level 5; then constant curvature", "statement", "curve", "reach", (700, 2000), 2,
     "c398917b skeleton", "c398917b", uses=["ALG", "KIL"], lib=["L-CURVEF"])
node("ALG", "pole types excluded at h_F!=0: alt. 1 (x, l bounded), alt. 2 (type (ii)), alt. 3 (x unbounded)",
     "statement", "curve", "reach", (300, 600), 2, "X75 alt*.md", "c398917b",
     uses=["POLE", "ALT1", "ALT2", "ALT3", "ARC"])
node("POLE", "pole table at k=infinity (pole part only): types (i), (ii), (iii)", "statement", "curve", "reach",
     (2500, 5000), 4, "X73 curvature_ends.md; M137 a_proof.md", "58f63063", uses=["C3", "PL"],
     lib=["L-CURVEF", "L-PUIS", "L-CERT"],
     machine=[("X73 blocks: cones, slow-slope and tie resultants, residues (curvature_ends_certificate)", "Rev",
               "sympy, profiles symbolic", "kernel"),
              ("M137: tropical refinement of 13 families into 210 strata with SYMBOLIC exponents; each decided by "
               "a lex GB over Q with guards, rational roots in the exponents", "Rel",
               "rows up to 11176 terms; verdicts only in transcripts (~120 KB)",
               "FORMAT GAP: parametric exponents/cells; then stored eliminations per stratum"),
              ("referee faces at one point per stratum (210) + 81 points", "M", "294 s", "superseded"),
              ("type (iii) first constraints (M152 static_M146_6.4_scaling.json)", "I", "4.2 KB", "kernel")])
node("ARC", "arclength lemma at a type-(ii) place: complex arclength is a local coordinate, k=-4/sigma^2+...",
     "statement", "curve", "reach", (3500, 10000), 3, "X75 arclength.md", "c398917b", uses=["POLE", "PL"],
     lib=["L-CURVEF"], machine=[("Kovalevskaya characteristic polynomial -r^2(r-4)(r-3)(r-2)^2(r-1)^2(r+1), "
                                    "symbolic in x0 and lower constants", "Rev", "sympy, single engine", "kernel")],
     note="complex arclength and the exp-integral Bishop lift are not needed: sigma = formal primitive of 1/V; "
          "in clause C: nu(t)=2, nu(V)=0")
node("ALT1", "alt. 1 at h_F!=0 (bounded spin R=1,2; square-root spin R=4/3,2)", "statement", "curve", "reach",
     (2000, 4000), 3, "X75 alt1.md (h_F!=0 part)", "c398917b", uses=["POLE", "PL"], lib=["L-CERT"],
     machine=[("indicial tables with symbolic exponent r; minors (2r-3)(5r-3)(4r^2-8r+7)(6r^2-10r+3)", "Rev",
               "sympy; single engine", "parametric-exponent certificate (format gap)"),
              ("jet ideals R=1, 2 and four sqrt(k)-spin runs: std = [1] after unit pivots", "Rel",
               "up to ~18k terms, no cofactors stored", "stored eliminations (M152 pattern)"),
              ("referee Frenet engine: unit ideal mod 65521, 65519 (7 cases)", "M", "-", "superseded by stored data")])
node("ALT2", "alt. 2 (type (ii)) at all h_F: M152 curve_ii_alt2.json / curve_ii_full.json", "statement", "curve",
     "reach", (1000, 2000), 3, "X75 alt2.md; M152 cert", "c398917b", uses=["ARC", "PL"], lib=["L-CERT"],
     machine=[("36-44 pivots, 7 defines, dilation; stored lincomb/reduce/divide data", "I", "157-199 KB", "kernel"),
              ("14 resultants, 3 gcds (W0 != 0, q != 0: degrees 408, 509 eliminants)", "Rel",
               "exact eliminants 4678/5945-bit coefficients; Bezout over Q ~0.6 GB", "stored eliminants verified "
               "by evaluation, or CRT, then gcd mod p with exact guards (modchain.txt)")])
node("ALT3", "alt. 3 (x unbounded) at its three residues", "statement", "curve", "reach", (1500, 4500), 3,
     "X75 alt3.md", "c398917b", uses=["POLE", "PL"], lib=["L-CERT"],
     machine=[("mixed cubics, third corrections, nonzero remainders", "Rev+Rel", "alt3_certificate.py",
               "kernel; second engine exact only at two of three residues; spinning residue mod p only")],
     note="the real-data clause is not used by the theorem at h_F!=0")
node("C6", "(C6) quadrupole-free axes: real solutions of levels <=4 with Q=0 are Killing (X73)", "statement",
     "curve", "reach", (500, 1200), 2, "X73 zero_quadrupole.md", "8af2d63b", uses=["C2", "HROW"], lib=["L-CERT"],
     machine=[("conic reduction of C3/k, W11, 24k^2 H03 (about 7 reductions)", "Rev", "small", "kernel")],
     note="lives on Q=Qb=0, outside the chart U: uses the PDE rows at Q=0, not the canonical rows; at h_F!=0 the "
          "reducible case already contradicts h_F!=0, the complex h_F=0 family is not needed")
node("PL", "place lemma: Lemma 0 and clauses E, S, G, C, R, F (M152)", "statement", "core", "lib", (3000, 8000), 3,
     "swarm/M152/lemma.md", "", lib=["L-VAL", "L-DER", "L-CURVEF"],
     note="E needs the structure of finite extensions of complete DVFs (residue char 0) unless restated as a "
          "choice of uniformizer; F (Taylor flow) is used by 5(a), 5(b), C8")
node("D5", "CONDITIONAL: level 5 as rational first integrals (Phi) and the 9-dimensional flow [7f4c1a9f]; needed "
     "only if pruning (a) fails for SURF", "statement", "surf", "cond", (1500, 3000), 3, "X73 fibers.md; M126 "
     "Prop. 7.1", "d5aef20e", uses=["C3"], lib=["L-CERT"],
     machine=[("ranks 3/4/4/5 of the 7x5 coefficient matrix", "Rel", "small", "minors"),
              ("reduction to the 9-dim flow X (E40 766 monomials)", "Rev", "one symbolic engine", "kernel")])
# ---------------------------------------------------------------- library prerequisites
L = [
    ("L-CALC", "vector calculus on R^3: fderiv, symmetric second derivatives, Lie bracket, curl/div/cross identities",
     "partial", (500, 1500), 2, "fderiv, ContDiff, second_derivative_symmetric, VectorField.lieBracket [K]; no curl"),
    ("L-IFT", "inverse/implicit function theorems (C^k and analytic)", "present", (0, 200), 1,
     "HasStrictFDerivAt.toOpenPartialHomeomorph, ContDiffAt.toOpenPartialHomeomorph, ImplicitFunctionData"),
    ("L-ODE", "ODE uniqueness (present); global linear ODE existence on an interval (Bishop frame)", "partial",
     (300, 800), 2, "IsPicardLindelof, ODE_solution_unique*; linear global existence missing"),
    ("L-CURVE", "space curves: Frenet and Bishop frames, curvature, torsion; closed constant (kappa,tau) => circle",
     "missing", (1000, 2500), 3, "only naturalParameterization / HasUnitSpeedOn"),
    ("L-TUBE", "tube coordinates along a curve: metric, gradient, Laplacian, det in tube coordinates; fibre jets "
     "with smooth s-dependence", "missing", (3000, 6000), 4, "no tubular neighbourhood material"),
    ("L-REG", "Weyl's lemma on R^3 (C^2 harmonic => C^infinity); only to keep the C^2 hypothesis of (N)", "missing",
     (3000, 6000), 4, "harmonic analyticity only for C; no mean value property in R^n"),
    ("L-ANA", "harmonic => real-analytic on R^3; analytic ODE solutions; only for Theorem 1(iii), not for (N)",
     "missing", (4000, 8000), 4, "ODE/PicardLindelof TODO for the analytic case"),
    ("L-NULL", "Nullstellensatz, Jacobson Laurent rings", "present", (50, 200), 1,
     "MvPolynomial.vanishingIdeal_zeroLocus_eq_radical, isJacobsonRing_localization"),
    ("L-DIM", "dimension via trdeg; dim = trdeg for f.g. domains; Kaehler differentials of rank trdeg (char 0); "
     "generic fibres over K_B", "partial", (2000, 4000), 3,
     "Algebra.trdeg, ringKrullDim, Noether normalization present; dim = trdeg missing"),
    ("L-DER", "derivations on fraction fields and quotients; differential ideals; unique extension to finite "
     "extensions (present, char 0)", "partial", (800, 2000), 2,
     "Differential.uniqueDifferentialAlgebraFiniteDimensional, Derivation.liftOfSurjective"),
    ("L-VAL", "places of function fields: divisorial valuations, extension to finite extensions, ramification, "
     "completion and coefficient fields", "partial", (3000, 6000), 4,
     "Valuation, IsDiscreteValuationRing, LocalSubring.exists_le_valuationSubring, Scheme.ord; Cohen missing"),
    ("L-CURVEF", "function fields of curves: places, nonconstant => pole, expansion O_v -> C[[p]]", "missing",
     (2000, 4000), 3, "pieces present (Chevalley extension, Ostrowski for K(X)); statements missing"),
    ("L-PUIS", "valuations on finite extensions of C((z)) / Newton polygons at places (Puiseux)", "missing",
     (1500, 3000), 3, "Isabelle Formal_Puiseux_Series, Rocq puiseuxth; mathlib LaurentSeries, HahnSeries only"),
    ("L-CLR", "complete local rings: Weierstrass, Hensel, Nakayama (present); idempotent lifting, formal IFT in "
     "A[[h]], finite modules from the closed fibre", "partial", (1000, 2500), 3,
     "PowerSeries.exists_isWeierstrassFactorization, HenselianLocalRing, IsAdicComplete.henselianRing"),
    ("L-PROJ", "projective closures of affine fibres, closed images, proper+quasi-finite => finite", "partial",
     (1500, 3500), 3, "IsFinite.of_isProper_of_locallyQuasiFinite, Proj proper; bridging to concrete varieties"),
    ("L-SURF", "smooth proper models of surfaces, saturated foliations, leaf discs (only for b400eeac as written)",
     "missing", (20000, 60000), 5, "no blow-ups, no foliations"),
    ("L-FUCHS", "regular-singular linear ODE, convergent Laurent-log solutions, analytic continuation (only for "
     "0d12eb98 5(b3) as written)", "missing", (3000, 6000), 4, "nothing"),
    ("L-CERT", "computable sparse polynomials over Q and F_p with reflection to MvPolynomial; truncated series with "
     "precision; modular determinants/ranks; resultants and gcd mod p; soundness lemmas for modular guards",
     "partial", (5000, 10000), 4, "outside mathlib: WuProver MonomialOrderedPolynomial, CompPoly; Polynomial."
     "resultant, resultant_eq_zero_iff in mathlib"),
]
for id, label, st, lean, diff, decl in L:
    node(id, label, "library", "lib", st, lean, diff, decl)

# library dependencies between library nodes
LIBDEP = {"L-CURVE": ["L-ODE", "L-CALC"], "L-TUBE": ["L-CURVE", "L-CALC"], "L-CURVEF": ["L-VAL"],
          "L-PUIS": ["L-VAL"], "L-REG": ["L-CALC"], "L-ANA": ["L-REG", "L-ODE"], "L-SURF": ["L-DIM", "L-VAL"],
          "L-FUCHS": ["L-ODE"], "L-PROJ": ["L-DIM"]}
for n in N:
    if n["id"] in LIBDEP:
        n["lib"] = LIBDEP[n["id"]]

# ---------------------------------------------------------------- checks and summary
ids = {n["id"]: n for n in N}
for n in N:
    for e in n["uses"] + n["lib"]:
        assert e in ids, (n["id"], e)
# acyclic + topological order
order, state = [], {}


def visit(i):
    if state.get(i) == 2:
        return
    assert state.get(i) != 1, f"cycle at {i}"
    state[i] = 1
    for e in ids[i]["uses"] + ids[i]["lib"]:
        visit(e)
    state[i] = 2
    order.append(i)


for i in ids:
    visit(i)

# variants: 'as written' (SURF branch with L-SURF, L-FUCHS) and 'restated' (PE without L-SURF, SW5b without L-FUCHS)
RESTATE_DROP = {("PE", "L-SURF"), ("SW5b", "L-FUCHS")}
RESTATE_ADD = {"PE": ["L-VAL"], "SW5b": []}


def closure(root, restated, include_cond=False):
    seen, stack = set(), [root]
    while stack:
        i = stack.pop()
        if i in seen:
            continue
        seen.add(i)
        n = ids[i]
        deps = n["uses"] + [l for l in n["lib"] if not (restated and (i, l) in RESTATE_DROP)]
        if restated:
            deps += RESTATE_ADD.get(i, [])
        stack.extend(deps)
    if include_cond:
        seen |= {"D5"}
    return seen


def totals(S):
    t = defaultdict(lambda: [0, 0])
    for i in S:
        n = ids[i]
        key = "library" if n["kind"] == "library" else n["part"]
        t[key][0] += n["lean_lines"][0]
        t[key][1] += n["lean_lines"][1]
    return dict(t)


def critical(restated):
    memo = {}

    def best(i):
        if i in memo:
            return memo[i]
        n = ids[i]
        deps = n["uses"] + [l for l in n["lib"] if not (restated and (i, l) in RESTATE_DROP)]
        if restated:
            deps += RESTATE_ADD.get(i, [])
        sub = max((best(e) for e in deps), default=(0, []))
        memo[i] = (sub[0] + n["lean_lines"][1], [i] + sub[1])
        return memo[i]
    return best("N")


out = dict(format="M153/graph/1", note="estimates in Lean 4 lines (low, high); see scoping.tex", nodes=N)
json.dump(out, open(os.path.join(HERE, "graph.json"), "w"), indent=1)
with open(os.path.join(HERE, "graph.dot"), "w") as f:
    col = {"reach": "white", "lib": "khaki", "redesign": "salmon", "cond": "gray90", "present": "palegreen",
           "partial": "khaki", "missing": "salmon"}
    f.write("digraph N {\n rankdir=BT; node [shape=box,style=filled,fontsize=9];\n")
    for n in N:
        f.write(f' "{n["id"]}" [fillcolor={col.get(n["status"], "white")},label="{n["id"]}\\n'
                f'{n["lean_lines"][0]}-{n["lean_lines"][1]}"];\n')
    for n in N:
        for e in n["uses"]:
            f.write(f' "{e}" -> "{n["id"]}";\n')
        for e in n["lib"]:
            f.write(f' "{e}" -> "{n["id"]}" [style=dashed];\n')
    f.write("}\n")

print(f"nodes: {len(N)} ({sum(n['kind'] == 'library' for n in N)} library); edges: "
      f"{sum(len(n['uses']) for n in N)} uses, {sum(len(n['lib']) for n in N)} library")
print("topological order:", " ".join(order))
for restated in (False, True):
    S = closure("N", restated)
    t = totals(S)
    tot = [sum(v[0] for v in t.values()), sum(v[1] for v in t.values())]
    name = "restated (PE by a formal leaf, SW5b algebraic)" if restated else "as written"
    print(f"\n== closure of (N), {name}: {len(S)} nodes; not in closure: "
          f"{sorted(set(ids) - S)}")
    for k in sorted(t):
        print(f"  {k:8s} {t[k][0]:6d} - {t[k][1]:6d} Lean lines")
    print(f"  {'TOTAL':8s} {tot[0]:6d} - {tot[1]:6d}")
    c = critical(restated)
    print(f"  critical path (upper estimates, {c[0]} lines): {' <- '.join(c[1])}")
# machine steps by class over the restated closure
S = closure("N", True)
cnt = defaultdict(int)
for i in S:
    for m in ids[i]["machine"]:
        for c in m["cls"].split("+"):
            cnt[c] += 1
print("\nmachine steps (restated closure), by class (a step with two classes counts in both):", dict(cnt))
lib = [(i, ids[i]["status"], ids[i]["lean_lines"]) for i in sorted(S) if ids[i]["kind"] == "library"]
print("library nodes in the restated closure:", lib)


def closure_stop(root, stop):
    seen, stack = set(), [root]
    while stack:
        i = stack.pop()
        if i in seen:
            continue
        seen.add(i)
        if i in stop:
            continue
        n = ids[i]
        stack.extend(n["uses"] + [l for l in n["lib"] if (i, l) not in RESTATE_DROP])
    return seen


MILESTONES = {
    "M1 top layer, (C1)-(C6) axioms": ("N", {"C2", "C3", "C4", "C5", "C6", "HAN"}),
    "M2 chart algebra + dimension (I),(III) + velocity boundary": ("X88III", {"C3"}),
    "M3 place lemma + curve leaves (C5)": ("C5", {"C3"}),
    "M4 threefolds (X89 + dominance)": ("C4", {"C3", "SURF"}),
    "M5 hierarchy from the PDE": ("C3", set()),
}
for name, (root, stop) in MILESTONES.items():
    S = closure_stop(root, stop)
    own = [i for i in S if i not in stop]
    lo = sum(ids[i]["lean_lines"][0] for i in own)
    hi = sum(ids[i]["lean_lines"][1] for i in own)
    print(f"{name}: {lo}-{hi} lines; nodes {sorted(own)}; axioms {sorted(stop & S)}")
