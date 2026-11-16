# M22: stellarator-symmetric vacuum QS fields: zero strain along the symmetry lines

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M22. Your cores are 12-15
(`swarm/sw run M22 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 12-15` and a `timeout`).
Memory: SW_MEM_GB at most 2 and no heavy elimination runs of your own: two Codex lanes (X29, X30) run exact algebra
alongside you and the machine has about 8 GB free. If you need a large exact computation, write the model to a file in
`swarm/M22/runs/`, describe it in NOTES.md and post an ASK line on the bulletin; the orchestrator will run it.

## Why

Practically all quasisymmetric designs are stellarator-symmetric. Each symmetry line (rotation by pi about a line
perpendicular to the magnetic axis) crosses the axis and every flux torus. The swarm's route to "no
stellarator-symmetric vacuum quasisymmetric field with nested tori and |B| varying on them" has two halves:

1. Pointwise (X29, Codex, running alongside you): at a point of a symmetry line, every real invariant vacuum
   stage-11 jet with dF ^ dG != 0 has zero strain S_u at its base point. X29 sweeps the five second-jet parameters
   (a, h, k, r, t), strain s = (r + t)/2. So far: one non-zero-strain second jet excluded exactly over Q, nine slices
   mod p, and every real s = 0 second jet carries symmetric (Killing-witness) germs, so s = 0 cannot be excluded
   pointwise.
2. Along the line (THIS lane): what remains after half 1 is a field whose witness u has S_u = 0 along every
   axis-crossing symmetry line (or, without X27's Morse hypothesis below, dG = 0 along it). Nobody has decided whether
   this can happen without u being Killing.

## Where things stand (read these)

- `swarm/X27/degenerate_geometry.md` (the core of your starting point), `swarm/X27/theorem.md`, `result.md`,
  `invariant_algebra.md`; referee notes `swarm/ORCH/referee_round3.md` sections M18, X27, X29, M21, X15, X17, X18.
  - Lemma A: at a regular closed axis, F = |B|^2 is constant on the axis, grad F = 2 F0 kappa != 0, so F is not
    constant along a symmetry line.
  - Lemma B: dG != 0 on the axis if the transverse Hessian Q of the witness flux psi is invertible (definite suffices).
    Then dF ^ dG != 0 on an interval of each symmetry line around the axis crossing.
  - Conditional corollary: with half 1 and invertible Q, S_u = 0 on each axis-crossing symmetry line (analyticity).
  - Section 3: zero strain on a line does not propagate by analyticity, parity and the bare witness equations alone
    (example chi = z, u = (4y^3, 0, 1), rank zero, not toroidal).
  - Lemma C: a Killing witness near the whole axis is incompatible with a definite Q in vacuum. So propagating S_u = 0
    from the line to an open set finishes the stellarator-symmetric vacuum case.
  - Local refinement: at a zero-strain axis point, definite Q forces omega_parallel != 0 (u . curl u != 0).
- X29 (`swarm/X29/NOTES.md`, `s0_point_theorem.md`, `s0_point_review.md`, `degenerate_analysis.md`, `theorem.md`): the
  s = 0 stratum, its Killing continuations, the rational smooth 19-dimensional stage-11 point on (1, 1, 1, 1, -1).
- M18 (`swarm/M18/theorem.md`, invariant counts), M21 (`swarm/M21/result.md`: Lemma A, the stage-L conditions are
  linear in the strain; Proposition C2; Corollary D, finite type on U off the umbilic locus: germs determined by their
  5-jet), X15 / X18 (rank criterion and tail effect: non-symmetry only in the top two levels does not count), X10
  (rank-one stratum excluded on nested QS tori), `swarm/ORCH/vacuum_U_background.md`.

## Task

Prove, under exact hypotheses: an analytic stellarator-symmetric vacuum QS field with nested flux tori about a regular
closed magnetic axis, |B| varying on the tori, whose witness has S_u = 0 along an axis-crossing symmetry line, has u
Killing (contradiction with Lemma C); or find the precise surviving structure. Possible routes (yours to choose):

1. Jets along the line. In X27's / X29's invariant normal form at a line point, impose S_u = 0 and its derivatives
   along the line up to the order the stage-L system sees, and decide by exact rank (python-flint, mod p at several
   primes, then Q) whether the invariant stage-L jets satisfying them are symmetric up to the tail. Symmetric at every
   finite order would give u Killing by analyticity. Check whether X29's 19-dimensional point on (1, 1, 1, 1, -1)
   contains non-symmetric directions with S_u = 0 along the line.
2. Finite type up to the line. Points near the line lie in U (G != 0 off the line, dF ^ dG != 0 near the axis
   crossing). Does M21's finite-type structure (Proposition C2's condition a Q kappa W0 != 0) extend to the line? If
   so, the 5-jet along the line obeys an ODE, and S_u = 0 along the line is a family of constraints on it.
3. A structural identity. The conditions are linear in the strain (M21 Lemma A); restricted to the line with
   S_u = 0, they may force the normal derivatives of S_u to vanish too (a unique-continuation statement for this
   overdetermined system, which is false for general elliptic systems but may hold here).
4. The dG = 0 alternative without X27's Morse hypothesis (Q singular at the axis: a degenerate elliptic axis such as
   psi ~ x^2 + y^4). Exclude it, reduce it to the zero-strain case, or describe it.

If the vacuum case closes, the pressure analogue (X27 `pressure_analysis.md`, M19's stage-12 counts) as far as time
allows.

Coordinate with X29 through the bulletin (`swarm/sw read M22`); do not redo its sweep. Write `swarm/M22/NOTES.md`
(status line at top), `swarm/M22/theorem.md` for proved statements, `swarm/M22/result.md` with each claim's evidence
level (exact over Q / exact mod p at several primes / numerical). Finite jets are not fields: say so.
