Last updated 2026-11-19 19:49 by M55 (Claude Opus 5.5)

# M55 NOTES: (AX0)(ii) at the simple zero, stage 10, exact over Q for all h (M53's chain of line certificates)

**Status (19:46): LANE COMPLETE.** (AX0)(ii) at stage 10 holds for every complex h, exact over Q, computer-assisted,
unrefereed (`theorem.md`: statement, hypotheses, proof, evidence map; `result.md`). L1CERT answered 19:14-19:36:
- degasc: deg D 1001, sha 47e87056...;
- rev: deg D 1100, sha 97e0d85e...;
- both verified by flint and by Singular; gcd over Q = h^13.
The "TO FINISH" recipe of 11:44 is done; the 19:36-19:46 log is below. Nothing is left for this lane. A referee
reads `theorem.md`.

**Status (11:44, historical):** L1CERT asked and submitted at 11:36 (jobs in `rounds/R8/JOBS.md`, M55/L1CERT rows;
outputs in out/M55/L1CERT on the cluster).
Earlier: started. Reading done; tools copied from M53 (`cert_line.py`, `verify2_sing.py`, `singrun.py`,
`order_probe.py`, `mkline_ax0.py`, `chain_link.sh`, `ax0_chain.sh`, `ax0_q.py`, `targets_check.py`, `vanish_q.py`).
Large files go to `swarm/M55/work/` (git-ignored; /tmp quota shared and nearly full: 5.5 of 6.2 GB at 10:28).

## Statement (M34 `theorem.md` Sec. 3; cluster AX0P2s10)
`ax0_par.py --stage 10 --h sym --s 0 --elim 1 --tests ay,az,s1,uy3,uz3` (M = 1): s = 0, g_1 = gM guarded (T2 gM - 1),
guard h (T5 h - 1); five targets ay, az, s1, uy3, uz3. Mod p: `[1]` at 65521 (ELIM 76 -> 47 eqs) and 32003 (76 -> 52 eqs!)
for all five (jobs 29465281 / 29465278). h = 0: decided locally mod p at stage 9 (M34 `runs/ax0_h0.txt`).

## Plan
1. Export over Q[h] (`ax0_q.py --M 1`), guard list = {h}; K57 check against M34's ORIGINAL `ax0_par.py` at two primes
   (run in a private fake root under `work/` so nothing is written into swarm/M34): equations, gM, five targets, guards.
2. Targets -> ideal of a few coordinates (exact). Vanishing coordinates (M53): k3v1 k3v3 k4v2 k4v4 k5v1 k6v2 k7v1.
3. Link sizes: point lifts (Rabinowitsch 1 and direct membership c in I), choose the chain; later links' sizes.
4. Gate: first link struct size + deg D at one prime + order probe (locally if memory-efficient code fits 3 GB, else
   the cluster gate job). Then one cluster request for the first link (array of one-core tasks).
5. h = 0 separately (point certificate).

## Log (workstation time)
- 10:28 read rules, MISSION, M53 REVIEW/result/theorem/NOTES/tools, M34 result/theorem Sec. 3-4/ax0_par/parelim,
  M49 cluster README/ocert, M52 cluster README, STATUS rows, K23/K40/K57/K65, bulletin tail.
- 10:33 export `runs/m1q_L10.json` (`ax0_q.py --stage 10 --M 1 --h sym --s 0 --elim 1 --prime 0 --tag m1q`, 25 s):
  47 equations, 19277 terms, unknowns k3v0 k3v1 k3v3 k4v0 k4v2 k4v4 k5v0 k5v1 k6v0 k6v2 k7v0 k7v1, GUARD h; all 102 raw
  pivots/contents are const*h^k (recorded in the export, key raw_guards). Content identical to M53's m1q_L10.json.xz.
- 10:35 the five targets (exact, read off the export): ay = 8 k3v3 - 64 k3v3^2 - 64 h^2 k3v3, az = 2 k3v3,
  s1 = ay - 32 h k3v1, uy3 = k4v2, uz3 = -(2/3) h^2 k3v3 - h k3v1 - (2/3) k3v3^2 + k3v3/12 - k4v4/3.
  So they lie in the ideal of FOUR coordinates k3v1, k3v3, k4v2, k4v4. gM = 64h^4 + 256h^2 k3v3 + 192h k3v0 + 128k3v3^2 - 16k3v3.
- 10:38 `subsys.py` (subsystems = equations whose unknowns lie in a growing set, random h mod 2147483629, Singular):
  S = {k3v0,k3v1,k3v3,k4v4}: 7 eqs, dim 3, nothing vanishes; +k4v0,k4v2: 15 eqs, dim 2, nothing; +k5v0: 22, dim 3,
  nothing; +k5v1: 30 eqs, dim 3, k3v1 k3v3 k4v4 k4v2 k5v1 vanish (!); full 47: dim 5, all 7 vanish.
- 10:40 point lifts (`lifts.py`, mem = lift(I, c) with I = (E, T2 gM - 1); rab = M53's Rabinowitsch lift of 1):
  full system: mem 7131 terms for EVERY coordinate (k5v1 k3v1 k4v2 k3v3 ...; 16 cofactors, deg <= 9, 17 s);
  rab: k5v1 7132, k3v1 14001, k4v2 15107, k3v3 no answer in 100 s. Subsystem S4 (30 eqs): mem 19656 (larger).
  After k5v1 = 0: mem 6829-6830 for k6v2 k3v1 k4v2 k3v3 k4v4 (k7v1 61686): the chain does NOT collapse after k5v1.
- 10:42 M34's ORIGINAL ax0_par.py run in a private fake root (`m34_orig.py`; work/m34root, symlinks; sha256 607e3d2c...):
  65521: ELIM 76 -> 47, 19277 terms, GUARD h; 32003: 76 -> 52 equations, 20492 terms, GUARD h (other pivot path).
- 10:45 K57 check (`k57_check.py`, outputs below): M34 ORIGINAL vs exact export: 65521 and 65519: base equations
  SET-EQUAL (47 = 47, up to scalars), gM EXACT, guard product h EXACT, all five targets EXACT. 32003 (M34 takes another
  pivot path: 52 equations): gM, guard, five targets EXACT; the localised ideals (base + T2 gM - 1) have equal reduced
  Groebner bases at 3 random h0 (Singular, own text; 8 elements: the 7 coordinates + guard), targets in both.
- 10:48 zero-set matrix (`runs/lifts_zero1.txt`, mem lifts): after k3v3 = 0 EVERYTHING collapses (k3v1 39, k4v4 18,
  k4v2 193, k5v1 185, k6v2 235, k7v1 1158 terms); after k3v3 = k4v4 = 0: k3v1 2, k4v2 9. Other first coordinates do
  not collapse the rest (k4v4: 4654; k3v1: 31935; k4v2: 3487; k5v1: 6829; k7v1: 7131). => chain k3v3 -> k4v4 -> k3v1
  -> k4v2; only link 1 is big. Subsystems for k3v3: S4 (30 eqs) 19656 terms, S5 25759, S6 (43 eqs, 10 unknowns, no k7)
  7131 = full. Link 1 uses S6.
- 10:50 tool changes (copies): `cert_line.py` membership form (system key 'rhs': D(t) * rhs = sum C_i F_i; support =
  Singular lift of rhs; struct/series/verify use rhs; verify asserts D != 0 and monic), lean series inverse (nmod_mat
  filled by non-zeros, row-wise extraction); `verify2_sing.py` membership form (S = L D RHS - sum ..., asserts D != 0);
  `mkline_mem.py` (membership line systems, --zero, --vars); `chain_link.sh` (M55 paths, deletes series files);
  `supp_root.py` (support at a root of a non-guard factor of D, M53 step 6).
- 10:52 link 1 `runs/L1_k3v3.json` (S6: 43 equations + T2 gM - 1, unknowns k3v0 k3v1 k3v3 k4v0 k4v2 k4v4 k5v0 k5v1
  k6v0 k6v2 T2, rhs k3v3, t-degree <= 20; sha256 68b4a349...): support 7131 unknowns in 16 cofactors (16 s);
  linear system 6467 rows x 7131 columns, 241707 non-zeros; struct degasc: rank 5460, square 5460 x 5460, entry
  t-degree <= 18 (87 s, 1.95 GB peak, locally).
- 10:55 links 2-4 (membership form, full 47 equations, earlier coordinates zeroed; `chain_link.sh`, 60-80 primes):
  L3 k3v1 (zero k3v3,k4v4): support 2; nat, rev: gcd = h. L4 k4v2 (zero k3v3,k4v4,k3v1): support 2; gcd = h^3.
  L2 k4v4 (zero k3v3): support 18 = square: nat and rev give the SAME certificate, D = h^4 P16 (P16 even); the
  Rabinowitsch form (`mkline_ax0.py`) gives the same D. `supp_root.py`: at a root of P16 mod 2147483629 k4v4 IS in the
  ideal (lift 47 terms, other support) => artefact; root-only support (L2c, 47 unknowns, rank 46): D = h^4 P20 P6;
  gcd(D_L2.nat, D_L2c.nat) = h^4. All six certificates: flint + Singular VERIFIED, flint controls detected.
- 10:59 gate (link 1, one prime 2147483629, `pp_degree.py`): degasc: deg D 1001 (Pade num 1005), 2819 non-zero
  unknowns, 1384110 non-zero coefficients; series 264 s (N 4000), peak 1.22 GB; per-prime recon 16 s.
- 11:05 `pp_task.py` (array task: series + per-prime recon, restart-safe) and `recon_fast.py` (Garner CRT in numpy,
  common-denominator rational reconstruction): on L2c identical content hash to cert_line.recon; on M53's refereed
  (AX0_2) link 1 (`swarm/M53/runs/ax0/ch_k4v4.json`, degasc_r1, 170 primes) the SAME certificate as M53 (content sha256
  74f4674a27dc...c079); also with only 45 / 60 / 75 primes (L 639 bits; 29 coefficients by ratrec).
- 11:12 order probe (`probe_l1.sh`, `runs/probe_l1.txt`; N 3000 at one prime): degasc_lex deg D 988 (2888 unknowns,
  1.40M coeff.), degasc_r1 1016 (2746, 1.37M), rev 1100 (3510, 1.89M). `gcd_probe.py`: gcd(degasc, degasc_lex) =
  t^12 (t^2 + 606588202) mod p (shared quadratic; degasc_r1 shares almost all of degasc's D); gcd(degasc, rev) = t^13,
  gcd(degasc_lex, rev) = t^12: POWER OF t. (Singular cannot test the quadratic in F_{p^2}: characteristic > 2^29.)
- 11:14 `lines_check.py` (flint substitution; independent of mkline): all line files = export with zeroed coordinates
  (as sets), rhs right.
- 11:16 h = 0 (`ax0_q.py --h 0`): stage 10: 72 eqs / 21 unknowns, no elimination; stage 9: 48 eqs / 17 unknowns.
  Targets (both stages): ay = -2 k3v2, az = 2 k3v3, s1 = 2 k3v1 - 2 k3v2, uy3 = k4v2, uz3 = -k4v4/3; gM = 4 k3v2 -
  12 k3v0. GB of (E, T2 gM - 1) at h = 0 is linear (all u-coordinates + k3v0 T2 - c). Singular lifts of single
  coordinates do not finish in 15-40 s; but E0 = 4 k3v3 (1 - 8 k3v3): branch k3v3 = 1/8 is EMPTY (lift of 1: 2465 terms
  at stage 9, 30581 at stage 10), and with k3v3 = 0 the lifts are small (stage 9: k4v4 1087; then k4v2 206, k3v1 16,
  k3v2 16). Use stage 9 (a stage-10 jet truncates to a stage-9 jet; M34 and its referee use the same step).
- 11:22 h = 0 point certificates (stage 9, `mkline_mem.py --set/--zero`, cert_line with kmax = 0 patch): H0b k4v4 |
  k3v3 = 0 (square 886), H0c k3v1, H0d k3v2, H0e k4v2 | k3v3 = k4v4 = 0: D = 1, flint + Singular VERIFIED (2 orders
  each). H0a (branch 1/8, rhs 1, 2465 unknowns) running.
- 11:28 probe finished: nat needs deg D >= 1494 (N 3000 too small); degasc_rev deg D 1002 (2740 unknowns, 1.35M).
  `runs/gcd_probe_l1.txt`: (x^2 + 606588202) divides D of degasc, degasc_lex, degasc_rev (twice in degasc, degasc_rev),
  never rev; gcd(rev, any degasc-type) = t^12..t^14. Choice: degasc + rev, backup degasc_lex. N = 2400 (rev needs
  1104 + 1100 + 12 = 2216). Series files deleted; struct files kept for degasc, rev, degasc_lex.
- 11:29 K57 outputs saved: `runs/k57_65521.txt`, `k57_65519.txt`, `k57_32003.txt`. `run_all.sh` written (local
  reproduction: export, K57, line files, links 2-4, h = 0).
- 11:30 H0a with M53's recon: 40 primes not enough (MORE PRIMES NEEDED) -> pp_task (80 primes, N 20) + recon_fast.
- 11:31 verifier calibration on M53's k4v4 certificate (29549 coefficients): verify2 0.8 s / 0.05 GB, flint 0.9 s /
  0.1 GB: for link 1 (~50x more, ~5x longer numbers) minutes and a few GB are expected.
- 11:33 H0a (branch k3v3 = 1/8 at h = 0, rhs 1, square 1700): pp_task 80 primes + recon_fast: 1071 coefficients,
  L 642 bits, max 1264 bits; flint VERIFIED (+control), Singular VERIFIED (1071 terms), fault at 500 -> FAILED. With
  H0b-H0e (11:22) Part B (h = 0) is exact.
- 11:34 driver test `l1cert.py pp rev 0` (one prime, N 2400): 187 s, 1.17 GB, deg D 1100. README finalised; commit;
  `swarm/sw ask M55 L1CERT` (11:34); ORCH submitted 11:36.
- 11:38 controls: k4v0 (free on V) -> support step stops ("2nd module does not lie in the first"); Singular faults at
  valid indices FAILED (L2c nat 60 terms, H0b nat 14 terms). (A fault index beyond the coefficient count injects
  nothing: 777 on L2c/H0b printed VERIFIED, as it should.) `nonvacuous.py`: with the 7 u-coordinates 0 all 47
  equations vanish, gM = 64h^4 + 192h k3v0; h = 0: 48 equations vanish, gM = -12 k3v0.
- 11:42 second engine (M35 adapted variables via M34's original ax0_adapted.py in the private root; `ms_sing_check.py`,
  Singular std, inputs linted): stage 10, h = 3, mod 65521 and 65519: base = (nr2, nr3, ni2, ni3, ni4, ni5, ni6,
  T2 a2 - c), targets nr2 ni2 s1 nr3 ni3 all unit (`runs/second_engine_h3.txt`).
- 11:38 `verify2_sing.py`: cofactors written in chunks of 20000 terms (env V2_CHUNK; tested with V2_CHUNK=50/1000 on
  L2c, H0b, H0a, M53's k4v4: VERIFIED, faults FAILED); ORCH told (pull before verify2 jobs start; optional).
- 11:41 positive control considered (stage-9 analogue of link 1, where 1554 exceptional h exist mod 32003): stage-9
  export over Q 28 equations / 10 unknowns, but the k3v3 support is 36209 unknowns (5x link 1): not run locally.
- Waiting for L1CERT (from here on nothing local is left; a fresh agent continues from the Status paragraph).
- 13:20 `cert_line.py gcd`: the gcd and its RESULT line are now printed BEFORE the factorisations of D_1, D_2 (degree
  ~1000: possibly slow; job 29656213 has 1 h). Tested on L2 (IS / is NOT). ORCH asked to pull before the gcd job starts
  and to raise its limit to 4 h. No news on the L1CERT jobs at 13:20 (bulletin quiet since 11:46).
- 13:35 stopped: no L1CERT news after ~2 h; state written here, result.md / theorem.md current. A fresh agent follows the
  "TO FINISH" paragraph of the status (and `cluster/README.md`, "Answers and meaning").
- 19:36 (fresh agent, Opus max, cores 4-7) L1CERT answered (`swarm/sw jobs M55`; logs `rounds/R8/cluster_out/M55_L1CERT/`).
  recon degasc: 15 min 33 s, 12.6 GB, 240 primes (none dropped), modulus 7409 bits, L 5521 bits, 0 failed and 0
  mismatches at 2147478649; 2819 entries, 1384110 cofactor coefficients + 1002 of D; 3107546537 bytes, content sha256
  47e87056b560d3a8c8315b1ba94b8c8524e4e451d0c170d71e8849e847aa4436. recon rev: 20 min 38 s, 17.5 GB, L 4547 bits,
  3510 entries, 1894453 + 1101; 4387273158 bytes, content sha256
  97e0d85eaadf9235c27a792f4deda9db0a7e3ea3e93a9acf3cca42201448c804. verify (flint) VERIFIED for both, with the +1/7
  control detected; verify2 (Singular) REMAINDER_TERMS 0 for both. gcd over Q = h^13.
  D_degasc = h^13 (824h^2 - 21)(35978h^2 - 25) Q2^2 P4 P12 P964 and D_rev = h^14 P4 P6 P6' P22 P1048, with
  Q2 = 2323638922449785277173096 h^2 + 50981803122257672311125. The log prints only factors of degree <= 2
  explicitly; it gives no explicit P4, P6, P12, P22, P964 or P1048. Not copied back: the per-task pp logs and the
  `stats` dicts (the recon logs give the counts). The orchestrator rewrote `recon_fast.py`'s loop (9cadf2e, 6d753af,
  9bbeec4; `result.md` Tools).
- 19:38 consistency with the gate (inline check). Q2 mod 2147483629 = h^2 + 606588202 up to a constant: the double
  factor of D_degasc mod p in `runs/gcd_probe_l1.txt`. The degree sums are 1001 and 1100. Entries and coefficients
  equal the gate's (2819 / 1384110, 3510 / 1894453). The three quadratics are irreducible over Q (sympy).
- 19:40 `targets_m1.py` -> `runs/targets_m1.txt`: all 102 raw guards are const * h^k; gM and the five targets equal the
  formulas of theorem.md A2 and vanish on k3v1 = k3v3 = k4v2 = k4v4 = 0. A control in a scratch copy (wrong uz3
  formula, extra guard) gave FAILED.
- 19:41 `runs/local_checks.txt` reruns the committed files:
  - flint verify with control: 18 local certificates (L2, L2c, L2r, L3, L4, H0a-H0e), all VERIFIED with the control
    detected;
  - gcd: L2 nat + L2c nat = h^4, L3 = h, L4 = h^3;
  - lines_check: all line files are SET-EQUAL to the export;
  - nonvacuous: as before;
  - L2/L3/L4 nat and rev are the same rationals (their hashes differ only by the order of the entries).
  The k4v0 control output (work/, git-ignored) is appended to `runs/local_checks.txt`.
- 19:44-19:46 theorem.md: final statement, hypotheses, evidence level, link-1 row and paragraph, conclusion, evidence
  map. result.md: status complete, Tools, What failed. Then sync CLAIM.
- 19:49 Found: `*.out` is git-ignored, so none of the Singular outputs `runs/*.v2.out` (and no fault-control output)
  were in git. Rerun of `verify2_sing.py` on all 18 committed local certificates -> `runs/verify2_local.txt`
  (tracked): all IDENTITY VERIFIED. Faults: L2c nat 0 / 300, H0b nat 0 / 300 and H0a nat 500 FAILED with remainders
  18 / 60 / 14 / 14 / 16; index 777 (beyond the count) verifies, as it should. The leftover `.v2.sing` inputs were
  deleted. theorem.md and result.md now point to the tracked files.
