STATUS 07:13 | now: writing scoping.tex | since last: graph.py/json/dot/txt (63 nodes), modchain.txt (exact: guard bounds not attained; eval/CRT costs), both step-classification sub-agents back | next: scoping.tex, result.md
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

## 07:13
- modchain.txt (exact, final): exact R1, R2 over Z: deg 413/516, ord 5/7, 4678/5945-bit coefficients (43 s, 91 s);
  formal Sylvester bounds 445/554, 2/3 not attained. Sound routes: (A) stored eliminants (~0.6 MB) verified at D+1
  points (1001 integer determinants of order 47/52: ~39 s natively) then gcd mod p with exact guards; (B) CRT,
  115 + 142 primes (Hadamard 7077, 8794 bits), ~13 s natively, nothing stored.
- graph.py -> graph.json, graph.dot, graph.txt. Totals (restated): ~70k-167k Lean lines, library 22k-46k;
  as written (with L-SURF for b400eeac) 93k-233k. Estimates: 1-3 Lean lines per word of proof text (heuristic).
- Sub-agent findings to carry into the doc: proofs use raw rows (bridge dictionary needed); C8 and h_F=0 parts not
  needed for surfaces; clause F also used by 5(b) and C8 (correction to M152 lemma Sec. 6); [0e11e0c0] graph text:
  r=+-i is excluded by (iii), not by one-slope; 5(b3) analytic continuation is the one non-algebraic step;
  census 2198 GBs (nothing stored); parametric-exponent steps (M137 210 strata, indicial tables, weight intervals)
  are a format gap of M152; [8af2d63b] lives at Q=0 (outside U), uses PDE rows; d5aef20e not used by any leaf;
  (III) needs only one inclusion of (6) and R0's top form.
