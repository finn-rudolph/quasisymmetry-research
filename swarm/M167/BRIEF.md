# Lane M167: Lean pilot P1, kernel cost of large polynomial identities

**Rules:** `rules/LANE.md`; for Lean, `lean/README.md` (Running Lean, Forbidden). This is a measurement lane, not a
statement or proof lane: you prove no theorem of the project and write nothing into `lean/`.

## The question

Can the Lean kernel check polynomial identities with 10^2 to 10^5 terms, by reflection, in acceptable time and
memory? How does that compare with `native_decide`, and with Mathlib's `ring`?

The answer decides the route for the certificate layer of the formal proof of (N): about 55 machine steps, of which
about 30 are polynomial identities with stored data, plus deterministic recomputations (row derivations) with
intermediate polynomials of 10^4 to 10^5 terms (`rounds/R19/strategy/strategy.tex` l. 329-333). If the kernel can do it, the certificates are kernel-checked with
the three standard axioms. Otherwise they go through `native_decide` (`Lean.ofReduceBool`: the compiler, the C
toolchain and GMP join the trust base) or to Isabelle.
- `swarm/M153/scoping.tex`: §"Routes for each kind of recomputation", items 1 and 2 (the sizes, and why `ring` and
  `linear_combination` are not expected to scale); §"Pilot measurements for a follow-up with a toolchain" (P1, the
  original proposal, with the libraries `WuProver/MonomialOrderedPolynomial` and `CompPoly`).
- `swarm/M153/REVIEW.md` l. 264 ("the binding unknown for the certificate layer") and Next steps 2.
- `rounds/R19/strategy/strategy.tex` l. 126-127 (what follows if P1 fails) and FU2 (l. 450-455).

## The inputs, from small to large

1. **M152's static certificate** `swarm/M152/cert/static_M148_prop2.json` (2.9 KB): the identity
   64t²T₅ − 384T₃ = −8m⁵t³cd(c+d) with two stored cofactors, in M152's format (`swarm/M152/FORMAT.md`; its checker
   `swarm/M152/check.py` passes it, `swarm/M152/check_all.txt` l. 74; `swarm/M152/result.md` l. 82). It is a real
   certificate of the target layer, on a static chart (u, v replaced by s, m).
2. **Theorem A's four identities** (`swarm/M163/lane/result.md`, §Theorem A, l. 52-73; the coefficients τ₁..τ₄ at l. 64-66):
   R₄..R₇ as combinations of R₀..R₃, DR₁, DR₂, as Laurent polynomials over ℚ in the seven chart variables and the 14
   constants. R₄..R₇ have 9382, 8720, 9409, 9443 terms (`swarm/M146/attach/rows/README.md`). M163 checked them exactly
   (`swarm/M163/lane/work/syzygy_explicit.py`, coefficients in `work/syzygy_coeffs.txt`) and at random points
   (`work/syzygy_pointwise_laurent.py`). Each identity needs DR₁ and DR₂: either computed in Lean from R₁, R₂ and the
   derivation D, or stored as data. Measure both, since computing D in the kernel is the "deterministic
   recomputation" case.
3. **R₇ in chart form against its jet form** (`R7_H40`, 9443 terms in `rows_chart.txt`; the jet form in
   `rows_jet.txt`, with the jets r₂..r₆, s₂..s₆ substituted through r_{j+1} = Dr_j + u·r_j,
   s_{j+1} = Ds_j + v·s_j, r₂ = A + η, s₂ = A − η: `statements/N_proof_nodes.md` §4, "Jets"). This is the larger
   recomputation: repeated D, then substitution, then comparison.
4. Optional, if time is left: **M145's relations (16) at degree 3** (`swarm/M145/hierarchy.md` l. 176-195; checker
   `swarm/M145/hierarchy_check.py`, output `hierarchy_check.txt`). They live in the source-row ring, not the chart.

The row data are in `swarm/M146/attach/rows/` (sha256 of `rows_chart.txt`:
481d57c755ffbd508d0554a00a93cf348301452b2a494715463c305a978a723d; `field.txt` gives D_t..D_e and A; conventions
and names in its `README.md`; `laurent.py` parses, evaluates, applies D and substitutes, in plain Python).
Lane X91 (worktree `~/Code/mhd_wt/X91`, not merged) has written R₀..R₃ and D as Lean data: read its `lean/gen/`,
`lean/QS/Data/` and `swarm/X91/result.md` for the costs it met when elaborating them. Reuse its generator where it
fits, by copying into your directory; if X91 left no usable data, generate your own from the source files.

## What to measure

For each input and each method, time and peak memory, split where possible into elaboration of the data, kernel
checking and `.olean` writing (`set_option profiler true`, `/usr/bin/time -v` through `lake env`):
- **kernel reflection:** a computable sparse polynomial type (Laurent exponents for t, c, d; integer or rational
  coefficients) with a normalizer and a Boolean checker, decided by the kernel (`decide +kernel` or equivalent).
  First try the two libraries M153 names, in a separate project outside the repository (at most 30 minutes: do they
  build against Lean v4.36.0 and Mathlib v4.36.0?); otherwise write a minimal checker yourself. A soundness proof
  (checker true implies the identity in `MvPolynomial`) is not part of the pilot: say what it would take, or whether
  a library provides it;
- **`native_decide`** on the same checker;
- **`ring` or `linear_combination`**, only up to the size where it stops being practical.

Every passing check gets a **negative control**: the same identity with one coefficient changed must fail. A timing
of a checker that cannot fail is worthless. `#print axioms` for each method.

Climb the sizes 10², 10³, 10⁴ (truncations or sub-identities of the inputs, as you choose; say how each was made),
and 10⁵ for an identity you construct if 10⁴ passes.

## Where to run

- Pilot files live in `swarm/M167/pilot/`, never in `lean/QS/` (`native_decide` is forbidden there; here it is
  allowed, since the comparison is the pilot's purpose). Run them with
  `swarm/sw lean M167 lake lean ../swarm/M167/pilot/<file>.lean` from the repository root (paths relative to `lean/`),
  importing only Mathlib modules.
- Workstation: cores 8-11, `SW_MEM_GB` up to 6, `SW_TIMEOUT` up to 3600.
- Cluster: allowed, through requests (`rules/LANE.md`, Cluster), for runs above 6 GB or an hour, e.g. the 10⁵ case.
  Lean v4.36.0 with Mathlib v4.36.0 is being installed in the cluster home (`swarm/ORCH/HOWTO.md`, Lean, Cluster;
  the orchestrator confirms in your `INBOX.md`). Lean's C compiler does not run there (old glibc): elaboration and
  the kernel do; whether `native_decide` does there is part of what you find out. Write each request with the
  exact commands and files.

## Result

`swarm/M167/result.md`:
- one table: input, terms (each side and in all), method, time, peak memory, pass, control fails;
- the largest size each method reaches within 6 GB and one hour, and an extrapolation to the sizes of the
  certificate layer (M153 §Routes: M152's certificates 3-200 KB, row identities up to 10⁴ terms per row and 1.3 MB
  in all, recomputations with intermediate 10⁴ to 10⁵ terms);
- a recommendation among M153's three routes (kernel, `native_decide`, Isabelle), per kind of step;
- what a reusable library would need (data format, normalizer, soundness lemma), with an estimate.

**Setup:** Claude Opus, effort xhigh; repository, own directory `swarm/M167/`; cores 8-11; workstation memory up to
6 GB per run; cluster through requests; time limit 4 h from the start in your prompt.
