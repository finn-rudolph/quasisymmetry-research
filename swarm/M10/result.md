# M10: the near-axis obstruction for nearly circular axes at fourth and fifth order; the vacuum case

Continues M3 (`swarm/M3/quadratic_form.md`). Same system: P2's truncated near-axis tower P_N (`swarm/P2/nae.py`,
Boozer coordinates, QS through order N-1), axisymmetric base z0, axis non-circularity eps in toroidal mode n,
Lyapunov-Schmidt obstruction o = Pi_coker(J_2n) R''[v,v]/2 on the bifurcation locus B_n. Everything here is numerical
linear algebra with clean rank gaps (kept singular values >= 1e-3 relative, dropped ones <= 1e-11), unless stated.
Code: `m10tools.py` (stellarator-symmetric restriction, bordered system, o), scripts named below; log in `NOTES.md`.

## Summary

1. **M3's seeds are stellarator symmetric up to gauge.** M3's P_5 seeds a and b re-solve in the stellarator-symmetric
   (SS) class to 3e-14, with constants unchanged to 3e-4. In the SS class the problem is real: B_2^SS has codimension 5 =
   QS cokernel + 1 in A_5^SS (dim 13, or 14 with p'(0) free). The full locus at these points is B_2^SS times the
   orbit of 8 explicit gauge symmetries times 3 odd directions supported on top-order data. M3's measured codimension 9
   (the count gives 10) is 5 even conditions plus an odd block of rank 4. It is an effect of the symmetric locus.
2. **Main result (fourth order, P_5, n = 2).** On B_2^SS the obstruction depends only on the first-order data:
   o = Phi(etabar, iota0, p'(0)) (with G0 = B0 = 1). D o vanishes to 1e-11 on every tangent direction of B_2^SS
   that fixes these three numbers (at 3 points, 2 seeds), and the order-2 and order-3 data are functions of them
   on B_2^SS. o has 4 components (the SS cokernel at mode 2n), so o = 0 is **4 equations in 3 unknowns**: zeros are
   not expected. This replaces the count of M3/P2, which expected a 10-dimensional zero set; it explains why no zero
   was found. Numerically |Phi| falls only toward iota0, p'(0) -> 0, where the fibres of B_2^SS blow up.
   M3's linear step of size 640 to o = 0 went through near-zero singular values that come from slight asymmetry
   and gauges; it was spurious.
3. **Third order (P_4)**, for comparison: o (1 component) depends on the data of order <= 2, which form a 5-dim
   image: zeros form hypersurfaces, as M3 found.
4. **Fifth order (P_6).** Data of order >= 2 control only 7 of the 9 SS bifurcation conditions (at P_5 they
   control all 5). So a P_6 bifurcation locus lies over at most a curve in (etabar, iota0, p'(0)), and the data of
   order 5 and 6 never enter. No P_6 seed was found. The SS homotopy from the P_5 seed reaches t = .61 at bounded
   data and then folds; M3's full-space homotopy stopped at .008. LM crawls at |F| = .037, and a scan with the
   first-order data held fixed has a valley with minimum .037. Even if B_6^SS exists (dimension <= 6, over a curve),
   o_6 has 8 components: by the corrected count a nearly circular axis does not survive fifth order (floor O(eps)
   without a seed, O(eps^2) with one).
5. **Vacuum.** No regular axisymmetric vacuum base exists in the tower. With I = p' = 0, G = G0 and beta = 0, the
   axisymmetric P_3 and P_4 solutions have iota0 = 0 (1e-18), as the sigma equation requires on a circle with
   I_2 = 0. The vacuum nearly-circular problem is therefore the corner iota0, p'(0) -> 0 of item 2, where Phi -> 0
   and the bifurcation data blow up: a singular perturbation with iota0 = O(eps^2). The Lyapunov-Schmidt results do
   not transfer. What remains of vacuum class (b) near a closed axis (M1) is the tower about a genuinely 3D axis.
   The count is balanced at third order (two axis functions against B20 = const and the third-order function) and
   overdetermined by 3 functions of phi at fourth order. Setup and suggested computation are in Section 5.

## 1. Stellarator-symmetric restriction and gauges (`m10tools.py`, `symseed.py`, `asymstep.py`, `gauge.py`)

Stellarator symmetry is (theta, phi) -> (-theta, -phi) with x_rf -> (x, -y, -z) in P2's rotating frame (rotation
by pi about the x axis). A coefficient's parity is the product of its theta parity (cos +, sin -), its phi parity,
and a field parity: x_rot +, y_rot -, z -, beta - (odd), B, G, I, iota, p' +. `SymNAE` fixes the odd coefficients
at 0. This removes every odd gauge.

| P_5, n = 2, p'(0) frozen                        | SS  | full | odd |
|-------------------------------------------------|-----|------|-----|
| dim A_5 (axisymmetric solutions)                | 13  | 28   | 15  |
| dim B_2 (bifurcation locus)                     | 8   | 19   | 11  |
| codim B_2                                       | 5   | 9    |     |

There are 8 gauge generators, all exact tangent vectors of A_5 (|J dz| ~ 1e-15) and all odd: z-translation,
rotation about z, phi -> phi + f1 psi + f2 psi^2 + f3 psi^3 (dbeta = -G f'), and
theta -> theta + g0 + g1 psi + g2 psi^2 (dbeta = -I g'). The odd part of T A_5 is these 8 plus 7 genuine
directions. The odd part of T B_2 is the 8 gauges plus 3 directions, mostly in x_5 and B_5. Steps along odd tangent
directions, projected back to 1e-14, keep dim T B_2 = 19. Beta_0 and the tangential part of x_2 at m = 0 are the
gauge phi -> phi + c psi, so raw odd coefficients are not a symmetry test.

## 2. Fourth order: o factors through the first-order data (`ohom.py`, `orank.py`, `odep.py`, `ogn.py`)

At SS seed a, |o| = .0963 (M3: .0956 in another gauge). The SS QS cokernel at mode 2n is 4 (rank gained by the
mode-2n B_k columns). Rank of D o restricted to T B_2^SS:

| p'(0)  | dim T B_2^SS | rank D o | singular values      | part of o outside range(D o) |
|--------|--------------|----------|----------------------|------------------------------|
| frozen | 8 (+1)       | 2        | .12, 6.4e-3 \| 1e-13 | .092 (4 points)              |
| free   | 9 (+1)       | 3        | .12, 1e-2, 3e-3 \| 1e-13 | 7.7e-3 (a), 1.2e-2 (b)   |

Order test (`odep.py`). Take the rank of the projection of T B_2^SS onto the base coefficients of order <= k, and
|D o| on the kernel of that projection:

| k | rank of the projection | \|D o on kernel\| / \|D o\| |
|---|------------------------|-----------------------------|
| 0 | 2                      | .39                         |
| 1 | 3                      | 1e-11                       |
| 2 | 3                      | 1e-12                       |
| 3 | 3                      | 1e-12                       |
| 4 | 5                      | 1e-12                       |
| 5 | 8                      | 1e-12                       |

The same holds at symmetrised seed b, and at an LM point with coefficients ~250 (where the kernel value is 2e-9,
the noise level). So o|B_2^SS = Phi(lambda) with lambda = (etabar, iota0, p'(0)), and Phi : R^3 -> R^4 has rank 3.
The image of o is locally a hypersurface, and o = 0 needs it to pass through the origin, which is not generic.

`ogn.py` minimises |o| along B_2^SS (Levenberg-Marquardt on the tangent space, projection to 1e-14):

| quantity     | start | end (it 16) |
|--------------|-------|-------------|
| \|o\|        | .096  | 6.7e-4      |
| iota0        | .216  | .042        |
| etabar       | -.70  | -.38        |
| p'(0)        | .143  | .023        |
| \|v\|        | 39    | 649         |
| max coeff.   | 5.7   | 269         |

This is the valley M3 found, with iota0 ~ etabar^2 at nearly fixed I_2. The sigma equation
iota0 (1 + etabar^4 R0^4) = 2 etabar^2 R0^2 G0 I_2 was checked at the seed. M3's own descent end (iota0 .045) is
not gauge-equivalent to an SS point: it left the symmetric class.

Third order (P_4), at M3's zero symmetrised: codim B^SS = 2 (full 4) and rank D o = 1. The kernel test gives .22 at
k = 1 and 3e-13 at k = 2. So o depends on data of order <= 2, with a 5-dim image, and its zero set is a hypersurface.

## 3. Fifth order (`p6seed.py`, `bifrank.py`, `p6lm.py`, `lamscan.py`)

`bifrank.py` takes a point of A_N^SS and the space W = range([J_g, b, J_B]) minus range(J_g) (dimension coker + 1).
It computes the rank of the conditions' derivative W^T d(J_n v)/dz0 on the directions that fix all data of
order <= k:

| k                 | -1 | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|-------------------|----|---|---|---|---|---|---|---|
| P_5 (5 conditions; dim A^SS 14) | 5 | 5 | 5 | 2 | 1 | 0 | 0 | |
| P_6 (9 conditions; dim A^SS 15) | 9 | 8 | 7 | 4 | 3 | 1 | 0 | 0 |

At P_6 two conditions fall on lambda. Attempts to find a seed:
- Homotopy F(w) - (1-t) F(w0): t = .05 ... .58 in 3-4 Newton iterations per step (|v| 31-41), then a fold at
  t = .6076.
- LM from the fold point: .0368, still creeping.
- LM from the padded seed: .128, still creeping.
- Scan at etabar = -.614 over iota0 .12-.40 and p'(0) 0-.30: floor .037-.41, minimum at (.25, .15).

Undecided whether B_6^SS is non-empty at regular data. It does not matter for survival: dim B_6^SS <= 6, and it
lies over a curve in lambda while o_6 has 8 components.

## 4. Consequences

- Nearly circular axis, fourth order: generically obstructed at O(eps^2). The obstruction is a function of three
  first-order numbers with four components. It tends to zero only in the degenerate corner iota0, p'(0) -> 0, where
  the bifurcation data diverge (|v| ~ iota0^-2, M3) and the eps-expansion's radius shrinks to zero.
- Fifth order: obstructed at O(eps^2) at the latest, by the corrected count; at O(eps) if B_6^SS is empty.
- The counts of P2/M3 overstated the freedom on B_n. Of its 19-20 dimensions, 8 are gauges and 3 are odd top-order
  data. Of the 8-9 symmetric ones only 3 (the first-order data) act on o, and at P_6 even those are cut to 1 by the
  bifurcation conditions.
- No SS seed at n = 3 near seed a's base (LM 1.43 -> .61 in 40 its, drifting to etabar -.35; `nseed.py`).
- Not shown: the factorisation for asymmetric bases (there the first-order data also include sigma: 4 parameters
  against 8 real components), for other modes n and other nfp, and an analytic reason for the factorisation (a
  natural guess is the order-triangular structure of J_n, whose diagonal blocks depend only on order <= 1 data).

## 5. Vacuum setup (M1: what survives of class (b) near a closed axis)

- Equations: P2's tower with I = 0, p' = 0, G = G0 (G_k = 0, k >= 1), beta = 0. Under these, E5 is void and E1
  reads Dx . x_r = 0. Weak QS equals Boozer QS here by M1's Lemma A.0 (u.B = c(psi~) with c(0) != 0 on a closed
  axis, normalised to 1). In `vacaxi.py` the constraints are a `fix` dict.
- No axisymmetric base: iota0 = 0 is forced (above), so there is no regular nearly-circular vacuum family. A vacuum
  axis with amplitude eps gets iota0 = O(eps^2) from torsion and the rotating ellipse, a degenerate (resonant)
  base. M3's slope descent at P_6 ended at such a base (iota0 = I_2 = p'(0) = 0, dim T 32 -> 46), and so does
  Phi -> 0 here.
- Genuinely 3D axis: unknowns are 2 axis functions plus constants (fewer than MHS: no I, p', G_k, beta). Function
  count: second order needs B20 = const (1), third order 1 more (balanced, isolated solutions possible), fourth
  order 3 more (overdetermined by 3 functions).
- Suggested decisive computation: P_4^vac with the axis free at nf = 5..9 from a second-order vacuum QS
  configuration with a non-planar axis, then the P_5^vac floor in resolved harmonics versus nf and versus a
  frozen axis amplitude, as P2 did for MHS (`swarm/P2/obs7.py`). Not run here.
