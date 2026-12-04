# X81: Q6 for tokamaks: the exceptional-direction-field system

Brief by the brief writer (4 Dec). Problem from the user and the orchestrator: the R16 strategy's P4
(`rounds/R16/STRATEGY.md`), X79's referee's Next steps 1-3 (`swarm/X79/REVIEW.md`), the open fact [cb872ec6].

## The problem

**Class T** [54ffed61]: axisymmetric analytic Grad-Shafranov equilibria with a circular magnetic axis at (R0, 0),
R0 > 0, I0 = I(0) != 0, P1 = P'(0) != 0 and a definite axis Hessian; B = (psi_z e_R + I e_phi - psi_R e_z)/R. Write
s = int dpsi/I for the normalized flux. The field direction is (s_z, 1, -s_R) in (e_R, e_phi, e_z), and s obeys the
normalized Grad-Shafranov equation

    Delta_* s + U(s)(1 + |grad s|^2) + R^2 V(s) = 0,     U = I'(psi), V = P'(psi)/I(psi),

with Delta_* = d_RR - (1/R) d_R + d_zz. A member is exceptional iff it carries an actual analytic non-Killing germ of
V(B) = {v : div v = 0, (sym Dv) B = 0} at an ordinary centre (then at every ordinary centre), and E_all = E_15
[54ffed61, accepted in outline]. V(B) depends only on the direction of B, so this is a question about (s, U, V).

**The question** [cb872ec6]: does some (s, U, V) with an elliptic critical point of s, satisfying the class-T
conditions, carry a non-Killing V(B) germ? Call the conditions on (s, U, V) for such a germ the
exceptional-direction-field (ED) system. Three parts:

1. **(The lane.)** Write the ED system as explicit equations in s, U, V, find its structure (finite type or not, the
   order at which it closes, its solution families), and decide whether it has a solution with an elliptic critical
   point in class T.
2. **(Small.)** The straight-isotropic subfamily [5362666b]: the members whose s is divisible by (R - rho)^2 + z^2
   near the axis. They are the only CLAIM-level exception in the round-axis results [0f918f54, 8e514852].
3. **(Small.)** Screen Q6's other open seeds [f67de93b, Notes "Open"] for non-Killing V(B) germs.

## What is known

- **Finite type** [936d52e4, ACCEPTED]. At an ordinary centre (field-line curvature, trace-free transverse shear and
  Gamma nonzero) the germ space of V(B) has dimension <= 14 and is fixed by 3-jets. An exceptional member is one
  where the analytic connection on the bundle W_6 (rank <= 14) has a parallel subbundle of rank > 6
  (`swarm/X79/type/bound.md`; constant rank on an open set is essential: a pointwise plateau at the (1, 2) design
  member's axis is not the germ space). The strain form [96de3ac4] links this to X18's criterion.
- **Angular sectors.** The germ space at an ordinary centre is invariant under L_K, K = d_phi. So a non-Killing germ
  can be taken as v = e^{lambda phi}(a e_R + b e_phi + c e_z), with a, b, c functions of (R, z), when lambda is not
  0 or +-i, or as a Jordan chain with a Killing source when lambda is 0 or +-i (`swarm/X79/inverse/axis.md`,
  `modes/axis_spectrum.md`). The sector equations are four first-order linear equations in (a, b, c) on the
  meridional plane. They are linear in lambda, and their coefficients involve only s_R, s_z and 1/R (written out in
  the docstring of `brief/ed_tangent.py`). Where G (n.n) != 0 they close to a connection on the first jets
  (`swarm/X79/modes/continuation.md` Section 1). Measured at a regular point (brief writer, mod p): the bundle has
  rank 5. The solutions' first jets span 5, 4 and 2 dimensions at prolongation orders 3, 4 and 5, then 0 for generic
  lambda and 2 for lambda = 0 or +-i (the Killing fields) from order 6 (`brief/first_test.txt` (a)). In each sector the
  question is a two-dimensional problem with lambda as a single parameter, while the referee's formulation is a
  three-dimensional bundle of rank 14.
- **Known exceptional direction fields** (none in class T). X19's vacuum fields chi = C(phi + k arsinh(z/R)), i.e.
  s = -k sqrt(R^2 + z^2), with one lambda = 0 mode at k^2 = 1/11 and three at k^2 = 1 [4aa51ce0, 05e4f39e]. X20's
  hyperboloidal pressure field s = sqrt(4z^2 - 2R^2)/2, I constant, V = 3/(4 s^3), mode R e_R + R q e_phi - 2z e_z
  (lambda = 0). It is complete within that mode ansatz, and spherical flux surfaces carry no pressure [b5a948c8;
  `swarm/X20/pressure_exception.md` Sections 2, 5, 6]. Not exceptional: separable vacuum profiles and multipoles
  [e58c2c58], every positive Solov'ev tokamak [b7775a90], generic seeds (E113 != 0) [26a5016c].
- **At the axis (X79).** Above flux degree 7 the data of an exceptional member are fixed by finitely many scalars
  [8e514852 (c)]. The sectors that are already excluded, and those still open, are listed in [6d396765]. Open are
  the invariant-shear sector (lambda = 0, eight parameters; the universal system SHU1/2 ran out of memory at 348 GB),
  general lambda with a nonzero axis value, and the tilted rotational Jordan sector. TSC, JTR and ROR are two-prime
  CLAIM. Excess nullity at finitely many centres proves nothing [464b3852].
- **First test** (brief writer; mod p at two primes; unrefereed; `brief/first_test.txt` (c), (d)). The lambda = 0 ED
  system was linearized at the known solutions. The unknowns were the variations of s, of the mode, of U and V as
  functions of s, and of lambda. Its formal tangent space is finite and closes by order 12 (matrices up to 700 x 700,
  seconds each):
  - X20's hyperboloid: 5, which is the 3-dimensional lambda = 0 part of V(B) plus z-translation plus the additive
    constant in s. It is infinitesimally rigid.
  - X19, k^2 = 1: 7, which is the 5-dimensional lambda = 0 part of V(B) plus the same two. Also rigid.
  - X19, k^2 = 1/11: 9 = 3 + 2 + **4 first-order deformations that switch on both profiles** (current and pressure).
    They are fixed by U, U', V, V' at the centre, and all higher profile coefficients follow from these. Whether they
    integrate (second and higher order) is not known.
- **The subfamily** [5362666b] (brief writer, by hand, unchecked). In u, v = R - rho +- i z the normalized GS
  equation reads s_uv = F(u, v, s, s_u, s_v). Asking s to vanish on both lines u = 0 and v = 0 is a Goursat problem
  with zero data. It has exactly one analytic solution for each rho and each analytic profile pair (U, V). That
  solution is real and up-down symmetric, with axis Hessian -(U(0) + rho^2 V(0))/2 times the identity. So the
  subfamily exists and is large: it is parametrized by (rho, U, V) and has no free Cauchy data. The CLAIM is
  `swarm/X79/modes/continuation.md` Sections 2-4. On this subfamily the two-row test itself rests on those sections
  [0f918f54], so a two-row computation alone does not remove the CLAIM.
- **Tools.** `swarm/X79/review/core/vjet.py`, the referee's three-dimensional V_n(B) engine at a centre (stage 15 in
  5 s). `swarm/X79/axis/query.py`, the exact two-row test from rational Cauchy and profile data.
  `brief/ed_tangent.py` and `brief/ser2.py`, the meridional sector engine and the linearized ED system, mod p.
  Reproduce with `brief/run_first_test.sh` (1 min).

## What is wanted

1. The ED system for each sector (generic lambda; the Jordan chains at 0 and +-i), as explicit equations in
   (s, U, V, lambda); its structure; and the decision for class T. A complete decision for one sector is already
   worth having, above all for lambda = 0, which X79's axis computation could not finish. So is a classification
   near the known solutions. In particular: do the four profile directions at k^2 = 1/11 integrate to a family of
   exceptional fields with current and pressure? If they do, what is the family, and does it reach an elliptic
   critical point?
2. Remove the CLAIM on the subfamily: either a complete written proof of continuation Sections 2-4 (or of a weaker
   statement that is enough there), or a proof that every member of the subfamily is regular. A moving-centre minor
   with symbolic profile data, as X79 used for Solov'ev at c = 4a, is one way. Otherwise, say where it fails.
3. The screen of part 3, by sector, at symbolic lambda.

**If no member of T is exceptional:** every analytic tokamak of class T has X25/X26's finite-jet axisymmetry
neighbourhood, so no QS equilibrium branches off one. A counterexample can then still live at finite distance from
every tokamak (the neighbourhoods are not quantified), outside T (I0 = 0, P'(0) = 0, degenerate or hyperbolic axes),
or among smooth non-analytic fields. This is the same far-from-symmetry region that (AX), (AX0) and (AX_p) address.
The lane closes the near-tokamak door, not those questions.

**If one is found:** it is the first candidate branch point of a non-symmetric QS equilibrium, and its nonlinear
branching becomes the question. Every exceptional seed tested so far was obstructed at second order [906451f7,
b5a948c8].

**If the lane fails:** report where the ED system stops (sector, order, size). The strategy's test of failure is
whether the conditions close at an order a workstation can hold, or can be decided only on sampled members.

## Angle

X79's referee's Next steps 1-3 (`swarm/X79/REVIEW.md`). The referee states step 1 on the bundle W_6. The sector
reduction above is an equivalent two-dimensional form; which one to use is the lane's choice. Cartan-Kaehler and
completion to involution apply to either. Exact over Q where possible.

## Setup

In the repository. Astra (Codex), effort xhigh; cores 12-15, memory 2 GB; time limit 4 h from 4 Dec 08:40. The lane
has the cluster.
Beside you: the other R16 lanes on cores 0-11.

## Reading

- `swarm/X79/REVIEW.md`: verdicts 2, 4, 8, 10, 14 and the Next steps
- `swarm/X79/type/two_step.md`, `type/bound.md`; `modes/continuation.md` (Section 1; Sections 2-4 for part 2);
  `modes/axis_spectrum.md`; `inverse/axis.md` (the sector recurrences)
- `swarm/X20/pressure_exception.md` Sections 2, 5, 6; `swarm/X19/result.md` (the k^2 = 1/11 family)
- Graph: cb872ec6, 54ffed61, 936d52e4, 8e514852, 6d396765, 0f918f54, 5362666b, f67de93b
- `brief/first_test.txt`, `brief/ed_tangent.py`
