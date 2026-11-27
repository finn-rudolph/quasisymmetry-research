Last updated 2026-11-26 21:42 by the referee of M105 (Claude Opus 5.5)

# Review of M105: guard weights by default (qslib.weights, qslib.calibrate, the F4 profile, the rule draft)

Read: `MISSION.md`, `PRIOR_ART.md` (Sec. 0-10) with `prior/`, `result.md`, `NOTES.md`, `checks/ident105.py`,
`cluster/` (README, `calx43.py`, `calm93.py`), `runs/`; the whole uncommitted qslib diff line by line (`git diff
qslib/`; the new `qslib/weights.py`, `qslib/calibrate.py`, `qslib/tests/test_weights.py`,
`qslib/tests/test_calibrate.py`); `swarm/M88/cluster/f4prof.py`, `swarm/M104/prof104.py`; K70, facts f254848b and
7ec0b7a5; `rounds/R11/JOBS.md` (M93/GATE, X43/PLANEBOUND, M105 rows), `rounds/R11/cluster_out/M93_GATE/`; M90's and
M91's reviews (the standard). Every computation ran through `swarm/sw run M105` on cores 12-15, at most two heavy
processes at a time. My scripts and logs: `review/`.

## What I reran

| What | Command | Time | Result |
|---|---|---|---|
| qslib suite, the lane's diff | `MALLOC_ARENA_MAX=2 swarm/sw run M105 -m pytest -q qslib/tests` | 338 s | 385 passed, none skipped (`review/qslib_suite_1.txt`) |
| qslib suite, with my fixes | the same | 340 s | 385 passed (my test lines are inside existing tests) (`review/qslib_suite_2.txt`) |
| msolve master suite | `swarm/sw run M105 -m qslib.msolve suite` (not recorded) | 72 s | PASS, 779 checks, fingerprint a67c0a6b (`review/msolve_suite.txt`) |
| `checks/ident105.py` (a copy writing to a scratch directory) | `x43 prof`, then `m93` | 8 s, 98 s (1.3 GB) | 0 DIFF on all 43 checks; the ni3 twin's full sha256 (47df6b3c...c187) equals `rounds/R11/cluster_out/M93_GATE/in_30644428.txt` (the lane compared a prefix) (`review/ident105_rerun.txt`) |
| backward compatibility | `review/compat.py` against a copy of HEAD's qslib | 1 s | see verdict 1 (`review/compat.txt`) |
| the invariance table, Singular as the engine | `review/invariance.py` | 3 s | see verdict 2 (`review/invariance.txt`) |
| `f4_profile` on spliced real logs | `review/segtest.py` | 1 s | see verdict 3 (`review/segtest.txt`) |
| the line check, M93 nr2 k 3 | `SW_MEM_GB=5 ... -m qslib.calibrate ...nr2_k3.ms --par t,u,v --linalg 2 --cap 3.5 --lines 2` | 34 s | L0 (seed 104) as the lane's to 0.1 CPU s; L1 (new) the same F4 counts; WEIGHTED 2.32x (`review/cal_nr2.txt`) |
| the line check, M93 ni3 k 8, another line | the same with `--seed 7 --timeout 900` | 463 s | WEIGHTED 2.16x (1042 / 482 CPU s, 1.52 / 0.68 GB), largest matrix 9.1x smaller in area, same rounds and zero reductions as the lane's line (`review/cal_ni3.txt`) |

## Verdicts

1. **Backward compatibility of `qslib.msolve`** (claim 1). ACCEPTED. `import qslib.msolve` loads no third-party
   module (checked in a fresh interpreter); `weights` and `calibrate` import only the standard library too. Against
   HEAD's `qslib/msolve.py` (`review/compat.py`): `format_input` gives the same text and the same WrittenInput on 300
   random families (characteristic 65521, 65519, 7 and 0; strings, sympy expressions, dicts, a flint polynomial;
   guards, targets, `aux_last`, `keep_unused`, another guard prefix; the same refusals where HEAD refuses); `write_input`
   and `extend_input` the same bytes on 40 files; `Run` keeps its fields in their order with `cpu_seconds` appended
   (default None); every old public name and every old parameter is kept, new parameters have defaults. Callers: 203
   files call `write_input` / `format_input`, all through the unchanged defaults; no code outside `qslib/msolve.py`
   builds an `msolve.Run` positionally (the `Run(` in `qslib/singular.py` is another class). The qslib suite (385
   passed, before and after my fixes) and the master suite (779 checks) pass, as the lane reported.
2. **The writers (`kummer`, `reweight`, `guard_reweighted`, `write_input(..., guard_weight=)`) and `restrict_to_line`:
   ACCEPTED (exact, as a tool).** Read line by line. The substitution is a map of exponents, injective on monomials,
   with the 32767 bound checked; `guard_variables` finds exactly the rows z^d G - c with z in no other row, one exponent
   d, a non-zero constant c and no other z-free term (target rows too, by design); `restrict_to_line` expands
   prod (a_i + b_i t)^{e_i} with cached powers, reduces mod p, puts t in the first parameter's place and refuses a row
   that becomes a constant or 0. Independent checks: the lane's tests against sympy's substitution and against
   evaluation at 20 points of lines with 1-3 parameters (char p and 0, fault injection); my rerun of the identities
   (verdict 5); my regex substitution of HEAD's text for `guard_weight` / `target_weight` on 300 families
   (`compat.py`); and the invariance table with Singular as the engine (`review/invariance.py`, three random
   zero-dimensional systems with a guard at 65521 and over Q): vdim 4 -> 24 under x -> x^2 with the guard at g = 3
   (x 2 x 3), the contraction to K[y] (y not substituted; `eliminate`) the same reduced basis, `[1]` through the guard
   at g = 1, 2, 3, 5, membership of six guard-free polynomials unchanged over Q. The algebra (README, "What a weighted
   run's answer means") is right: K[v'] is free of rank prod k over K[v], so extension and contraction commute with
   the substitution for `[1]`, membership, colon ideals and contractions to unsubstituted variables, and
   dim_K B/IB = prod k * dim_K A/I. `read_weights`, the median and `lambda_star` read the input exactly (lambda* equal
   to `prof104.py`'s lambda_c maximum on Bs (3) and Z2P (2/3), and to a brute force in the tests); the median and
   lambda* are heuristic numbers, as the docstrings say. `random_lines` draws a_1, b_1, a_2, b_2, ... and is cal104's
   draw for two parameters (line files identical, verdict 5).
3. **The `qslib.msolve` additions** (claim 3): `Run.cpu_seconds`, `f4_profile` / `F4Profile` / `F4Segment`, the command
   lines `weights`, `reweight`, `profile`. ACCEPTED. `cpu_seconds` is `ru_utime + ru_stime` of `os.wait4` on msolve's
   own pid (`taskset` execs msolve), also after a kill, None when msolve did not start. `f4_profile` equals `f4prof.py`'s
   totals on the 17 single-run logs (rerun). Segments (`review/segtest.py`): on each of the 17 real logs, cut inside a
   random row, the old driver's glued marker and the new form's own-line marker, then a fresh launch with the whole log:
   the current computation's totals equal the whole run's in both forms, the killed segment keeps its own rows (the cut
   row counted only when complete), and `f4prof.py` on the same text adds the killed segment (e.g. 9749 rounds for a
   5017-round run); a launch followed by a restore sums both parts as documented (upper bounds). The "complete row before
   a glued marker" test relies on msolve ending a row with blanks, which the real logs do. Not checked: a real
   multi-segment log (the raw logs are on the cluster; the repository holds only profiles).
4. **`python -m qslib.calibrate`** (claim 4). ACCEPTED as a tool, after two fixes (Errors 3, 4): its runs are
   measurements and its verdict is a cost heuristic that decides nothing. Read line by line: the variants are the
   line's polynomials with each guard SET to g (and, in `--grid`, the unknowns scaled), written by `write_input` and run
   by `run_msolve` with the run's mode, `-l`, `-m`, threads, a time limit and an RSS cap; a variant is stopped at
   slack x the line's best wall time (never before `--min-stop`) and is then unfinished and unranked; the verdict
   (`verdict()`, a pure function) is WEIGHTED unless g = 1 takes more than 1.2x less CPU or g = 4 did not finish,
   "plain+twin" when g = 4's largest matrix (rows x cols) is at least 1.5x smaller, BOTH when neither finished (exit
   3); non-unit answers are warned about under `-l 44`, differing answers under exact linear algebra as INCONSISTENT;
   a temporary directory is removed; `--write` needs `--out`. The stub tests cover slack, pick, verdicts, warnings, the
   grid's doubling and the exit status; my two live runs reproduce the lane's numbers (table above). Usage notes, not
   errors: the default cap of 2.6 GB per variant plus the Python process's copy of a plane-sized input (1.3-1.5 GB for
   M93's 37-43 MB units) exceeds `swarm/sw run`'s default 3 GB, so such inputs need `SW_MEM_GB` (the lane used 5);
   the check compares guard weights at the input's unknown weights only (scales only in `--grid`).
5. **The exact identities** (claim 5, `checks/ident105.py`). ACCEPTED (exact), rerun: `reweight(guard_weight=4)` =
   X43's seven `*_cert_g4.ms` (X43's own writer; hashes in `swarm/X43/cluster/hashes.txt`); `reweight({'zg': 4})` =
   the orchestrator's three M93 twins written by `prof104.py --rekummer` on the cluster (g0 k 3, s0 k 8 with full
   hashes in JOBS; ni3 k 8 by its full hash in the cluster log, which the lane had only as a prefix);
   `restrict_to_line` on seed 104 = cal104's line files on six units (Bs, utT, vtT, Z2, a2vwt, M93's g0 edge);
   `f4_profile` = `f4prof.py` on 17 logs. Each source file's hash is checked against its committed record first.
6. **The line checks** (claim 6), calibration only (each `[1]` or basis a CLAIM mod 65521 in another formulation; single
   runs on 4 threads of the workstation):
   - M93 nr2 k 3: WEIGHTED, g = 4 2.3x less CPU, largest matrix 3.8x smaller. ACCEPTED as a measurement (reproduced, and
     the same F4 counts on a second line).
   - M93 ni3 k 8: WEIGHTED, 2.2x less CPU and memory, matrix 9.2x smaller. ACCEPTED as a measurement (on another line:
     2.16x, 9.1x).
   - M93 s0 k 8: neither weight finished within 3.5 GB. Correctly reported as unfinished, not as a sign; not rerun.
     CALM93 (30656699) pending.
   - X43's six units: CALX43 (30656697) pending; its generator path and the job on Bs were tested by the lane
     (`runs/calx43_local.txt`; not rerun).
   After the lane ended, the orchestrator ran its idea I-M105a: nr2 k 3's plane at zg^4 (30658145, JOBS 11-26 21:27)
   took 56 s / 340 CPU s / 2.6 GB against the plain plane's 74 s / 536 CPU s / 5.2 GB (another node model): the line's
   sign held, 1.6x against the line's 2.3x. It is the first plane pair with both forms finished since M104, and the first
   guard-weighted run with three symbolic parameters (R11 I93). A job-log reading, no cluster-result check yet; it
   decides nothing (calibration).
7. **`result.md` Sec. 5, 7, 9** (plane outcomes against line signs, the price table, the structure). Accepted as a
   record and as heuristics. Sec. 5's "no plane A/B pair finished today" held at 21:15; nr2's pair finished at 21:22
   (verdict 6). Sec. 9's observation that the largest matrix shrank on every finished line pair while the CPU sign
   differed is right on the lane's numbers (g0: 7.6x shrink and 1.2x worse; vtT: 7.6x shrink and 2.1x better) and is
   now in U41.
8. **The `--guards` semantics** (SET, not multiply). Sound and the better choice; kept. For a variable that occurs in
   one row only and always as z^d, the input is the Kummer image (z -> z^d) of its d = 1 form, so the d = 1 form, the
   input and any z -> z^g form have the same `[1]`, membership, colon ideals and contractions of z-free polynomials;
   only vdim and the point count change, by g/d against the input (Singular: 24 -> 16 for g = 3 -> 2). SET makes "guard
   weight 4" a property of the file whatever the generator wrote (a request's "g = 4" means zg^4), makes a reweighting
   step idempotent when a generator runs twice, and lets the line check compare g = 1 with g = 4 on an input that is
   already weighted (multiplying would compare 4 with 16 there). The cost is two semantics in one command (`--w zg=4`
   multiplies, as `prof104.py` does; `--guards 4` sets); `reweight` refuses a guard named in both, and the command
   prints `zg^d -> zg^g`. The README overstated the invariance against an already weighted input (Errors 1, fixed).
9. **The rule draft** (claim 7): see "The rule draft" below; for the user.

## Errors and overstatements

1. `qslib/README.md`, "What a weighted run's answer means", and `qslib/weights.py` `guard_reweighted`'s docstring: "the
   table holds against the input as given" / "every invariant ... is that of the input". False for the vdim and point
   rows when a guard is already at weight d > 1: they change by g/d, not by g (`--guards 1` on a zg^4 input divides
   vdim by 4). **Fixed** in both places. No run so far read a vdim from such a file.
2. `qslib/README.md`: "M93's g0 edge, 2.8x" next to the 1.5x twin threshold, which `verdict()` applies to rows x cols:
   2.8x is the ratio of rows; in area the g0 edge's line matrix is 7.6x smaller. The same bullet omitted that a g = 4
   variant that does not finish also gives PLAIN. **Fixed**.
3. `qslib/calibrate.py` `cluster_command` (`--print-cluster`): the cluster command kept the workstation's default of
   600 s per variant unless `--timeout` was given, so a line that needed the cluster would most likely stop again (s0's
   line had run 695 s and 1059 s locally without finishing). **Fixed**: without `--timeout` the limit per variant is 45 %
   of the job's (two variants fit); an explicit one is kept. Test lines added.
4. `qslib/calibrate.py` `main`: `--write 4,x` (or any non-numeric list) raised a traceback after all runs had finished.
   **Fixed**: refused with exit 2 before any run. Test line added.
5. Minor, not changed: `guard_variables` labels as a guard any variable with the Rabinowitsch row shape, including a
   target row zt (documented) and an unknown that happens to occur in one row as z^d G - c; every Kummer substitution is
   sound for `[1]`, so only the label can mislead. `verdict()` reads cpu1 = 0 as an infinitely faster g = 1 (impossible
   with `os.wait4`'s microsecond times on a real run).
6. `result.md` Sec. 3: the ni3 twin "prefix only in JOBS"; the full hash is in `rounds/R11/cluster_out/M93_GATE/
   in_30644428.txt` and matches (verdict 5). Not an error.

## My fixes (in the working tree, with the lane's diff)

- `qslib/README.md`: the SET semantics' vdim factor g/d (Errors 1); the g0 edge's 7.6x in area and the PLAIN case of
  an unfinished g = 4 (Errors 2); `--print-cluster`'s time limit (Errors 3); header line.
- `qslib/weights.py`: `guard_reweighted`'s docstring (Errors 1).
- `qslib/calibrate.py`: `cluster_command`'s default time limit per variant and its docstring (Errors 3); `--write`
  validated before the runs (Errors 4).
- `qslib/tests/test_calibrate.py`: three assertions (the default and an explicit `--timeout` in the cluster command; a
  refused `--write pick4`).

**Verdict on the diff: commit it with these fixes.** The suite passes with them (385 in 340 s), the master suite
passes, and the default writer output is byte-identical to HEAD's. Commit together: `qslib/README.md`,
`qslib/__init__.py`, `qslib/msolve.py`, the new `qslib/weights.py`, `qslib/calibrate.py`,
`qslib/tests/test_weights.py`, `qslib/tests/test_calibrate.py`, with `swarm/M105/` (this review and `review/`) and the
knowledge, graph and IDEAS files below. Not `reports/notes.md`, not `swarm/M106/`.

## The rule draft (result.md Sec. 6; for the user, `rules/` not edited)

The data support its core, "g = 4 by default, overruled by a line check": g = 4 within 1.7x of the best on all 19
objects where it ran, g = 1 out of memory or 1.9-20x slower on ten (`PRIOR_ART.md` Sec. 5), the median unknown weight
wrong in both directions on 26 Nov's units, and now nr2's plane (verdict 6). Comments:
- **"plain+twin" is in practice "send both".** g = 4's largest line matrix was 3.8-114x smaller in area on every
  finished line pair (the lane's six and my two), never below the 1.5x threshold. Say so in the rule: a PLAIN verdict
  sends g = 1 and g = 4 as twins, and g = 1 alone only if g = 4's line matrix is not smaller. The one PLAIN line (the g0
  edge) is the case where that twin mattered: both forms ran out of memory at 128G, and the plain one at 380G too.
- **The 1.2x threshold rests on lines alone.** The only line-negative plane (the g0 edge) has no answer in either form,
  so no plane has yet tested a PLAIN verdict. The next sign tests are M93's s0 and ni3 pairs (running), CALM93 and
  CALX43. Mark both numbers as provisional in the rule.
- **VERDICT BOTH, cluster check.** Right to send g = 4 at once and decide g = 1 by a cluster check rather than send
  twins blindly. With Errors 3 fixed, `--print-cluster` gives the check a usable time limit. Where the plane run itself
  is expected to take less than the cluster check, sending both forms is cheaper: allow it.
- **Memory is not predicted by lines.** Eight of today's twelve 128G plane requests (M93's gate, X43's PLANEBOUND) ran
  out of memory at either weight, against line peaks of 0.3-1.5 GB. The rule should not size memory from the line;
  the line's largest matrix is its only memory signal, as the draft says.
- **Reading.** The draft's last sentence is right. It could add the useful positive case: a membership read from a
  weighted basis (M93's tau^3: tau is not substituted) and an elimination that keeps only unsubstituted variables are
  the input's (README table).
- The `rules/LANE.md` item (state the weights and the check's `--json` table, or why it was skipped) is cheap and
  makes requests checkable.
Recommendation: adopt it with the first two changes; the user decides.

## Graph changes

- New **4a7cd524** "qslib.weights and qslib.calibrate (Kummer re-weighting, guard weights, line restriction, the line
  check)" (tool, Exporters and engines; proved: exact, ACCEPTED, verdict 2, with 1, 3, 4; `checked_by` f254848b);
  placed after f254848b in `layout.toml`.
- **f254848b** (M104's Kummer re-weighting and line restriction): notes only, pointing to its library successor
  (byte-identical outputs); status and statement unchanged.
- `swarm/sw facts check`: passes (one warning that predates this review, 0e3b3ff8).

## Knowledge changes

- **K70** (`knowledge/methods.md`): title ("g = 4 by default, check the sign on a line" for "send planes at two guard
  weights"); Calibration bullet rewritten: the tool is `python -m qslib.calibrate` /
  `qslib.weights` (cal104.py stays for the files that cite it); the guard weight to send is g = 4 unless the line check
  says g = 1, since the median unknown weight missed in both directions on 26 Nov's units (it was K70's rule); the
  best-g bullet qualified (median on planes only, coarse grids) with nr2 k 3 as a fourth plane that kept its sign; Scope:
  the first g > 1 run with three parameters (nr2 k 3) and the lines of M93's three-parameter units, out of "Not
  tried"; Reopen if: a PLAIN line whose plane runs faster at g = 4 (or the reverse); Source and history line; index line
  in `knowledge/INDEX.md`.
- `knowledge/attempts.md`: one line in "(AX)(i) for all (h0, g0, s0)" (M105: the line checks of M93's gate units,
  where they stopped, scope, pointers).
- `knowledge/review_log.md`: section "Referee of M105".

## Ideas and unexplained observations (`rounds/R11/IDEAS.md`)

- **I93** (the wall runs with the guard weighted): state set to "partly tried": the line check now handles three
  parameters (M105); the lines of M93's three-parameter units nr2 and ni3 prefer g = 4 by 2.2-2.3x; the first
  three-parameter plane at zg^4 (nr2 k 3) took 1.6x less CPU; the W11ALL twin and the wall runs themselves untried.
- **I94** (ET0's plane with the guard squared): state unchanged (open); one sentence added: M93's g0 edge is a second
  line-negative family, and its plane pair is undecided (both forms out of memory).
- **I100** new (I-M105b): M93's g0-edge unit with the guard at zg^4 above 128G, the only gate unit without an answer
  (plain out of memory at 128G and 380G); its line matrix is 7.6x smaller at g = 4. It bears on M93's pricing and on
  I98.
- I-M105a: done by the orchestrator (30658145); recorded in I93 and verdict 6, no entry.
- U-M105 (why the g0 edge's line loses at g = 4 although its matrix shrinks as much as vtT's): merged into **U41**
  (Observation rewritten; the median clause qualified).
- The lane's "tool uses beyond guards" (three-parameter calibration, `--grid` for scales): in K70 and the README; no
  entry.

## Open ends

1. The orchestrator: commit the qslib diff with my fixes (above), then push and pull the cluster checkout. CALX43 and
   CALM93 then switch to `qslib.calibrate` if they restart (`--tool auto`); both tools run the same check.
2. CALX43 (30656697), CALM93 (30656699): a cluster-result check of their verdicts against the plane runs (calibration
   only; no fact changes). CALM93's ni3 job is not needed (ni3's line fits the workstation, twice now).
3. Plane pairs that test a line sign: M93 ni3 (line WEIGHTED; 30644425 plain 380G, 30644431 zg4 192G) and s0
   (30644422, 30644430); the g0 edge at zg^4 above 128G (I100); nr2's pair (30658145) wants a cluster-result check if
   K70's number is to be cited as more than a job-log reading.
4. The rule: the user's decision (comments above).

## Usage

21:17-21:42 (25 min). Runs on cores 12-15: two qslib suites (338 s and 340 s, 4 cores), the master suite (72 s), the
identities (2 min, 1.3 GB), two line checks (34 s and 463 s on 4 threads, up to 1.5 GB for msolve plus the parsed
input), the review scripts (seconds). No run left going.
