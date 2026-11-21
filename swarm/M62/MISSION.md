Last updated 2026-11-21 08:48 by the brief writer of M62 (Claude Opus 5.5)

You are lane M62 (Claude). Rules: rules/COMMON.md, rules/LANE.md, rules/CLUSTER.md.

# M62: CORE10 is the second engine's core, exactly (trust base of generic validity of (AX)(i)); then qexp's other exports

Kind: target lane, short; time box 2.5 h. Prior-art check, with first tests already run: `swarm/M62/PRIOR_ART.md` and
`swarm/M62/prior/`. Read it first.

## Question

Generic validity of (AX)(i) [fc3ae9bc] is proved, exactly and relative to qexp and CORE10. Its trust base has one
sampled link. M50's independently written second engine agrees with qexp's raw system and with CORE10 only at sample
points mod p (CLAIM: CORE10 [73a41666], second evidence; e50 [4031ca90]; M50 REVIEW v2, v5). The question is to
replace this by an exact statement.

The prior-art check found the right statement and measured it. Neither of the forms first proposed is the statement:
OCERT's verifier on M50's core passes but checks a different generating set, and an ideal-level comparison over
Q[h0, g0, s0] would be heavy. The cores of M50 and CORE10 differ only because the two exporters solve the c-jets from
different pivot rows. With qexp's c-jet pivot rows (labels only), the following holds in one checker (PRIOR_ART T3, T4):
- **(A1)** e50's 55 symbolic raw conditions equal qexp's: 54 are identical and D[1,1,0] differs by the factor h0.
- **(A2)** M50's Singular elimination of these rows (`swarm/M50/elim_line.py`, unchanged) returns CORE10 polynomial by
  polynomial, up to sign. CORE10's f_14 = (2h0 - g0) f_2 is merged with f_2. Its 18 pivots are `core10.log`'s up to
  sign, with the same stages (nr5 now comes from a stage-8 row, as in CORE10).

## What is known (pointers)

- **The chain, and where it reads CORE10:** `PRIOR_ART.md`, first section; M46 `theorem.md`; M49 REVIEW v1-v4;
  M43 `theorem.md` Prop. 1 and Lemma 2.
- **M50's engine and its caveats:**
  - `swarm/M50/result.md`, `REVIEW.md`: v1 (independence caveat: `line_data`, `smul` and `sinv1` follow qexp's
    structure), v3 (its elimination, exact), Error 6 (`gexpn` in `elim_line.py`; not triggered here).
  - Symbolically, with M50's own pivot rows: 9 of 55 raw rows proportional and 2 of 19 core polynomials proportional.
    The prior check reproduced the 9 of 55 (`prior/copy_control.txt`).
- **The first tests and their files.** These were run by the brief writer, with python-flint as the only checker:
  - T1: OCERT's verifier on M50's own core: 0 violations, 3 s.
  - T2: exact identity at points.
  - T3: (A1), symbolic, 70 s.
  - T4: (A2), 45 s plus 10 s, with two faults detected.
  - T5: the (ii-a) form (s0 = 0) and the (ii-b) form (s0 = 0, nr2 = ni2 = 0): 55 of 55 rows each.
  - Commands to regenerate them: `PRIOR_ART.md`.

## What is wanted

### Part A (required, at most about 1 h)

1. **Reproduce T3 and T4 from git, and compare the scripts with the originals.**
   - Run `prior/harm_sym.py --dump` and `elim_line.py`, then `prior/cmp_cores_prop.py`. Record the sha256 of every
     input and output: the CORE10 cluster file 6760dd27..., M50's files, and the dumped rows.
   - `prior/harm_p0.py` and `prior/harm_sym.py` contain copies of `qexp.QEng.solve_stage` and `e50line.Line.run`.
     Show by a diff against the originals that only the pivot logging and the forced pivot selection changed.
   - Or rewrite the scripts as subclasses with a minimal hook, and show that the output is unchanged (same hashes).
2. **A second checker for (A1) and (A2) that does not share code with the first.**
   - It runs in Singular, which reads both sides as text.
   - CORE10 is converted from `coresym_L10.json.gz` by a converter of your own. It must not use m46lib, the M62 prior
     parser or python-flint; for example plain `json` plus `fractions` writing Singular text.
   - qexp's symbolic export is written by `qexp.QEng.dump` (JSON) and converted the same way.
   - The checker tests P_i - s_i Q_j == 0 with s_i = +-1, f_14 - (2h0 - g0) f_2 == 0, and that the matching uses
     every polynomial on both sides.
   - It prints the sha256 of every file it reads. Read its full output: Singular continues after a read error.
3. **Faults** in both checkers, each detected:
   - a coefficient changed on a monomial that occurs;
   - a term deleted;
   - two polynomials swapped across stages;
   - one raw row of the dumped e50 export changed. (A1) must fail. (A2) must fail too, unless the change lies in the
     ideal; choose one that does not, and say so.
4. **The exact statement in `result.md`.**
   - Scope: symbolic (h0, g0, s0); polynomial identities over Q[h0, g0, s0].
   - Where each pipeline is equivalent to its raw system:
     - CORE10 where h0 g0 s0 != 0;
     - the harmonised Singular run where h0 g0 s0 (8h0 - g0)(2h0 - g0) != 0 (its two non-monomial contents).
   - The common modes that remain: M25 Lemma 1 and the formulas, by design; the structure of `line_data`, `smul` and
     `sinv1`; python-flint in both exporters; the c-jet pivot labels taken from qexp. The last one is a choice, and
     the harmonised blocks have Delta = const * g0^e.
   - Do not claim that qexp, Fact E or M25's model is checked. Say what the identity adds to Fact E: e50's own check
     that the same pivot blocks have Delta = const * g0^e.
5. **Optional, 15 min: relate M50's original core to CORE10 by the ideal.** Write a short proof that the c-jet
   elimination ideal does not depend on the invertible pivot block (Delta a unit off g0 = 0). Then M50's core
   (`elim_sym.core.out`, own pivots) generates the same ideal as CORE10 over Q[p][1/(h0 g0 s0 (8h0 - g0))]. This is
   relative to M50's exact elimination (v3). T1 then becomes a consistency check, no longer needed for the chain.

### Part B (time-boxed, at most 1.5 h, after Part A): the same identity for qexp's other exports behind ACCEPTED exact facts

`rounds/R8/RESULTS.md` Sec. 3, row 2 says that e50 agrees with qexp only at sample points mod p. For each export below:
- find the exact qexp call (L, h0, g0, s0, n2zero, line mode `'*c'`) and the stored file the certificate read (sha256);
- record qexp's c-jet pivot rows for that call;
- run e50 with the same specialisation. Substitute the fixed values in the raw rows before the c-jet elimination: 0,
  constants, or g0 -> c h0 on lines. `prior/harm_sym.py` already does s0 = 0 and nr2 = ni2 = 0;
- compare the result exactly with the stored file. A fresh qexp run is not enough unless it equals the stored file.

The exports, in this order:
1. M43 Prop. 1: qexp at p0, 53 conditions. T2 already gives proportionality there.
2. M31 Theorem 1, (ii-b) off 16h0 + g0 = 0 [c4a63570]: `swarm/M31/runs/iib_L9.json` and the chart exports its SLP
   certificates read. See `swarm/M31/theorem.md` Sec. 3 and `verify_iib.sh`.
3. M54, (ii-b) on 16h0 + g0 = 0 [1af6196b]: the line export at stage 10.
4. X37's chart B [f54f8dbc] and X37's h0 = 0 certificate [ec334c80]. Then M53 g0 = 6 [3fa6c8e6] and M57 [8906f171],
   whose inputs are X37's chart B and qexp.

Use the flint checker and, for the items you finish, the Singular checker of Part A. A mismatch is a finding: localise it
(stage, label, a rational point where it shows, which branch of either exporter), report it at once
(`swarm/sw sync M62 CLAIM ...`), and do not "fix" either exporter.

## What we learn

- **If it works (A).** CORE10, the polynomials that M46, M49's OCERT and M60 read, is reproduced exactly by an
  independently written exporter and elimination. The CLAIM evidence on CORE10 and e50 becomes exact. Generic validity
  then rests on the shared model and formulas and on flint arithmetic, not on sampling.
  - A lesson for the referee to weigh: compare independent pipelines exactly after harmonising their pivot choices
    (labels only). K57's sampled ideal-level comparison then becomes the fallback.
- **If it works (B).** The exporter link of the listed exact (AX) facts becomes exact in the same sense. This is row 2 of
  the trust-base table.
- **If it fails.**
  - (A) is measured already. A failure means a reproduction problem: nondeterminism, a changed file, a stale cache.
    Find it before anything else.
  - A (B) mismatch is a finding about qexp or e50 on a special parameter set. `swarm/sw facts revoke <id> --dry-run`
    lists the facts it would touch; name them in `result.md`.

## Required reading

`PRIOR_ART.md` ("Required reading" lists the files, facts and knowledge entries), `rules/LANE.md`, and
`knowledge/INDEX.md`. Its tool pitfalls are most important here: Singular checkers, "a rerun is not a second engine",
and evidence that git ignores.

## Standards and controls

- **Exact only.** Every identity is a polynomial identity over Q[h0, g0, s0], or over Q at a point for B1. No mod-p
  step anywhere.
- **Two checkers for (A1), (A2) and each finished B item**: flint, and Singular off flint and off the first checker's
  loaders. Fault-inject both. Every checker prints the sha256 of what it read.
- **Controls:**
  - the own-pivot run must reproduce M50's `line_sym.sing.out` (sha256 f8f14260..., compared after the header line);
  - the copied code differs from the originals only in the pivot lines (diff);
  - CORE10 is read from the cluster file with its pinned sha256 6760dd27..., not only through a cache.
- **Files and git.** Nothing over 2 MB in git. Large intermediate files go to scratch, with their sha256 and the
  command that regenerates them. Cited evidence is `.txt`; check it with `git ls-files`.

## Cores, model, limits

- Cores 4-7 (`swarm/.state/M62.cores`), one heavy run at a time. 3 GB is enough: the largest run of the prior check
  used 0.55 GB.
- Model: Opus at maximum effort.
- No cluster.
- Write only inside `swarm/M62/`. Do not edit M31, M43, M49 or M50 files; copy or subclass them.

## Stop criterion and deliverable

Stop when one of these holds:
- Part A is done (items 1-4, with both checkers and the faults) and Part B is done or has had its 1.5 h;
- a mismatch in Part A has been localised and reported;
- the 2.5 h are used.

Deliverables:
- `swarm/M62/result.md`: the exact statements with their scope and common modes, a table of the exports compared with
  their hashes and results, what failed, and the knowledge candidates;
- `NOTES.md`, kept current;
- the scripts;
- the logs as `.txt`.
