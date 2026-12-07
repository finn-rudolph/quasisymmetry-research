STATUS 07:00 | now: target graph + trust base; modular-guard measurement on M152 alt-2 | since last: read target docs, library survey back (sub-agent) | next: write scoping.tex, graph.py/graph.json
# M153 notes

(Scoping a formalization of the proof of (N); brief `swarm/M153/BRIEF.md`.)

## Done (evidence level, file)

- Read: M147 composition.tex, node map + dictionary, proof map Secs 0-5, M152 lemma/FORMAT/result, X89 proof +
  REVIEW cert table, M145 hierarchy (H), (H'), X88 proof Secs 3, 5, M148 result Sec 0 + REVIEW, graph facts of the
  surface/curve nodes.
- Library survey (sub-agent, web, mathlib master e4b540f, 2026-12-07): summary kept in scoping doc Sec. 2.
  Present: Nullstellensatz/Jacobson, Noether normalization, resultant (+ eq_zero_iff, Bezout), Weierstrass prep.,
  Hensel, Chevalley extension (LocalSubring.exists_le_valuationSubring), unique extension of derivations to finite
  ext. in char 0 (Differential.uniqueDifferentialAlgebraFiniteDimensional), Scheme.ord, ZMT, Proj proper, IFT
  (analytic), identity theorem, Picard-Lindelof + uniqueness. Missing: harmonic => analytic on R^3, analytic ODE
  solutions, curves (Frenet), tube coordinates, Puiseux/Newton polygon, Hilbert-Serre, dim = trdeg, places of
  function fields / smooth projective curve model, differential ideals, Groebner (outside mathlib: WuProver),
  reflective big-polynomial checking (no scaling data; a few-hundred-KB certificate broke kernel reduction,
  only native_decide worked: Zulip Jan 2026).
- Sub-agents (read-only) classifying machine steps: surface half; curve half + X88/M148. Pending.
- `modchain.py` (exact, internally checked): M152 alt-2, branch q != 0, last closing from data mod p only.
  B_k = RV_k/q^j have 192/322/480 terms, 2/5/10 KB. Rbar = Res_U mod p in 0.1 s. BUT the formal Sylvester bounds
  are NOT attained: deg 413 vs bound 445, order at 0: 5 vs bound 2 (and 516 vs 554, 7 vs 3). So the naive guard
  fails; a sound modular closing needs the true extreme coefficients (exact top/bottom coefficients, or CRT with a
  Hadamard bound). Exact run (--exact) for comparison: running.

## Ideas / decisions so far

- Top layer without analyticity: prime ideal via Noetherian subarc stabilization (I_{A'} maximal among subarcs is
  prime); global constancy via ODE uniqueness at the stationary point P* (zero of D) instead of analytic
  continuation; Q identically 0 on all of Gamma handled by (C6) on overlapping arcs. Then (N) needs only C^k fields
  (k ~ 8); C^2 => C^infty is Weyl's lemma (missing on R^3). Theorem 1 (iii) (Killing) still needs analyticity but
  (N) does not.
- Ellipticity without psi: Hess psi_p = symmetric derivative of the 1-form B x u at p (closed form, zero on Gamma).
- Scope: rows form (Phi-free) of (T); dominance by M148 (ACCEPTED, M152 certs exist); four genuine rows from the
  PDE + identity (16) at degree 3 so that 8-row certificates are reused.
