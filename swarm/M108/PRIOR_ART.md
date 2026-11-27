Last updated 2026-11-27 10:54 by the prior-art check of M108 (Claude Opus 5.5)

# M108 prior art: shrink (AX0)(i)'s curve D(h, s) = 0 by more Cramer circuits (R11 I106)

The question (the user and the orchestrator, 27 Nov): can (AX0)(i) at stage 10 (ea4faafd) be proved over Q on the
curve D(h, s) = 0 that X47 left (6957894c), by a second Cramer circuit D' and K67's resultant test? If so, Theorem A0
(881d8f5d) is proved over Q without the one-prime lift. Check run 27 Nov 09:50-10:55 on cores 4-7, every computation
through `swarm/sw run M108`, at most two processes, at most 0.5 GB each. **Nothing here is refereed.** Scripts and
logs: `prior/` (`prior/README.txt`); regenerable data in `scratch/`.

## 0. The answer in brief

1. **As posed, with a second g1^2 circuit, the route is walled by structure.** Every certificate D g1^2 in I, whatever
   its support, column order or minor, vanishes on two curves that the ideal itself forces:
   - C_V: 3 s (16 h^2 + 1) + 32 h^3 (h^2 + 1) = 0, exactly where X47's g1-edge sheet drops rank (V = 0);
   - C_13: an unidentified curve of s-degree 13.
   There the order of g1 on the g1 = 0 part of the fibres jumps to 3. Measured: the eliminant
   (I : g1^2) cap F_p[s] on the lines h = 3, 5 mod 65521, and three g1^2 circuits that all contain both curves.
   D and D' must share C_V and C_13, so piece A cannot shrink to finitely many points this way.
   Evidence: CLAIM mod 65521 on the two lines (the eliminants are exact Singular computations mod p). For the plane
   it is heuristic. C_V's equation is exact (X47's V_g); the jump along C_V is seen at its points on the two lines.
2. **With target g1^3 the structural part goes away, but only in the small, inexact denominator.**
   - (I : g1^3) cap F_p[s] = s^5 on both lines, and g1^3 circuits exist whose canonical denominator (den) avoids
     C_V and C_13. Their support must be lifted at a point of C_V.
   - Two such circuits from different column-order families share only s^8 (s + 3) on h = 3: I106's gcd test passes
     at the den level.
   - Every circuit tried (7, two targets, three orders) contains the line s = -h, which no eliminant forces. It is
     rational and can be closed on its own.
3. **The exact polynomial is det M, not den, and det M is both bigger and structurally shared.**
   - What an unexpanded circuit proves over Q (6957894c) is det M g1^k in I. den is smaller but is certified only
     mod p, and a mod-p plane statement adds nothing to M106's UNIT.
   - Measured on h = 3: deg det M >= 2600 for X47's circuit (its den has degree 1262; the bound is 12106).
   - For every circuit, both g1^2 and g1^3, det M vanishes at the points of C_V, C_13 and s = -h on h = 3 and h = 5.
     M drops rank there by 1 to 4; a random point has full rank. These are rank drops of the multiplication matrix.
     The reading "the family's non-flat locus, which no choice of target, support or order removes" is heuristic:
     only these supports were tried.
4. **So the exact route needs all of the following.**
   - Strip C_V, s = -h and C_13 and close piece A on each over Q: one-parameter certificates on the two rational
     curves; C_13 must be identified first.
   - Run K67's three-curve resultant test on det curves of total degree at least about 3900. That means at least
     7.6e6 det evaluations per curve (at least about 1400 core-h each) and resultants of degree at least 1.5e7, seven
     times X38's largest.
   - Bound the local intersections exactly at a corner h = s = 0 of high multiplicity.
   Odds about 10 %. Price: thousands of cluster core-h and a long lane. If det's degree is near its bound, it is
   out of reach.
5. **Recommendation: do not launch I106 now** (Sec. 10).
   - The test settled the structural question: what D is made of, and why two g1^2 circuits cannot do it.
   - The findings for I107 matter more:
     - the g1-edge rank drop projects onto C_V and has g1-order 3 (theta = g1, k = 3);
     - a second order-jump curve C_13 exists that X47's tables do not show.
   - `MISSION.md` keeps a narrowed brief with a cheap gate, in case the user prefers the curve route to the lift.

## 1. Closest earlier attempts

| Who | What | Outcome | Files |
|---|---|---|---|
| X47 + referee | piece A: one Cramer circuit for g1^2 (support from one point lift, 2336 cofactor monomials, 1769-square minor, 77 exact left relations in Q[h, s], 71 s) | D(h, s) g1^2 in the ideal over Q; D not expanded, "nothing is known about its zero set" (ACCEPTED, 6957894c) | `swarm/X47/theorem.md` ("Exact fallback line", "Generic two-parameter base"), `REVIEW.md` verdict 2 |
| M53, M54, M55 (K65) | one-parameter certificates over Q: several column orders, gcd of the D's | worked; order FAMILIES share non-guard factors (degree 88 in M54) | `knowledge/methods.md` K65 |
| M57, M59 (K67) | plane certificates over Q (210-422 square): three orders, exact local intersection bounds, resultants mod p | worked on planes of that size; M59 stripped a curve shared by every degasc order (two lines and a rational quintic) by line certificates on its components | K67 |
| X38 (K67, mod p) | (AX)(i) on h0 = 3, 844-square sections, curves of total degree about 1580, four resultants of degree 2.2e6 (2 h each), about 86 core-h of line sampling | the plane CLAIM mod two primes; two orders shared a conic; "over Q at that size: not tried" | `swarm/X38/REVIEW.md` verdicts 4-11, K67 |
| M69, M102 (K65) | what a denominator contains | shared linear forms and order artefacts; the rest are large irreducible factors, different per section; "a denominator is intrinsic only at the eliminant" | K65 |
| M106 | (AX0)(i) mod 65521 and 65519 on all of s g1 != 0 (weighted F4, 3.5 min per prime) | CLAIM, two primes; the strongest mod-p evidence | `swarm/M106/PRIOR_ART.md` Sec. 0, 4 |

No earlier attempt computed a second circuit for (AX0)(i), the denominators' degrees, or the eliminant
(I : g1^k) cap Q[h, s] that every circuit contains.

## 2. What is new

- The eliminant E_k = (I : g1^k) cap F_p[s] on a line (I the 17-row core, h fixed) as the floor of every circuit with
  target g1^k: it separates what the ideal forces (structural) from what a support or a column order adds (artefact).
- Two structural curves for the target g1^2, one of them identified exactly; none for g1^3.
- Measured sizes: the denominators (Pade of the canonical solution, K65 series), their total degree, the determinant.

## 3. The first test (measured)

All at h = 3 unless said; the rows are the exact core (`swarm/X47/scratch/coreq.pkl`, sha256 a8059a6b...) reduced
mod p. Logs in `prior/runs/`.

**T1. What every circuit must contain** (`prior/jump108.py`; Singular, 81-454 s and at most 0.4 GB per line; `runs/jump_h3.txt`,
`runs/jump_h5.txt`, `runs/jump_h3_e2.txt`). Mod 65521:

| line | E_1 | E_2 | E_3 | E_inf (Rabinowitsch) |
|---|---|---|---|---|
| h = 3 | 0 | s^6 (s + 576/29) f_13 | s^5 | s^4 |
| h = 5 | | s^6 (s + 104000/1203) l_1 l_2 f_11 | s^5 | |

(f_13, f_11 irreducible of degrees 13, 11; l_1, l_2 linear.) Hence (heuristic beyond the two lines, CLAIM mod p on
them):
- **Every circuit with target g1^2 vanishes on two curves**, whatever its support or column order: E_2 divides its
  denominator. Both are order jumps of g1 on the g1 = 0 part of the fibres, not piece-A points (E_inf has none).
- **C_V: 3 s (16 h^2 + 1) + 32 h^3 (h^2 + 1) = 0, identified exactly.** It is where the g-component of X47's kernel
  vector V of the g1-edge sheet vanishes (`swarm/X47/theorem.md`, "The finite g-edge": V_g is proportional to
  32 h^5 + 32 h^3 + 48 h^2 s + 3 s), i.e. the projection of the rank-drop curve V = 0. It gives s = -576/29 on h = 3
  and s = -104000/1203 on h = 5, as found. Pointwise: Singular's `lift` of g1^2 fails at (3, -576/29) ("2nd module
  does not lie in the first"), while g1^3 lifts there.
- **C_13**: a second curve, s-degree 13 (13 on h = 3, 1 + 1 + 11 on h = 5), not identified. It is not the
  k3v3-unit part of the g1-edge: (I + (g1) + (1 - k3v3 u)) cap F_p[s] = s^2 on h = 3 (`runs/jump_h3_zedge.txt`).
- **With target g1^3 nothing is forced** on these lines (E_3 = s^5): the order of g1 on the g1 = 0 part is at most 3
  there, and exactly 3 on C_V.

**T2. Seven circuits and their denominators** (`prior/circ108.py`: supports from one Singular `lift` at a point,
K65's struct, series and Pade of two independent random projections at one prime, N = 3000-12000; 25-140 s per
line; `runs/circuits.txt`). Degrees of the minimal common denominator of the canonical solution (den; the circuit's
true denominator, a divisor of det M):

| circuit | target | support (lift at; variable order) | square | column order | den on h = 3 | contains C_V, C_13 |
|---|---|---|---|---|---|---|
| c1 = X47's | g1^2 | (3, 177); x z w g | 1769 | degasc_rev | 1262 (both primes) | yes, yes |
| c2 | g1^2 | (3, 1234567); g w z x | 2081 | degasc_rev | 1307 | yes, yes |
| c3 | g1^2 | (3, 98765); z w x g | 2033 | degasc_rev | 1244 | yes, yes |
| c4 | g1^3 | a point of C_V; x z w g | 2117 | degasc_rev | 1267 | **no, no** |
| c4 nat | g1^3 | as c4 | 2117 | nat | 1608 | yes, no |
| c4 degdesc | g1^3 | as c4 | 2117 | degdesc | 2896 | yes, yes |
| c7 | g1^3 | a point of C_V; g w z x | 1798 | degasc_rev | 1270 | no, no |

- The generic g1^3 lift gives g1 times the g1^2 support: the same linear system, the same denominator. A g1^3 circuit
  loses C_V and C_13 only with a support lifted at a point of C_V (or C_13: the same 2942 monomials) **and** a column
  order regular there (degasc_rev was; nat and degdesc were not).
- Pairwise gcds of the denominators on h = 3 (and h = 5 for c4, c7), guards s^a apart:
  - the three g1^2 circuits: C_V, C_13 and 8 more degrees (all degasc_rev);
  - c4 and c7 (g1^3, both degasc_rev): 17 degrees on h = 3 and 17 on h = 5 (the order family);
  - c4 and c4 nat (g1^3, two order families): **only s + 3**;
  - c4 and c1: s + 3 and the 7 degasc_rev degrees.
- **The line s = -h is in every circuit** (s + 3 on h = 3, s + 5 on h = 5), although E_2, E_3 do not contain it: an
  artefact common to all our supports and orders (on s = -h the k3v3- and g1-free part h s^2 (h + s) of M48's Q
  vanishes; not checked further). It is rational: a one-parameter certificate on s = -h closes it (K65, K67 M59).

**T3. Sizes.**
- den of c4 on the generic line (h, s) = (3 + 7t, 11 + 5t): degree 1926 (`runs/circuits.txt`), of which about 22 are
  guard multiplicities. So the curves den = 0 have total degree about 1900, s-degree about 1265, close to X38's
  scale (1580).
- det M, the polynomial that 6957894c and any exact certificate of this kind actually use: degree bounds on h = 3 of
  12106 (c1, rows) and 14426 (c4); one det mod p takes 0.64 s (1769) and 1.0 s (2117) (`prior/det108.py`).
- det M of c1 on h = 3 by interpolation (`runs/det.txt`):
  - the interpolant from 1400 points fails at 4 further points, and so does the interpolant from 2600 points (two
    slices of 1300, 14 min each);
  - hence **deg det M(3, s) >= 2600**, more than twice den's 1262. The "den divides det" lines in that log compare
    with a wrong interpolant and mean nothing.
- det M at single points (`runs/detpoints.txt`, `prior/detpt108.py`):
  - on h = 3, for c1, c4 and c7: det M = 0 at s = -576/29 (C_V; rank drop 2-3) and at s = -3 (rank drop 3-4);
  - on h = 5, for c4 and c7: det M = 0 at the C_V point 13094, at the two C_13 points 53393 and 10077 (rank drop 1),
    and at s = -5;
  - at the control point 12345 the rank is full.
  So det M contains C_V, C_13 and s = -h, even for the g1^3 circuits whose den avoids C_V and C_13.

## 4. Is the route sound? Step by step

## 4. Is the route sound? Step by step

1. **The certificates.** X47's argument (square minor M = A[R, C], adjugate, exact sparse left relations for the
   rows outside R) gives det M g1^k in the ideal over Q[h, s] for any target g1^k, support and column order; the
   referee checked it line by line (6957894c). A new circuit costs a support, a struct and its left relations
   (X47: 71 s for 1769). Sound.
2. **Which polynomial.** The identity's polynomial is det M. The canonical solution's denominator den (what K65's
   series and Pade measure, and what I106's first test names) divides det M and also satisfies den g1^k in I over Q,
   but proving that needs den over Q and the cofactors den x, neither of which a circuit expands. Mod p, den_p (the
   reduced system's) only divides den_Q mod p. So every exact step must be on det M; den is a CLAIM-level stand-in.
   det M commutes with reduction (det (M mod p) = det M mod p), which is what makes mod-p work on it exact.
3. **The shared-component test.** For D_k = det M_k: if on one line h = c the leading s-coefficients are p-units and
   deg_s D_k(c, s) is the generic degree, then gcd(D_1(c, s), D_2(c, s)) mod p of degree 0 excludes a common
   component with positive s-degree over Q (a common factor f over Q, primitive in Z[h, s], reduces to a common
   factor of positive degree on the line). One horizontal line does the same for vertical components. Exact, and
   cheap once D_k(c, s) mod p is known. With den in place of det it is a CLAIM: a component can hide in the finitely
   many lines where the specialisation of the reduced fraction loses it (K20).
4. **Structure.**
   - With target g1^2 the test must fail: every circuit's den contains C_V and C_13 (T1).
   - With target g1^3 it passes for den (E_3 = s^5 on two lines) except for the line s = -h.
   - For det M it fails for every target: every det tried contains C_V, C_13 and s = -h (T3), the rank-drop
     (non-flat) loci of the multiplication matrices.
   - These curves must be stripped, and piece A closed on each over Q, as M59 did for a shared curve (K67). C_V and
     s = -h are rational: one K65 certificate each, target g1^3, after substituting the parametrisation. C_13 must be
     identified first.
5. **Closing the leftover points.** Two curves of degrees d_1, d_2 without common component meet in up to d_1 d_2
   points in the torus (about 3.7e6 for curves of den's size, more for det's): point certificates are out of the
   question. The only scalable closure is K67's: a third circuit, gcd(Res_h(D_1, D_2), Res_h(D_1, D_3)) mod p a power
   of the guards, and exact lower bounds of the local intersection numbers at every shared boundary point (the
   corner h = s = 0, where the circuits carry high guard powers, s^8 and h^14 on the generic line; the points at
   infinity; the line s = -h). That needs each D_k mod p as an expanded bivariate polynomial.
6. **Exactness.** Steps 1, 3 and 5 are exact for D_k = det M_k (K67's argument: a common zero over Q-bar reduces to a
   common zero mod p or to a boundary point, whose multiplicity is bounded exactly). They are CLAIM-level for den.

**In sum:**
- The route is sound with target g1^3 and det M, after stripping C_V, C_13 and s = -h.
- With target g1^2 it is walled by structure.
- With den it reaches only a mod-p statement, which M106's UNIT already gives far more cheaply (3.5 min per prime,
  ec049f39).

## 5. Expected failure mode

- **Size of det M.** deg det M(3, s) >= 2600 (bound 12106) against den's 1262. The total degree of the det curve is
  probably at least 1.5 times that (den: 1926 against 1267). Expanding one det curve mod p takes about Delta^2 / 2
  evaluations at 0.65-1 s each. That is at least 7.6e6 evaluations (about 1400-2100 core-h) at Delta = 3900, and
  about 1.6e8 if det is near its bound. Resultants have degree Delta^2.
- **Structural components of det.** Every circuit's det M contains C_V, C_13 and s = -h, where M drops rank. They
  are probably the family's non-flat loci, which every large enough multiplication matrix sees; that reading is
  heuristic. They must be stripped, and
  piece A closed on each over Q, before any resultant test. C_13 is not identified. More such curves may exist
  (only two lines were tested).
- **Shared artefacts of det.** det M / den contains the invariant factors of M that e does not see. Different
  supports built from the same core rows may share them (as all circuits share s = -h in den); a shared one is a
  common curve that only a one-parameter certificate on it (if rational) or a further circuit removes.
- **The corner h = s = 0.** All circuits vanish to high order there; K67's local bounds at a point of high
  multiplicity on curves of degree in the thousands have not been done before (M59's were on curves of a few
  hundred).

## 6. Alternatives compared

- **Exact factorisation of D's specialisations.** On h = 3 the denominators split into a few small factors and large
  irreducible ones (degrees 881, 776, 615, 1131, 1250), different per circuit; the only shared content is C_V, C_13,
  s = -h and the order family's 8-17 degrees. The eliminants E_k (T1) give the structural part directly and cheaply
  (81 s per line); factorising D adds nothing.
- **A structural reason for D (as M96's stratified Cramer rules).** Found, and it is small: for target g1^2 the
  intrinsic part of D is the order-jump locus of g1 on the g1 = 0 part of the fibres, C_V (the g1-edge sheet's
  rank drop, exact formula) and C_13; for g1^3 there is no intrinsic part off h s = 0 on the lines tested. Everything
  else in D is the support and the column order. There is no hidden piece-A locus to explain: E_inf = s^4 on h = 3.
- **A resultant against another exact certificate.** There is no other exact plane certificate for piece A; the
  h = 0 certificates (23824c47) are for another system.
- **The one-prime lift (I107).** Its open strata include the g1-edge at rank drop, whose projection is C_V. T1 says
  that the order of g1 there is 3 (E_3 = s^5 on h = 3, 5, mod p; heuristic for the plane). I hoped a g1^3 circuit
  could supply the characteristic-0 side there: residues of piece-A points lie on det M mod p = 0, and C_V would
  meet it in finitely many points. That fails: det M contains C_V for every circuit (T3). The circuits do not shorten
  the lift.

## 7. What a lane would deliver, the odds, the price

**What a lane could deliver.**
- At best: Theorem A0 over Q (piece A on D = 0 closed by K67 with det curves, plus the three stripped curves).
- Short of that, partial facts:
  - (AX0)(i) on C_V and on s = -h over Q (one-parameter certificates, cheap);
  - C_13 identified;
  - det degrees measured;
  - an exact gcd test on lines showing which det components all circuits share.

**What it would take.**
- Three g1^3 circuits from different order families, regular along C_V, with exact left relations over Q[h, s]
  (minutes each).
- Their det curves expanded mod p, at least about 1400 core-h each on the cluster (more if det is near its bound).
- Four resultants of degree at least 1.5e7.
- Exact local bounds at the corner and at infinity.
- Closure on C_V, C_13 and s = -h.

**Odds and price.**
- Odds about 10 % for Theorem A0 by this route. The main risks:
  - det's true degree;
  - further shared det components;
  - the high-multiplicity corner;
  - C_13 being non-rational.
- Price: thousands of cluster core-h and a lane of several sessions.

**The cheapest useful part** is the gate in `MISSION.md`: about 3-5 h locally, plus one cluster day if the user
wants the full degree of det.

## 8. Observations for other work

- **I107 (the lift).** The g1-edge rank-drop curve projects onto C_V: 32 h^5 + 32 h^3 + 48 h^2 s + 3 s = 0. On the
  lines h = 3, 5 mod 65521, g1^2 fails exactly on C_V and C_13 and g1^3 lies in the line ideal everywhere off s = 0:
  use theta = g1 with k = 3 there (T1 at order 3). The characteristic-0 side (T2) cannot come from a circuit, because
  det M contains C_V. C_13 is a second order-jump curve that X47's tables do not show. It is not the k3v3-unit part of
  the edge, which has no point on h = 3 off s = 0. Identify it before the lift relies on its g1-edge list.
- **6957894c (the fact).** D = det M has degree at least 2600 on h = 3 (not "up to 22997", which is a bound) and
  contains C_V, C_13 and s = -h. Its den has degree 1262.
- **K65 (supports).** A point lift for g1^(k+1) at a generic point gives g1 times the g1^k support, hence the same
  linear system and the same denominator: to pass an order jump, lift at a point of the jump locus. Column-order
  families share 8-17 degrees on a line; across families (degasc_rev with nat or degdesc) two g1^3 circuits share only
  s^8 (s + h). A circuit's den is 0.7 degrees per pivot row on a vertical line here (1262 for 1769).
- **The line s = -h** is in every circuit's den on h = 3 and h = 5, but in no eliminant E_k there. On it the
  (k3v3, g1)-free part h s^2 (h + s) of M48's Q vanishes. Unexplained.

## 9. Required reading

- `swarm/X47/theorem.md`: "Exact fallback line for piece A", "Generic two-parameter base in characteristic zero",
  "The finite g-edge" (grep the headings; read by section); `swarm/X47/REVIEW.md` verdicts 2, 7, 10.
- `knowledge/methods.md` K65, K67 (the plane closure, X38's scale), K84 (the g1-edge items).
- Facts: `swarm/sw facts show 6957894c`, `ea4faafd`, `d4dedf66`, `881d8f5d`.
- This file's Sec. 3 and `prior/README.txt` (the scripts are the starting tools).

## 10. Recommendation

**Do not launch a lane on I106 now.**
- As posed, the route is walled.
  - With target g1^2, the ideal forces C_V and C_13 into every circuit (Sec. 3, T1).
  - With target g1^3, the test passes only for den, which is not exact.
  - The exact det M shares C_V, C_13 and s = -h across circuits, and its degree is at least 2600 per line.
  - The exact closure would be K67 at seven or more times X38's largest size, plus curve stripping and a
    high-multiplicity corner. Odds about 10 %, price thousands of cluster core-h.
- The lift (I107) remains the cheaper route to Theorem A0 over Q. This check gives it two inputs (Sec. 8):
  - the order k = 3 at the g1-edge rank drop (C_V);
  - the second order-jump curve C_13.

**What the brief had to change against the question.**
- Target g1^3 instead of g1^2: g1^2 is walled by structure.
- det M instead of den: only det is exact.
- Two structural curves and a line to strip before any resultant test.
- A gate, written into `MISSION.md`, that measures what this check could not in an hour: det's true degree, the
  components shared by two g1^3 circuits' dets on a line, and C_13's equation. It closes the two rational curves
  over Q.

If the user still wants the curve route, launch that brief. It is a pipeline lane (Opus), cores 4-7, and it stops
after the gate unless the gate's numbers fall inside the stated bounds.
