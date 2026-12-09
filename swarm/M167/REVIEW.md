Last updated 2026-12-09 by the referee of M167 (Claude Opus 5.5, cores 8-11, at most 6 GB per run)

# M167 review: Lean pilot P1, kernel cost of large polynomial identities

Scope: `swarm/M167/` at commit d5b557d (a046cfd before the 9 Dec squash): `BRIEF.md`, `result.md`, `NOTES.md`, `INBOX.md`, `pilot/` (the generator
`gen.py`, the cores `core_src.lean`, `core_rec2.lean`, the calibration `sound_merge.lean`, `run.sh`, `table.py`),
`pilot/logs/` (on disk, not in git), `cluster/` (README and sha256 lists); the cluster logs
`rounds/R19/cluster_out/M167_{kernel_big,kernel_big2,kernel_big3,ring_big}/` and their rows in `rounds/R19/JOBS.md`.
Context read: M153 `scoping.tex` §§3.1-3.3 (classes, routes, pilots), M153 `REVIEW.md` open question 3,
`rounds/R19/strategy/strategy.tex` l. 126-127, 329-333, 450-455, M163 `result.md` §Theorem A, the M146 row files,
X91's `result.md`, `lean/README.md`, `lean/check.py`, graph entry 9229f3d5.

My scripts and logs: `swarm/M167/review/` (`decode_check.py`, `controls.py`, `numerals.py`, `run.sh`, `logs/`).
Regenerated Lean files: `scratch/M167_review/` (not in git; sha256 list in `review/gen_sha256.txt`). The lane's
CompPoly build was used in place (`~/Code/lean/M167_libs/CompPoly`, outside the repository).

**Headline.** The pilot answers its question, and the answer holds up: the Lean kernel checks this project's
polynomial identities by reflection, at about 0.2-0.45 ms of kernel time per term product, with `[propext]` as the only
axiom. I regenerated all 61 files byte for byte, matched every cluster input to the generator, re-ran the main
workstation measurements (within the lane's stated 2x noise), and decoded the Lean data independently: the operands are
the M146 rows up to scale, the field is `field.txt` times 512, and the identities hold under my own parser and
arithmetic. Every pass has a control that fails, and two more controls of my own fail too. Everything else I re-ran
also reproduces: `native_decide`, `ring` in prefix form, CompPoly at 89 terms, the raw-literal effect, and the
soundness calibration. The kernel route is open, so the strategy's branch "P1 fails" (strategy.tex l. 126-127) does
not occur.

One soundness point needs fixing before a library is written. The checker's `true` implies the identity only if no
product of monomial codes carries from one 8-bit field into the next. The kernel checks the input operands' fields,
but it does not check the cofactors'. I built a false identity whose inputs pass `valid` and whose cofactor passes the
generator's own range assertion, and the kernel accepts it (`ctl_carry`, §Errors 1). The lane's own data are safe
(the largest field sum is 54 < 256). A library must range-check, in the kernel, every polynomial that enters a
product. The lane names this gap in §7, but it understates it: "the generator asserts their range" is not enough.

## Verdicts

Reruns: workstation cores 8-11 (a laptop, P-cores with frequency scaling), `swarm/sw lean M167 lake env
/usr/bin/time -v lean <file>`, `SW_MEM_GB=6`. Peaks in GiB (maximum RSS of `lean`). Kernel = the profiler's
`type checking took` for the pass theorem, then the control.

| file | lane (WS) | referee rerun | log |
|---|---|---|---|
| M152_kernelrec / native | 7 ms, 0.46 / < 1 ms | pass, 0.40 s wall, 0.46 / pass, 0.45 s | `review/logs/M152_*.txt` |
| A1L3_kernelrec | 0.66-0.75 s, 0.2 s; 0.59 GiB | 0.84 s, 0.23 s; 0.59 | `A1L3_kernelrec.txt` |
| A1L4_kernelrec | 6.3-10.5 s, 1.7-3.4 s; 1.53 | 11.0 s, 3.1 s; 24 s wall; 1.53 | `A1L4_kernelrec.txt` |
| A1L4_kernel (structural core) | 10.4 s, 3.6 s; 2.20 | 19.6 s, 6.7 s; 2.20 | `A1L4_kernel.txt` |
| A1L4_native | interpreter 0.25 s; 13 s wall; 1.36 | 0.66 s, 0.32 s; 23 s wall; 1.36 | `A1L4_native.txt` |
| A1w5_kernelrec (1.2·10^5 products) | 32.1 s; 4.67 | 50.4 s, 2.8 s; 64 s wall; 4.67 | `A1w5_kernelrec.txt` |
| A2S_kernelrec | 11.2 s; 2.30 | 19.1 s, 5.5 s; 42 s wall; 2.30 | `A2S_kernelrec.txt` |
| Dchunk3_kernelrec | 34.7 + 24.2 + 18.8 s; sums 1.9 + 10.3 s; 3.05 | 32.3 + 23.9 + 17.4 s; 1.7 + 10.0 s; 3.05 | `Dchunk3_kernelrec.txt` |
| R7jetC_kernelrec (19 theorems) | 231 s in all, largest 43 s; 4.5 min wall; 4.48 | 237 s in all, largest 45.3 s; 4.5 min wall; 4.49 | `R7jetC_kernelrec.txt` |
| A1L3_ringp | ring 6.7 s, kernel 4.6 s; 70 s wall; 3.36 | ring 7.3 s, kernel 4.6 s; 77 s wall; 3.34 | `A1L3_ringp.txt` |
| CP_A1L2 (CompPoly, 89 terms; lane's file in `~/Code/lean/M167_libs/CompPoly/M167/`) | 12.1 s, 10.7 s; 3.51 | 10.7 s, 11.0 s; 33 s wall; 3.50 | `CP_A1L2.txt` |
| referee: A1L3 data with ordinary numerals (`review/numerals.py`) | — | typeclass inference 18.8 s (raw literals: 1.9 ms); 24 s wall (2.5 s) | `A1L3num_kernelrec.txt` |
| referee: controls on A1L4 (`review/controls.py`) | — | `ctl_mid` false 7.1 s, `ctl_cof` false 3.1 s, `ctl_carry` **true**; 1.31 | `A1L4_ctl.txt` |
| referee: `pilot/sound_merge.lean` | no `sorry` | compiles, 1 s; axioms standard (below) | `sound_merge.txt` |

Peak memory reproduces to 1 %. Kernel times are 0.9-1.8x the lane's, mostly slower, on an idle machine (load
0.5). I read this as clock-speed variation on the laptop, which the lane reports as up to 1.9x. Ratios inside one run
are stable: for example, the structural core costs 1.8x the `List.rec` core in my run and 1.65x in the lane's.

1. **Kernel reflection decides the lane's checker on every input, at a near-linear cost per term product.**
   Statement: `checkLin g ps terms = true` (and, for the chunked files, the analogous `isNil (sumAll …)` checks) is
   proved by `decide +kernel` with the `List.rec` core `core_rec2.lean`. This holds for M152's static certificate,
   Theorem A's four identities (stored DR, and DR computed in the kernel), the D ladder, D(R1) in three chunks, R7
   from the jets (one theorem on the cluster, 19 on the workstation), and the constructed 1.2·10^5- and
   1.08·10^6-product identities. Cost: 0.2-0.45 ms and 35-47 KiB per product. Axioms `[propext]`. Each pass has a
   control (one coefficient +1) on which the checker returns `false`, proved as a theorem. In the chunked files
   (Dchunk3, R7jetC) only the last theorem (the sum, the assembly) has one; the chunk and step theorems use the same
   functions and have none.
   - Grade: **ACCEPTED** as a measurement. Evidence: the cluster logs, my reruns above, and the checks below.
   - The generator reproduces. A copy of `gen.py` (only `OUT` changed) wrote 61 files, all byte-identical to the
     lane's `scratch/M167/gen_out/`.
   - The cluster inputs are the generator's. Every hash in `cluster/*.sha256` matches the regenerated files, or the
     regenerated file with the documented edit undone. kernel_big's A2D-A4D: `fld1` not `noncomputable`.
     kernel_big's A1w50 kernelrec and native: no heartbeat lines. kernel_big2's A1w50: the earlier two-line comment
     and `4000000`. I rebuilt each of these and its sha256 matches. The code that ran is the submitted file: the
     job runs `lake env lean <file>` on the input, with no repository code. The checkout 55ef2e3 logged by
     `shell_job.sbatch` is irrelevant here.
   - The answers are read correctly. In every passing log `exit 0` and two `type checking took` lines (pass, then
     control) appear. Wherever printed, `#print axioms` gives `[propext]`. The units check out: 51 358 288 kB =
     49.0 GiB.
   - The data are what they are said to be (`review/decode_check.py`, output `review/decode_check.txt`; my own
     Singular-syntax parser and dict arithmetic, not `laurent.py` and not the generator). In A1L2, A1L3, A1L4,
     A2D, A2S, A3D, A4D, A4S, A1w5 and Dlad2902, every stored operand is a rational multiple of the named row of
     `rows_chart.txt`, or of its specialization with the stated variables set to 0. The stored DR are multiples of
     D(row). The stored D_x are 512 times `field.txt`. Σ q_i X_i = 0 holds exactly, and the product counts match
     the lane's (24 012 for A1, 120 060 for A1w5, 2 929 for A1L3, 89 for A1L2). The largest sum of a cofactor field
     and an operand field is 54, so no product carries, and the kernel's code arithmetic is monomial arithmetic on
     these inputs.
   - Two controls of my own (`review/controls.py`, log `review/logs/A1L4_ctl.txt`). One coefficient in the middle of
     R3_H04 changed by +1 (chunk 17, term 100) gives `false` (kernel 7.1 s). The cofactor of R1_W12 multiplied by u
     gives `false` (3.1 s). The checker is sensitive away from the lane's control position, not only at the first
     term of the first operand.
   - Scope. What the kernel proves is that a Boolean function returns `true`. That this implies the identity in the
     Laurent ring needs (i) the soundness lemma (not written; §7 of the result) and (ii) bounded cofactor and
     intermediate fields (not checked by the kernel; see Errors 1). I verified (ii) directly for the ten linear
     files above (largest field sum 54). A1w50's cofactors are A1's times w (each variable to at most the first
     power, no t, c, d), so its sums stay below 42. For R7jet and R7jetC every factor has fields below 32 (validated
     in the kernel, or asserted by `encode` for `R7jetC`'s C_k) and the depth is at most 6, so sums stay below 192.
     So each pass corresponds to a true identity.
   - Missing for "proved" in the library sense: the soundness lemma, with kernel-side range checks.
2. **Scaling and the 10^6 case.** A1w50 (A1 times a 45-term factor, 1 080 540 products) passed in one theorem:
   kernel 403 s, control 2.2 s, 49.0 GiB, `[propext]` (kernel_big3). Against A1w5 on the cluster (23 s, 4.65 GiB),
   the time exponent is 1.30 and the memory exponent 1.12.
   - Grade: **ACCEPTED** (cluster log; I checked the arithmetic). The memory per product at 10^6 is 47 KiB above the
     0.47 GiB baseline, not 45 KB (§2 says "45 KB"). Minor.
   - The node differs between the 4·10^6-heartbeat stop (420 s, node2306) and the pass (403 s, node2619). So "stopped
     just short" is right, but the 420 s and 403 s are not comparable times.
3. **The kernel obeys `maxHeartbeats`.** kernel_big: "(kernel) deterministic timeout" at 200 000 after 157 s.
   kernel_big2: "(deterministic) timeout at `isDefEq`" at 4·10^6 after 420 s. kernel_big3 passed at 10^8.
   - Grade: **ACCEPTED** for the practical statement: a 10^6-product theorem needs a raised, commented cap, or
     chunks.
   - The second message names the elaborator's `isDefEq`, not the kernel. Which counter stopped it there is not
     settled, but this does not change the conclusion.
4. **Chunking bounds the memory of each declaration.** D(R1) in one theorem peaks at 5.72 GiB, in three chunks with
   stored partial results at 3.05 GiB. R7 from the jets peaks at 14.9 GiB in one theorem (cluster) and at 4.48 GiB
   in 19 theorems (workstation). The cost is about 2x the time.
   - Grade: **ACCEPTED** (Dchunk3 and R7jetC reproduced: 3.05 and 4.49 GiB; R7jetC 237 s of kernel time against the
     lane's 231 s).
   - The mechanism the lane gives ("the kernel's caches keep every intermediate expression within a declaration")
     is heuristic, and the lane labels it so.
5. **`native_decide`.** It passes on every input in under 1 s of interpretation on the workstation, and in 6.2 s at
   10^6 products on the cluster. It runs in the IR interpreter ("interpretation of …native_decide.decl_1"). It adds
   one auxiliary axiom per theorem, `<thm>._native.native_decide.ax_1`, and `#print axioms` does **not** show
   `Lean.ofReduceBool`. The `.olean` of A1L4 grows from 5.1 MB to 65 MB.
   - Grade: **ACCEPTED** for passing, timings and axioms (reproduced: M152_native, A1L4_native). CLAIM for the olean
     sizes (incidental; not in the logs, and I did not rerun them).
   - This corrects M153 `scoping.tex` l. 642-644. In this Lean, as run here, the trusted code is the compiler front
     end (LCNF to IR), the IR interpreter and GMP, not a C toolchain. The trust base shows per theorem through the
     auxiliary axioms. `lean/check.py` already rejects any axiom outside propext, Quot.sound and Classical.choice
     (l. 25, 502), so it catches these.
6. **Mathlib `ring`.** With the statement in prefix form: 553 terms (ring 1.4 s, 1.96 GiB), 2579 terms (ring 6.7 s,
   70 s wall, 3.36 GiB), and 22 476 terms on the cluster (ring 61.8 s, 11.4 min wall, 18.8 GiB). With infix
   statements: the 553-term statement alone did not finish in 600 s, `ring` at 553 and 2579 terms did not finish in
   900 s and 1200 s, and the cluster run at 2579 terms was cancelled after 63 min.
   - Grade: **ACCEPTED** for the measured numbers (A1L3_ringp reproduced: ring 7.3 s, 3.34 GiB).
   - "The statement itself does not elaborate at 553 terms" (l. 13) overstates an unfinished run. Write "did not
     elaborate within 10 min".
   - The attribution to the `binop%` elaborator is **heuristic**. The infix files also differ in `^` exponents
     (default-instance elaboration) and in untyped numerals (`(-3072)` against `(-3072 : R)`), and nothing isolates
     the cause. The practical rule (prefix form, explicit types) stands either way.
   - No control for `ring`. A sound tactic cannot prove a false statement, so the control would only guard against a
     vacuous statement. Missing, minor.
7. **CompPoly builds; its kernel path is several hundred times slower.** It builds at v4.36.0, Mathlib fc4f59e5
   (local clone `~/Code/lean/M167_libs/CompPoly`, HEAD 5f57cef, manifest checked). At 89 terms the kernel takes
   12.1 s and 10.7 s, 3.51 GiB in all (the table says 3.68). At 2579 terms the data time out at 4·10^6 heartbeats,
   with one recursion-depth error.
   - Grade: **ACCEPTED** at 89 terms (reproduced: 10.7 s and 11.0 s, 3.50 GiB, from the lane's file in the lane's
     build); the 2579-term elaboration failure is read from the log, not rerun. The comparison at 89 terms, about
     11 s against 32 ms, is enough for the conclusion.
8. **WuProver/MonomialOrderedPolynomial not built.** Its lakefile (local clone, HEAD 395c5f7) requires `groebner` at
   v4.29.0-rc8 and `lean4export`.
   - Grade: **ACCEPTED** as stated (verified in the clone). The view that its design would meet the same elaboration
     costs is heuristic, and labelled so.
9. **Raw literals.** "With ordinary numerals, typeclass inference took 11.4 s at 2.6k terms; with raw literals it
   takes 2 ms (`A1L3_kernel` against `A1L3r_kernel`)."
   - Both cited logs now show raw-literal files, with typeclass inference of 0.8 ms and 2.4 ms. The numerals run was
     overwritten, so the evidence cited is gone.
   - My test (`review/numerals.py`: the same A1L3 file with `(-112, 856846)` in place of the raw literals):
     typeclass inference 18.8 s against 1.9 ms, wall 24 s against 2.5 s, the kernel unchanged.
   - Grade: **ACCEPTED** (re-measured; cite `review/logs/A1L3num_kernelrec.txt`).
10. **Soundness calibration** (`pilot/sound_merge.lean`). Proved without `sorry`: `sem_addP` (the merge adds
    coefficient functions, with no hypothesis), `field_add` (no carry when every field sum is below 256) and
    `field_sub_unit` (no borrow when the field is at least 1).
    - Grade: **ACCEPTED** as a calibration. It compiles in 1 s, no `sorry`; axioms `sem_addP` [propext,
      Classical.choice, Quot.sound], `field_add` and `field_sub_unit` [propext, Quot.sound]. The statements say what
      §7 says. `field` is defined by `% 256` and `/ 256`, the checker uses `>>>` and `&&& 255`; the bridge is standard.
    - Scope: `sem_addP` is for the structural `addP` of `core_src.lean`. The kernel route uses the `List.rec` twin in
      `core_rec2.lean`. The agreement of the two (§7, "about 50 lines") is not done.
11. **Extrapolation** (§4: "5-60 min of kernel time" for the certificate layer).
    - Grade: **heuristic**, labelled so.
    - The arithmetic of its own inputs gives a wider range: 10^6-10^7 products at 0.2-0.45 ms is 3-75 min, and the
      measured chunking overhead (1.5-2x) brings the top to about 2.5 h. Still far inside what is practical. The
      conclusion does not change.
12. **Recommendation and library estimate** (§§6-7: kernel for identities and chunked recomputations; `native_decide`
    only as an accelerator; 600-1200 lines for the soundness lemma).
    - Grade: the recommendation is **supported** by items 1-6. The line count is **heuristic**, and it omits the
      kernel-side range checks of Errors 1 (small).

## Errors and overstatements

1. **`result.md` §7, "Cofactor codes are not checked in the kernel (the generator asserts their range)".** The
   comment at the top of `core_src.lean` ("Inputs pass `valid` … Then sums of at most 8 codes never carry") holds for
   valid codes, but cofactors are never validated. The generator's `code()` asserts only 0 ≤ field < 256 (≥ 1 for
   t, c, d). That does not prevent a carry in a product of a cofactor and an operand.
   - `review/controls.py`, theorem `ctl_carry`, proved by `decide +kernel` with axioms `[propext]`:
     `checkLin G [X, Y] [(q, X), (r, Y)] = true`. Here X = t^-6, Y = t^-13·c (both pass `valid`), q = t^234 (field
     250, accepted by `code()`) and r = −t^-15. The true sum is t^228 − t^-28·c ≠ 0. The code product 250 + 10
     carries into the c field.
   - Correct statement: `checkLin = true` implies the identity when every field of every cofactor plus the matching
     field of its operand stays below 256. For a depth-T identity, a sufficient kernel check is cofactor fields below
     32·(T−1) with operands below 32, and T ≤ 8.
   - The same applies to every polynomial that enters a code addition or subtraction (`mulP`, `shiftP` by a nonzero
     code, `derivP`). In the pilot's files these are the cofactor literals of every `checkLin` theorem and the
     jet-form coefficients `C0..C2` of `R7jetC`, which enter `mulP` in `assemble0..2` with no `allValid`. Stored
     intermediates that are only merged (`P…`, `S…`, `A…`) need no bound: a `Nat` code determines its base-256
     digits, so merging is exact.
   - Not affected: the lane's data (largest field sum 54, Verdict 1).
2. **`result.md` l. 13**, "the statement itself does not elaborate at 553 terms": unfinished at 600 s (Verdict 6).
3. **`result.md` l. 33-34 (raw literals)**: the cited logs no longer show the numerals run. The claim is right
   (re-measured, Verdict 9); the citation should point to a log that shows it.
4. **Evidence not in git.** `result.md` cites `pilot/logs/` for every workstation number, but the `*.log` files are
   ignored by `.gitignore` l. 13. None of the 53 logs (240 KB) is in git. They should be committed as `.txt`
   (`rules/COMMON.md`, Git). The workstation's generated files have no sha256 list (the cluster's have). The
   generator reproduces them byte for byte, and I wrote the list: `review/gen_sha256.txt`.
5. Small numbers.
   - Some peaks in the §2 table are kB/10^6, not GiB: M152 ring 1.74 (1.66 GiB), A1L25 ringp 2.06 (1.96), A1L3 ringp
     3.52 (3.36), CompPoly 3.68 (3.51), A1L25 kernelrec 0.52 (0.50).
   - Memory per product at 10^6 is 47 KiB, not 45.
   - The §4 range is 3 min to about 2.5 h, not 5-60 min (Verdict 11).

## Relation to the graph

- No fact of the equilibrium problem changes. The pilot is infrastructure: it settles a route question of the
  formal proof of (N).
- Theorem A's identities ((A1), (A2) and mirrors in 9229f3d5; M163 Theorem A) are now also checked by the Lean
  kernel on M146's chart files. This is a further engine, not a second derivation: same files, and the checker has no
  soundness proof yet. No change to 9229f3d5 is needed. If the merge wants an evidence line:
  > Lean kernel check (M167 pilot P1): `decide +kernel` on a reflective checker without a soundness proof proves the
  > four identities on M146's `rows_chart.txt` and `field.txt` (DR stored, and DR computed in the kernel), axioms
  > `[propext]`; the referee decoded the Lean data independently and verified that no code product carries. Exact,
  > internally checked by the referee.
- A new entry under "Tools and engines", if the graph records formalization tools (the merge decides):
  > **The Lean kernel checks reflective Laurent-polynomial identities of this project's size (M167, pilot P1).**
  > With packed `Nat` monomial codes (21 fields of 8 bits, Laurent bias 16 per factor) and a `List.rec` normalizer
  > (`swarm/M167/pilot/core_rec2.lean`), `decide +kernel` costs about 0.2-0.45 ms and 35-47 KiB per term product,
  > from 10^2 to 3.5·10^5 products in one declaration. One 1.08·10^6-product theorem took 403 s and 49 GiB; memory is
  > freed between declarations, so stored intermediates bound each declaration (D(R1): 3.05 GiB in three chunks; R7
  > from the jets: 4.48 GiB in 19). Axioms `[propext]`. `native_decide` is 25-200x faster and adds one auxiliary axiom
  > per theorem (`…native_decide.ax_1`, not `Lean.ofReduceBool`). Mathlib `ring` reaches 2.2·10^4 terms only with
  > prefix-form statements (11.4 min, 18.8 GiB). Scope: the checker has no soundness proof, and `true` implies the
  > identity only when cofactor and intermediate fields are bounded so that no product carries (not checked in the
  > kernel; held for all the pilot's checked data). Evidence: measured, Lean 4.36.0; referee reproduced on the workstation.
  > Files: `swarm/M167/result.md`, `swarm/M167/REVIEW.md`, `rounds/R19/cluster_out/M167_*/`.

## Open questions

1. What does the kernel cost for the Rel steps of the certificate layer: unit ideals and finite closings (about 20 of
   the 55 machine steps), the three large integer minors (X89b, orders 161-399), and M152's Route A Sylvester
   determinants? This is M153's P2 and P3, and it is now the binding unknown of the certificate layer. P1 was the
   easy half.
2. Can the soundness lemma be proved once for the `List.rec` core with the range checks of Errors 1, so that every
   certificate theorem is `soundness (by decide +kernel)`, and in how many lines (§7 estimates 600-1200)?
3. Why does memory grow at about 40 KiB per product inside one declaration, and does `Nat`-literal sharing or a
   different list encoding cut it? Memory, not time, is the binding limit (5.7 GiB at 1.3·10^5 products).
4. Which construct makes infix `ring` statements fail: `binop%` over a long sum, `^` with default instances, or
   untyped numerals? A 553-term statement in three variants separates them in minutes.

## What it answers

- **The brief's question** ("can the kernel check 10^2-10^5-term identities by reflection, and how does that compare
  with `native_decide` and `ring`?"): answered, yes. The climb (10^2, 10^3, 10^4, a constructed 10^5, and 10^6 on the
  cluster), the controls, the axioms and the three-way comparison are all there. Input 4 (M145's relations (16)) was
  optional and is not done; at 282 terms it is far inside the measured range.
- **M153 REVIEW open question 3** ("the binding unknown for the certificate layer"): answered for reflective identities
  (P1), not for integer determinants (P3).
- **Strategy.** The branch "Pilot P1 fails" (strategy.tex l. 126-127) does not occur. The certificate layer can stay
  in the Lean kernel with the three standard axioms (in fact only `propext`), without `native_decide` or Isabelle.
  FU2's P1 part (l. 450-455) is done.
- **Premise.** The question was the right one: it gated the choice between kernel, `native_decide` and Isabelle for
  about 30 of the 55 machine steps. Two qualifications:
  - The pilot checks identities between packed lists. In the formal proof, the rows must be the objects the
    statements of `QS/` talk about. In `lean/QS/` (merged from X91) a row is already the evaluation of a term list
    (`TermTable.eval`, `QS/Defs/TStarTerms.lean`; `row k j := proj (specialize k (rowTable j))`,
    `QS/Defs/TStarSystem.lean`). That is the right shape, but it uses a different encoding: base-24 factor lists,
    constants specialized to `Constants ℂ`. So there are now two encodings of the same rows. Either `QS/Data/`
    moves to the packed format while its rows are still `draft`, or the library proves that the two decoders agree,
    once, as a lemma about the decoders rather than a per-row computation. The soundness lemma must target this
    ring, not a fresh one.
  - It is off the round's aim (statements, no proofs), but the user asked for it.

## Tools and techniques

- **Packed `Nat` monomials with a Laurent bias** ("depth"): one GMP addition per monomial product, one `Nat.blt` per
  comparison, no exponent vectors. The constant per term operation is then independent of degree and variable count.
  This is the reason the kernel route works where CompPoly (21-entry vectors in a balanced tree) is several hundred
  times slower. The same idea should carry over to P2/P3: rows of integer matrices as lists of `Int`, elimination
  with GMP operations.
- **The `List.rec` core**, without `BEq Int`, `Decidable` instances or structural-recursion compilation: 25-45 %
  faster in the kernel, and the only axiom is `propext`. Worth keeping as the style of every kernel-evaluated
  function.
- **Raw literals in data** (`nat_lit`, `Int.ofNat`, `Int.negSucc`) in chunks of 256 terms: elaboration at 0.2 ms per
  term. Together with prefix-form statements for `ring`, this gives the rule "large data never passes through the
  expression elaborator".
- **Chunking by stored intermediates**: each step is one declaration with its own memory. This is M152's Lemma C1
  pattern in Lean, and it makes intermediates first-class data in the certificate format.
- **My `ctl_carry`** belongs in the library's test suite, as a planted error that the range check must reject.

## Important

1. **The soundness gap of Errors 1 must be closed in the library.** Today a kernel `true` implies the identity only
   if every polynomial that enters a product has bounded fields, and the kernel checks only the input operands, not
   the cofactors (nor `R7jetC`'s C_k). Without the check a wrong certificate can pass the kernel (`ctl_carry`). The
   fix is cheap: one mask per cofactor term, negligible next to the products. The pilot's results are not affected.
2. **The lane's workstation logs are not in git** (`*.log` is ignored), but `result.md` cites them as evidence. Commit
   them as `.txt`, or point `result.md` to `swarm/M167/review/logs/`, which hold my reruns of the main numbers.
3. **M153 `scoping.tex` l. 642-644 is out of date** for Lean 4.36.0: `native_decide` shows as a per-theorem auxiliary
   axiom, not `Lean.ofReduceBool`, and it runs in the interpreter with no C toolchain. Anyone who relies on M153's
   text when reading axiom reports should know this. `lean/check.py` is not affected (allowlist).

## Next steps

1. **L-CERT core lane** (the lane's next step 1, with my addition). Put `core_rec2.lean` into `QS/Lib/` with:
   - kernel-side range checks for every polynomial that enters a product or a derivative (cofactors included);
   - a decoder at depth k into X91's chart ring;
   - the soundness theorem;
   - `ctl_carry` and the lane's controls as tests.

   Keep the structural twin of `core_src.lean` for `#eval` and `native_decide` during development. It needs the
   agreement lemma only if its results are to count. One Lean lane, Opus, 6 GB. First test: `soundness` applied to
   A1L4, and `ctl_carry` rejected.
2. **P2/P3 pilot** (open question 1). The order-399 minor mod p and one order-47 Sylvester determinant in the kernel,
   with the packed-`Int` style of this pilot. This is now the binding unknown.
3. **Generator to library format** (the lane's next step 2): emit chunked theorems of at most 10^5 products
   automatically, and run the whole row layer (R0..R7 from the jets, Theorem A, M152's seven static certificates)
   as one `lake build` under 6 GiB per file. The expected total is under an hour of kernel time. It would also turn
   §4's extrapolation into a measurement.
4. **A cheap clarification** (open question 4, 15 min): three 553-term statement variants, to name the elaboration
   cliff for `ring`. Worth doing only if `ring` is wanted for glue identities above 10^2 terms.
