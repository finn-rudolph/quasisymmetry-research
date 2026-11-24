Last updated 2026-11-24 18:33 by the qslib assessor of round 11 (Claude Opus 5.5)

# qslib after round 10: proposals

The user's question (24 Nov): how round 10 used `qslib/`, what was written repeatedly and is broadly relevant, and
what should change. Evidence: `INVENTORY.md` (this directory). Nothing in `qslib/` was changed; the user decides.

## 0. In brief

- `qslib.msolve` is the project's most used code: 112 round-10 files in 11 lanes, the panel and ORCH. The rest of
  qslib saw almost no use (`exact` once, `engines` once, `acceptance` never).
- What lanes wrote again and again lies outside it: Singular drivers (75 files; a runner copied 10 times since
  round 8), multi-modular reconstruction (12 implementations), parametrisation readers that guess msolve's sign (2,
  with 25 users), Krawczyk tests (4, plus 2 in round 9), and engines imported from lane directories by `sys.path`
  (qexp, M40's engine, m46lib: 16-26 importing files each).
- Tests: 240 pass in 172 s on two cores (msolve 0.11.0, Singular 4.4.1, nothing skipped).
- Do now: P1-P5 and the fixes F1-F3, about 15 h of one Opus lane. Do when needed: P6-P10. Don't: Sec. 3.

## 1. Proposals, ordered by value for future lanes

### P1. `qslib.singular`: run Singular fail-closed, write polynomials for it, check Groebner bases [do now]

What: a new module, the Singular counterpart of `qslib.msolve`.

```python
from qslib import singular
run = singular.run(script, timeout=600, max_rss_gb=None, cores=None, log_path=None)
#   writes the script to a file (run.script_sha256), appends an end marker and `quit;`, runs `Singular -q --no-warn`;
#   no `ulimit -v` (K31): an RSS watchdog and a process-group kill at the timeout, as M53's singrun.py
run.ok          # exit 0, not killed, end marker printed, no line starting with `?`, no fatal text (allocation
                # failure, "trying to restart", "Singular : signal", "flint exception", segmentation fault, ...)
run.output, run.errors, run.seconds, run.peak_rss_kb, run.version, run.binary
run.values      # {key: text} from lines the script printed with singular.emit(key, expr); a key twice is an error
singular.ring(char, variables, order="dp", params=())     # 'ring r = (0,t), (x,y), dp;'
singular.poly(p, variables)     # flint mpoly / {exponents: coefficient} / sympy / strict msolve string -> text with
                                # rationals as (a/b)*monomial (Singular reads x^2/3 as x^(2/3))
singular.from_msolve_input(path)  # ring and ideal of a strict .ms file via msolve.parse_input (replaces ms2sing.py)
singular.check_basis(G, F, char=, variables=, order=, params=(), both_ways=True)
#   -> is_gb (lead(std(G)) = lead(G)), F_in_G (every f reduces to 0 mod G), G_in_F (optional: reduce G mod std(F)):
#   the (G'1)-(G'3) checks of M85's frecon.py in one tested function
```

Built from: X41 `singular_log_audit.py` (the fatal list) and `audit_runtime.py`; M53 `singrun.py` (watchdog);
`qslib/tests/test_msolve_live.py` (`singular_text`, `singular_basis`); M83 `work/chartlib.singular`; the G'1-G'3 code
of M85 `work/frecon.py`, M83 `work/trecon.py`; X41 `affine_gb.py` (lift / liftstd membership).
Tests: agreement with msolve on the systems already in `test_msolve_live.py`; a script with an error in the middle
(marker still printed) gives `ok` False; X41's planted fatal texts give `ok` False; a spinning script hits the
timeout, a memory hog the watchdog; `poly` round trips (rationals, coefficients above 2^64, negative terms) read
back through Singular's `string()`; `check_basis` on a basis, a non-basis, a basis missing one generator, over Q(t).
Effort: 5-6 h. Risk: low (a new module; nothing running changes). A runner shared by lanes and referees is one engine
for running and parsing, as `qslib.msolve` already is (K57); the mathematics of a referee's check stays its own.
Evidence: 75 round-10 drivers (X41 29, M83 16, strategy 8, M85 6, M75 5, M76 4, ...); 26 of them under
`ulimit -v` although K31 says that Singular hangs or aborts there; only X41's 20 look for `?` lines; X41's first
runner read a run that had recovered from an allocation failure with an empty G as complete; M83's and M85's
decisive Singular checks over Q (G'1, G'2) rely on positive markers only (`frecon.py`, `trecon.py`), which that
incident shows is not enough. Six converters to Singular text; `ms2sing.py` three times.

### P2. `qslib.exact`: multi-modular reconstruction with hold-out primes [do now]

```python
exact.primes_below(n, count, exclude=())            # deterministic descending list (exact.is_prime)
exact.crt(residues, moduli) -> (a, M)
rec = exact.reconstruct(data, crt_primes, holdout_primes, required=(65521,), structure=None)
#   data: {p: {key: residue}} (keys: exponent tuples, (element, monomial), ...; a missing key is 0)
#   structure: p -> hashable (e.g. the set of leading monomials); primes outside the majority are DROPPED AND LISTED
rec.ok          # False if any key fails, a hold-out prime disagrees or divides a denominator, a key is non-zero at a
                # hold-out prime but at no CRT prime, a `required` prime was dropped or is missing, or no hold-out
                # prime is left
rec.values, rec.failures, rec.dropped, rec.modulus_bits, rec.max_bits, rec.denominator_lcm
rec.heights(n)  # how many keys are stable with the first n primes: size against form (M85's hprofile.py)
exact.rational_function(ts, vals, p, holdout=8) -> (num, den) | None   # Pade on samples mod p, checked on held-out
```

The docstring states the evidence level: a candidate over Q validated at the hold-out primes (CLAIM), exact only after
a check over Q (P1's `check_basis`, or an identity).
Built from: M83 `work/trecon.py` (and its three siblings), M85 `work/frecon.py`, `hprofile.py`, `diag_recon.py`, M56
`m56_qmodel.crt`, M80 `review/exact_point.py`; Pade from M68 `prior/line_degree.py`, M68 `review/ref_trace_recon.py`.
Tests: random rational dictionaries reduced at primes come back exactly; too few primes are listed as failures; a
planted wrong residue at a hold-out prime, a deviating structure at 65521, a missing 65521, a key present only at a
hold-out prime each give `ok` False with the reason; Pade recovers a known rational function and refuses a planted
wrong sample.
Effort: 3-4 h. Risk: low (pure functions).
Evidence: 12 round-10 implementations (M83 4, M85 4, M80's referee, M72, X41 2) after M40's and M56's in round 8;
`qslib.exact.rational_reconstruction` (one modulus) used once. M83's referee (Errors 2): a validation prime (65521)
among the dropped primes was called harmless; `frecon.py` now prints a warning, not a failure. Prime lists five
times (M72; M83's literals; M85's `primes()` and its copy in ORCH's `m83_recon_more.sh`; M40's, used by M70). Pade
five times, two of them copies of X38's `padedeg.py`, whose projection bug was fixed in M82's copy only. The height
profile would have shown early that M83's block-order elements (tails of t-degree 143, RECON400 failed at 6200 bits;
M85 `REVIEW.md` verdict 9) were hopeless.

### P3. msolve provenance: which binary, which input [do now]

What:
- `Run` gains `input_sha256`, `executable_path` (resolved) and `version` (`msolve_version`: '0.11.0' or
  '0.11.0+dev'), and `Run.summary()`, one line with status, hash, build, path, seconds and peak memory, so that the
  line a lane prints carries the hash and the build. New fields get defaults (backward compatible).
- `run_msolve(..., elim_drl=None)`: passes `--elim-drl k` to a dev build only and refuses it for 0.11.0; the docstring
  says master's default changes `-e` runs (`rounds/R10/algorithms/INFRA.md` Sec. 1).
- `gen_solve.sh`: the header prints the build as `msolve_version` does (the `--elim-drl` probe) and the binary path
  with `$HOME` written as `~`; the CLI `python -m qslib.msolve run|answer` prints the same.
Tests: the fields on a tiny input; a stub master binary (as in the existing `msolve_version` test) shows
'0.11.0+dev' in `Run.version` and in gen_solve's header; `swarm/ORCH/cluster_out.py` still parses the header
(its pattern `msolve (.*)$`; run `swarm/ORCH/test_cluster_out.py`).
Effort: 1.5-2 h. Risk: `gen_solve.sh` is read lazily by running jobs: deploy it on the cluster only when no queued or
running job executes it (`rules/CLUSTER.md`, Submitting); round 10's M61, M77 and X41 jobs may still.
Evidence: M84/MPLANE's logs (master) say `gen_solve: ... msolve 0.11.0` under a `with_master` line
(`rounds/R10/cluster_out/M84_MPLANE/`); M83's referee (Errors 7): the cert and t1fam logs do not print the hash of
the regenerated input although `WrittenInput.sha256` was at hand; M84's referee (Error 3): a run labelled by the
current build, not the one that computed.

### P4. Parametrisations and Galois orbits from `msolve -P 1` [do now]

```python
par = answer.parametrization()   # solve mode with -P 1: char, variables, linear form, eliminant w, denominator,
                                 # numerators (coefficient lists, low degree first); NoAnswerError / None as usual
par.coordinates()                # x_i = -v_i(theta) / den(theta) (the sign msolve uses; pinned by a test)
msolve.galois_orbits(par, check=polys)   # mod p: per irreducible factor phi of w its degree, multiplicity and the
                                         # coordinates in F_p[theta]/phi, verified by substitution into polys
```

Built from: M40 `m40_point.parse_param`, `solve_points`; M68 `prior/m68lib.parse_rur`, `parse_elim`, `pattern`.
Tests: a system with rational points, one with a quadratic orbit, one with a double root (multiplicity), an empty and
a positive-dimensional one; a truncated output is NO ANSWER; the sign test substitutes the coordinates. (On
x^2 + y - 3, y^2 - 2x - 1 mod 65521 msolve prints the numerator 1/2 - y^2/2 for x = (y^2 - 1)/2: the minus sign.)
Effort: 3 h. Risk: low (additive).
Evidence: M40's reader serves 17 round-10 files (M70 11, M73 5, the panel 1; M63 in round 9); M68 runs msolve
itself to get `-P 1` and parses it again (8 files: M68 7, M69's referee). Both try both signs because the
convention is written down nowhere (`swarm/M40/m40_point.py` l. 79, `swarm/M68/prior/line_degree.py` l. 49).

### P5. Pin the engines that lanes import from lane directories [do now]

What (no move):
- a README section "Engines outside the library": M31 `qexp.py` (divides by g0), M40 `m40_engine.py`,
  `m40_point.py`, `m40_red.py` (the h = 0 family of K45), M46 `m46lib.py` (CORE10, hash-pinned; M49 has an unpinned
  copy of the same name: put `swarm/M46` first), M50 `e50.py`, M56 `m56_qmodel.py`: what each computes, its importers,
  its caveats, and which pairs serve as each other's second engine (qexp / e50; M40 / CORE10, whose identification M89
  proves);
- `tests/test_lane_engines.py`: the sha256 of each file (skipped where the file is missing), so that an edit of a
  shared engine fails the suite;
- optional: `qslib.lanes.load("swarm/M46/m46lib.py", sha256=...)`, an import by path under a unique module name that
  refuses another hash, instead of `sys.path.insert`.
Why not copy them into `qslib.engines`: they have not changed since 17-19 Nov, their lanes are finished, they are
used as each other's cross-checks, and a copy makes two versions; the pin gives the protection without that.
Effort: 1.5 h (2.5 h with the loader). Risk: none for running lanes.
Evidence: qexp 16 importing files in 6 lanes, M40's engine 19 (M70, M73, M74, panel), m46lib 26 (M68, M69, M70, M73,
panel, strategy), while qslib's own `axis`, `pline`, `pcross` had no importer in round 10. Same-named modules in
several lanes (`singrun.py` 10, `cert_line.py` 5, `probe.py` 3, `tower.py` 3, `m46lib.py` 2) and K31's
`import *` rebinding make `sys.path` imports fragile.

### P6. Krawczyk with the parameters in the box [do when needed]

`qslib.certify.krawczyk(F, J, mid, radius_bits=, prec=, params=None, field="real"|"complex")` with F(x, P), J(X, P)
in arb/acb and the parameter balls inside the box (K46); `certify.check_jacobian(F, J, x)` against central
differences (K46: a wrong Jacobian shows as linear Newton convergence and a failing test at a true zero).
From M65 `m65_et.krawczyk` (already generic), M81 `c10.krawczyk_param`, M79 `review/ref_et56.py` (complex).
Tests: known simple roots; a double root fails; a parameter ball across a fold fails; a complex root.
Trigger: the next lane that certifies real points (M87 if it turns numerical). Effort 3 h. Referees keep their own.
Evidence: 4 implementations in round 10, 2 in round 9.

### P7. Weighted and toric charts, family-form GB checks (M83, M85) [do when needed]

Generalise M83 `work/chartlib.py` (`chart5`, `toric_transform`) and the pipeline `t1cert.py`, `ffam.py`, `frecon.py`
when a second system needs Lemma G' or (T1) (M87's planes of (i), R11 I67), with the referees' independent
transforms (M83 `review/indep.py`, M85 `review/ref_fam.py`) as test oracles. M86 uses the scripts as they are: they
are hard-wired to the line g0 = 6 (`g6_N10_<p>.json`, the guard `zg*(8*t^2+6*t)-1` written into `frecon.py`), and the
method is one round old. Effort 6-8 h then. Evidence: chart transforms in M83, M80 (2), X41 (4); the pipeline in
M83, M85 and ORCH's `m83_recon_more.sh`.

### P8. One (ii-a) chart generator instead of seven copies [do when needed]

When a lane needs another variant: one generator (mod p or exact, `--json`, a required `--outdir`, the real sha256 of
the core it read) instead of an eighth copy of M52 `chart.py` (M61, M72 2, M82 2, M83). Fix then: `chart72.py`
records a constant core-hash prefix (fixed only in `chart82.py`) and defaults to a dead session's scratchpad. It
belongs in `qslib.engines` only if its 22 MB input (`swarm/M52/work/core_iia_L10_nr2_top_allow.json`, git-ignored)
becomes regenerable from git. Effort 3-4 h.

### P9. Kummer weights in `write_input` [do when needed]

`write_input(..., kummer={"a2v": 2, "a3v": 5})`: the substitution v -> v^k, recorded in `WrittenInput` (weights and
the factor prod k of the degree). The cover rule stays in the lanes. Trigger: M88 (weighted F4 for (i) on planes).
Effort 1 h. Evidence: M61's chain (`--kummer`, five copies), M70 `et_line2.py --weights`, X41 `parameter_inputs.py`.

### P10. Groebner.jl as a third Groebner engine [do when needed]

`qslib.gbjl.run(ms_path, timeout)` returning an `Answer`, from M84 `gb_trace.jl` (plain mode), for K40-type
cross-checks on lines (INFRA.md Sec. 6 item 5). Effort 2 h. Trigger: a lane that wants a second F4 engine.

## 2. qslib's present content

- Tests: `MALLOC_ARENA_MAX=2 swarm/sw run ORCH -m pytest -q qslib/tests`: 240 passed in 171.8 s (two cores; msolve
  0.11.0 and Singular 4.4.1 on PATH, so the pitfall tests ran; nothing skipped).
- Used: `msolve` (heavily), `gen_solve.sh` (7 drivers). Rarely used, kept: `engines` (`JetSys` once; `axis`,
  `pline`, `pcross` not in round 10, last by M41, M47, X37; they pin regression results and take most of the suite's
  time), `acceptance` (the FOUND gate), `extend_input`, `format_input`, `lint_text` and the converters of `exact`
  (no user outside qslib; building blocks). Nothing is dead enough to delete.
- **F1** Outdated pointers "KNOWLEDGE.md K.." (the knowledge base moved to `knowledge/` on 20 Nov):
  `engines/__init__.py` l. 14 and 22, `engines/axis.py` l. 81, `acceptance.py` l. 197, `tests/test_engines.py` l. 9
  and 131. 10 min.
- **F2** README gaps: gen_solve's header shows `msolve -V`, wrong for master (P3); how to read `-P 1` answers (P4);
  `run_msolve(executable=...)` and `--elim-drl` for master runs; the engines outside the library (P5); Singular has
  one sentence (P1). With P1-P5.
- **F3** README says the suite takes 2.5 min, `rules/COMMON.md` about 4 min; measured 2 min 52 s on two cores. 5 min.

## 3. What should NOT go into qslib

- D1 Referees' second-engine code (`review/ref_*`, `indep_*`): its value is that it is written apart (K57). Lanes
  should not import review code either: the M81 lane imports the M79 referee's `ref_et56.py`, so the M81 lane and its
  referee share that engine (accepted, but it is one engine).
- D2 Lane mathematics: the Macaulay chain (M75 `mac.py`, `m75lib.py`, M76, M80 `tropint.py`, `autocert.py`), M79's
  tracker, BFS and capture-recapture, M81's `arcs.py` and `c10.py`, X41's `affine_reduce.py`, `rur_newton.py`, S1,
  M71's `m71eng.py`: one system each, finished or still changing meaning.
- D3 Block-order family reconstructions (`tfam.py`'s minimal elements over Z[t]): K84 says no; a library must not
  make that path easy.
- D4 F_p census loops: thin loops over `qslib.msolve`, each with its own system and positive control (K54); the
  protections are already in `run_msolve`.
- D5 ORCH tools (`cluster_out.py` with its own tests, the watcher, `codex_lane.sh`, `submit_*.sh`) and per-lane
  cluster drivers: process tools, they stay in `swarm/ORCH/` (`rules/CLUSTER.md`). M84's `msolve_ckpt.sbatch` and
  `with_master.sh` are adopted drivers: if they move, then to `swarm/ORCH/cluster/`, not qslib.
- D6 X41's ctypes adapter to libflint (`rur_real_count.py`) and its pack/restore of files over 2 MB
  (`affine_gb.py`): one lane; fragile or process.
- D7 Path trackers (M79 `trk.py`, M81 `arcs.py`, the referees' RK4): numerical, tied to their systems, with a history
  of sheet jumps near folds (K46).

## 4. Outside qslib (for the orchestrator; small)

- O1 Exit status: 10 M83/M85 scripts exit 0 after NO ANSWER or a failed reconstruction, so their jobs end COMPLETED
  either way (K37). A rule in `rules/LANE.md`: a script exits 3 when it has no answer (as `python -m qslib.msolve`);
  M86 applies it to the scripts it reuses.
- O2 Generators take their output paths as arguments; M79 copied M70's `oddcore_q.py` only to move a path.

## 5. Order and timing

One short Opus lane (or the orchestrator) develops P1-P5 and F1-F3 in its own directory with tests; a referee reads
them; the orchestrator moves them in (`qslib/README.md`, "Adding to the library"). Order: P3 (1.5-2 h), P1 (5-6 h),
P2 (3-4 h), P4 (3 h), P5 (1.5-2.5 h), F1-F3 (0.5 h): about 15 h. All are additive except `gen_solve.sh`'s header
(P3), which waits for the cluster jobs that run it. Most useful before M86 and M87 start: P1, P2.

## 6. Questions for the user

1. P5: pin the lane engines where they are (recommended), or copy them into `qslib.engines`?
2. Who implements P1-P5, and when: a lane of its own now, or after M86-M88 are launched?
3. May referees run Singular through `qslib.singular.run` (the runner only, as they use `qslib.msolve`), keeping their
   checks' mathematics in their own code? Recommended: yes.
