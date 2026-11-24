Last updated 2026-11-24 18:33 by the qslib assessor of round 11 (Claude Opus 5.5)

# Round 10's code by function (evidence for `PROPOSALS.md`)

Scope: files added or changed in 436aac3..d0df122 under `swarm/` (lanes, `prior/`, `review/`, ORCH) and
`rounds/R10/` (panel, strategy, algorithms): 792 files (.py, .sh, .sbatch, .jl), 64k lines; X41 alone 336. Counts by
grep and an import scan (AST); "copies" are files that say they copy another. Paths are under `swarm/` unless they
start with `rounds/` or `qslib/`.

## 1. qslib in round 10

| Part | Round-10 users | Bypassed where it fits |
|---|---|---|
| `qslib.msolve` | 112 files, 11 lanes + panel + ORCH (X41: 45) | M68, M83 `prior/`, X41 (a), `homogenize_ms.py` |
| `gen_solve.sh` | 7 drivers (b) | M83, M85 `cluster/job.sh` |
| `qslib.exact` | M75 `recon.py`, `calib.py` (one prime) | 12 own reconstructions (row 4) |
| `qslib.engines` | M70 `review/ref_jetsys.py` (`JetSys`) | `axis`, `pline`, `pcross`: no importer in round 10 |
| `qslib.acceptance` | none (no candidate) | - |

(a) `write_input` 72 calls, `run_msolve` 57, `parse_input` 31 files, `parse_polynomial` 26, `lint_file` 17,
`read_answer` 8. Bypasses: M68 `prior/m68lib.py` runs `msolve -P 1` itself with its own parser; M83
`prior/dest_sample.py` writes `.ms` by hand (no lint) and runs msolve directly; X41 writes `.ms` by hand in 14 files;
`rounds/R10/algorithms/homogenize_ms.py` parses `.ms` by hand.
(b) ORCH `cluster/submit_M70.sh`, `submit_M75.sh`, `submit_M77.sh`, `submit_X41.sh`, `submit_X41b.sh`; M84
`cluster/pcap_job.sh`; M75 `review/leaf_gen.py`.

## 2. Functions written more than once

| # | Function | n (R10) | Lanes | Proposal |
|---|---|---|---|---|
| 1 | Run Singular | 75 drivers | X41 29, M83 16, strategy 8, M85 6, M75 5, M76 4, 5 more | P1 |
| 2 | Polynomials as Singular text, `.ms` to Singular | 6 + 3 | M46, M72, M75, M83, M85, qslib tests | P1 |
| 3 | GB identity checks over Q, Q(t) | 8 | M83 3, M85, X41, referees M83, M85 2 | P1 |
| 4 | CRT + rational reconstruction + hold-out primes | 12 | M83 4, M85 4, M80 ref, M72, X41 2 | P2 |
| 5 | Rational functions of t from samples (Pade) | 5 | M68, M68 ref, M83 prior, M72, M82 | P2 |
| 6 | Prime lists | 5 | M72, M83, M85, ORCH, M70 (M40's) | P2 |
| 7 | msolve `-P 1` parametrisations, Galois orbits | 2 (25 users) | M40's: M70, M73, panel; M68's: M68, M69 | P4 |
| 8 | Weighted / toric charts, blow-ups | 7 + refs | M83, M80 2, X41 4; referees M83, M85 | P7 |
| 9 | Family GBs, (T1) certificates, line g0 = 6 | 1 pipeline | M83, M85, ORCH | P7 |
| 10 | Kummer weights | 3 | M61 chain, M70, X41 | P9 |
| 11 | Krawczyk (certified zeros) | 4 | M81, M79 ref, M81 ref, X41 | P6 |
| 12 | Path tracking | 5 | M79 2, M79 ref, M81, M81 ref | D7 |
| 13 | F_p censuses | 10 | M67, M68 2, M70 2, M73, M75, M77, X41 2 | D4 |
| 14 | (ii-a) chart generator | 5 copies | M72 2, M82 2, M83 | P8 |
| 15 | Engines imported from lane dirs | - | qexp, M40, m46lib, e50, mac, chartlib | P5 |
| 16 | Cluster drivers per lane | 13 | M83, M85, ORCH, M79, M81, M84 4, M70, X41 2, M67 | D5 |
| 17 | Hashing, provenance | 254 files | X41 201, M83 18, M71 8, ... | P1, P3 |

File pointers per row:
1. Python files calling `Singular` in a subprocess; 16 of them in `review/`, 10 in `prior/`. `singrun.py` was copied
   10 times in rounds 8-10 (M43, M46, M49, M50, M53, M54, M55, M57, M72). 26 R10 drivers run Singular under
   `ulimit -v` (M83 12, M85 6, `rounds/R10/strategy/` 8) although K31 says it hangs or aborts there; only X41's 20
   drivers check for `?` lines (`X41/singular_log_audit.py`, `X41/audit_runtime.py`). M83's `chartlib.singular`
   serves M83 and M85.
2. M46 `m46lib.sing_poly`; `sing_poly` in M72 and M75; M83 `work/chartlib.pstr5`, `work/trecon.py` `pstr/qstr`; M85
   `work/frecon.py` `pstr/qstr/pmod`; `qslib/tests/test_msolve_live.py` `singular_text`. `ms2sing.py`: M34, M48,
   X41 `prior/`.
3. M83 `work/trecon.py`, `recon_gb.py`, `recon5.py`; M85 `work/frecon.py` (G'1-G'3); X41 `affine_gb.py` (liftstd,
   lift); referees M83 `review/indep_gcheck.py`, M85 `review/ref_fam.py`, `review/ref_direct.py`.
4. M83 `work/recon_rows.py`, `recon_gb.py`, `recon5.py`, `trecon.py` (one `ratrec`, four times); M85 `work/frecon.py`,
   `fstruct.py`, `hprofile.py`, `diag_recon.py`; M80 `review/exact_point.py` (`crt_rr`); M72 `prior/cert72.py`; X41
   `rur_reconstruct.py`, `hensel_rational_probe.py`; M70 `qmodel.py` imports M56's `crt`. Round 8: M40 `m40_crt.py`,
   M56 `m56_crt.py`, `m56_qmodel.py`.
5. M68 `prior/line_degree.py`, M68 `review/ref_trace_recon.py`, M83 `prior/recon.py`; M72 `prior/padedeg72.py` and M82
   `prior/padedeg82.py` copy X38's `padedeg.py`, whose constant-projection bug was fixed only in M82's copy.
6. M72 `prior/cert72.py` `primes_below`; M83 `work/units.sh` (CRT28, CRT_MORE literals); M85 `cluster/job.sh`
   `primes()`; ORCH `cluster/m83_recon_more.sh` (copy of M85's); M70 `qmodel.py` imports M40's `primes_below`.
7. M40 `m40_point.parse_param`, `solve_points` (round 8; 17 R10 users: M70 `crosscheck.py`, `et_line2.py`,
   `et_newton.py`, `h0_census.py`, `h0_line.py`, `prior/census_et.py`, `et_line.py`, `et_plane.py`, `ext10_check.py`,
   `odd_core_slice.py`, `review/ref_jetsys.py`; M73 `prior/t2_core10.py`, `t3_triples.py`, `review/ref_mismatch.py`,
   `ref_double_point.py`, `ref_double_control.py`; panel `work_opus/branch_core10.py`); M68
   `prior/m68lib.parse_rur`, `parse_elim`, `pattern` (8 users: M68 7 files, M69 `review/ref_fq_fibres.py`). Both
   fix msolve's sign convention by trying both signs (`M40/m40_point.py` l. 79, `M68/prior/line_degree.py` l. 49).
8. M83 `work/chartlib.py` (`chart`, `chart5`, `toric_setup`, `toric_transform`; 11 M85 importers); M80
   `autocert.toric`, `tropint.blowup`; X41 weighted offsets in `guard_offsets.py`, `guard10_offsets.py`,
   `check_exceptional_sources.py`, `stage10_zero_offset_link.py`. Referees wrote their own on purpose: M83
   `review/indep*.py`, M85 `review/ref_*.py`.
9. M83 `work/tfam.py`, `t1cert.py`, `fam5.py`, `jk_family*.py`, `cluster/job.sh`; M85 `work/ffam.py`, `radp.py`,
   `etale_ms.py`, `cluster/job.sh`; ORCH `cluster/m83_recon_more.sh`. Hard-wired to the line: file names
   `g6_N10_<p>.json`, the guard `zg*(8*t^2+6*t)-1` as a literal in `frecon.py`, the inverse row read as `e[5] == 1`.
10. `--kummer` in M72 `prior/chart72.py`, `chartq72.py`, M82 `prior/chart82.py`, `chartq82.py`, M83
   `work/chart72Q.py` (from M61 `chart61.py`); M70 `et_line2.py --weights`; X41 `parameter_inputs.py --weights`
   (with a cover check); M61 `wsearch.py`.
11. M81 `c10.py` `krawczyk_param`; M79 `review/ref_et56.py` (complex; also imported by the M81 lane's `points.py`,
   `refine.py`); M81 `review/ref81_core.py`; X41 `real_gamma_interval.py`. Round 9: M65 `m65_et.krawczyk` (already
   generic), `m65_core.krawczyk`.
12. M79 `trk.py`, `prior/monodromy.py`, `review/ref_track.py` (RK4); M81 `arcs.py`, `review/ref81_core.track_ball`.
13. M67 CENQ (`cluster/submit_cenq.sh`); M68 `prior/frob.py`, `prior/m40_census_cycles.py`; M70 `h0_census.py`,
   `prior/census_et.py`; M73 `prior/t3_triples.py`; M75 `linecensus.py`; M77 `prior/q2census.py`; X41
   `prior/sigcensus.py`, `review/census.py`.
14. M72 `prior/chart72.py`, `chartq72.py`; M82 `prior/chart82.py`, `chartq82.py`; M83 `work/chart72Q.py` (exact);
   chain M52 `chart.py` -> M61 `prior/chart61.py` -> M61 `chart61.py`. `chart72.py` records a constant core-hash
   prefix (fixed in `chart82.py` only) and defaults to the scratchpad of a session that no longer exists.
15. M31 `qexp.py` (16 importing files, 6 lanes: M71, M72, M77, M78, M82, X41); M40 `m40_engine.py`, `m40_point.py`
   (19 each: M70, M73, M74, panel), `m40_red.py` (11); M46 `m46lib.py` (26: M68, M69, M70, M73, panel, strategy);
   M50 `e50.py` (M75, X41); M75 `mac.py` (19: M76, M80); M83 `work/chartlib.py` (11: M85). `m46lib.py` exists also in
   M49 without the hash pin; same-named modules in several lanes: `singrun.py` 10, `cert_line.py` 5, `probe.py` 3,
   `tower.py` 3. M79 copied M70's `oddcore_q.py` only to move its output path.
16. M83, M85 `cluster/job.sh`; ORCH `cluster/m83_recon_more.sh`; M79 `cluster/bfs_node.sh` and M81
   `cluster/arcs_node.sh` (near copies); M84 `cluster/cmp_job.sh`, `pcap_job.sh`, `msolve_ckpt.sbatch`,
   `with_master.sh`; M70 `cluster/gen_targets.sh`; X41 `cluster/run_rur_lift*.sh`; M67 `cluster/submit_cenq.sh`.
17. Helpers: M70 `qmodel.canon_hash`, M72 `cert72.content_hash`, `sha256_file`, X41 `affine_gb.sha`, `pack/restore`,
   M46 `m46lib._sha256`. `WrittenInput.sha256` exists; the M83/M85 scripts do not print it.

## 3. Pitfalls of round 10 that code could have stopped

| Pitfall | Where | Remedy |
|---|---|---|
| msolve master answers `-V` with 0.11.0 | (c) | P3 |
| A validation prime dropped as "another structure" | M83 `REVIEW.md` Errors 2 | P2 |
| Regenerated inputs not hashed in logs | M83 `REVIEW.md` Errors 7; (d) | P3, P1 |
| Singular under `ulimit -v` | row 1 (26 drivers); K31 | P1 |
| Singular goes on after a failure, prints its markers | X41 `singular_log_audit.py` (e) | P1 |
| Block-order elements with t-degree-143 tails | M85 `REVIEW.md` verdict 9; K84 | P2, D3 |
| Exit status 0 after NO ANSWER or a failed reconstruction | (f) | O1 |
| Copies carry bugs; a fix stays in one copy | rows 5, 14 | P2, P8 |
| Sign of msolve's parametrisation guessed | row 7 | P4 |

(c) `rounds/R10/cluster_out/M84_MPLANE/mplane_65521_30256470.txt`: the `with_master` line names master, the next
`gen_solve:` header says `msolve 0.11.0`. (d) M81 `REVIEW.md` l. 290 (cores rebuilt on the node, not hashed); M71
`REVIEW.md` Errors 5 (two of seven hash comparisons skipped silently). (e) run `generic10Q_dp` recovered from an
allocation failure, continued with an empty G and was first read as complete. (f) 10 scripts: M83 `work/tfam.py`,
`t1cert.py`, `trecon.py`, `fam5.py`, `raw8.py`, `jk_family_sing.py`; M85 `work/ffam.py`, `frecon.py`, `radp.py`,
`bn_mp0.py`; their cluster jobs end COMPLETED either way (K37).
