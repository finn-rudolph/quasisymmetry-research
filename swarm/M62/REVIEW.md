Last updated 2026-11-22 15:43 by the batch referee of M68, M69, M73 (addendum on 11bdaf28; Claude Opus 5.5)

# M62 REVIEW: CORE10 is the second engine's core, exactly; qexp's other exports equal e50's

Referee: fresh Opus agent (effort xhigh), `rules/REFEREE.md`. Read in full: `MISSION.md`, `PRIOR_ART.md`, `result.md`,
`lemma_pivot.md`, `NOTES.md`; the scripts `chk_flint.py`, `chk_sing.py`, `tosing.py`, `harm_gen.py`, `qexp_dump.py`,
`run_partB.py`, `faults.py`, `fault_row.py`, `run_faults.py`, `struct_rows.py`, `diff_copies.py`, `prior/harm_sym.py`,
`prior/harm_p0.py`; the originals `swarm/M31/qexp.py` (`solve_stage`, `unit_inverse`, `clear_z`), `swarm/M50/e50line.py`,
`swarm/M50/elim_line.py`, `swarm/M43/cluster/core10_sym.py`, `swarm/X37/generate.py` (`raw_export`, `read_rows`);
M50 REVIEW v1-v6; facts 73a41666, 4031ca90, 8da8c3b8, fc3ae9bc and the facts behind Part B; K57, K23, K58, K42.

**Reruns from git.** A `git archive` copy of HEAD 30effc1 (`swarm/M31`, `M43`, `M50`, `M62`, `M54/runs/iib_A_L10.json`,
`rounds/R8/cluster_out/M43_CORE10`, `qslib`) in the session scratch directory, cores 4-7, `ulimit -v` 3 GB (peak RSS
0.5 GB). The one input git does not hold, `swarm/M31/runs/iia_L10.json`, was copied in after its sha256 matched the
recorded 589e1d85 (and it equals the fresh qexp dump, verdict 4). Script: `review/rerun.sh`; key lines and timings:
`review/referee_log.txt`. Everything reproduced; no mismatch.

## Verdicts

1. **(A1), (AX)(i) symbolic, stage 10.** e50 (`e50.Exporter(10, 'sym')`, c-jet elimination of `e50line.Line.run`) with
   its c-jet pivot rows set to qexp's (labels only) writes 55 conditions; qexp `QEng(10, sym, sym, sym)` writes 55. There
   is a stage-preserving bijection under which 54 pairs are identical polynomials in Z[h0, g0, s0][jets] and qexp's
   D[1,1,0] = h0 times its partner. **ACCEPTED (exact, two checkers).**
   - Rerun: `prior/harm_sym.py --dump` 66 s, dump sha256 da0bfc68... (the lane's); `qexp_dump.py 10 sym sym sym 0` 18 s,
     d098f96d... (= `swarm/M31/runs/i3_L10.json`, also recorded in `swarm/M41/NOTES.md`); `chk_flint.py a1` PASS
     (5.3 s), `chk_sing.py a1` PASS (2.6 s), same matching and ratios.
   - Labels: the dump carries no e50 labels, so the two checkers match by stage and polynomial, not by label. That the
     partners carry the same label rests on `prior/harm_sym.py`'s in-memory comparison (flint only); I checked its log
     `runs/a1_harm_sym.txt`: all 55 pairs are same-label. No use needs the labels (Errors 1).
   - Over R_e = Q[h0, g0, s0][1/(h0 g0 s0)] the two condition sets generate the same ideal, stage by stage (h0 is a
     unit); in fact for all (h0, g0, s0), since D[1,1,0] = h0 D[0,0,1] (verdict 7).
2. **(A2).** M50's `elim_line.py` (unchanged) on the harmonised rows returns 18 polynomials K_i = ±C_pi(i) of CORE10
   (`coresym_L10.json.gz`, sha256 6760dd27..., the hash pinned in `swarm/M46/m46lib.py` and M50 REVIEW v6), a
   stage-preserving bijection onto CORE10 minus C_14, with C_14 = (2h0 - g0) C_2; its 18 pivots equal `core10.log`'s
   (variable, stage, polynomial up to sign, order). **ACCEPTED (exact, two checkers).**
   - Rerun: `elim_line.py` 38.5 s, core sha256 c7592709... (the lane's; the `.log` differs only by timers and paths);
     `chk_flint.py a2` PASS (2.4 s), `chk_sing.py a2` PASS (5.0 s).
   - With (A1): CORE10, the polynomials M46, OCERT and M60 read, is reproduced polynomial by polynomial by an
     independently written exporter and elimination. The sampled link of the trust base of [fc3ae9bc] (M50 v2, v5:
     "OCERT's input (CORE10) equals M50's core only as CLAIM") is replaced by an exact identity. What stays shared:
     verdict 9.
3. **The two checkers.** `chk_flint.py` (python-flint, own text parser, CORE10 read from the cluster file) and
   `chk_sing.py` + `tosing.py` (standard library; Singular does every identity, reads both sides as text, prints the
   sha256 of what it read, and the driver fails on any `? `/error line or a missing DONE). **ACCEPTED as checkers of
   these identities (exact).**
   - No shared code: `chk_sing.py` imports only `tosing`, which imports json, gzip, fractions, hashlib, re; neither
     imports the other, m46lib, qslib or the prior check. What they share is design: the dump regex, the formats, and
     the bookkeeping (greedy same-stage pairing, the duplicate rule), written twice in near-identical form (Errors 2).
     I find that design sound: a PASS gives, stage by stage, equal ideals over R_e (each qexp row is a unit times a
     distinct e50 row of its stage; each other e50 row is a unit times a qexp row of lower or equal stage).
   - My own faults (`review/referee_faults.py`; all ran on both checkers): a syntax error in one dump row (flint:
     parse error, no verdict; Singular: 13 error lines, FAIL); a change inside the ideal (row += h0 D[0,0,1]): FAIL,
     FAIL; a non-unit multiple ((2h0 - g0) times a row): FAIL, FAIL; one CORE10 stage-10 coefficient doubled in a copy
     of the cluster file: FAIL, FAIL; C_14 changed by +1: FAIL (C_14 test), FAIL. Two controls PASS by design: a row
     times s0 (a unit; ratio printed) and D[0,0,1] appended as a stage-10 row (a duplicate). So the checkers certify
     identities up to units of R_e, not up to ideal membership, as intended.
   - The lane's 16 + 2 faults (`runs/a3_faults.txt`, `runs/b_faults.txt`) I read, not reran.
   - The committed `runs/a1_sing.txt` was written by an earlier `chk_sing.py` (without the SIZEQS lines; 170 vs 225
     output lines); the committed version gives the same verdict and matching (my rerun).
4. **Part B: qexp's other exports behind exact (AX) facts equal e50's.** For each call below, the stored file is the
   one the certificate read (sha256 as recorded there), a fresh qexp dump is byte-identical to it, and e50 with qexp's
   pivot labels, the fixed values substituted in its raw rows before the c-jet elimination, matches it under both
   checkers: every qexp row is a unit times a same-stage e50 row; e50's extra rows (qexp drops exact duplicates) are
   units times qexp rows of lower or equal stage. **ACCEPTED (exact, two checkers), as an exporter identity per call.**

   | qexp call (L, h0, g0, s0, n2zero) | read by | stored file, sha256 recorded in | result |
   |---|---|---|---|
   | (10, 1, -2, 3/2, 0) | M43 Prop. 1 ([73f54d5f]) | none: M43's checkers call qexp at p0 | 53 identical + 2 duplicates of D[0,0,1] |
   | (9, sym, sym, 0, 1) | [c4a63570] charts A, B | `M31/runs/iib_L9.json` e33a5917, `cert_iib_B.slp` header | 36 identical, D[1,1,0] by h0 |
   | (9, 0, sym, 0, 1) | [c4a63570] chart C | `iib_h0_L9.json` 71df1c96, `cert_iib_C.slp` | 34 identical + 2 duplicates |
   | (9, sym, *-16, 0, 1) | M31 Theorem 1' (chart D2), used by [1af6196b] for n3 | `iib_A_L9.json` bccb797f, `cert_iib_D2.slp`, M54 REVIEW v2 | 32 identical + 2 duplicates |
   | (10, sym, *-16, 0, 1) | [1af6196b] | `iib_A_L10.json` 0a93ee55, M54 `theorem.md`, REVIEW v1 | 50 identical + 2 duplicates |
   | (10, sym, sym, 0, 0) | [f54f8dbc], [8906f171], [dc3f3ff7], [80e146af] | `M31/runs/iia_L10.json` 589e1d85, `M57/rerun.sh`, M52 REVIEW | 54 identical, D[1,1,0] by h0 |
   | the same at h0 = 0 | [ec334c80] | the same file, h0 -> 0 | 54 rows, units ±1, ±2, ±g0 |
   | the same at g0 = 6 | [3fa6c8e6] | the same file, g0 -> 6 | 55 rows, constants and 2h0 for D[1,1,0] |

   - Rerun: `run_partB.py` 122 s (all six calls, fresh dumps byte-identical, 12 PASS); h0 = 0: `harm_gen.py` 31 s and
     both checkers PASS (1.1 s, 1.2 s); g0 = 6: 40 s, PASS, PASS. The e50 files equal the lane's after the header line
     (the committed `harm_gen.py` also writes the pivot call into the header; `runs/hashes.txt` holds the older hashes).
   - Which file was read: the SLP certificates name `swarm/M31/runs/*.json` with these hashes in their second line;
     X37's `generate.raw_export` prefers `swarm/X37/runs/iia_L10.raw.json`, which does not exist, so X37, M53 (M53 REVIEW
     l. 142) and M57 (`rerun.sh` checks 589e1d85) read `swarm/M31/runs/iia_L10.json`; its mtime (17 Nov 08:32) precedes
     X37, and qexp.py is unchanged since 17 Nov 08:05 (sha256 8c026667), before every certificate.
   - [80e146af] (M52's split core) is covered too: `swarm/M52/core.py` l. 42 runs `QEng(10, 'sym', 'sym', '0')` in
     memory, the call of `iia_L10.json` (Errors 5).
   - Scope: the exporter link only. Not checked: the reductions after the export (M43's elimination is checked for
     CORE10 by (A2); X37's chart B, the SLP reductions, M53's and M57's tools are not), the certificates, the model.
   - h0 = 0: qexp keeps the factor h0 of D[1,1,0], e50 strips it, so the symbolic e50 export is not a polynomial second
     engine on h0 = 0; the direct run (row 7) closes this for X37. At the ideal level the plane exports agree on h0 = 0
     anyway, because D[1,1,0] = h0 D[0,0,1] (verdict 7).
5. **`lemma_pivot.md`, Lemmas 1 and 2** (unit-pivot elimination: the outputs generate I ∩ S, whatever the pivot rows;
   the same for one-variable-at-a-time elimination with unit pivot coefficients). Read line by line. **ACCEPTED
   (proved).**
   - Lemma 1: the kernel of sigma_w is (c_(<w) - phi_(<w)) because phi lies in S; the identity sigma_w(f) - A_f (c_w -
     phi_w) = Delta^(-1)(Delta b_f - A_f adj(A_P) b_P) is right, 0 on P since A_P adj(A_P) = Delta; the retraction
     argument for I ∩ S is right.
   - Remark on e50: the code tests (H1) on u sigma_w(f) (after `ff_subst`, which multiplies by Delta powers, and
     `strip`), not on sigma_w(f); A, b, Delta and kappa then change by units of R_e and phi does not, so the proof is
     unchanged. (H1) is fully asserted (`param_only` for A, no c-jet at all in b, which also excludes higher degrees);
     (H2) by `guard_exponents`; (H3) holds (`strip` divides by h0, g0, s0 and the rational content only).
   - Remark on qexp: `unit_inverse` accepts only a single term rational * g0^e zg^e' (h0 in line mode); rows are
     asserted of degree <= 1 in the solved jet; `clear_z` multiplies by a g0 power and divides by g0- and integer
     content. So qexp is a Lemma 2 run over Q[h0, g0, s0][1/g0] when nothing stays pending (every log: "pending []").
   - Lemma 2: right; it allows any degree d with the factor c^d (CORE10, `elim_line.py`).
6. **Corollary: M50's own-pivot core and CORE10 generate the same ideal** of R'[s1v, s2v, nr2, nr3, ni2], R' =
   Q[h0, g0, s0][1/(h0 g0 s0 (8h0 - g0))], and so do the stage-9 parts. **ACCEPTED (proved, relative to (A1), the code
   checks of verdict 5, M50 REVIEW v3 and the CORE10 log).** It holds over R_e as well (referee's addition):
   - Steps 1-5 checked: CORE10 divides only by its guards g0, s0, h0 (`core10.log`: "new guard s0", "new guard h0") and
     rational contents (`prim`); `elim_line.py` substitutes exactly and logs every non-monomial content; both pass-9
     eliminations use rows of stage <= 9 and eliminate the same 14 variables (logs compared); s6v is absent from both
     cores; the localisation step (J R') ∩ R'[z] = (J ∩ R_e[z]) R' is elementary.
   - Stage 9: s5v (eliminated in pass 10) occurs in stage-<=9 raw rows, so the final stage-9 rows of `elim_line.py` are
     the pass-9 stage-9 rows only if pass 10 touches none of them. My pass-9-only run (`elim_line.py`'s script with
     ORDER10 moved to the free variables, about 1 min) gives 7 stage-9 rows for M50's own export (5 for the harmonised
     one), all in s1v, s2v, nr2, nr3, ni2 only: the same rows as in the final cores. So the stage-9 parts are 7 and 5
     polynomials and the statement holds for them.
   - Over R_e: the only non-monomial content of M50's own run (8h0 - g0, removed at load from raw row 9 = D[0,3,0])
     leaves a duplicate: in e50's own-pivot export, row 9 = (8h0 - g0) row 1 and row 3 = row 1 exactly
     (`review/own_d030.py`, Singular, 1 s, on the rerun of `harm_sym.py --own --dump`, which reproduces M50's
     `line_sym.sing.out` after the header). So M50's elimination is equivalent to its input wherever h0 g0 s0 != 0, the
     restriction 8h0 - g0 != 0 of M50 REVIEW v3 is not needed, and the corollary holds over R_e. My rerun of
     `elim_line.py` on that export (48 s) gives M50's core byte-identically (sha256 415b9ca9...); that file is git-ignored
     (`*.out`) but regenerates from git in 2 min.
   - Consequence, as the lane says: OCERT's verifier on M50's own core (prior T1) is a consistency check of another
     generating set of the same ideal; nothing in the chain of [fc3ae9bc] needs it.
7. **Side identity.** In qexp's symbolic exports of (i) (`QEng(10, sym, sym, sym)`), (ii-a) (`QEng(10, sym, sym, 0)`) and
   (ii-b) (`QEng(9, sym, sym, 0, n2zero)`), D[1,1,0] = h0 D[0,0,1] and D[0,3,0] = (8h0 - g0) D[0,0,1] identically in the
   jets; the same holds in e50's (i) exports with its own and with qexp's pivot labels. **ACCEPTED (exact).** Engines:
   Singular `division` (`struct_rows.py`, rerun 2.8 s, remainders 0, quotients h0 and 8h0 - g0); flint proportionality
   (`chk_flint.py a1` reports e50's D[0,3,0] ~ D[0,0,1] with ratio 1/(8h0 - g0) for (i), (ii-a), (ii-b)); my Singular
   check on e50's exports (verdict 6). Consequences: 8h0 - g0 is not a guard of (AX)(i) in any elimination met so far
   (M50 v4's "inference" is now a fact); the two rows qexp drops at points are these multiples; the h0 = 0 caveat of
   verdict 4 is harmless at the ideal level. Why the rows are such multiples is unexplained (`rounds/R9/IDEAS.md` U6).
8. **Controls and reproduction (Part A item 1).** **Confirmed.**
   - Copied code: my own diff (`sed` line ranges + `diff`, not `inspect`) of `qexp.QEng.solve_stage` (l. 370-451)
     against `QLog.solve_stage` and of `e50line.Line.run` (l. 128-205) against `LineForced.run`: only the pivot log, the
     raw-label log, the forced selection (own selection kept as the else branch, without its rank assert), the `subst`
     hook (empty in Part A), the non-singularity assert and the prints. `diff_copies.py` reran with identical output.
   - Own-pivot control: `harm_sym.py --own --dump` (66 s) equals `swarm/M50/runs/line_sym.sing.out` (f8f14260...) after
     the header; its elimination equals M50's core (verdict 6).
   - Input hashes: every one matches the hash recorded where the fact was refereed (table of verdict 4; CORE10
     6760dd27...).
9. **Scope and common modes (result.md Sec. 1 "Scope", Sec. 4).** **Accepted, with two additions and one
   sharpening.** "Independent" means here: an independent implementation of the same formulas (M50 v1), compared
   exactly after harmonising two choices. Shared:
   - by design: M25's model and the formulas (T, D, chi, a1, p, (E0), gamma_3, c_3) and the label convention;
   - structure: e50's `line_data`, `smul`, `sinv1` follow qexp's `line_series`, `xs_mul`, `xs_inv` (M50 v1, Errors 3);
   - python-flint in both exporters and in CORE10's elimination (not in M50's elimination, not in `chk_sing.py`);
   - choices taken from the first pipeline: the c-jet pivot labels (from qexp) and, by M50's design, the elimination
     order (`elim_line.py` ORDER9/ORDER10 = CORE10's order); result.md names only the first (addition 1). Both are
     choices, not polynomials: e50 computes its own Delta_w = const * g0^e, and Lemma 1 makes the ideal independent of
     them;
   - both exporters run in one Python process in `harm_sym.py`/`harm_gen.py`; e50 imports nothing from qexp
     (addition 2; harmless).
   - Not checked: M25's model; qexp's Fact E as a proof; the raw rows of the two exporters directly (they are compared
     only after the c-jet elimination). Sharpening of "what the identity adds to Fact E": for every export of verdicts
     1 and 4, (A1)/(B), Lemma 1 and e50's asserts give the conclusion of Fact E (the conditions generate the elimination
     ideal of the raw system, where h0 g0 s0 != 0) for e50's raw system, an independent implementation of the same model.
10. **Heuristic remarks (result.md Sec. 10, second and third bullets).** The Delta exponents (2, 0, 0, 1, 4, 9 with
    qexp's labels; 2, 0, 1, 4, 8, 14 with e50's own) are exact data of these runs; "only g0 is ever inverted" holds for
    them (h0 on the line g0 = -16 h0). Graded heuristic as stated; no objection.

## Errors and overstatements

1. `result.md` Sec. 1, (A1): "Q_lab = E_lab for 54 of the 55 labels". The two checkers verify a stage-preserving
   bijection with ratios 1 (54) and h0 (qexp's D[1,1,0]); label equality is checked only by `prior/harm_sym.py` in memory
   (flint). Correct statement: verdict 1. No consequence.
2. `result.md` header and Sec. 3: "two checkers that share no code". True for code; they share the bookkeeping design
   and the input formats (verdict 3). The design is sound; say "no code" rather than "independent".
3. `result.md` Sec. 1, Scope: "The harmonised Singular run <=> its input where h0 g0 s0 (8h0 - g0)(2h0 - g0) != 0".
   Correct but conservative: both removed contents leave duplicates (8h0 - g0: verdict 7; 2h0 - g0: (A2) and
   C_14 = (2h0 - g0) C_2), so it holds where h0 g0 s0 != 0. The same widening applies to M50 REVIEW v3's open set and to
   the corollary (verdict 6).
4. `result.md` Sec. 4: the common modes omit the elimination order taken from CORE10 (verdict 9).
5. `result.md` Sec. 7: "Not done: ... exports of other lanes not in the brief's list (e.g. M52's split core input ...)".
   M52's split core runs the call of `iia_L10.json` in memory, so Part B covers its exporter link (verdict 4).
6. Records, no effect: `runs/a1_sing.txt` and the Part B e50 hashes in `runs/hashes.txt` come from earlier versions of
   `chk_sing.py` and `harm_gen.py`; the committed scripts reproduce the verdicts and the files up to the header line.

## Graph changes

- CORE10 [73a41666]: the CLAIM entry (sample points mod 4 primes, M50 v2, v5) replaced by an exact entry, ACCEPTED
  (verdicts 1-2), checked by e50.
- e50 [4031ca90]: the CLAIM entry (raw ideals at sample points, M50 v2) replaced by an exact entry, ACCEPTED (verdicts
  1, 2, 4), covers the agreement with qexp's exports and CORE10; a note on the M50 v3 entry (also on 8h0 - g0 = 0);
  status stays partial.
- qexp [8da8c3b8]: the CLAIM entry (M54 v4, the (ii-b) line at 4 points) replaced by an exact entry, ACCEPTED
  (verdicts 1, 4), covers the exports listed; status stays partial (Fact E in outline).
- Exporter link of the Part B facts: `checked_by` e50 [4031ca90] and a note on the entry that reads the export:
  [73f54d5f] (M43 entry), [c4a63570], [1af6196b], [f54f8dbc], [ec334c80], [3fa6c8e6], [8906f171],
  [dc3f3ff7] (M57 Theorem 2 entry), [80e146af]. Statuses unchanged.
- New facts:
  - [a4731932] Pivot independence of unit-pivot eliminations (M62): lemma, proved (verdict 5).
  - [ec89daa4] M50's own core and CORE10 generate the same ideal (M62): side result, proved (verdict 6), over
    Q[h0, g0, s0][1/(h0 g0 s0)], stage 9 and 10.
  - [383be15b] D[1,1,0] and D[0,3,0] are multiples of D[0,0,1] (M62): side result, proved (verdict 7).
  - [a2adde55] M62's identity checkers: tool, proved (verdict 3); the new exact entries depend on it.
- `swarm/sw facts check` passes (0 errors, 0 warnings). A concurrent cluster-result check (M41 CEN3c/CEN3q, in
  `swarm/M52/REVIEW.md`) edited b99154b5, dc3541db and f55883cb meanwhile; those edits are not mine.

## Knowledge changes

- K57 (process.md) rewritten: harmonise the pivot labels first and compare polynomial by polynomial (exact); the
  sampled ideal-level comparison is the fallback; a set-wise matcher passes a swap across stages. Index line and the
  pitfall line "A rerun of the same exporter ..." updated.
- K42 (methods.md) rewritten (Scope): with qexp's c-jet pivot labels M50's pipeline gives CORE10 exactly; 8h0 - g0 is
  the content of D[0,3,0] = (8h0 - g0) D[0,0,1], not a guard.
- K58 (methods.md) rewritten (one bullet): a removed non-monomial content is a guard unless the quotient is already a
  generator; index pitfall line on `cleardenom` updated.
- `attempts.md`: (AX)(i) section (M43-M50 line: the identity is now exact; "Not tried: OCERT's verifier on e50's core"
  removed; an M62 line added); "Trust base" section rewritten.
- `review_log.md`: section "Review of M62 (21 Nov)".

## Ideas and unexplained observations

Added to `rounds/R9/IDEAS.md`:
- I14: the harmonised exact identity for (AX0): M35's adapted-variable engine against X29's exporter with M34's driver
  [dbdb7d35] (agreement only at sample points). The lane's idea (result.md Sec. 11), not tried.
- U6: D[1,1,0] = h0 D[0,0,1] and D[0,3,0] = (8h0 - g0) D[0,0,1] in all symbolic exports (verdict 7), unexplained.
- U3 rewritten: M50's core has CORE10's pivots exactly once the c-jet pivot labels agree (the g0-power differences
  were pivot choices).
- The lane's other idea (Lemma 1 as a referee's tool for ideal-level comparisons of logged unit-pivot eliminations) is
  in K57.

## Open ends

- No cluster request. Smallest next steps: I14 (one hour: do both (AX0) pipelines expose their pivot choice at one
  point?); the stage-11 exports when a stage-11 statement is used as evidence (`harm_gen.py 11 ...`, minutes); a full
  read of M25 (row 1 of `rounds/R8/RESULTS.md` Sec. 3); Fact E in full.
- For the orchestrator: `rounds/R8/RESULTS.md` Sec. 3, rows 2 and 8 ("e50 agrees ... at sample points mod p",
  "identity of the cores") are now exact for the exports of verdicts 1 and 4 (R8 is an archive; the current status file
  may want the line). The referee wrote `swarm/M62/review/` (`rerun.sh`, `referee_faults.py`, `own_d030.py`,
  `pass9_only.py`, `referee_log.txt`), cited above and in the new graph entries; keep them, or drop them together with
  those citations.

## Addendum (22 Nov 2026): X37's stage-9 export on g0 = -8h0 (11bdaf28)

Written 2026-11-22 15:43 by the batch referee of the prior-art checks M68, M69, M73 (R9 `RESULTS_REVIEW.md`, open end 2): the one
qexp export behind an exact fact that verdict 4 did not cover. Script `review/addendum_x37_s9.sh` (M62's scripts
unchanged; one new helper `review/spec_json.py`), log `review/addendum_x37_s9_log.txt`; core 8, under 3 GB, 31 s.
- Which file. [11bdaf28] is X37's stage-9 conditional (`swarm/X37/conditional_proof.md`): `resultants.py` ->
  `conditional.system_on_diagonal(level=9)` -> `generate.raw_export(9)`, which reads `swarm/X37/runs/iia_L9.raw.json`
  (not in git, 1018886 bytes, 18 Nov 22:07; sha256 d39979c1..., recorded nowhere in X37), written by
  `QEng(9, 'sym', 'sym', '0')` (n2zero False) through `QEng.dump`. qexp.py is unchanged since 17 Nov (8c026667).
- Fresh = stored: `qexp_dump.py 9 sym sym 0 0` writes the same JSON plus four keys (h0, g0, s0, n2zero) that X37's
  `raw_export` does not pass; without them it is byte-identical to the stored file. So the export is regenerable from
  git.
- e50 vs qexp, symbolic: `harm_gen.py 9 sym sym 0 0` (qexp's c-jet pivot labels of this call; e50's Delta = const x
  g0^e, e = 2, 0, 0, 1, 4): 37 rows each, stage counts 1, 2, 8, 8, 18; a stage-preserving bijection with 36 rows
  identical and qexp's D[1,1,0] = h0 times its partner, no extra rows. `chk_flint.py a1` PASS, `chk_sing.py a1` PASS
  (as verdict 4's (10, sym, sym, 0, 0) row, one stage lower). The flint checker also lists e50's D[0,3,0] as
  proportional to D[0,0,1] with the non-monomial ratio 8h0 - g0 (verdict 7's identity; informational, not a failure).
- The specialisation the conditional makes after the export's elimination, g0 -> -8 h0 (as h0 -> 0 for [ec334c80]):
  e50 with g0 = -8 h0 substituted in its raw rows before its elimination (`harm_gen.py 9 sym '*-8' 0 0 --pivcall sym
  sym 0`; Delta = const x h0^2, const, const, const, const x h0^2) against the stored export with g0 -> -8 h0
  substituted after it (`spec_json.py`; the checkers' own substitution argument takes integers only; no row becomes
  zero): 37 = 37 rows, every qexp row a non-zero constant or a constant times h0 times its same-stage e50 partner;
  both checkers PASS. On the line h0 != 0 (8h0 - g0 = 16 h0), so every ratio is a unit there.
- Tie to the certificate: X37's reduction from the stored file (`resultants.py --export`, 0.5 s) reproduces
  `swarm/X37/stage9_equations.json` byte for byte, and the three resultants have X37's recorded hashes
  (`runs/diag_s9_resultants.txt`; degrees 31, 33, 51, gcd 0).
- Control: one coefficient of the stored stage-9 row T[0,0,5] changed by +1 in a copy: FAIL in both checkers, at that
  row.
- **ACCEPTED (exact, two checkers), as an exporter identity for this call** (QEng(9, sym, sym, 0), and its
  specialisation at g0 = -8 h0). Scope: the exporter link only, as in verdict 4; X37's chart reduction and resultants
  are X37 REVIEW verdict 3 (not re-checked here beyond the byte-identical reproduction above). Graph: [11bdaf28]'s
  evidence names qexp in `depends_on` and e50 in `checked_by`, with this addendum.
