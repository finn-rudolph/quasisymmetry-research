Last updated 2026-12-09 by S5 (Claude Opus 5.5)

# The certificate inventory: what one data format and its checker must carry

Scope: the machine steps of the Lean route of `nodes.md` (minimal route at h_F ≠ 0, four rows). Off the route and
not listed: M137's 210 strata, the census of 2198 fibres (replaced by M164's elimination), the prime tree, X75's h_F = 0
files, M160's Lemma H''. Sources for the sizes: M153 `scoping.tex` §3.1-3.2 (classes I, Rev, Rel, M, H), round-18
strategy §1 (certificate table), M165 `n0.tex` l. 477-484 (C1-C8), M167 `result.md` and `REVIEW.md`, the files
themselves. A design is not proposed here; M169 (running since 12:21, `swarm/M169/BRIEF.md`) designs the format
and proves the checker sound, starting with kinds 1-4.

## Kinds

Ring notation: **O** = ℚ[t±,c±,d±,a,u,v,η] ⊗ ℚ[14 constants] (21 variables; inverse symbols ti, ci, di), the
constants symbolic unless said otherwise; **J** = ℚ[jets of K, K̄, g, ḡ, Q, Q̄; constants]; ℚ(…) a function field.

| # | kind | instances on the route (node: file, size) | ring, coefficients | generator in the repository | X91 | M167 |
|---|---|---|---|---|---|---|
| 1 | **data**: the field D and the rows | D (7 components, 4-142 terms), R_0..R_3 (768-9424 terms; 381 KB in Lean); R_4..R_7 (36 954 terms, about 0.9 MB) for Theorem A | O | `lean/gen/tstar4.py` from `swarm/M146/attach/rows/` (`field.txt`, `rows_chart.txt` 1.3 MB) | yes (`TermTable`, frozen; R_0..R_3) | yes (packed codes, own encoding) |
| 2 | **identity with stored cofactors**, Σ q_i X_i = target (0, 1 or a stored polynomial) | M163 Thm A (4 identities, 24 012 products for the first); M152 static certificates of dominance (7 files, 2.9-3.6 KB, 5d4db2d5); N = 0 syzygies C2 (27-79 terms, `M160/n0/lifts9.json` 10.6 KB, fa81b4a3); velocity boundary lifts (3 small vectors, beca9ab9); first-layer identities C7 (9 in t, c, d); 9229f3d5's corollary identities (M149, M160) | O; ℚ | `M163/lane/work/syzygy_explicit.py`; `M152/check.py` inputs; `M160/n0/state_ranks9.py`, `axis9.py`; `M149/lane/check_identities.py` | no checker | yes: `checkLin`, to 10^6 products (49 GB; 1.3·10^5 per theorem in 6 GB) |
| 3 | **derivatives in the checker**: D f from the stored field, charged derivatives Df + m(a−2c)f, D^k R_j for k ≤ 2 | DR_1, DR_2 (Thm A; 5.7 GB in one theorem, 3.1 GB in 3 chunks); rows 0-8 of N = 0 (C1: 768-25 894 terms per row) | O | `M160/n0/verify9.py`, `X89/generators.py` | no | yes (`derivP`), chunked |
| 4 | **chart identity "rows = jet rows with jets substituted"**, r_{j+1} = Dr_j + u r_j | R_j chart against jet form (R7: 14.9 GB in one theorem, 4.5 GB in 19); d25aee00 (the field solved from (L2), C3, W11) | O and the jets r_2..r_6, s_2..s_6 | `M146/attach/rows/laurent.py`; `X88/raw.py`; `M147/brief/first_test.py` | no | yes (`R7jet`, `R7jetC`) |
| 5 | **substitution steps**: pivot, define, exact division by units or by nonzero hypotheses, reduce (h ∣ f − r), keep, dilation by weighted homogeneity | every M152/M155 leaf; X84's spin and position certificates (414 B, 1 KB) | O and chart variables; ℚ | `M152/check.py`, `M155/check.py` (formats M152/1, M155/1) | no | no |
| 6 | **unit ideals and case splits with nonzero hypotheses**: f ≠ 0 as f·i_f − 1; split zero/nonzero, by factors; closing Σ a_i g_i = 1 with stored cofactors (no modular unit ideal: unsound) | M152/M155 closings; surfaces' bounded logs (3 unit ideals, lifts not stored: redesign); M164 `cert/G_cert.txt` (2 KB, 0e11e0c0) | O plus inverse symbols | as 5; `M164` | no | partly (`checkLin` with target 1; no hypotheses, no splits) |
| 7 | **resultants and gcds**: stored eliminant, checked as det Sylvester at deg+1 integer points; gcd mod p with leading and trailing coefficients as guards; exact degrees and orders stored | M152 alt. 2 (14 resultants, 3 gcds; the last eliminants of degree 413 and 516, 4678- and 5945-bit coefficients, 0.6 MB stored; 1001 determinants of order 47-52: M153 route A); surfaces (degree up to (151, 18), gcds over ℚ(B)); N = 0 C8 (two resultants of degree 12, gcd g²); 58f63063 (one); 90f798f4 and 5dc10038 (M153's nodes KIL, OS: 1357824, 81684, 398856092112) | ℤ[x, y] (2-3 variables), big integers | `M152/check.py` (recomputes with flint: not a stored certificate), `M153/modchain.py`, `X89/collision_certificate.py`, `X73/constant_curvature_certificate.py`, `X73/one_slope_certificate.py` | no | no (P2/P3 pilot pending: M167-b) |
| 8 | **integer determinants and ranks**: a nonzero minor mod one prime (sound lower bound); rank upper bounds by stored kernel vectors; small exact determinants | N = 0 C3 (orders 560, 161, 203 from 742×581, 336×161, 512×203; 2025-7934 bits), C4 (local ranks, 70 and 126 columns), C6 (3×3, det −90720); X88 (2 minors, bd5c8b3e); surfaces (9×9 minor, 3×3 determinants) | ℤ, 𝔽_p | `M160/n0/state_ranks9.py`, `state_minors9.json`; `X88/top.py`; `X89/collision_certificate.py` | no | no (M167-b) |
| 9 | **rank over a function field** | N = 0 C5: 35 columns, 8 rows, ranks 18, 25, 19, 18 over ℚ(t, c, d, profiles), two charts | ℚ(t, c, d, 13 constants) | `M160/n0/branch9.py`, `X89/branch_rank.py` | no | no; upper bounds need stored syzygies of unknown size, or a hand proof (X89 open question 1) |
| 10 | **truncated series at a place**: valuation, uniformizer, ramification, unknown coefficients, checked by substitution to a stated order (M152 Lemma C1; congruence charts, clause R; twisted jets, clause T) | M152 `curve_ii_full.json` (199 KB, c398917b alt. 2); M155 `cert/` (12 files, 1.6 MB, alt. 1 at h_F ≠ 0 and alt. 3); N = 0 C8 (Newton series to weight 45, 6 series of ≤ 75 terms); surfaces (series to degree 12); a5f03b8f (M152's congruence-chart pilot `dreg_a5f03b8f_first.json`, 4.9 KB) | O ⊗ ℚ[z, z^{-1}] or Puiseux in z^{1/e}; ℚ | `M152/check.py`, `M155/check.py` and their generators | no | no |
| 11 | **weighted leading forms** (static charts, clause S; `expect` against stored forms) | dominance (M148 via M152), surfaces (forms up to 2417 terms), velocity boundary top forms | O with weights | as 5 | no | no |
| 12 | **symbolic exponents**: first exponent ρ outside a semigroup (amplitude minors, rational-root tests; clause P); polyhedral cells with vertices, rays and a constant top group | M155's first-exponent charts; M158's fan (the curve case split at h_F ≠ 0; `fan/curve_cells.json` 576 KB, `refined_cells.json` 900 KB); 90f798f4's weight intervals | O with a symbol ρ; ℚ | `M155/check.py` (clause P); `M158/fan/curve_fan.py`, `decide2.py` | no | no; **no format exists for the fan** (M158 v9, S4 §4.3) |
| 13 | **factorization and irreducibility** | dominance (M148 `fam_bc` C4: irreducible by factorize) | ℚ[x] | M148 `lane/work/` | no | no (a product check is kind 2; irreducibility needs a certificate or a hand argument) |
| 14 | **dimension statements by Hilbert numerators and ideal equalities** | bd5c8b3e, beca9ab9 (3 ideal equalities, Hilbert polynomials 4n + 26, 4n + 30) | O | `X88/hilbert.py`, `boundary.py` (Singular) | no | no; restate with trdeg and places (M153 §5 items 5-6), then kinds 2, 6, 8 |
| 15 | **the hierarchy from the PDE** (Rev): the jets of χ, F, G, H, W through degree 4 (1521-12 639 terms), coefficient extraction (3795 terms), the rows of levels 3-5 | the bridge's discharge: 64f35a61, c0286807, 9229f3d5, d25aee00 | J (and ζ, ζ̄) | `M145/hierarchy_check.py` (28.8 KB, 18 s); M126 `lane/code/`; X73 `brief/export_L5.py` → `res_L45.json` (940 KB); M156 `count/jet_count.py` | no | no |
| 16 | **depth and order tables** (a finite scan of terms) | 0d40f6e8 (radial depths of the 24 rows), 80f59c90 (z-orders 10, 12, ∞) | O with a grading | `M162/review/depth_rows.py`, `M165/verify.py` | no | no (a scan is a computable Bool function over data, kind 1) |

Modular and sample steps (M153 class M) serve only as second engines on the route (M153 §3.2 item 8): the format
need not carry them, except "nonzero mod p" for integers (kind 8) and coprimality mod p with attained degree guards
(kind 7), which are sound.

## What X91's frozen format and M167's pilot each cover

- **X91** (`QS/Defs/TStarTerms.lean`, `QS/Data/TStar4.lean`): data only. A `TermTable` is a list of chunks of
  (ℤ coefficient, ℕ monomial) with one ℚ scale; a monomial is a bijective base-24 list of factors over the fixed
  alphabet t c d a u v e ti ci di and the 14 constants. `eval` substitutes into any ℚ-algebra (so `#eval` at
  rational points works, `QS/Tests/TStar4.lean`); `specialize` builds the `MvPolynomial` and `ChartRing` element at
  constants k. It covers kind 1 for D and R_0..R_3. No checker, no other variables (auxiliary, inverse symbols of
  hypotheses, uniformizer, jets), no cofactors or steps.
- **M167** (`swarm/M167/pilot/core_rec2.lean`, `sound_merge.lean`): a computable checker for the kernel. Sorted
  (ℤ coefficient, packed ℕ code) lists, 21 exponents in 8-bit fields, Laurent offset 16 for t, c, d, one integer
  denominator per identity, raw literals in chunks of 256 terms; merge, product, shift, ∂_x, D from a stored field,
  `checkLin`. It covers kinds 2, 3, 4 (and 1 in its own encoding), with chunked stored intermediates, measured to
  10^6 products with `[propext]` only. Missing: range checks on cofactors and every product factor (M167 REVIEW
  Errors 1, `ctl_carry`: a false identity accepted), the soundness proof (three parts written), a decoder into
  `ChartRing` and agreement with X91's encoding, more than 21 variables, kinds 5-16.

## Requirements: what the format must carry

1. **Polynomials over ℚ** in a declared variable list: the 7 chart variables (Laurent in t, c, d), the 14 constants
   symbolic or specialized, inverse symbols for nonzero hypotheses, auxiliary variables (`define`), a uniformizer and
   series unknowns, jet variables (kind 15), eliminant variables (kind 7). One denominator per polynomial or per
   identity. Exact degrees and orders stored where they act as guards (M153 REVIEW: support-based guards are unsound).
2. **Agreement with the frozen objects**: a theorem that the stored D and R_0..R_3 decode to X91's frozen
   `field k`, `row k j` (frozen files are not edited), and a decoder into `ChartRing` at every `k : Constants ℂ`, so
   an identity over ℚ[constants] specializes to every complex k.
3. **Provenance**: input files with sha256, generator and command, the node and leaf served (M152's header does this).
4. **Hypotheses and case splits**: nonzero conditions, the guards on constants (δ h_F ≠ 0, …), zero/nonzero and
   factor splits with checked exhaustiveness. M152's recorded-but-unchecked hand steps (`case_split`,
   `ramification`, `D_form`, `conclusion`) become Lean lemmas of the node, not format entries.
5. **The step kinds 2-13 and 16** above; kind 14 is restated away; kind 15 belongs to the hierarchy track and may get
   its own verified expansion instead.
6. **Soundness hooks**: range checks in the kernel for every polynomial that enters a product, shift or derivative
   (M167 REVIEW Errors 1); one soundness theorem per step kind, proved once (C1 first).
7. **Chunking**: stored partial results with summing identities, so that every theorem fits 3-5 GB (M167: about
   1.3·10^5 products per theorem in 6 GB; chunks cost 1.5-2× the time), and every file stays under 2 MB.
8. **Sizes to plan for**: rows of 10^4 terms, generators of 2.6·10^4 terms (N = 0 C1), 10^5-10^6 products per
   identity, eliminants of degree 516 with 6000-bit coefficients, integer matrices up to 742×581, about 3-5 MB of
   certificate data in all (M152, M155, M158, M160/M165, M164), plus 1.3 MB of rows.
9. **No trusted evaluation**: kernel reduction only (`native_decide` is forbidden unless the user allows it;
   M167 REVIEW verdict 5 on what it would trust).
