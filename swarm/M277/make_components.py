"""M277. Writes components.json (the machine-readable hand-off to M278).  Entries are edited here, never in
the JSON; every change gets a new time stamp in the entry's `history`.
Run: python3 swarm/M277/make_components.py   (plain Python, no dependencies)
"""
import json

CHECK = "swarm/sw run M277 swarm/M277/families.py {} --seed 1 --prime 1000003"
COMMON = {
    "conventions": {
        "setting": "b29712d1 / X162 disk.md sections 1-3: psi = r^2/2, theta = theta_B - N phi_B, B0 = eta = 1, I0 = 0, "
                   "arclength l, D = d/dl, n = (iota0 - N)/g != 0, K = k^2, x = -n sigma, p = D log k + x, "
                   "Y = tau - I2 + n/K, G = p^2 + Y^2",
        "P4": "Riccati Dx = x^2 + n^2 (1 - K^-2) + 2 n Y / K and Q2 = C32 = Q3 = 0 identically, one set of real constants",
        "constants": ["b20", "b11", "b02", "c30", "c21", "c12", "c03", "j2", "I2", "I4", "pp"],
        "gauge": "c03 = 0 in every entry (the direction c21 -> c21 + s, c03 -> c03 + s is free; on a plateau c03 = 0 "
                 "is the exporter's gauge and j2 = 0)",
        "rows": "swarm/X162/cartesian.py raw(top=4, plateau=False) for the particular branch; raw(top=4, plateau=True) "
                "for pairs: first pair (a, b), D(a + i b) = i n (a + i b); second pair (c, d), D(c + i d) = 2 i n (c + i d)",
        "conic": "K = A + e cos(2 om (l - l0)), e = sqrt(A^2 - 1), A > 1; sigma = D log k / om = DK / (2 om K); "
                 "tau = J - om / K; then Riccati holds for every n with I2 = J + (n - om) A, and "
                 "p = (1 - n/om) D log k, Y = (om - n)(A - 1/K). The first-order ellipse has constant shape "
                 "(K (1 + sigma^2) + 1/K = 2A) and turns at the constant rate J against a parallel frame.",
        "notion": "third order = P4 of b29712d1 (X28 levels <= 3, M23's 'third order'). Whether this equals '|B| "
                  "quasisymmetric through r^3 in some flux label' is open (1728231a); not decided here.",
        "dimension": "number of real parameters of the family of (orbit, constants), not counting the shift of l "
                     "and the gauge",
        "closure_of_a_conic": "k, tau even and sigma odd about every extremum of K; rho_i = half-turn about the "
                              "principal normal line at the i-th extremum; one cell (length pi/|om|) acts by rho_1 rho_0. "
                              "Closed after m cells iff the two normal lines meet and their angle is a rational "
                              "multiple j pi/m of pi (X151 periodic.md; M23 theorem.md section 8). Then L = m pi/|om| and "
                              "n g = n L/(2 pi) = m n/(2 |om|).",
    },
    "checker": "swarm/M277/families.py (uses swarm/M277/p4lib.py): random F_p parameters and orbit points, "
               "Riccati checked on series, constants solved from the affine systems, rows evaluated at fresh points. "
               "Evidence of the checker itself: exact mod p; the grades below are those of the source lanes.",
}
T0 = "2026-12-20 07:10 EST"
E = []
E.append(dict(
    label="killing", time=T0, history=[T0 + ": first version"],
    branch="particular", stratum="constant curvature, constant data (G = x^2 + Y^2 constant; G = 0 iff sigma = 0 and Y = 0)",
    orbit=dict(K="k^2 constant", sigma="constant", tau="constant", pairs="none"),
    parameters=dict(free=["k > 0", "sigma", "tau", "n != 0", "pp", "b11", "b02", "c30", "c21", "c12"],
                    constraints="none"),
    constants=dict(I2="tau + (n/2)(K (1 + sigma^2) + 1/K)   [Riccati]",
                   b20="affine in (b02, b11, pp): Q2 = 0 (one equation; swarm/M277/killing_rows.txt)",
                   I4="C32 = 0 (coefficient of I4 is -1)",
                   j2="Q3 = 0 (coefficient -(3 K^2 x^2 - 3 K^2 n^2 - n^2)/(2 K n); where it vanishes solve for c30 or c12)",
                   c03="0 (gauge)"),
    dimension=10,
    real_points="all real values of the parameters",
    periodic="every member (constant data)",
    closed="tau = 0 (circle of radius 1/k, L = 2 pi m / k; embedded iff m = 1); then 2 I2 / n = K (1 + sigma^2) + 1/K "
           ">= 2. Helices (tau != 0) never close.",
    evidence="exact (rows on constant data, X151 circles.md Prop. S for realization by axisymmetric fields: CLAIM); "
             "this lane: exact mod p",
    sources=["swarm/X151/circles.md", "swarm/M277/killing_rows.txt"],
    check=CHECK.format("killing"),
))
E.append(dict(
    label="m23", time=T0, history=[T0 + ": first version"],
    branch="particular", stratum="G = 0 identically (p = Y = 0), moving curvature",
    orbit=dict(K="A + sqrt(A^2 - 1) cos(2 n (l - l0))", sigma="D log k / n", tau="I2 - n / K", pairs="none",
               conic=dict(om="n", J="I2")),
    parameters=dict(free=["n != 0", "A > 1", "I2"], constraints="none"),
    constants=dict(
        b11="0", b20="b02 + 1/2", c21="0", c03="0 (gauge)", c30="c12 + 1/6",
        b02="-(2 A^2 I2^2 n^2 + 2 A I2^2 - A n^2 - 2 I2^2 n^2 + 4 I2 n - 1)/4",
        pp="n (2 A^2 I2^2 n - A n - 2 I2^2 n + 4 I2)/2",
        j2="-n (2 A I2^2 - 1)/4",
        c12="(8 A^3 I2^4 n + 6 A^3 I2^2 n^3 - 8 A^2 I2^3 n^2 - 8 A^2 I2^2 n - 3 A^2 n^3 - 8 A I2^4 n - 6 A I2^2 n^3 "
            "+ 12 A I2 n^2 + 2 A n + 8 I2^3 n^2 - 8 I2^2 n + 8 I2 + 2 n^3)/(16 A n)",
        I4="(4 A^3 I2^4 n - 2 A^2 I2^3 n^2 - 4 A^2 I2^2 n - 4 A I2^4 n - 4 A I2^3 + A I2 n^2 + A n + 2 I2^3 n^2 "
           "- 4 I2^2 n + 6 I2)/8"),
    dimension=3,
    real_points="all (n, A, I2) with n != 0, A > 1; A = 1 is the Killing circle k = 1, sigma = 0, tau = I2 - n",
    periodic="every member, period pi/|n| in l",
    closed="closure_of_a_conic with om = n: L = m pi/|n|, n g = +-m/2. Certified closed embedded nonplanar members "
           "at I2/n = 0, 1/5, 2/5 with m = 3 (X31 closure_proof.md); closed members along curves for I2 != 0: "
           "numerical CLAIM (M23 section 8). Vacuum (pp = I2 = I4 = 0) impossible (M23 Lemma 5).",
    evidence="proved (e9ddaa30, M23 Theorem 6, ACCEPTED); 'real G = 0 forces this class': X153 REVIEW section 1",
    sources=["swarm/M23/theorem.md#Theorem 6", "swarm/X31/closure_proof.md", "knowledge/graph/e9ddaa30.md"],
    check=CHECK.format("m23"),
))
E.append(dict(
    label="x31", time=T0, history=[T0 + ": first version"],
    branch="particular", stratum="G = (om - n)^2 (A^2 - 1) != 0, constant on the orbit; moving curvature",
    orbit=dict(K="A + sqrt(A^2 - 1) cos(2 om (l - l0))", sigma="D log k / om", tau="J - om / K", pairs="none",
               conic=dict(om="om", J="J")),
    parameters=dict(free=["n != 0", "om != 0, n", "A > 1", "J"],
                    constraints="H(n, om, A, J) = (A^2 - 1)(A F + G) - 3 A om + 8 J = 0, "
                                "F = 4 (2n - om)(J^2 + (n - om)^2)(3 J^2 + 6 n^2 - 8 n om + 3 om^2), "
                                "G = -8 om (2n - om) J (J^2 + (n - om)^2) + 4 (3n - om) J^2 "
                                "- 2 (20 n^3 - 43 n^2 om + 32 n om^2 - 8 om^3)"),
    constants=dict(I2="J + (n - om) A", b11="0", c21="0", c03="0 (gauge)",
                   others="b20, b02, pp, c30, c12, j2, I4: rational functions of (A, J, nu = n, om) in "
                          "swarm/X31/runs/pressure_frequency_solutions.json (keys Q2, Q3)"),
    dimension=3,
    real_points="the real hypersurface H = 0 in {(n, om, A, J): A > 1, n om (n - om) != 0}; om < 0 by reflection "
                "(negate n, I2, I4, j2, b11, c21, c03, sigma, tau)",
    periodic="every member, period pi/|om|",
    closed="closure_of_a_conic. Seven certified closed embedded nonplanar branches: geometries J/om = 0, 1/5, 2/5 "
           "(m = 3, L = 3 pi/om), n = roots of H (X31 pressure_new_family.md section 3)",
    evidence="proved (1c5c866f; X31 theorem, rechecked X151 REVIEW item 5); brief: full local component, tangent "
             "dimension 5 with constants free (exact mod p, three points)",
    sources=["swarm/X31/pressure_new_family.md", "swarm/X31/runs/pressure_frequency_solutions.json",
             "knowledge/graph/1c5c866f.md", "swarm/M277/brief/x31_point.txt"],
    check=CHECK.format("x31"),
))
E.append(dict(
    label="helical", time=T0, history=[T0 + ": first version"],
    branch="particular", stratum="constant curvature, Y constant, p = x moving (G != 0)",
    orbit=dict(K="k0^2 constant", sigma="-x/n with Dx = x^2 + n^2 (1 - K^-2) + 2 n Y0 / K", tau="Y0 + I2 - n/K constant",
               pairs="none"),
    parameters=dict(free=["k0 > 0", "Y0", "pp"],
                    constraints="R0 = 13 I2 K - 14 Y0 K - 37 n = 0 and R3 = -36 I2^2 K^2 - 30 I2 Y0 K^2 + 171 I2 K n "
                                "+ 78 Y0^2 K^2 + 52 Y0 K n + 7 K^3 - 25 K^2 n^2 - 227 n^2 = 0  (K = k0^2): I2 from R0, "
                                "then n from a quadratic"),
    constants=dict(b11="0", c21="0", c03="0 (gauge)", pp="free",
                   others="b20, b02, c30, c12, j2, I4 rational in the parameters (1685d63f); numerically by "
                          "p4lib.solve_constants"),
    dimension=3,
    real_points="real (k0, Y0) with a real root n of the quadratic; contains the vacuum point P* (42a45e8c)",
    periodic="none: a nonconstant real solution of Dx = x^2 + C is monotone (C <= 0) or blows up in finite length (C > 0)",
    closed="none",
    evidence="proved (1685d63f, ACCEPTED, exact over Q); this lane: exact mod p",
    sources=["knowledge/graph/1685d63f.md", "swarm/M141/"],
    check=CHECK.format("helical"),
))
E.append(dict(
    label="arc", time=T0, history=[T0 + ": first version"],
    branch="particular", stratum="moving curvature, Y = t constant, G = p^2 + t^2 != 0",
    orbit=dict(description="algebraic curve with its vector field: Y = t, K = (p^2 + t^2)/g, g = t (t^2 - 4 n^2)/(8 n), "
                           "x = p/2 + n g p/(t (p^2 + t^2)), Dp = p^2/2 + 3 t^2/8 + n^2/2", pairs="none"),
    parameters=dict(free=[], constraints="(n, t, I2) on a zero-dimensional set: z = n^2/t^2 a root of a degree-21 "
                                         "polynomial (X151 constant_T.md, cone_cert.py), one real orbit up to the symmetries"),
    constants=dict(all="determined by the orbit (X151 cone_cert.py `low`); c03 = 0 gauge"),
    dimension=0,
    real_points="one isolated real orbit (X151 constant_T.md, REVIEW section 8)",
    periodic="none: Dp > 0",
    closed="none",
    evidence="CLAIM with exact internal checks (X151 constant_T.md; REVIEW section 8); brief: rigid isolated "
             "component, tangent dimension 2 = orbit + gauge (exact mod p)",
    sources=["swarm/X151/constant_T.md", "swarm/X151/cone_cert.py", "swarm/M277/brief/cone_point.txt"],
    check=CHECK.format("arc"),
))
E.append(dict(
    label="t_second", time=T0, history=[T0 + ": first version"],
    branch="transported: plateau (j2 = 0), active second pair (index 2); needs 2 w in Z, w = n g",
    stratum="G = 0 identically, moving curvature: M23's conic with the shear replaced by the pair",
    orbit=dict(K="A + sqrt(A^2 - 1) cos(2 n (l - l0))", sigma="D log k / n", tau="I2 - n / K",
               pairs="(c, d) = V (K sigma, K - A), V = (n/4)(1 - 2 A I2^2); first pair zero",
               conic=dict(om="n", J="I2")),
    parameters=dict(free=["n != 0", "A > 1", "I2"], constraints="none for P4; V != 0 off 2 A I2^2 = 1"),
    constants=dict(pp="n (2 A^2 I2^2 n - A n - 2 I2^2 n + 4 I2)/2  (M23's value)", j2="0", c03="0",
                   others="b20, b02, b11, c30, c21, c12, I4 by the triangular solve (p4lib.solve_constants; X165 helix.py "
                          "`lower(False)`, X164 matched conic)"),
    dimension=3,
    real_points="all (n, A, I2), n != 0, A > 1",
    periodic="every member, period pi/|n|",
    closed="closure_of_a_conic with om = n; then w = n g = +-m/2, so 2 w is an integer on every closed member and the "
           "pair is admissible. Closed embedded nonplanar members with pp = 0 for every large m (X165 helix.md, bec5ac7b)",
    evidence="CLAIM, analytic proof with exact internal checks (X165 helix.md); this lane: exact mod p",
    sources=["swarm/X165/helix.md", "knowledge/graph/bec5ac7b.md"],
    check=CHECK.format("t_second"),
))
E.append(dict(
    label="t_first", time=T0, history=[T0 + ": first version"],
    branch="transported: plateau (j2 = 0), active first pair (index 1); needs w = n g in Z",
    stratum="G != 0 constant on the orbit (G = 9 n^2 (A^2 - 1)/4), moving curvature, conic with om = -n/2",
    orbit=dict(K="A + sqrt(A^2 - 1) cos(n (l - l0))", sigma="sqrt(A^2 - 1) sin(n (l - l0)) / K",
               tau="n (r - 3A/2) + n/(2K)",
               pairs="(a, b) = n v (-K sigma, K - A); second pair zero",
               conic=dict(om="-n/2", J="n (r - 3A/2)")),
    parameters=dict(free=["A > 1", "r = I2/n"],
                    constraints="1/n^2 = D*/56, D* = 7 A (3A - 2r)^2 + 81 A + 108 r > 0; v = -H/J from the affine "
                                "equation [0,0]Q3 = 0 (X165 helix.md section 1)"),
    constants=dict(I2="r n", j2="0", c03="0",
                   others="by the triangular solve (p4lib.solve_constants; X165 helix.py `lower(True)`). On the slice "
                          "r = 3A/2 (J = 0): closed forms in swarm/X165/examples.txt lines 4-11, "
                          "v = (117181 A^2 - 136864)/(243 (219 A^2 + 28)), pp = 28 (85 A^2 - 112)/(6561 A^2)"),
    dimension=2,
    real_points="real (A, r) with D* > 0",
    periodic="every member, period 2 pi/|n|",
    closed="closure_of_a_conic with |om| = n/2: w = n g = +-m, an integer on every closed member. Closed embedded "
           "nonplanar members with pp != 0 for every large m (X165 helix.md, bec5ac7b)",
    evidence="CLAIM, analytic proof with exact internal checks (X165 helix.md, examples.md); this lane: exact mod p",
    sources=["swarm/X165/helix.md", "swarm/X165/examples.md", "knowledge/graph/bec5ac7b.md", "knowledge/graph/2d1e44ec.md"],
    check=CHECK.format("t_first"),
))
T1 = "2026-12-20 07:22 EST"
T2 = "2026-12-20 07:46 EST"
E.append(dict(
    label="x31_vacuum", time=T1, history=[T1 + ": first version (new in this lane)",
                                              T2 + ": 'closed' and 'evidence' upgraded from numerical to interval-"
                                              "certified (vacuum_certify.txt); no value changed"],
    branch="particular (in vacuum there are no pairs)", stratum="vacuum slice pp = I2 = I4 = 0 of x31; moving curvature, "
           "G = (om - n)^2 (A^2 - 1) constant",
    orbit=dict(K="A + sqrt(A^2 - 1) cos(2 om (l - l0))", sigma="D log k / om", tau="J - om / K", pairs="none",
               conic=dict(om="om", J="(om - n) A")),
    parameters=dict(free=[], constraints="q(A) = 124416 A^20 - 1373760 A^18 - 4114584 A^16 - 14081643 A^14 - 24281895 A^12 "
                    "- 39837619 A^10 - 37821415 A^8 - 32466505 A^6 - 8025677 A^4 - 321881 A^2 + 5436403 = 0, A > 1 "
                    "(one real root); s = om/n the common root of h(A, s), g(A, s) (swarm/M277/vacuum_point.txt); "
                    "n^2 = A (4s - 5)/(2 (A^4 - 1)(s - 1)^2 (2s - 3))"),
    values=dict(A="3.7481243052488845431594708108093524855216698768213",
                om_over_n="1.0850227682025682316313461367627901927099744213521",
                n_squared="1.0497682502201351982314051355478588395388693304764",
                n="+-1.0245819880420186257605963158104287263829601030258",
                om="1.1116947849158417111093190665476763222853125182157 (times sign n)",
                J="0.32650959126098535311892237835394023434320129215038 (times sign n)"),
    constants=dict(I2="0", pp="0", I4="0", b11="0", c21="0", c03="0 (gauge)",
                   b20="0.5219192180408010665422362759294955095065", b02="-0.06310355016176716508910986083329468320343",
                   c30="0.2007428918167711173263702744185751654901", c12="-0.02983449143110201799321878011689362770214",
                   j2="-0.04000939142634832842178398504647365728103 (times sign n)",
                   exact="X31's rational functions at the point"),
    dimension=0,
    real_points="one orbit, and its image under the reflection (n, om, J, j2 -> their negatives)",
    periodic="yes, period pi/om = 2.8259...",
    closed="no: the cell motion is a screw with translation 2 d = 0.0990 and angle 2 theta, theta/pi = 0.5880 "
           "(certified in interval arithmetic: coplanarity triple product f1 = -0.05294609... +- 2e-32 != 0, "
           "swarm/M277/vacuum_certify.txt; numerical, 25 digits, swarm/M277/vacuum_closure.txt)",
    evidence="CLAIM, internally checked: exact elimination over Q on X31's ACCEPTED family; exact mod p on X162's rows "
             "(4 points, 3 primes) and on X151's polar chart over X87's exporter (R_j = 0, j <= 24); existence and uniqueness of the real point and non-closure "
             "certified in interval arithmetic (Krawczyk, exact root isolation, X31's validated closing map)",
    sources=["swarm/M277/vacuum_x31.txt", "swarm/M277/vacuum_point.txt", "swarm/M277/vacuum_tower.txt",
             "swarm/M277/vacuum_closure.txt", "swarm/M277/vacuum_certify.txt"],
    check="swarm/sw run M277 swarm/M277/vacuum_point.py; swarm/sw run M277 swarm/M277/vacuum_certify.py",
    fourth_order="fails P5: X151 Theorem P needs om/n = 1 or 1/2",
))
# ---- 08:22: conventions for pairs with shear (INBOX 07:55, M278's pitfall); four pair families on conics
T3 = "2026-12-20 08:22 EST"
T4 = "2026-12-20 08:37 EST"
T5 = "2026-12-20 08:50 EST"
T6 = "2026-12-20 09:07 EST"
T7 = "2026-12-20 09:44 EST"
T8 = "2026-12-20 09:49 EST"
T9 = "2026-12-20 09:56 EST"
COMMON["conventions"]["pair_conventions"] = {
    "literal": "only the rows Q2, C32, Q3 (they read b through degree 3 and beta through degree 2); pairs and the shear "
               "j2 are independent unknowns. Exact fact: no monomial of the three rows contains both j2 and a pair "
               "variable (swarm/M277/pair_parts.txt).",
    "plateau": "X162 raw(plateau=True): a pair is admitted only with j2 = 0 (and c03 = 0). It is the slice j2 = 0 of "
               "the literal convention.",
    "radial": "literal, and the radial force equation (D + omega R) H = p_psi (S - S_*) (X166 core.md (3)) solvable in "
              "periodic functions through degree b_* = 3 (b_* = 5 if pp = 0). Then a nonzero first pair forces j2 = 0; "
              "a nonzero second pair forces j2 = 0 only if pp = 0.",
    "detail": "swarm/M277/pairs.md (Theorem F)",
}
CONV = {
    "killing": "no pair: the same in all three conventions",
    "m23": "no pair: the same in all three conventions. Literal/radial: it is the member V = 0 of m23_pair_shear",
    "x31": "no pair: the same in all three conventions. Its members with om = -n carry x31_m1_pair; its members with "
           "om = -n/2 are the members V1 = 0 of first_pair_m2_shear",
    "helical": "no pair: the same in all three conventions",
    "arc": "no pair: the same in all three conventions",
    "t_second": "plateau (j2 = 0). Literal and radial: it is the member j2 = 0 of m23_pair_shear",
    "t_first": "plateau (j2 = 0) = radial. Literal: it is the slice j2 = 0 of first_pair_m2_shear",
    "x31_vacuum": "no pair (vacuum has none): the same in all three conventions",
}
for e in E:
    e["convention"] = CONV[e["label"]]
    e["history"].append(T3 + ": field 'convention' added (answer to INBOX 07:55); no other field changed")
    if e["label"] == "x31":
        e["closed_force_free"] = ("numerical (float64): 36 closed members with pp = 0 for 14 rational angles, q <= 7 "
                                  "(swarm/M277/forcefree_closed.txt, .json); simplest: p/q = 1/2, A = 1.5037704534, "
                                  "om = 1.0988947517, J = 1.0196588985, n = 0.4279403743, I2 = 0.01069753, "
                                  "I4 = -4.965951, j2 = -4.766938")
        e["history"].append(T4 + ": field 'closed_force_free' added; no other field changed")
        e["closed_force_free"] += (". CERTIFIED (interval arithmetic, swarm/M277/forcefree_certify.txt and "
                                  "forcefree_embed.txt): one closed EMBEDDED member with pp = 0, p/q = 1/3 (three "
                                  "cells): A = 2.0598933352217466145 +- 9e-20, om = 0.9179841047460399478 +- 5e-20, "
                                  "J = -0.29217368518453411593 +- 7e-21, n = 1.3527553477419913 +- 5e-17, "
                                  "I2 = 0.60340870061, I4 = 0.0589868, j2 = -0.009053916; L = 10.2668204297249155, "
                                  "w = n g = 2.21042282881. Check: swarm/sw run M277 swarm/M277/forcefree_certify.py ; "
                                  "swarm/sw run M277 swarm/M277/forcefree_embed.py")
        e["history"].append(T5 + ": 'closed_force_free' extended by the certified member; nothing removed")
        e["closed_force_free"] += (". CERTIFIED the same way (swarm/M277/closed_certify.txt, closed_certified.json): six "
                                  "more closed embedded members with pp = 0, p/q = 1/4 (A = 1.42124587926864952, "
                                  "om = 0.75500322663885961, J = -0.19564213954030075, n = 1.43152359853053098), 1/4 "
                                  "(A = 1.41009750583923445, om = 0.66531141009013020, J = 0.19061556658647520, "
                                  "n = 0.138757946478971697), 2/5 (A = 3.3003554338409157, om = 1.1175408631587833, "
                                  "J = -0.27657658128086321, n = 1.3870969591290581), 2/7 (A = 1.63446443740300722, "
                                  "om = 0.82493284738377730, J = -0.26000187797485087, n = 1.39441946919670746), 2/7 "
                                  "(A = 1.59252734386108797, om = 0.71623215375453711, J = 0.26732071077459701, "
                                  "n = 0.22979712870734999), 3/7 (A = 4.531004850166483, om = 1.2864251369919983, "
                                  "J = -0.25439860423229960, n = 1.487403599580658). All seven certified members pass "
                                  "X162's rows at 40 digits (closed_check_rows.txt). Knot type (numerical, "
                                  "knot_type.txt): p = 1: unknotted (the first 1/3 and the first 1/4 member wind once "
                                  "about the symmetry axis with monotone angle; the second 1/4 member has a "
                                  "two-crossing projection); 2/5 and 2/7: torus knots (2,5), (2,7) (closed 2-braids, "
                                  "determinants 5, 7; the second 2/7 member has determinant 7); 3/7: closed 3-braid, "
                                  "determinant 1, consistent with the (3,7) torus knot. The members with a, b or rho "
                                  "outside X31's integrator range (|a| < 3, |b| < 1, |rho| < 1/2) are not certified")
        e["history"].append(T6 + ": 'closed_force_free' extended by six more certified members and knot types; "
                                 "nothing removed")
        e["closed_force_free"] += (". CERTIFIED with this lane's generalisation of X31's tail bound (not reviewed; "
                                  "swarm/M277/closed_certify2_ff.txt): three more closed embedded members with pp = 0: "
                                  "p/q = 1/2 (two cells; A = 1.5037704534496836774, om = 1.0988947517152711919, "
                                  "J = 1.0196588984536440921, n = 0.42794037430798200, I2 = 0.0106975300958346, "
                                  "I4 = -4.96595117134, j2 = -4.76693840796, L = 5.717731654803270365; total curvature "
                                  "2.14 pi < 4 pi, so UNKNOTTED by Fary-Milnor, total_curvature2.txt), p/q = 1/3 "
                                  "(A = 1.4638217120572703042, om = 0.7942325132094233356, J = 0.63865927347360655964, "
                                  "n = 0.125212888078427388; trefoil, numerical), p/q = 2/3 (A = 3.1097349174775533169, "
                                  "om = 0.47689589779805929997, J = -0.29676976819032464726, n = 0.74206242767833574; "
                                  "unknotted, numerical). In all ten certified closed embedded force-free members")
        e["history"].append(T7 + ": 'closed_force_free' extended by three members certified with the generalised tail "
                                 "bound; nothing removed")
        e["closed_force_free"] += (". CERTIFIED UNKNOTTED (interval arithmetic, swarm/M277/unknot_certify.txt: winds once "
                                  "about a line with angular momentum of one sign): the members p/q = 1/2, the first 1/3 "
                                  "(A = 2.0598...) and the first 1/4 (A = 1.4212...); certified closed braids on 2, 2, 3, 2 "
                                  "strands: 2/5, first 2/7, 3/7, second 1/3")
        e["history"].append(T9 + ": 'closed_force_free' extended by the unknottedness certificates; nothing removed")
PCHECK = "swarm/sw run M277 swarm/M277/pairs_shear.py {} ; swarm/sw run M277 swarm/M277/pairs_analyze.py"
E.append(dict(
    label="m23_pair_shear", time=T3, history=[T3 + ": first version (S+ of pairs.md)"],
    convention="literal; also radial where pp != 0 (at pp = 0 the radial convention needs j2 V = 0). "
               "Its plateau slice is t_second, its slice V = 0 is m23",
    branch="transported: second pair (index 2) WITH free shear; needs 2 w in Z on a closed axis",
    stratum="G = 0 identically, moving curvature: M23's conic (om = n)",
    orbit=dict(K="A + sqrt(A^2 - 1) cos(2 n (l - l0))", sigma="D log k / n", tau="I2 - n / K",
               pairs="(c, d) = V (K sigma, K - A), i.e. c + i d = i V (xi + i eta); first pair zero",
               conic=dict(om="n", J="I2")),
    parameters=dict(free=["n != 0", "A > 1", "I2", "j2"], constraints="none"),
    constants=dict(V="(n/4)(1 - 2 A I2^2) - j2", j2="free",
                   I4="I4[M23 Theorem 6] + A (j2 - (n/4)(1 - 2 A I2^2))",
                   pp="n (2 A^2 I2^2 n - A n - 2 I2^2 n + 4 I2)/2  (M23's value, independent of j2)",
                   others="b11 = 0, c21 = c03, b20 = b02 + 1/2, c30 = c12 + 1/6, b02 and c12 as in M23 Theorem 6 "
                          "(independent of j2); complete expressions: swarm/M277/pairs/pairs_1_2_shear.json",
                   c03="0 (gauge)"),
    dimension=4,
    real_points="all (n, A, I2, j2), n != 0, A > 1",
    periodic="every member, period pi/|n|",
    closed="closure_of_a_conic with om = n (the closed M23 conics: M23 theorem.md section 8, X31 closure_proof.md); "
           "every closed M23 conic carries the whole line in j2; 2 w = +-m is an integer there. Certified closed "
           "geometries at I2/n = 0, 0.2, 0.4 (three field periods) have pp = -0.666, -0.336, +0.079, so they are "
           "admissible in the radial convention too. M278's closed embedded fourth-order example "
           "(swarm/M278/sigma_closed_2_3.txt) is a member",
    evidence="exact over Q (X87 engine, pairs_shear.py) and checked on X162's rows in 40-digit arithmetic at two real "
             "points (pairs_analyze.txt); agrees with M278 quad_shear.txt and X152 axis.md 4.2; internally checked",
    sources=["swarm/M277/pairs.md", "swarm/M277/pairs/pairs_1_2_shear.json", "swarm/M277/pairs_analyze.txt",
             "swarm/M278/quad_shear.txt", "swarm/X152/axis.md", "swarm/X166/core.md"],
    check=PCHECK.format("1 2"),
    fourth_order="see M278 (surface Sigma: F_q = 0)",
))
E.append(dict(
    label="x31_m1_pair", time=T3, history=[T3 + ": first version (S- of pairs.md)",
                                               T4 + ": 'closed' changed from 'not computed' to the numerical closed "
                                               "members of closed_pairs.txt",
                                               T7 + ": field 'closed_certified' added; no other field changed",
                                               T8 + ": 'closed_certified' extended (embedding of three more members); "
                                               "nothing removed"],
    closed_certified="interval arithmetic with this lane's generalisation of X31's tail bound (not reviewed; "
                     "swarm/M277/closed_certify2_sm.txt, closed_certified2_sm.json): six closed geometries with n = -om, "
                     "H = 0 and pp != 0 (certified nonzero): p/q = 1/4 (A = 1.1606758585961574006, "
                     "om = 0.43536977294679077854, J = 0.52033964809432054990, pp = -0.224535948584, j2 = -0.0771706287293; "
                     "EMBEDDED; closed 5-braid with crossings of one sign, as the (4,5) torus knot, numerical), 3/4 (A = 1.6296212633009390827, om = 0.33979480296536830837, "
                     "J = 0.32424525913582318669, pp = 0.227495748904), 1/5 (A = 1.0252207697879635587, "
                     "om = 0.62534141842971708677, J = 0.61088727818245407351, pp = -0.770996248015; EMBEDDED; closed 4-braid, as the (4,5) "
                     "torus knot, numerical), 1/5 (A = 1.1335620215860339584, om = 0.45110014511640973868, "
                     "J = 0.54420867697384542240, pp = -0.284452532582; passes within 0.001 of its symmetry axis, embedding "
                     "undecided), 4/5 (A = 1.6184047075343060769, om = 0.33622832297134575537, "
                     "J = -0.120979721299649195709, pp = 0.417151837083), 4/5 (A = 1.5837692478730478752, "
                     "om = 0.28373233810051166094, J = 0.46002743104412581695, pp = -0.000808838911061). Embedding of the "
                     "four not marked EMBEDDED: test failed or undecided (proves nothing). All six pass X162's rows with a "
                     "second pair at 40 digits (closed_check_rows2.txt). Added " + T8 + " (swarm/M277/embed_thin.txt: "
                     "midpoint curve plus a perturbation bound of this lane, not reviewed): 3/4 and both 4/5 members are "
                     "EMBEDDED as well; the first 4/5 member (J = -0.1209...) is unknotted numerically (four-crossing "
                     "projection, determinant 1). Only the second 1/5 member remains undecided",
    convention="literal; also radial where pp != 0. Plateau slice: the curve of conics H = F = 0 below, pair still free",
    branch="transported: second pair (index 2), both phases free, with the shear of x31; needs 2 w in Z on a closed axis",
    stratum="G = 4 n^2 (A^2 - 1) constant, moving curvature: the members om = -n of x31",
    orbit=dict(K="A + sqrt(A^2 - 1) cos(2 om (l - l0))", sigma="D log k / om", tau="J - om / K",
               pairs="c + i d = (U + i V)(xi - i eta), xi + i eta = (K - A) + i (-k k'/om); first pair zero",
               conic=dict(om="-n", J="I2 + 2 A om")),
    parameters=dict(free=["two of (A > 1, W = om, I2)", "U", "V"],
                    constraints="H(A, W, I2) = 0: X31's H at (n, om, J) = (-W, W, I2 + 2 A W), unchanged by the pair "
                                "(E in swarm/M277/pairs_analyze.txt)"),
    constants=dict(c21="c03 + U/(3 W)", c30="affine in V (c12 follows c30)",
                   j2="-(W/4)(40 A^3 W^2 + 40 A^2 I2 W + 10 A I2^2 + 56 A W^2 - 48 I2 W - 25)  (x31's, independent of the pair)",
                   others="pp, b20, b02, b11 = 0, I4 as in x31; complete expressions: "
                          "swarm/M277/pairs/pairs_-1_2_shear.json",
                   c03="0 (gauge)"),
    dimension=4,
    real_points="real points of H = 0 exist for every sampled (A, I2) (pairs_analyze.txt); U, V arbitrary",
    periodic="every member, period pi/|om|",
    closed="yes (numerical, float64): closure_of_a_conic with om = -n on the two-dimensional set H = 0 gives isolated "
           "geometries per rational angle; 13 found for q <= 7, six polished (swarm/M277/closed_pairs.txt), e.g. "
           "p/q = 1/4: A = 1.160675859, om = 0.435369773, J = 0.520339648, n = -om, I2 = -0.49030672, pp = -0.224536, "
           "j2 = -0.077171, I4 = -2.057891, 2 w = -4; whole curve closes to 4e-12; least distance of non-neighbours "
           "0.11 of diameter 3.43 (crude embedding test). Each carries the free pair (U, V)",
    evidence="exact over Q (X87 engine) and checked on X162's rows in 40-digit arithmetic at three real points and one "
             "plateau point; internally checked. X152 axis.md 4.1 knows the case R = -1 and removes it at level 4",
    sources=["swarm/M277/pairs.md", "swarm/M277/pairs/pairs_-1_2_shear.json", "swarm/M277/pairs_analyze.txt",
             "swarm/X152/axis.md"],
    check=PCHECK.format("-1 2"),
    fourth_order="fails P5 (X152 axis.md 4.1: C42[4,0] = -48 n^3/5 modulo H)",
))
E.append(dict(
    label="first_pair_m2_shear", time=T3, history=[T3 + ": first version (F- of pairs.md)"],
    convention="LITERAL ONLY. Plateau and radial conventions keep only its slice j2 = 0, which is t_first",
    branch="transported: first pair (index 1) WITH shear; needs w in Z on a closed axis",
    stratum="G = 9 n^2 (A^2 - 1)/4 constant, moving curvature: every conic with om = -n/2",
    orbit=dict(K="A + sqrt(A^2 - 1) cos(2 om (l - l0))", sigma="D log k / om", tau="J - om / K",
               pairs="a + i b = i V1 (xi - i eta); second pair zero",
               conic=dict(om="-n/2", J="I2 + 3 A om")),
    parameters=dict(free=["A > 1", "W = om != 0", "I2"], constraints="none"),
    constants=dict(V1="2 H(A, W, I2)/(W D), H = X31's H at (n, om, J) = (-2W, W, I2 + 3 A W), "
                      "D = 54 A^4 W^2 + 36 A^3 I2 W + 6 A^2 I2^2 + 72 A^2 W^2 + 12 A I2 W + 5 A + 2 I2^2 + 18 W^2 > 0",
                   j2="-(W/2)(63 A^3 W^2 + 42 A^2 I2 W + 7 A I2^2 + 81 A W^2 - 54 I2 W - 14)",
                   others="b11 = 0; b20 from Q3[0,0] (coefficient 12 W^2 D); the rest by monomial pivots: "
                          "swarm/M277/pairs/pairs_-2_1_shear.json",
                   c03="0 (gauge)"),
    dimension=3,
    real_points="all (A, W, I2), A > 1, W != 0",
    periodic="every member, period pi/|om|",
    closed="closure_of_a_conic with om = -n/2: curves of closed members per rational angle (not computed here); "
           "the closed members of t_first (X165) are members",
    evidence="exact over Q (X87 engine) and checked on X162's rows in 40-digit arithmetic at two real points; at j2 = 0 "
             "it reproduces t_first's condition 14 = W^2 D*, at V1 = 0 X31's H; internally checked",
    sources=["swarm/M277/pairs.md", "swarm/M277/pairs/pairs_-2_1_shear.json", "swarm/M277/pairs_analyze.txt"],
    check=PCHECK.format("-2 1"),
))
E.append(dict(
    label="first_pair_p2", time=T3, history=[T3 + ": first version (F+ of pairs.md)",
                                                 T4 + ": 'closed' changed from 'not computed' to the numerical closed "
                                                 "members of closed_pairs.txt",
                                                 T6 + ": 'closed' extended by two certified closed embedded members; "
                                                 "the numerical text kept",
                                                 T7 + ": 'closed' extended by four members certified with the "
                                                 "generalised tail bound; nothing removed",
                                                 T9 + ": unknottedness of the first two members certified; nothing "
                                                 "removed"],
    convention="literal: three parameters, shear free. Plateau = radial: the slice j2 = 0, two parameters, NEW as a "
               "third-order family (X152 axis.md 4.1 knows the case R = 1/2 and removes it at level 4)",
    branch="transported: first pair (index 1); needs w in Z on a closed axis",
    stratum="G = n^2 (A^2 - 1)/4 constant, moving curvature: conics with om = n/2",
    orbit=dict(K="A + sqrt(A^2 - 1) cos(2 om (l - l0))", sigma="D log k / om", tau="J - om / K",
               pairs="a + i b = i V1 (xi + i eta); second pair zero",
               conic=dict(om="n/2", J="I2 - A om")),
    parameters=dict(free=["A > 1", "W = om", "I2"],
                    constraints="literal: pp is a real root of the quadratic C32[0,0] (leading coefficient -1; real "
                                "roots on an open set, none on another). Plateau: additionally Q3[2,0] = 0; then pp is "
                                "rational in (A, W, I2) and one equation Phi(A, W, I2) = 0 remains "
                                "(swarm/M277/pairs_analyze.txt)"),
    constants=dict(V1="(8 A^4 W^4 - 16 A^3 I2 W^3 + 8 A^2 I2^2 W^2 + 16 A I2 W^3 - 6 A W^2 - 8 I2^2 W^2 + 4 I2 W "
                      "- 8 W^4 - pp)/(2 A W)",
                   others="b11 = 0, c21 = c03; b20, b02, j2, I4, c12, c30 rational in (A, W, I2, pp): "
                          "swarm/M277/pairs/pairs_2_1_shear.json",
                   c03="0 (gauge)"),
    dimension=3,
    real_points="literal: sample points with two real roots pp in pairs_analyze.txt. Plateau: 2252 real grid points "
                "with 1 < A < 5, |I2| <= 2, all with V1 != 0 (numerical)",
    periodic="every member, period pi/|om|",
    closed="CERTIFIED (interval arithmetic, swarm/M277/closed_certify.txt; added " + T6 + "): two closed EMBEDDED "
           "members of the plateau slice with V1 != 0: p/q = 1/3, A = 2.0819240099025267084, om = 0.9337419683668488604, "
           "J = -0.32294996921166004942, I2 = 1.621029853784928178, pp = -8.94392561324, V1 = 6.89580885706, w = 3; "
           "p/q = 1/4, A = 1.4974260665268326026, om = 0.8687119879355737510, J = -0.40976042239124087216, "
           "I2 = 0.8910715526478305887, pp = -6.50459552074, V1 = 3.74371910384, w = 4; both pass X162's rows at 40 "
           "digits (closed_check_rows.txt) and are unknotted (numerical, knot_type.txt: winding 1, monotone angle; "
           "CERTIFIED in interval arithmetic " + T9 + ", unknot_certify.txt). "
           "Added " + T7 + ", certified with this lane's generalisation of X31's tail bound (not reviewed; "
           "closed_certify2_fp.txt): four more closed EMBEDDED plateau members with V1 != 0: p/q = 1/3 "
           "(A = 1.3796738119261201924, om = 0.7874713046281128701, J = 0.66350223100904084159, pp = -4.75965714702, "
           "V1 = 4.55203757042; trefoil, numerical), 2/3 (A = 3.2434332496859334753, om = 0.49357040415396405420, "
           "J = -0.35222608121230874474, pp = -1.08902330930, V1 = 1.75995688894; unknotted, numerical), 1/4 "
           "(A = 1.2183120270674104472, om = 0.67528610829109798508, J = 0.56322820476322427975, pp = -2.31576240466, "
           "V1 = 2.48695602301; closed 3-braid, as the (3,4) torus knot, numerical), 3/4 (A = 2.1819689860826459082, "
           "om = 0.42082170393244679162, J = -0.37983541035228551731, pp = -0.415662261815, V1 = 0.389780625605; "
           "unknotted, numerical). "
           "Before: yes on the plateau slice (numerical, float64): isolated geometries per rational angle; 38 sign changes of "
           "Phi on the closed conic geometries with q <= 7, six polished, eight Newton runs did not converge "
           "(swarm/M277/closed_pairs.txt), e.g. p/q = 1/3: A = 2.081924010, om = 0.933741968, J = -0.322949969, "
           "n = 2 om = 1.86748394, I2 = 1.62102985, pp = -8.943926, V1 = 6.895809, j2 = 0, w = 3; whole curve closes "
           "to 2e-12; least distance of non-neighbours 0.41 of diameter 2.74 (crude embedding test). Literal family: "
           "curves of closed members per rational angle, not computed",
    evidence="exact over Q up to the quadratic (X87 engine); checked on X162's rows in 40-digit arithmetic at four "
             "literal points and one plateau point (j2 = 0 to 4e-39); real points numerical; internally checked",
    sources=["swarm/M277/pairs.md", "swarm/M277/pairs/pairs_2_1_shear.json", "swarm/M277/pairs/pairs_2_1_plateau.json",
             "swarm/M277/pairs_analyze.txt", "swarm/X152/axis.md"],
    check=PCHECK.format("2 1"),
    fourth_order="fails P5 (X152 axis.md 4.1: Q4[4,0] = 6 V1 n^3/5)",
))
out = dict(lane="M277", updated=T9, **COMMON, components=E)
json.dump(out, open("swarm/M277/components.json", "w"), indent=1)

# ---- the same for a human reader
def lines(d, ind=""):
    res = []
    for k, v in d.items():
        if isinstance(v, dict):
            res.append(f"{ind}- **{k}:**")
            res += lines(v, ind + "  ")
        elif isinstance(v, list):
            res.append(f"{ind}- **{k}:** " + "; ".join(f"`{x}`" if " " not in str(x) or len(str(x)) < 40 else str(x) for x in v))
        else:
            res.append(f"{ind}- **{k}:** {v}")
    return res

md = ["# M277: third-order (P4) components", "",
      "Generated by [make_components.py](make_components.py) from the same data as [components.json](components.json). "
      "Entries are never changed silently: each has a `history`.", "", f"Updated {out['updated']}.", "",
      "## Conventions", ""]
md += lines(COMMON["conventions"])
md += ["", "**Checker.** " + COMMON["checker"], "", "## Overview", "",
       "| Label | Branch | Stratum | Dimension | Periodic | Closed members |", "|---|---|---|---|---|---|"]
for e in E:
    md.append(f"| [{e['label']}](#{e['label']}) | {e['branch'].split(':')[0]} | {e['stratum']} | {e['dimension']} | "
              f"{e['periodic'].split(':')[0].split(',')[0]} | {'yes' if not e['closed'].startswith('none') else 'none'} |")
for e in E:
    md += ["", f"## {e['label']}", ""]
    md += lines({k: v for k, v in e.items() if k != "label"})
open("swarm/M277/components.md", "w").write("\n".join(md) + "\n")
print("wrote", len(E), "components")
