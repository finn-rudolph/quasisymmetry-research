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
E.append(dict(
    label="x31_vacuum", time=T1, history=[T1 + ": first version (new in this lane)"],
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
           "(numerical, 25 digits; swarm/M277/vacuum_closure.txt)",
    evidence="CLAIM, internally checked: exact elimination over Q on X31's ACCEPTED family; exact mod p on X162's rows "
             "(4 points, 3 primes) and on X151's polar chart over X87's exporter (R_j = 0, j <= 24); closure numerical",
    sources=["swarm/M277/vacuum_x31.txt", "swarm/M277/vacuum_point.txt", "swarm/M277/vacuum_tower.txt",
             "swarm/M277/vacuum_closure.txt"],
    check="swarm/sw run M277 swarm/M277/vacuum_point.py",
    fourth_order="fails P5: X151 Theorem P needs om/n = 1 or 1/2",
))
out = dict(lane="M277", updated=T1, **COMMON, components=E)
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
