Last updated 2026-12-09 by the referee of M173 (Claude Opus 5.5, cores 4-7, at most 3 GB per run)

# M173 review: Lean pilot P2/P3, kernel cost of integer determinants and resultants

Scope: `swarm/M173/` at commit 7b5c3ea (`BRIEF.md`, `result.md`, `NOTES.md`, `INBOX.md`, `pilot/` with its logs,
`cluster/`), the lane's regenerable inputs in `scratch/M173/` (sha256 checked against `pilot/gen_sha256.txt`: all 26
match), the two p2_big cluster logs that have arrived (`rounds/R19/cluster_out/M173_p2_big/`, JOBS.md row of 18:10).
Context read: `rounds/R19/formalization_plan/certificates.md` (kinds 7, 8), M153 `scoping.tex` Sec. 3.2 and the
pilots, the frozen `lean/QS/Defs/CertPoly.lean`, `CertCheck.lean`, `CertBranchPoly.lean` and the frozen data in
`lean/QS/Data/`, `lean/README.md` (including the orchestrator's new bullet of commit 63c4f16), M152's
`cert/curve_ii_alt2.json` (the resultant steps), the Lean toolchain sources (`Init/Data/Hashable.lean`,
`Lean/Expr.lean`) and the kernel's C++ sources of v4.36.0 on GitHub (`src/kernel/type_checker.{h,cpp}`, `expr.{h,cpp}`,
`expr_maps.h`, `expr_eq_fn.cpp`), Mathlib's `RingTheory/Polynomial/Resultant/Basic.lean` and
`LinearAlgebra/Matrix/AbsoluteValue.lean`.

My scripts and logs: `swarm/M173/review/` (`run.sh`, `hash_min.py`, `hash_checksum.py`, `sylv_spread.py`,
`lint64.py`, `v2pairs.py`, `res_check.py`, `gcd_check.py`, `minor_check.py`, `logs/`). Generated Lean files go to
`scratch/M173R/` (not in git; regenerate with the scripts). Every Lean run: `swarm/M173/review/run.sh <file> <log>`,
i.e. `swarm/sw lean M173 lake env /usr/bin/time -v lean <file>` at `SW_MEM_GB=3`. Peaks in GB = 10^6 kB of
`time -v`, as the lane's.

**Headline.** The lane answers its question, and its numbers reproduce. M153's route A (the last closing of M152's
alt. 2) runs completely in the kernel in about 4.5 min, and N = 0 C3's order-560 minors run in 5 segments under 3 GB,
both in plain `decide +kernel`. I reran the decisive files (reproduced within 10 %), and checked the ground truth by
second and third engines: sympy rebuilds the B's from M152's pickle and agrees with the stored eliminants at all 1201
points; numpy agrees with the six minors' residues and with M160. The hash pitfall is real and correctly explained.
I confirmed it from the kernel's source and by an independent experiment that separates the hash from trailing zeros.
On M152's real Sylvester matrix, a same-shape matrix with spread low bits finishes in 11 s; the original hits the
heartbeat limit after 293 s.

One claim is wrong as stated, and it has already reached `lean/README.md`: "M169's `checkSum` is not affected." It
is not affected by colliding *codes* (the lane's test) or on today's frozen data. It *is* affected by colliding
*coefficients*. The frozen checker on A1 takes 167 s with every coefficient ×2^64, against 4.7 s with ×(2^64+k) of
the same size. With ×2^45 it takes 11.7 s, against 4.1 s. M152's alt-2 polynomials are of this kind: 15-62 % of their
coefficient products are 0 mod 2^64. Frozen checkers are never wrong because of this, but they can become slow.

## Verdicts

Reruns (the lane's own files, hash-checked; kernel = the profiler's `type checking took`):

| file | lane | referee rerun | log (`review/logs/`) |
|---|---|---|---|
| route A, Res_U(B_3P, B_34) at w = 1..534, one theorem per point | 123 s, wall 2:08, 0.58 GB | 119.9 s (sum of 534), wall 2:06, 0.60 GB, 534/534 pass, 0 errors | `rerun_P3E_3P_34_all0.txt` |
| route A, Res_U(B_3P, B_45) at w = 1..667 | 133 s, 2:24, 0.61 GB | 139.4 s, 2:31, 0.60 GB, 667/667 | `rerun_P3E_3P_45_all0.txt` |
| closing gcd mod 65521 (with control) | 11.9 s, 1.95 GB | 9.7 s, 1.93 GB, no axioms | `rerun_GCD_kernel_c.txt` |
| C3 minor 161, salted packed (pass, control) | 1.72 / 1.62 s, 0.95 GB | 1.75 / 1.78 s, 0.96 GB | `rerun_P2_minor161_135_kernelPkR_c.txt` |
| C3 minor 203, salted packed (pass, control) | 3.15 / 2.5 s, 1.19 GB | 2.85 / 2.59 s, 1.20 GB | `rerun_P2_minor203_135_kernelPkR_c.txt` |
| C3 minor 560 (1,3,5), 5 segments | 7.9+1.6+2.3+4.4+7.4 s, peak 2.93 GB | 6.9+1.9+2.9+4.0+7.8 = 23.4 s, peaks 2.94/1.08/1.46/1.85/2.85 GB | `rerun_P2SR_minor560_135_seg*.txt` |
| exact Bareiss on Syl(w = 1), order 47 | "> 272 s, then heartbeat timeout", 1.09 GB | 293 s, then `(deterministic) timeout at isDefEq, maximum number of heartbeats (200000)`, 1.09 GB | `rerun_diag2_full.txt` (its last lines are an unrelated `swarm/sw` syntax error: the file was being edited during my run) |

The regenerated files (my copy of `gen.py`, output to `scratch/M173R/gen/`) are byte-identical for the nine 560-segment
files. For route A, the gcd and the 161/203 files, only the inlined core differs, because the committed
`core_det.lean` has grown since those files were written (the old core is a strict subset). The data and the theorems
are identical (E6).

1. **The hash pitfall** (result.md §0 item 1, §4). *Statement:* the kernel's caches hash a `Nat` literal by its
   value mod 2^64. Many distinct literals that agree there make every cached term built from them collide, and
   reduction turns quadratic. **ACCEPTED** (exact source reading plus measurements).
   - *Source.* `instance : Hashable Nat := ⟨fun n => UInt64.ofNat n⟩` (`Init/Data/Hashable.lean` l. 15-16) and
     `.lit l => mkData (mixHash 3 (hash l))` (`Lean/Expr.lean` l. 513): both citations are right. The kernel's `mk_lit`
     calls the Lean-exported `lean_expr_mk_lit`, so kernel-made literals get this hash. `expr_map` (`expr_maps.h`) is
     an `unordered_map` keyed by `hash(e)`, which is the low 32 bits of the stored data word. Equality first compares
     hashes, then structure, then literal values.
   - *Which caches.* The caches are `m_whnf` (`reduce_nat` results are inserted, keyed by the unreduced term),
     `m_whnf_core`, `m_infer_type` and the def-eq success and failure sets. A bare literal is returned before any
     cache lookup, so the collisions are among *compound* terms that hold colliding literals in the same positions.
   - *Independent experiment* (`hash_min.py`; core Lean, none of the lane's code): Σ x_i·y over N literals of 128
     bits, four families with the same high 64 bits.

     | N | 2000 | 4000 | 8000 | 16000 |
     |---|---|---|---|---|
     | S (low 64 bits random) | 16 ms | 33 ms | 62 ms | 142 ms |
     | Z32 (low 32 bits zero) | 15 ms | 52 ms | 51 ms | 149 ms |
     | Z (low 64 bits zero) | 117 ms | 643 ms | 2.58 s | 12.1 s |
     | C (one odd constant in the low 64 bits) | 118 ms | 592 ms | 2.52 s | 11.9 s |

     So the cause is equal low 64 bits, not trailing zeros: C is as slow as Z, and Z32 is fast. The growth is
     quadratic, about 4.5× per doubling.
   - *Attribution on the real instance* (`sylv_spread.py`). M152's Syl_U(B_3P, B_34) at w = 1: 97 % of the nonzero
     Bareiss intermediates are 0 mod 2^64 (the lane says 98 %). The same matrix with every nonzero entry shifted by a
     random odd 64-bit number has the same order, zero pattern and sizes, and 0 % such intermediates. It runs through
     the lane's own `bareiss` in 5.1 + 6.1 s (two kernel passes), against 293 s and unfinished for the original.
   - *What is missing:* nothing for the mechanism. Its effect on *frozen* checkers needs the narrowing in verdict 2.

2. **"The frozen `checkSum` is not affected (measured)"** (result.md l. 189-197, 252-253; NOTES status line). The
   verdict is split.
   - **ACCEPTED** for colliding *codes*: A1 with M167's variable order runs 4.07 s, and with digits reversed (24
     low-64 classes) 4.44 s. I reran the frozen theorem's own call `checkSum QS.Cert.A1.a1` on the imported frozen
     data: 4.33 s (`hcs_frozen.txt`).
   - **ACCEPTED** for today's frozen data (`lint64.py`, `logs/lint64.txt`). Every coefficient in `lean/QS/Data/` is
     below 2^64, except 87 in `CertBranchExamples.lean`, which fall in 84 classes. No coefficient has 2-adic
     valuation ≥ 32. Codes of 2^64 or more fall in classes of at most 17.
   - **Rejected** as a general statement. `hash_checksum.py` runs the frozen checker itself (`import
     QS.Defs.CertCheck`) on A1 with every coefficient multiplied by S. The identity still holds, scaled by S².

     | S | kernel | peak |
     |---|---|---|
     | 1 | 4.22 s | 2.70 GB |
     | 2^45 + k, k odd, 41 bits (control) | 4.10 s | 2.66 GB |
     | 2^45 (inputs spread, every product 0 mod 2^64) | **11.7 s** | 2.71 GB |
     | 2^64 + k, k odd, 63 bits (control) | 4.67 s | 2.71 GB |
     | 2^64 (everything 0 mod 2^64) | **167 s** | 2.72 GB |

     The lane's own heuristic predicts this ("bites when the colliding literals are the operands of the cached
     arithmetic itself"): coefficients are exactly such operands. The frozen `CertBranch` checker uses the same
     `mulP`/`checkSum` and adds powers (`timesPower`, `pivotForm`), so the same holds for it (by mechanism; not run).
   - *Correct statement:* "M169's frozen `checkSum` is not affected by colliding codes, and today's frozen data are
     clean; it is affected by colliding coefficients: A1 with all coefficients ×2^64 takes 167 s instead of 4.7 s,
     ×2^45 takes 11.7 s instead of 4.1 s."

3. **Route A complete in the kernel** (result.md §0, §1 rows "P3, route A" and "kind 7, closing").
   - *Statement:* the checker `resAtE` returns `true` at every w = 1..534 for (B_3P, B_34, R1), with
     M = 2^12487 − 1, and at every w = 1..667 for (B_3P, B_45, R2), with M = 2^17807 − 1. `coprimeModP 65521 5 7 R1
     R2` returns `true`, and its control (R1, R1) returns `false`. No axioms.
   - **ACCEPTED as a kernel computation** (reproduced, table above). I parsed the theorem statements: one M per
     file, M = 2^K − 1, and the point lists are exactly 1..D+1 with D = 533 and 666.
   - *Ground truth by two further engines.* (a) `res_check.py` rebuilds B_3P, B_34, B_45 from
     `scratch/M152/nz_resV.pkl` with sympy, with my own parse, W0-power and q-power stripping and primitive part:
     they equal the lane's B's exactly. sympy's subresultant `resultant` equals the stored R_i(w) at **all** 1201
     points (`logs/res_check_all.txt`, 134 s), and the formal U-degrees are attained at every point. With
     deg R_i = 413, 516 ≤ D, this re-derives R_i = Res_U on its own. (b) `gcd_check.py`: sympy over GF(65521) gives
     gcd(S1, S2) = 1, with lc(S1) ≢ 0 and the dropped coefficients exactly 0.
   - *The algorithm against Mathlib:* the lemmas the lane names exist with these names and forms in the local
     Mathlib: `resultant_comm`, `resultant_C_mul_left`, `resultant_add_mul_left` (hyp. `p.natDegree + n ≤ m`),
     `resultant_succ_left_deg` (`(-1)^n * g.coeff n`, matching the loop's `C ← C (−1)^n b`),
     `resultant_C_zero_left/right`, `resultant_map_map`, and `Matrix.det_le` (`card! • x^card`). I found no
     Hadamard inequality in Mathlib.
   - *As a certificate of the mathematical step:* **accepted in outline**. Missing are the soundness proofs of
     `resAtE` and `coprimeModP`, the row-max degree lemma, `Nat.Prime 65521`, and a kernel check that the stored R
     has length at most D + 1 (E5). The statement itself was already exact (flint, M152/M153); the kernel adds an
     independent evaluation algorithm on the same B's.

4. **N = 0 C3's minors nonsingular mod 65521 in the kernel** (salted packed rows; 161 and 203 in one theorem, 560 in
   4 or 5 segments).
   - **ACCEPTED as a kernel computation.** I reran 161, 203 and the 5-segment 560 (1,3,5). The 4-segment runs of
     both directions are in the lane's logs; I did not rerun them, but they use the same functions.
   - `minor_check.py` (dense numpy elimination mod p, not flint) gives the six residues 11206, 1036, 4856, 30122,
     1885, 54693, equal to the JSONs and to M160's `verify9.txt`.
   - The segment chain holds. Each segment's `cpOut` equals the next segment's `cpIn` literal for literal, the step
     counts add up to 560 (25+35+55+92+353 and 51+64+92+353), and the `len` arguments are 560 minus the steps done.
   - I read the packed arithmetic. The slots stay in [0, 2p), v < 8p² < 2^35, vμ < 2^69 ≤ 2^72, Q < 2^19 fits in
     W − s = 23 bits, the Barrett error is below 1, and the salt column never pivots: no carries or borrows across
     slots.
   - *As a certificate:* accepted in outline. Missing are the soundness lemmas (digit lemmas in base 2^72, Barrett,
     row operations over 𝔽_p, `RingHom.map_det`), the minor built in the kernel from the stored rows, the
     checkpoints as one shared Lean term rather than textual copies in separate files, and files under 2 MB.

5. **Cost models and extrapolations** (§1 projections, §2). **CLAIM** (heuristic, labelled so by the lane), with
   one correction from the cluster.
   - The kind-8 model, 0.15 ms per row step × N²/2, fits the measurements (3.1 s at 203, 23.5 s at 560).
   - The kind-7 model, 0.3-0.42 ms per coefficient update, is measured on route A.
   - The **element-list** constants, 40 µs and 8 KB per update from random dense n ≤ 80, overestimate the real
     minors. The cluster (p2_big, Cluster result below) gives 25.5 s and 3.9 GB at 161, and 45.9 s and 7.1 GB at 203,
     against the predicted 55 s and 11 GB, and 110 s and 21 GB.
   - Corrected with fill.py's dense update counts (1.4e6, 2.8e6, 5.8e7): about 17 µs and 2.4 KB per update, so the
     order-560 element-list theorem needs about **140 GB and 16 min**, not 450 GB and 40 min. That is still out of the
     workstation's reach, so the conclusion (pack the rows) stands. Packing gains about 15× in time and 4-6× in
     memory on the real minors (cluster against workstation: different machines).

6. **The instance table: "Nothing in kinds 7 and 8 needs the cluster"** (§2). **CLAIM.** It is measured for the
   last closing of M152 alt. 2 and for C3. Elsewhere it has gaps:
   - *The other 12 resultants of M152 alt. 2.* These are `RVY3P = Res_V(R1_W12[0], Y3P)` and similar
     (`cert/curve_ii_alt2.json`, steps 44/nonzero/28-34). They eliminate V into ℤ[U, W0], so their eliminants are
     bivariate. "Eliminant at points w = 1..D+1" then becomes a grid of about (d_U+1)(d_W+1) points, or a nested
     check. "Each below the last one" has no support yet (E4).
   - *C8's "gcd g²".* A nontrivial gcd needs a stored factorization R_i = g²·S_i (kind 2) and then coprimality of
     the S_i. `coprimeModP` alone does not cover it.
   - *Surfaces.* D is unknown, and so is M's size; the estimate there is a guess.

7. **The stored forms for track C** (§3). **Accepted**, with these additions:
   - kind 7: a kernel check `length R ≤ D + 1` next to range checks (i)-(iii). Without it, D + 1 points do not
     determine a stored R of higher degree.
   - kind 7: forms for bivariate eliminants and for nontrivial gcds (verdict 6).
   - kind 7, optional: store eliminants primitive, with their content separate. R1 and R2 carry 2^913 and 2^1147 in
     every coefficient (`v2pairs.py`), so every one of their literals is 0 mod 2^64. The lane's checkers touch them
     only in Horner and one `mod p` pass, which is harmless; any checker that multiplies them is not.
   - kind 8: the soundness proof must treat the salt as an extra column, never pivoted.

   The rest I checked and agree with: Euclid mod M = 2^K − 1 with `gcd(F, M) = 1` instead of primality of M (the
   lane's caught 2^K + 1 failure shows why), one theorem per point or segment, Barrett with constants computed in
   the kernel, and no CRT or Bézout over ℚ.

8. **`native_decide` under 1 s everywhere.** **CLAIM** (the lane's own logs; not rerun; `native_decide` is forbidden
   in the project and the brief allowed it only as a comparison).

9. **Memory is per declaration** (4 points in one theorem cost 2× per point). **ACCEPTED**: it agrees with M167, and
   the kernel's caches live in the per-declaration `type_checker::state`. This is also why the hash pitfall's
   quadratic cost is per theorem, and why splitting into more theorems bounds it.

10. **M153's P2/P3 premises superseded; the Isabelle fallback for this layer is not needed.** **ACCEPTED** for
    P2/P3. M153's condition for the fallback ("if P1-P3 show that the Lean kernel cannot reach the sizes") does not
    occur. The soundness proofs remain to be written.

## Errors and overstatements

- **E1** `result.md` l. 189-197 (§4) and l. 252-253 ("For the user"); `NOTES.md` l. 1 (status: "the frozen checkSum is
  not affected"); and since commit 63c4f16, **`lean/README.md` l. 115**: "M169's `checkSum` is not affected".
  Correct statement: not affected by colliding codes (measured), and today's frozen data are clean (lint), but
  affected by colliding coefficients. A1 with every coefficient ×2^64 takes 167 s instead of 4.7 s, and ×2^45 takes
  11.7 s instead of 4.1 s (verdict 2).
- **E2** `result.md` l. 14, 67 and 203, and `NOTES.md` l. 25 cite `pilot/logs/diag2_full.txt` for "272 s, then
  heartbeat timeout, 1.09 GB". The committed log is a different run: SIGTERM (exit 143) after 205 s of CPU time, 0.99
  GB. The same holds for `P3_3P_34_w1n1p1_kernel_c.txt`: SIGTERM after 215 s. The claim itself reproduces (293 s, then
  the heartbeat error, 1.09 GB: `review/logs/rerun_diag2_full.txt`). Cite that log, or relog. The "98 %" comes from
  `scratch/M173/v2.py`, which is not in git; `review/sylv_spread.py` recomputes it (97 % of the nonzero
  intermediates).
- **E3** `result.md` l. 79 and `NOTES.md` l. 34: the element-list extrapolations (161: 55 s, 11 GB; 203: 110 s, 21 GB;
  560: about 40 min, 450 GB). Measured on the cluster: 25.5 s and 3.9 GB, and 45.9 s and 7.1 GB. The corrected
  extrapolation for 560 is about 140 GB and 16 min (verdict 5).
- **E4** `result.md` l. 97: "the other 12 resultants and 2 gcds ... each below the last one, in sum at most a few
  minutes". The earlier resultants are eliminations in V with bivariate eliminants (verdict 6), so the univariate
  cost model and stored form do not apply as written. Correct statement: "different shape (bivariate eliminants);
  cost and stored form open."
- **E5** `result.md` l. 121-124 (§3, kind 7, points implicit): the range check that the stored R has degree at most D
  (length ≤ D + 1) is missing. It holds here (414 ≤ 534, 517 ≤ 667).
- **E6** `pilot/gen_sha256.txt`: the sha256 of the P3E, GCD and PkR files are those of files generated with an earlier,
  shorter `core_det.lean`. The committed generator reproduces their data and theorems but not their hashes. Say so,
  or regenerate the list. The 560 segment files reproduce byte for byte.

## The hash pitfall: is it real, is it explained correctly, are frozen checkers affected?

- **Real:** yes (verdict 1). The same quadratic law appears in four independent settings: my `hash_min` families, the
  lane's Bareiss ×2^8, the real Sylvester matrix against its spread twin, and the frozen `checkSum` with scaled
  coefficients.
- **Explained correctly:** yes, in substance. Three refinements belong in any write-up:
  1. The kernel's maps key on 32 bits of `mixHash(3, n mod 2^64)`. Literals with equal low 64 bits always collide;
     the others collide only by chance (2^-32).
  2. Bare literals are not cached. Compound terms are, and so are `reduce_nat` results (keyed by the unreduced
     term). The cost is quadratic in the number of distinct colliding cached terms *per declaration*.
  3. The trigger is not "large powers of 2" as such: equal low 64 bits are enough (family C). Typical sources are
     values divisible by 2^64, including products of two values each divisible by 2^32, and packed rows whose low
     slot is constant.
- **Frozen checkers:** see verdict 2.
  - On today's frozen data, unaffected: the lint is clean, and A1 runs 4.3 s.
  - On data with colliding coefficients, affected: up to 36× in the A1 test.
  - M152's alt-2 data are such data. Coefficient valuations have medians 20/24/35 and maxima 51/62/83, and every
    coefficient of lc_U(B_45) is 0 mod 2^64. Between 15 % (B_3P×B_3P) and 62 % (B_45×B_45) of the coefficient
    products are 0 mod 2^64, and every coefficient of R1 and R2 is (`logs/v2pairs.txt`).
  - Any kind-2/5/6 certificate over these polynomials, through the frozen `checkSum` or `CertBranch`, should be linted
    and chunked. The extra cost grows like the square of the colliding products per theorem: about 7 s at 2.4·10^4
    in the ×2^45 test, about 160 s in the ×2^64 test.
  - Soundness is untouched: only time is at stake.
- **The README line** (now `lean/README.md` l. 112-115, commit 63c4f16). Keep it, and replace its last sentence with:
  "M169's `checkSum` is not affected by colliding codes, but it is by colliding coefficients (A1 with every
  coefficient ×2^64: 167 s instead of 4.7 s, `swarm/M173/REVIEW.md`); lint data with integers ≥ 2^64 or large powers
  of 2 (`swarm/M173/review/lint64.py`), and split such checks into more theorems." Also "multiples of a large power
  of 2" would be more exact as "numbers equal mod 2^64 (multiples of 2^64, products of two multiples of 2^32)".

## Cluster result: p2_big, jobs 32445041 and 32445044 (element lists, 161 and 203)

The other two jobs (unsalted packed 560) are still queued.
- *Input = generator output:* the sha256 of both files in `cluster/p2_big.sha256` (4cb9d64c…, 63036ad5…) equal the
  workstation files in `scratch/M173/gen/`, and those reproduce from `gen.py p2 … --control` (data and theorems; the
  inlined core as E6).
- *The code that ran:* the files are self-contained core Lean (the checker `nonsingModP` is inlined), run with
  `lake env lean` in the cluster's base project, Lean v4.36.0 (`swarm/ORCH/HOWTO.md`, Cluster). The checkout
  a6192952 does not matter. No restart.
- *The answer, read correctly:*
  - 161: exit 0, `type checking took 25.5s` (pass) and `25s` (control), "does not depend on any axioms", peak 3.94 GB.
  - 203: exit 0, 45.9 s and 45.1 s, no axioms, peak 7.08 GB. The sacct peaks (4.1, 7.9 GB) include the batch shell.
- *Meaning:* the element-list form passes on the real minors, at 2.2-3× less than the lane predicted (E3). The
  verdicts on packing and on 560 stand. Nothing in `result.md` depends on it, as the lane said.
- *For the remaining two jobs* (`P2_minor560_*_kernelPk_c`, sha256 60cca685…, ddce8af4…), read: exit, the two
  `type checking` lines, the peak. The lane expects 3-15 min and 3-6 GB, slowed by the hash pitfall in its unsalted
  form. They give the one-theorem cost of 560 and the salting gain at full size. If both pass, they confirm verdict
  4's form; if they fail, segments remain the form.

## Relation to the graph

- No fact changes status. The lane's results are infrastructure measurements and second computations of steps that
  are already exact.
- The last closing of M152 alt. 2 serves [c398917b] (alt. 2 "also exact in the canonical chart, M152"). The C3
  minors serve [fa81b4a3] (minors 560, 161, 203).
- Proposed evidence lines for the graph merge, optional:
  - for [fa81b4a3]: "[exact, kernel computation | ACCEPTED as a computation] M173: the six C3 minors are
    nonsingular mod 65521 by `decide +kernel` (salted packed elimination; 560 in 4-5 segments, ≤ 3.3 GB); residues
    equal M160's `verify9.txt` (referee: numpy). The checker's soundness proof is not written. Files
    `swarm/M173/result.md`, `swarm/M173/REVIEW.md`."
  - for [c398917b]: "[exact, kernel computation | ACCEPTED as a computation] M173: M153's route A for M152 alt. 2's
    last closing in the Lean kernel: Res_U(B_3P, B_34) = R1 at 534 points, Res_U(B_3P, B_45) = R2 at 667 points
    (Euclid mod 2^K − 1), gcd(R1/W0^5, R2/W0^7) = 1 mod 65521; about 4.5 min, no axioms; R_i re-derived by the
    referee with sympy at all points. Soundness proofs of the checkers not written."

## Open questions

1. Kind 7 for **bivariate eliminants** (the 12 earlier resultants of M152 alt. 2, Res_V into ℤ[U, W0]): a grid of
   points, a nested univariate check, or a different closing? What does it cost?
2. Does the frozen `CertBranch` / `checkSum` run in acceptable time on M152 alt. 2's real polynomials, where 15-62 %
   of the coefficient products are 0 mod 2^64? This is to be measured on the first real alt-2 step before a lane
   commits to it.
3. Should track C have a second identity checker (kind 2) that works mod an odd M with a stored coefficient bound
   (sound when the bound is below M/2)? It would avoid both the hash pitfall and the growth of big integers, and the
   frozen `checkSum` would stay as is.
4. The one-theorem cost of the salted order-560 minor. The cluster row exists but was not submitted. It is only
   needed if a one-theorem form is wanted.

## What it answers

- The brief asked for kernel time and memory against size on real instances, extrapolations, the native comparison,
  what fits where, and one stored form per kind with its range checks. All of it is delivered, measured on the
  largest instances themselves rather than extrapolated to them.
- The premise was right. Track C needs these forms before it writes the kind-7 and kind-8 checkers. The result also
  removes the strategy's open branch for this layer: M153's "kernel cost unknown" and the Isabelle fallback.
- What remains for kinds 7 and 8 is proof work (soundness of `resAtE`, `coprimeModP` and the packed elimination) and
  the gaps of verdict 6. No feasibility question is left.

## Tools and techniques

- **Salted packed rows**: one GMP number per row, 72-bit slots, Barrett slot by slot, with a salt in the low slot.
  This is SIMD inside the kernel's bignums, and the most reusable result. It fits any mod-p linear algebra the route
  needs (rank lower bounds; specializations of kind 9; mod-p gcds). On the real minors it is about 15× faster than
  element lists, and about 7× faster than packing without the salt.
- **Euclid mod 2^K − 1 with gcd(F, M) = 1**: the cheapest exact evaluation of a resultant at a point, with every step
  a Mathlib lemma. For univariate eliminants it is the natural kind-7 checker.
- **Checkpointed segments**: memory per theorem bounded by data stored between theorems. This is M167's chunking for
  elimination.
- **Hash hygiene** as a design rule for every checker that is not frozen: keep the low 64 bits of big literals
  spread (residues mod an odd M, salts). Lint the data of frozen checkers with `review/lint64.py`; it belongs in
  `qslib` or `lean/gen/`, run by every generator of `QS/Data/`.

## Important

1. **Correct `lean/README.md` l. 115** (commit 63c4f16): "M169's `checkSum` is not affected" is false for colliding
   coefficients (167 s instead of 4.7 s on A1 ×2^64). Proposed text above.
2. **Heads-up to track C and to any lane that certifies M152 alt. 2 with the frozen `checkSum` or `CertBranch`**:
   those polynomials collide (15-62 % of coefficient products, and all eliminant coefficients, are 0 mod 2^64). Lint
   first, chunk, and measure one real step. Today's frozen data are clean.
3. Nothing in the knowledge graph is wrong because of this lane.

## Next steps

- Track C, as the lane proposes: a `QS/Lib` soundness proof of `resAtE` (with `length R ≤ D + 1` and the row-max
  lemma), then of the salted packed elimination.
- A generator for route A: per-point theorems in files under 2 MB, eliminants stored primitive with their content,
  and checkpoints in hex or more segments.
- A short measuring lane (about 1 h): the frozen `CertBranch` on one real M152 alt-2 step, and kind 7 on one
  bivariate eliminant (RVY3P) by a grid of points. Together they answer open questions 1-2.
- Move `review/lint64.py` into shared tooling and run it in `lean/check.sh` as a warning on `QS/Data/`.
