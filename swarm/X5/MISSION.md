# X5: class (b) MHS jets at chart stage 11: zero, positive infimum, or degeneration?

Codex lane (round 3, continued; continues M2, M9, M15). Protocol: `swarm/README.md`, all sections, with your ID X5.
Your cores are 12-15 (`swarm/sw run X5 ...` pins them). The machine has little free RAM: prefer jobs under 3 GB
(`SW_MEM_GB` at most 6); single runs at most 3 h.

## Why this is the central question

By M8 (refereed), class (b) is the whole non-symmetric problem: a quasisymmetric MHS equilibrium (grad p != 0,
C = u.B a non-zero flux function) without Euclidean symmetry is a class-(b) solution, and every chart jet of stage
>= 9 is a class-(b) jet (M9). If class-(b) jets end at a finite chart stage, there is no non-symmetric solution even
locally (a strong nonexistence statement); if they continue to all orders, that is the first formal evidence for
existence.

## What is known (read `swarm/M15/result.md`, `swarm/M15/NOTES.md`, `swarm/M9/result.md`, `swarm/M2/result.md`,
## and `swarm/ORCH/referee_round3.md` sections M2, M9, M15)

- Chart (p, b = |B|^2, s), one-system form, s-gauge, residual gauge fixed (M2's sfix layout). Stage N = all
  equations of level <= N; stage N is affine in the levels > N/2 (exact elimination). Exact counts (mod p, two primes,
  reproduced by the referee with `pcount.py`): conditions on the 6-jet 15, 25, 32, 45, 64, 91 at stages 7-12; stage
  11 adds 19 conditions on the class-(b) family pi_6(Z_10) (locally 6-dim, 8 free with C0, |u0|), stage 12 adds 27.
- M15's search (exact fiber elimination, nonlinear only on the 8-dim base, trust-region Gauss-Newton, then Newton with
  a finite-difference Hessian): on six branches (M2, b1, b2, A, B, C) the stage-11 residual fell 1.3-16-fold along
  long curved valleys without converging; at b1 the Hessian is indefinite at every step and the residual kept falling
  (6.4e-5 -> 3.9e-5 in 12 steps) at a fixed radius of convergence (~.2); on A and M2 the jets degenerate (radius
  shrinks) along the valley. Each Newton step cost ~4 min with finite differences. No zero, no positive minimum.
- Invariants of the slice: C0/|u0| and e_s(0)/|u0|^4. In free runs C0 drifts slowly (A: .30 -> .23).

## Tasks

1. **Exact derivatives.** Replace M15's finite-difference Hessian by exact second derivatives (jax is available in
   `.venv`; or exact forward-mode on M15's affine structure). Validate against M15's projected gradient and its
   finite-difference Hessian on a branch point. Aim: Newton steps in well under a minute.
2. **Follow the valleys** from M15's endpoints (`swarm/M15/runs/*.npy`, e.g. `nt_b1.npy`) with a second-order method
   (trust-region Newton with negative-curvature steps, or a valley-following continuation), and track along the way:
   the stage-11 residual, a scale-free degeneration measure (radius of convergence of the jet, conditioning of the
   stage-10 constraints, beta0 = B.grad b, C0, |u0|, the strain of u), and distance from the symmetric locus.
3. **Decide which of three outcomes holds**, with evidence: (a) a zero: a non-symmetric stage-11 jet (then verify it in
   high precision, mpmath 40+ digits on the final Newton correction, and push to stage 12); (b) a positive infimum on
   every branch (a genuine local minimum with positive-definite Hessian and positive value, robust to rho rescaling);
   (c) the residual goes to zero only along degenerating jets (radius of convergence -> 0, or a constraint becoming
   singular): say exactly which degeneration, because that would be the structural reason class (b) ends.
4. Explore new branches, varying C0/|u0| and e_s(0)/|u0|^4, if the old ones are inconclusive.

## Output

`swarm/X5/NOTES.md` (status line at the top), scripts and logs in `swarm/X5/`, and at the end `swarm/X5/result.md` with
each claim's evidence level (exact / high precision / float64 with gaps / heuristic) and what remains open. Import
M15's, M9's and M2's code by path (`sys.path.insert`); do not edit their directories.
