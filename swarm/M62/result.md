Last updated 2026-11-21 09:50 by M62 (Claude Opus 5.5)

# M62 result: CORE10 is the second engine's core, exactly; qexp's other exports equal e50's

Evidence words as in `rules/COMMON.md`. Everything below is **exact** (polynomial identities over Q[h0, g0, s0], or
over Q at a point), checked by **two checkers that share no code**: `chk_flint.py` (python-flint, own text parser,
CORE10 read from the cluster file) and `chk_sing.py` (Singular does every identity; the JSON exports are converted to
Singular text by `tosing.py`, standard library only; no flint, m46lib, qslib or prior-check code). Both print the
sha256 of every file they read and were fault-injected (Sec. 3). **Unrefereed.** Large files are in the session
scratch directory (`<scratch>` = `/tmp/claude-1000/-home-d92-Code-mhd/67fe763b-ccb5-459c-80d4-fcdf4052e1b3/scratchpad/m62`),
with sha256 in `runs/hashes.txt` and regeneration commands in Sec. 8.

## 1. The exact statements (Part A)

Notation. Q_lab: the conditions of qexp `QEng(10, 'sym', 'sym', 'sym')` (stages 5-10, 55 rows, written by qexp's own
`QEng.dump`: sha256 d098f96d..., byte-identical to `swarm/M31/runs/i3_L10.json`). E_lab: the conditions of M50's
exporter e50 (`e50.Exporter(10, 'sym')`, c-jet elimination of `e50line.Line.run`, copied in
`prior/harm_sym.py` `LineForced.run`) with the c-jet pivot rows set to qexp's (labels only; Sec. 2), dumped to
`<scratch>/harm_sym.sing` (sha256 da0bfc68...). C_0..C_18: CORE10 (`rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz`,
sha256 6760dd27..., read directly, "stage10"; C_0..C_4 = its "stage9"). K_0..K_17: the core written by M50's
`elim_line.py` (unchanged) from E (`<scratch>/harm_elim.out.core`, sha256 c7592709...).

**(A1)** As polynomials in Z[h0, g0, s0][a_n, s_j, nr_n, ni_n]: Q_lab = E_lab for 54 of the 55 labels, and
Q_D[1,1,0] = h0 · E_D[1,1,0]. Each pair has the same stage; the matching is a bijection.
(`runs/a1_flint.txt`, `runs/a1_sing.txt`.)

**(A2)** K_i = ε_i C_π(i) with ε_i = ±1 (signs - - - + + - + + + + + - - - + + + -), π(i) = i for i <= 13 and
π(i) = i + 1 for i >= 14, a bijection onto {0..18} \ {14} with equal stages (five of stage 9, thirteen of stage 10);
C_14 = (2h0 - g0) C_2 (the Singular run divided this content out and merged the row with C_2); the 18 pivots of the
run (variable, stage, polynomial) equal `core10.log`'s up to sign, in the same order. (`runs/a2_flint.txt`,
`runs/a2_sing.txt`; both checkers find the same matching and signs.)

Scope and where each pipeline is equivalent to its raw system:
- qexp's conditions <=> qexp's raw stage-<=10 system where g0 != 0 (Fact E: pivots rational * g0^e, g0-content
  stripped); CORE10 <=> qexp's raw system where h0 g0 s0 != 0 (pivots constant * monomials, strips h0, g0, s0).
- e50's conditions <=> e50's raw system where h0 g0 s0 != 0 (Delta_w = const * g0^e; `strip` divides by h0, g0, s0).
- The harmonised Singular run <=> its input where h0 g0 s0 (8h0 - g0)(2h0 - g0) != 0: its two non-monomial
  contents, 8h0 - g0 (raw D[0,3,0], as in M50) and 2h0 - g0 (`runs/a1_elim_line.txt`).
- Proof of these equivalences, and of the independence from the pivot block: `lemma_pivot.md` (Lemmas 1, 2).

Controls and reproduction (Part A item 1):
- T3 and T4 rerun from git: the dump and the core have the prior check's hashes (da0bfc68..., c7592709...); the prior
  flint comparison gives 18 of 18 again (`runs/a1_harm_sym.txt`, `runs/a1_elim_line.txt`, `runs/a1_cmp_cores_prop.txt`).
- Copied code (`diff_copies.py`, `runs/a1_diff_copies.txt`): `QLog.solve_stage` differs from `qexp.QEng.solve_stage`
  only by the pivot log, the raw-label log and the removed verbose print; `LineForced.run` differs from
  `e50line.Line.run` only by the forced pivot selection (own selection kept as the else branch), a `subst` hook (empty
  in Part A), a non-singularity assert and the print.
- Own-pivot control (`runs/a1_own_control.txt`): with e50line's own pivots the copied code reproduces M50's
  `line_sym.sing.out` (sha256 f8f14260...) byte for byte after the header, and 9 of 55 rows proportional, as M50.

## 2. qexp's c-jet pivot rows used (labels), and e50's Delta

(i), symbolic: 5: T[0,1,0], T[0,0,1]; 6: T[1,1,0], T[1,0,1]; 7: T[0,3,0], T[0,2,1], T[0,1,2], T[2,0,1];
8: T[1,3,0], T[1,2,1], T[1,1,2], T[3,0,1]; 9: T[0,3,2], T[0,4,1], T[0,5,0], T[2,2,1], T[0,1,4], T[4,0,1];
10: T[1,5,0], T[1,4,1], T[1,3,2], D[3,3,0], T[1,1,4], T[5,0,1]. e50 computes Delta_w = const * g0^e with
e = 2, 0, 0, 1, 4, 9 for w = 5..10. The other calls: `runs/partB/*_harm_gen.txt` (every Delta is a constant times a
power of g0, or of h0 on the line g0 = -16 h0).

## 3. Faults (Part A item 3): all detected, by both checkers, at the right rows

`faults.py` (text edits; `runs/a3_faults_made.txt`), `run_faults.py` (`runs/a3_faults.txt`, reasons in
`runs/a3_fault_reasons.txt`, full logs `runs/faults/`):

| fault | file | flint | Singular |
|---|---|---|---|
| coefficient +1 on an occurring monomial, stage-9 raw row 20 | dump | FAIL (row 19 / T[0,0,5]) | FAIL (row 20) |
| last term deleted, stage-10 raw row 50 | dump | FAIL | FAIL |
| raw rows 4 (stage 7) and 12 (stage 8) exchanged | dump | FAIL (both rows) | FAIL |
| raw row changed: stage-5 row D[0,0,1], -4 nr2 -> -5 nr2 | dump | FAIL (A1) | FAIL (A1) |
| the same, then M50's elimination: a core of 36 polynomials | core | FAIL (A2) | FAIL (A2) |
| coefficient +1, stage-9 core polynomial 3 | core | FAIL | FAIL |
| last term deleted, stage-10 core polynomial 10 | core | FAIL | FAIL |
| core polynomials 2 (stage 9) and 13 (stage 10) exchanged, stage tags kept | core | FAIL | FAIL |

- The raw-row change is not in the ideal it changes: the stage-<=5 ideal is principal, generated by D[0,0,1] = f,
  and f - nr2 is no Q(h0, g0, s0)-multiple of f (f has several jet monomials). So (A2) had to fail, and it does.
- The prior check's `cmp_cores_prop.py` does NOT detect the stage swap (18 of 18, `runs/a3_prior_checker_on_swap.txt`):
  it matches polynomials as a set. Both new checkers compare stages.
- Part B paths (duplicates, specialisation): two more faults, both detected by both checkers (`runs/b_faults.txt`).

## 4. Common modes that remain (Part A item 4)

- By design: the model and the formulas (M25 Lemma 1: T, D; the chi expansion; a1, p, (E0), gamma_3, c_3).
- Structure: e50's `line_data`, `smul`, `sinv1` follow qexp's `line_series`, `xs_mul`, `xs_inv` (M50 REVIEW v1,
  Errors 3; checked by reading; `linecheck_q.py` checks the dictionary from first principles at two rational points).
- Arithmetic: python-flint in both exporters (and in the first checker; the second checker is Singular).
- The c-jet pivot labels are taken from qexp (a choice, no polynomial is taken). Lemma 1 shows that the ideal does
  not depend on it.
- Not checked here: qexp, Fact E and M25's model as such. What the identity adds to Fact E: e50 computes the same
  pivot blocks itself and finds them invertible off g0 = 0 (Delta_w = const * g0^e), and the conditions it then
  writes are qexp's, polynomial by polynomial. The sampled agreement (CORE10 [73a41666] and e50 [4031ca90] second
  evidence, M50 REVIEW v2, v5) becomes an exact identity.

## 5. M50's original core and CORE10 (Part A item 5, optional): same ideal

`lemma_pivot.md`, Corollary: M50's own-pivot core (`swarm/M50/runs/elim_sym.core.out`, 19 polynomials) and CORE10
generate the same ideal of Q[h0, g0, s0][1/(h0 g0 s0 (8h0 - g0))][s1v, s2v, nr2, nr3, ni2] (also the stage-9 parts).
Written proof, relative to (A1), the code checks of both exporters and M50's exact elimination (REVIEW v3). M50 REVIEW
Error 6 (`gexpn`) is not triggered: the pivots of both runs are printed as polynomials and equal CORE10's monomials.
Consequence: OCERT's verifier on M50's own core (prior T1) is a consistency check; the chain behind fc3ae9bc does not
need it.

## 6. Part B: qexp's other exports behind ACCEPTED exact facts

Method (`harm_gen.py`, `run_partB.py`): qexp's pivot labels for the certificate's call (QLog); e50 with (h0, g0, s0)
symbolic, the fixed values substituted in its RAW rows before the c-jet elimination (constants; g0 -> -16 h0 for
qexp's line mode `'*-16'`; s0 -> 0; nr2, ni2 -> 0 for n2zero), forced pivots; then both checkers against the STORED
file. A fresh qexp dump was compared byte for byte with each stored file. Rule for rows qexp drops (it drops a
condition identical to an earlier one; e50 keeps it): an extra e50 row must be a term multiple of a qexp row of lower
or equal stage. Results (`runs/b1_p0.txt`, `runs/b2_b4.txt`, `runs/b5_*.txt`, details `runs/partB/`):

| fact(s) | qexp call (L, h0, g0, s0, n2zero) | stored file read by the certificate (sha256) | fresh = stored | e50 vs stored | both checkers |
|---|---|---|---|---|---|
| M43 Prop. 1 (in 73f54d5f) | (10, 1, -2, 3/2, 0) | none: the checkers call qexp at p0 (fresh dump 8754e8b1) | n/a | 53 rows identical; 2 extra e50 rows (D[1,1,0], D[0,3,0]) = D[0,0,1] | PASS |
| c4a63570 charts A, B | (9, sym, sym, 0, 1) | `swarm/M31/cert/iib_L9.json` = `runs/` copy (e33a5917) | yes | 36 identical, D[1,1,0] ratio h0 | PASS |
| c4a63570 chart C | (9, 0, sym, 0, 1) | `swarm/M31/cert/iib_h0_L9.json` (71df1c96) | yes | 34 identical; 2 extra e50 rows = lower rows | PASS |
| M31 Thm 1' (chart D2); M54 step 3 | (9, sym, *-16, 0, 1) | `swarm/M31/cert/iib_A_L9.json` (bccb797f) | yes | 32 identical; 2 extra = D[1,0,1] | PASS |
| 1af6196b (M54) | (10, sym, *-16, 0, 1) | `swarm/M54/runs/iib_A_L10.json` (0a93ee55) | yes | 50 identical; 2 extra = D[1,0,1] | PASS |
| f54f8dbc, 8906f171 (plane), 3fa6c8e6, ec334c80 | (10, sym, sym, 0, 0) | `swarm/M31/runs/iia_L10.json` (589e1d85; not in git; = `swarm/M41/mkexport.py iia`) | yes | 54 identical, D[1,1,0] ratio h0 | PASS |
| ec334c80 (X37, h0 = 0) | the plane export specialised at h0 = 0 after its elimination | same file, h0 -> 0 (D[1,1,0] -> 0) | yes | e50 with h0 = 0 substituted before the elimination (plane pivots): 54 rows, ratios ±1, ±2, ±g0 | PASS |
| 3fa6c8e6 (M53, g0 = 6) | the plane export at g0 = 6 | same file, g0 -> 6 | yes | 55 rows, constant ratios, D[1,1,0] ratio 2 h0 | PASS |

Scope of Part B:
- It upgrades the exporter link of these facts: the stored export equals an independently written exporter's,
  exactly. It does not check the reductions after the export (X37's chart-B construction, the SLP reductions, M53's and
  M57's certificate tools) or the model.
- h0 = 0. qexp keeps the factor h0 of D[1,1,0], e50 strips it, so e50's symbolic export is NOT a second engine on
  h0 = 0. For the one use that specialises a symbolic export at h0 = 0 (X37's certificate reads the plane export with
  h0 -> 0), the direct run (row 7 of the table) closes this: both pipelines lose D[1,1,0] there, and the other 54 rows
  agree. Elsewhere the ratio h0 is a unit.
- The extra e50 rows at points and on special lines are exact multiples of lower qexp rows (the Singular checker
  verifies Q_j = m E_i for each), so the ideals agree.

## 7. What failed, open ends

- Nothing failed. No mismatch in Part A or Part B. No cluster request.
- Not done: the (AX0) analogue (M35's engine against X29's exporter with M34's driver, CLAIM at sample points;
  [dbdb7d35]); the stage-11 exports; exports of other lanes not in the brief's list (e.g. M52's split core input,
  `i_161_L10.json`, `iia_h0_L9.json`).
- `swarm/M31/runs/iia_L10.json` and `i3_L10.json` are not in git (3.8 MB, 11.8 MB); their hashes are reproduced
  by a fresh qexp run (Sec. 6, `runs/a1_qexp_dump.txt`).

## 8. Files and regeneration (from the repository root; about 6 min on cores 4-7, at most 0.6 GB)

    S=<scratch>; mkdir -p $S/w_a1 $S/w_a2
    SW_TIMEOUT=1500 swarm/sw run M62 swarm/M62/prior/harm_sym.py --dump $S/harm_sym.sing        # T3, 65 s
    SW_TIMEOUT=1500 swarm/sw run M62 swarm/M50/elim_line.py $S/harm_sym.sing $S/harm_elim.out sym   # T4, 40 s
    swarm/sw run M62 swarm/M62/qexp_dump.py 10 sym sym sym 0 $S/qexp_sym_L10.json                # 17 s
    swarm/sw run M62 swarm/M62/chk_flint.py a1 $S/harm_sym.sing $S/qexp_sym_L10.json
    swarm/sw run M62 swarm/M62/chk_sing.py a1 $S/harm_sym.sing $S/qexp_sym_L10.json $S/w_a1
    swarm/sw run M62 swarm/M62/chk_flint.py a2 $S/harm_elim.out.core $S/harm_elim.out.core.log rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz
    swarm/sw run M62 swarm/M62/chk_sing.py a2 $S/harm_elim.out.core $S/harm_elim.out.core.log rounds/R8/cluster_out/M43_CORE10/coresym_L10.json.gz $S/w_a2
    swarm/sw run M62 swarm/M62/faults.py $S/harm_sym.sing $S/harm_elim.out.core $S/faults
    SW_TIMEOUT=2400 swarm/sw run M62 swarm/M62/run_faults.py $S
    SW_TIMEOUT=2400 swarm/sw run M62 swarm/M62/run_partB.py $S                                     # Part B, 2 min
    swarm/sw run M62 swarm/M62/harm_gen.py 10 0 sym 0 0 $S/partB/b5_iia_h0_e50.sing --pivcall sym sym 0
    swarm/sw run M62 swarm/M62/chk_flint.py a1 $S/partB/b5_iia_h0_e50.sing swarm/M31/runs/iia_L10.json h0=0
    swarm/sw run M62 swarm/M62/chk_sing.py a1 $S/partB/b5_iia_h0_e50.sing swarm/M31/runs/iia_L10.json $S/partB/w_b5_h0 h0=0
    (g0 = 6: the same with "sym 6" and g0=6; the own-pivot control: harm_sym.py --own --dump, see runs/a1_own_control.txt)

Scripts: `diff_copies.py`, `qexp_dump.py`, `harm_gen.py`, `chk_flint.py`, `chk_sing.py`, `tosing.py`, `faults.py`,
`fault_row.py`, `run_faults.py`, `run_partB.py`, `struct_rows.py`. The Singular check scripts and their full outputs:
`runs/singular/`.

## 9. Knowledge candidates

- K57 (rewrite): to compare independent exporters or eliminations, first harmonise their pivot choices (labels only,
  taken from one of them) and compare polynomial by polynomial: an exact identity with no sampling and no Gröbner
  basis (M62: CORE10 = e50's core; qexp's (ii) exports = e50's). The sampled ideal-level comparison is the fallback
  for pipelines whose pivots cannot be matched. Pivot independence of the ideal: `swarm/M62/lemma_pivot.md`.
- Pitfall (tools): a checker that matches polynomials as a set passes a swap of polynomials across stages
  (`prior/cmp_cores_prop.py`, demonstrated); compare stage labels too, and check the files that the next step reads,
  not objects in memory.
- Pitfall (exporters): two exporters that strip different guard factors (qexp: g0 only; e50: h0, g0, s0) are equal off
  the guard loci only; a symbolic export specialised after its elimination onto a guard locus (h0 = 0) needs a direct
  run there (M62 Sec. 6).

## 10. What this says about the structure (graded)

- Exact: the two exporters' raw systems are the same polynomial system once the pivot labels agree; M50's differences
  (9 of 55 rows, 2 of 19 core polynomials) were pivot choices only.
- Exact (Singular, `struct_rows.py`, `runs/struct_rows.txt`): in qexp's symbolic exports (i), (ii-a) and (ii-b),
  D[1,1,0] = h0 · D[0,0,1] and D[0,3,0] = (8h0 - g0) · D[0,0,1]: the stage-6 row D[1,1,0] and the stage-7 row D[0,3,0]
  add nothing to the stage-5 condition. This explains M50's content 8h0 - g0 of D[0,3,0] (M50 REVIEW v4: "the row
  reduced to zero in CORE10's elimination"), the two rows qexp drops as duplicates at points, and why 8h0 - g0 is not a
  guard of (AX)(i). Heuristic: the low stages carry fewer independent conditions than labels; a count of conditions
  per stage should use ranks (K9).
- Heuristic: the pivot blocks of the harmonised runs have Delta = const · g0^e with e growing with the stage (2, 0, 0,
  1, 4, 9); only g0 is ever inverted in the c-jet step, as Fact E says.

## 11. New ideas and unexplained observations

- Idea: the same harmonised identity for (AX0): M35's engine against X29's exporter with M34's driver (dbdb7d35,
  CLAIM at sample points). The tools here (`harm_gen.py` pattern: record pivot labels in one exporter, force them in
  the other, compare both ways with stages) carry over if the second exporter exposes its pivot choice.
- Idea: `lemma_pivot.md` Lemma 1 makes "different pivots, same ideal" a proved statement; a referee can use it to
  accept ideal-level comparisons of eliminations that log their pivots as units, without sampling.
- Unexplained: why D[1,1,0] and D[0,3,0] are multiples of D[0,0,1] with exactly the factors h0 and 8h0 - g0 (a
  symmetry of T, D at low order?). Not pursued.
