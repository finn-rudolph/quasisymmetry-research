# M24: close the stellarator-symmetric vacuum case (after M22 and X29)

Claude lane (Fable, maximum effort). Protocol: `swarm/README.md`, all sections, with your ID M24. Your cores are 16-19
(`swarm/sw run M24 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 16-19` and a `timeout`).
Memory: SW_MEM_GB at most 3. **Large computations go to the MIT cluster**: put a standalone job in `swarm/M24/cluster/`
(msolve inputs, or generator commands that run from a clean checkout of branch swarm with python-flint/sympy/numpy and
print `EXPORTED <file>`; see `swarm/M22/cluster/README.md` for the format that works) with a README saying what each
outcome means, and post an ASK line on the bulletin. The orchestrator submits them (16-32 cores, 96-380 GB, minutes to
hours) and posts results in `swarm/ORCH/cluster/JOBS.md` and on the bulletin.

## Where things stand

Read `swarm/ORCH/referee_round3.md` sections X27, X29 (both entries), M22, M21, X15; then M22 completely (`result.md`,
`theorem.md`, `NOTES.md`, `cluster/README.md`), X29's `result.md` and `theorem.md`, X27's `degenerate_geometry.md`.

For an analytic stellarator-symmetric vacuum QS field (nested tori about a regular closed axis, |B| varying on them),
the route to "B is symmetric" now rests on three finite algebraic statements at points of a symmetry line l:
- (P) pointwise (X29): no invariant stage-11 jet with non-zero strain s and W != 0. Exact over Q at one second jet;
  mod p on 7 slices and a whole line; two-parameter models running on the cluster.
- (B) base case (M22): zero strain along l forces the quadratic part of u to vanish at invariant stage 9. Exact over Q on
  5 second jets with a = 0; mod p on 54; parametric runs (h, a, (h, omega), (a, h, omega) free; two primes) on the
  cluster. With M22's Lemma 1 (proved) this gives: zero strain along l => u Killing => B symmetric.
- (R) the dG = 0 alternative (M22): W = 0 along l with non-zero strain only on the helical hypersurface a h^2 = k(r - h)
  (exact family, G = 0). Exact over Q on 40 second jets; on the cluster, the whole (h, r)-plane at a = k = t = 1 has only
  complex exceptional points (4h^2 + 1 = 0). Needs all stages L, so a structural argument.

## Task

1. Assemble the theorem: state precisely "(P) + (B) + (R) => every analytic stellarator-symmetric vacuum QS field with
   nested tori about a regular closed axis and |B| varying on them is symmetric", with every hypothesis (analyticity,
   regular axis, nested tori, which symmetry lines, how the cases F' = 0, a = 0, h = 0, pivot loci are covered), and
   prove the implication completely. Find and close any gap (e.g. points of the line where a hypothesis fails only on a
   discrete set; the axis crossing; the real versus complex exceptional loci).
2. (R) for all L: a structural proof (an ODE / induction along the line in the spirit of M22's Lemma 1, the strain-linear
   form of the conditions, M21's Lemma A), or the exact obstruction.
3. (B) for all real zero-strain second jets: combine the cluster results (ask for missing pivot loci and the second
   prime), and look for a structural or parametric characteristic-zero argument (B(9) is linear-algebraic in the Killing
   2-jet once the line conditions are imposed?).
4. (P): read X29's evidence; if a structural shortcut exists (strain linearity), pursue it; otherwise specify the
   cluster jobs that would finish the parametric sweep.
5. Pressure, as time allows: carry Lemma 1 and Proposition 2 to equilibria with pressure (the non-symmetry guard is the
   strain of u/a(p), X18 / X24); a Codex lane (X32) does the pointwise pressure jets; read its bulletin lines.

Evidence standards as in the README. Write `swarm/M24/NOTES.md` (status line at top), `swarm/M24/theorem.md`,
`swarm/M24/result.md` with each claim's evidence level. Finite jets are not fields: say so.
