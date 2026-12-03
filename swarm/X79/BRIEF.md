# X79: the exceptional tokamaks: does every analytic tokamak have an X18-regular point?

Brief by the brief writer (3 Dec). Problem from the user and the orchestrator: Q6 [f67de93b], X26's open item, as
X74's brief writer proposed it (`swarm/X74/BRIEF_NOTES.md`, option 1). The brief writer's first test moved the
starting point to the magnetic axis; see "What is known", last item.

## The problem

**The class T** (X26 `genericity.md` Sec. 1). Axisymmetric analytic Grad-Shafranov equilibria with a circular
magnetic axis at (R, z) = (R0, 0), built from analytic Cauchy data f(r) = psi(R0 + r, 0), g(r) = psi_z(R0 + r, 0)
and profiles P(psi), I(psi), with f(0) = f'(0) = g(0) = P(0) = 0, I0 = I(0) != 0, P1 = P'(0) != 0, and a definite
axis Hessian

    a = f''(0) = psi_RR,  b = g'(0) = psi_Rz,  d = psi_zz = -a - I0 I'(0) - R0^2 P1,   a > 0, ad - b^2 > 0.

Field B = (psi_z e_R + I(psi) e_phi - psi_R e_z)/R, pressure p = P(psi), profiles C(p) = P'(psi) I(psi),
D(p) = I'(psi). Every such equilibrium has compact nested flux tori around the axis.

**Regular and exceptional.** A member is *regular* if at some centre x satisfying X18's guards (H)
(dp, C, G = B.grad|B|^2 nonzero, dF ^ dG != 0) and some stage L the full one-system Jacobian has the regular rank
rank J_L(x) = n_L - (5L + 13) (X18's criterion (R_L); stage 9 is the first stage where it can hold). It is
*exceptional* if it has no regular point at any stage. E_all denotes the exceptional members.

**The question.** Is E_all empty? Equivalently in one direction: does any member of T carry a local non-Killing
element of V(B) = {v : div v = 0, (sym Dv) B = 0} (analytic or formal, at any centre)? Such a germ forces the member
into E_all (X25 `global_corollary.md` Theorem P); the converse is not known. The exceptional members are the only
places near a tokamak where a non-symmetric QS equilibrium could branch off.

## What is known (pointers; do not re-derive)

- **X18 Theorem 1** [795c032a] (`swarm/X18/theorem.md` Sec. 1): (R_L) at a symmetric jet satisfying (H) gives a jet
  neighbourhood in which every smooth or formal solution germ is Euclidean-symmetric. At every symmetric jet the
  nullity is at least 5L + 13 (the symmetric family lies in the kernel); at non-(H) jets this lower bound holds by the
  closure argument of `swarm/X74/REVIEW.md`, verdict 1.
- **Regular gives global** (X25 Theorem A, `global_corollary.md` Theorem G [bc834f11]; X26 Theorem C [2abeef12]): for a
  regular member, every analytic QS equilibrium whose jet at the regular centre is close and which has a compact
  regular pressure surface is axisymmetric on its whole domain. Theorem P: one regular centre excludes non-Killing
  V(B) germs at every centre, including the axis.
- **Genericity** (X26 Theorems A, B [26a5016c]; `genericity.md` Sec. 2-3, `axis_minor.md`): near the axis, points of
  the ray (R0, t), small t != 0, satisfy (H) automatically (genericity.md eq. (4)). E_all lies in a proper algebraic
  cylinder E113 = 0, built from the t^113 coefficient of one fixed 673-minor along that ray (Cauchy and profile data
  through degree 123). Not known: whether E_all meets T. The t-adic routine of `swarm/X26/axis_minor_valuation.py`
  (Schur complements over F_p[[t]]) is reusable.
- **Mode results** (X25 Theorems E-G, `swarm/X25/theorem.md`; X26 Theorem D, `axis_conditions.md`): a nonzero
  angular mode of V(B) that extends to the axis is fixed by its axis value (dim <= 2; n = +-1 Killing); an extra
  rotation-invariant mode extending to the axis forces up-down symmetry and a triangular recurrence on the radial
  Cauchy data; for Solov'ev psi = (R^2 - 1)^2 + c R^2 z^2, I = 1, every global mode containing the whole axis is
  Killing, for all c > 0 [fc7022a9]. Local non-periodic germs are not covered.
- **The magnetic axis is a good centre** (X74's first test, `swarm/X74/REVIEW.md` verdict 1, ACCEPTED (exact)): at
  Solov'ev c = 2 the stage-L Jacobian at the axis point itself has the regular nullity 5L + 13 (L = 9, 10, 11).
- **Brief writer's first test** (this lane's `brief/`; exact mod p, two primes, internally checked, unrefereed):
  - *Reduction to the axis.* If rank J_9(axis) = 673, the member is regular: the rank of J_9(x) is lower
    semicontinuous in the centre x, so it is >= 673 on the ray (R0, t) for small t, where (H) holds and the nullity is
    >= 58; there (R_9) holds. J_9(axis) depends polynomially on finitely many axis data: psi's Taylor coefficients at
    the axis through order 9 and profile coefficients through order about 6 (about 30 numbers; R0 = I0 = 1 by
    scaling). So "axis-regular" is an explicit open condition, much smaller than E113.
  - *Engine.* `brief/axis_seed.py` builds the axis jet of any member of T from (R0, f, g, I, P) mod p (Grad-Shafranov
    by Cauchy-Kowalevski in q = R^2, seed residual checked to be 0) and ranks X18's `linearize.jacobian` there.
  - *Strata* (`axis_strata.txt`, `axis_circular_stages.txt`): rank 673 at the axis for random generic data,
    up-down symmetric data, constant I, linear P, their combination, and Solov'ev c = 1/3, 1, 2, 5, 17/4. On the
    **round stratum a = d, b = 0** (round axis Hessian: zero elongation at the axis) the axis rank is 671 at L = 9
    (nullity 60), and the excess stays 2 at L = 10, 11 (nullity 65, 70), on every sample, Solov'ev c = 4 included.
    A rotated ellipse (a = d, b != 0) and near-round members have rank 673 (`axis_shape_check.txt`). X25's
    independent cleared assembler gives the same ranks (`axis_second_engine.txt`).
  - *Scans over all of F_10007* of one-parameter families (`axis_scan_*.txt`). Solov'ev c over all of F_p: rank 673
    except c = 0 (d = 0, outside T) and c = 4 (round). A generic line (b != 0, f''(0) over all of F_p): rank 673
    except at d = 0 (outside T); the points with a = 0 or ad = b^2 keep rank 673. An up-down symmetric line
    (b = 0, f''(0) over all of F_p): rank 673 except at d = 0 (672) and at its one round point (671). A drop
    component of codimension 1 would meet a random line in about one F_p-point on average, so these scans make one
    unlikely, not impossible.
  - *Near-axis grading* (`axis_lambda_orders.txt`): the zoom x = lambda X about the axis point is a symmetry of the
    system (C, D scale by lambda); the lambda-adic elementary divisors of the zoomed Jacobian show at which order the
    axis rank is decided (pivots of order k involve axis data of degree <= k). Generic members: 561, 85, 12, 8, 0, 3,
    2, 2 pivots at orders 0-7 (total 673); Solov'ev c = 2: 561, 85, 12, 8, 0, 2, 3, 2; round members: 561, 85, 5, 14,
    1, 1, ... stopping at 671. Roundness is visible at order 2, but the total is settled only at order 7, with
    sub-strata.
  - *The round stratum off the axis* (`circular_offaxis.txt`, `circular_ray_orders_c4.txt`): exact polynomial
    round members (Solov'ev c = 4; X26's family psi = (q - 1)^2 + (cq + d) z^2 + e H6 with a = d) have the regular
    rank 673 at off-axis points (1, 1/2), (1, 1/4), (1, 1/10) and others. Along the vertical ray (1, t) the
    elementary divisors over F_p[[t]] of the full cleared J_9 are: 671 pivots at order 0, none at order 1, the last
    2 at order t^2 (`circular_ray_orders_c4.txt`), also for round members without up-down symmetry
    (`round_odd_ray.txt`: Solov'ev c = 4 plus f [z (q - 1)^2 - (4/3) q z^3], f = 1, -5/3). So on the round stratum
    the question moves two orders off the axis, to a 2 x 2 block in the next axis data.

## What is wanted

- **Primary: prove that E_all does not meet T, or find a member of E_all in T.** A natural split, which the lane may
  replace:
  1. *Off the round stratum.* Prove that J_9 at the axis has rank 673 for every member of T with (a - d, b) != 0
     (or determine exactly where it drops). The measurements say the drop set is the round stratum; a proof needs
     a reason, not a minor in 30 variables: for example a filtration of the axis Jacobian (near-axis weights) in which
     the rank is decided by low-order data. Exact over Q for all data, with any guards stated.
  2. *On the round stratum.* Move off the axis: the t-adic elementary divisors of J_9 along rays from the axis, as
     functions of the next axis data. Find the condition under which the two extra kernel directions survive, and
     classify what survives.
  3. *What survives:* decide it, by a regular point at some stage and centre, or by an actual non-Killing V(B) germ
     (which proves exceptionality, Theorem P), or by a proof that the criterion fails everywhere.
- **What we learn if it works.** No analytic tokamak in T is exceptional. With X26 Theorem C: every analytic QS
  equilibrium with a compact regular pressure surface whose jet near the axis of any tokamak is close enough to the
  tokamak's is axisymmetric; with Theorem P: no tokamak carries a non-Killing V(B) germ anywhere, so no analytic
  family of non-symmetric QS equilibria starts at a tokamak. Q6's tokamak item closes. A counterexample could then
  still live (i) at finite distance from every tokamak (the neighbourhoods are not quantified), (ii) among smooth,
  non-analytic equilibria near a tokamak, (iii) near axisymmetric equilibria outside T: I0 = 0, P1 = 0 (flat pressure
  at the axis), a degenerate or hyperbolic axis. `result.md` states this set explicitly as it stands after the lane.
- **If it fails.** Give the surviving data explicitly: an algebraic family of axis data (with its real points in the
  elliptic region) on which the criterion fails at every stage and centre you tested, and what is known about V(B)
  germs there. An explicit exceptional tokamak would be the first concrete place with pressure and nested tori where
  a branch could start.

## Angle

From the orchestrator (X74's option 1), with the brief writer's addition: start at the magnetic axis, where the
criterion depends on finitely many data; the round stratum is where the work is. The route is yours. Prefer
statements uniform in the data to sampled data: a sample says nothing about isolated exceptional values.

## Setup

- Agent: Astra (Codex), maximum effort, in the repository (`swarm/ORCH/codex_lane.sh`). Rules: `rules/LANE.md`,
  `rules/COMMON.md`.
- Cores 0-3 (`swarm/sw run X79 ...`), memory 3 GB (`SW_MEM_GB=3`). Beside you: X78 on cores 12-15 (paused for the
  cluster); M138 (paused) on 4-7; M136 on 8-11 (until 14:59).
- Time limit: 4 hours from 14:39 on 3 Dec 2026.
- The cluster is available through `swarm/sw ask` (`rules/LANE.md`).

## Reading

`swarm/X26/theorem.md`, `genericity.md` Sec. 1-3, `axis_minor.md`, `axis_conditions.md` Sec. 1-2;
`swarm/X25/theorem.md` (Theorems A, B, E, G), `global_corollary.md` Sec. 1 and Theorem P; `swarm/X18/theorem.md` Sec. 1;
`swarm/X74/REVIEW.md` verdicts 1-2; this lane's `brief/` (scripts and outputs). Graph facts: [f67de93b], [795c032a],
[bc834f11], [2abeef12], [26a5016c], [fc7022a9].
