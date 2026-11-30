STATUS 21:30 | now: everything left waits on the cluster; nothing runs on the workstation; result.md, PROOF_A.md, PROOF_B.md (conditional), cluster/README.md are final as of this sync | since last: MODELA/MODELB: the model t2 = t3 = 0 has universal degree 18 = line degree + 3 (as the smaller model: 14 -> 17): the real universal degree is predicted to be 21; LUPROBE21B (32-bit storage, 700 GB) -> CERT21 (afterok; exact certificate with checkpoints; RESUBMIT THE SAME COMMAND if the time limit kills it) is the complete route to part (b) in that case; MODELCERT (exact certificate for the jets with t21 = t31 = 0 on the whole plane); the lifting now checkpoints and resumes (tested: bit-identical certificate) | TO THE ORCHESTRATOR: progress lines of the blocked probes are not in the logs (README note); cancel rules: README sections | next: wrap-up (final message) when asked or at 23:30; until then I only record results you relay (ILINE7's certificate line, LUCERT19's RESULT lines)

# M120 notes

(started 2026-11-29 07:20; limit 17:20; the first agent was stopped at 10:05, this one continued at 10:08)
(third agent from 19:35, after the reboot; limit 21:00 unless the user extends it)

## State at the end of the lane (29 Nov, 21:30; the lane is not resumed)

Everything a reader needs is in `result.md` (results with evidence levels, the table of pending cluster jobs and
how to read each end, ideas), `PROOF_A.md` (the exact statements: Theorems A, A', A'', A'''), `PROOF_B.md`
(conditional write-up of part (b) for a `CERTIFICATE OK` of LUCERT19 / LUCERT20B) and `cluster/README.md` (every
request with its command). Short form:
- Exact: part (a) (h0 = 0); the lines g0 = -2 h0 and g0 = 8 h0 at stage 17; the whole (h0, g0)-plane for the
  jets with all t_{k,1} = 0 (stage 15, one universal certificate of degree 17).
- Part (b) in general: open. Mod p: no universal form at degree 18 at stage 17 (LUCERT18). In two models the
  universal degree is the line degree + 3 (14 -> 17 with all t = 0; 15 -> 18 with t2 = t3 = 0: MODELA, MODELB), so
  21 is the predicted degree. Pending: LUCERT19, LUCERT20B (probe + certificate at 19, 20), LUPROBE21B (probe at
  21, 32-bit storage, running since 21:28) -> CERT21B (the exact certificate at 21, checkpointed; resubmit the same
  command if the time limit kills it), MODELCERT (exact certificate for the jets with t21 = t31 = 0).
- Part (i): mod p a pure statement of degree 19 on the line (s0, h0, g0) = (-s/2, -s, 2s) at stage 17; ILINE7 was
  lifting its certificate; ILINE6 (stage 15) had nothing at 19; ILINE7B, ILINE7C: two lines of the plane h0 = 0.
- New tools of this evening: `lane/luprobe.py`, `lane/lucert_auto.py`, `lane/model_probe.sh`, `lane/ms_i.py`,
  `maccert.py --cols/--newvars`, lines `A:B1:B0` and `aff:g=C`, the blocked `eliminate` in `dixon_abcd.c`,
  `exporter2.py --afree`, `sysgen7.py a=free`.
- The estimates of the 19:45 report below are superseded: its odds for degrees 18-20 were too high (it sized the
  universal problem from the lines).

## Report to the orchestrator, 19:45 (the user decides on the time limit from it)

No run was started for it; nothing of M120 runs on the workstation.

**1. State.** Exact (cofactor certificates over Z, each checked by `maccert.py` and the independent `certcheck.py`;
relative to the exporter's equations; no referee yet):
- Part (a): h0 = 0, every g0 != 0 (complex too): nr2 = 0 on J_15(0, g0, 0), no exceptional set (`PROOF_A.md`).
- One generic line at stage 17, g0 = -2 h0: nr2 = 0 on J_17 for every h0 != 0.
- Part (c), partly: EXPORTER2 finished: the second implementation reproduces all 29 stage-15 and all 47 stage-17
  equations with every unknown kept. Still relative to M112's recursion (no derivation from T and D).

Part (b) is open. Mod p, one prime (CLAIM):
- Lines at stage 17: the target appears at degree 18 on b = 0, b = g, b = -g/4 (nothing at 17 on the first two).
  Stage 15 needs degree 19 on the two generic lines (LINEPURE, new). Stage 19 changes nothing on b = g (UNIVPURE8,
  new: nothing at 16, 17; the same 14 forms at 18). Any rational line is a workstation certificate of 20-45 min.
- A universal form phi(kappa, b, g) restricts to each line. If the two tested lines are generic: no universal form
  below degree 18 at stages 17 and 19 (UNIVPURE8's `dimension 0` at universal degree 17 was forced: no news), none
  below 19 at stage 15, and every universal form lies in (b, g)^3 (best case kappa^13 g^3 r2).
- All of (b) is one universal certificate at a degree D >= 18 that is still unknown: no universal Singular run at
  degree >= 18 has finished after 4.5-7 h.

Pending, and what each decides now:
- UNIVPURE7 (stage 17, D = 18, 19) -> UNIVCERT7: the main pair. A monomial in K_18 or K_19, then `CERTIFICATE OK`
  (dense block 30-40 GB at 18, about 100 GB at 19, my estimates) = part (b) proved at stage 17. My guess for the
  probes' end: D = 18 tonight, D = 19 tomorrow afternoon or evening.
- UNIVPURE7B (D = 20) -> UNIVCERT7B: the same at 20. At about 3 times per degree the Singular run may not fit its
  48 h; the certificate (about 235 GB dense, LU 10 h, lifting about a day) is near the limit too.
- UNIVPURE8 (stage 19, universal D = 18, since 17:49): can only add forms to UNIVPURE7's K_18. Low odds of news.
- UNIVPURE, UNIVPURE2 (stage 15, universal 18-21): superseded (D = 18 forced to 0); I have no use for their answers.

**2. In reach.** Part (b), my odds for the first universal degree at stage 17: 18: 20 %; 19: 15 %; 20: 20 %; 21 or
more: 45 % (for a gap: universal slices r2 = 3 kappa^2 are empty up to 17; on lines they collapse 2 below the target).
- 18 or 19: (b) is proved by jobs already queued, in 1-2 days, plus about 1 h of lane work (`PROOF_B.md`; choosing
  forms if K has no monomial; real exceptional lines, if any, are line certificates). 90 % that it then verifies.
- 20: needs item b below; 3-4 days; 60 %. 21 or more: out of reach as built; (b) stays at "any rational line".
- Overall 35-40 % that (b) is exact on the whole plane within 3 days by this route.

(i): the same method applies with a = -2 s0 kept (target: a monomial kappa^x a^y g^z in the ideal). Unpriced: no
equation with a != 0 is generated yet. As 1 itself lies in the ideal I expect a lower degree than for r2 (15-17 on
lines, by the slices; M112's point certificate for (i) is half the size of its (ii-a) one). Exact certificates on
lines through the origin of (s0, h0, g0): 70 %, the same evening. All of g0 s0 != 0 needs a universal certificate
with one more parameter: 20-25 %, days; it has the same unknown gap between line and universal degree, so
UNIVPURE7's answer is the best predictor.

**With a longer limit** I would ask for 5 h of work (to about 01:30), then pause until UNIVPURE7 reports:
 a. (2 h) (i): system with a symbolic, grading check, line probes mod p, first exact line certificates, and the
    universal probe as a cluster request.
 b. (2-3 h) `dixon_abcd.c` finds its pivot columns itself (elimination mod p with column skipping, checkpoints), so
    that universal probes and certificates at D = 19, 20 no longer wait for Singular's basis; cluster requests.
 c. background, 6 GB: the certificates cut by the suspension (lines b = -g/4, g/8, g/4, -g/2), 45 min each.
Without an extension nothing is lost: the lane is PAUSED on UNIVPURE7, UNIVCERT7, UNIVPURE7B, UNIVCERT7B, UNIVPURE8
and needs about 1 h when UNIVCERT7 or UNIVCERT7B ends.

## RESUME HERE (history: written for continuations during the day; the lane is not resumed, see the top)

**Work of the third agent (from 19:50; limit 23:30; a sudden stop is possible, so this list is kept current).**
Order: (1) part (i) with the lane's method; (2) pivot search inside `dixon_abcd.c`; (3) the cut line certificates.
- (i), 20:05: `lane/raw_i_m6.json` = the exporter at M = 6 with a = -2 s0 kept (`sysgen7.py 6 a=free out=..`, 72 s):
  29 equations, unknowns b2..b6, i2..i6, r2..r6, t2..t6 (b6 is new), parameters a, b, g. Weighted-homogeneous with a
  of weight 1 and odd z-parity (the assertions of `maccert.line_generators` pass). Lines of the parameter space:
  `--line A:B1:B0` means (a, b, g) = s (A, B1, B0); `univ` keeps a, b, g. Target of (i): a monomial kappa^x s^y in the
  ideal (`univ_probe.py D OUT --line A:B1:B0 --raw swarm/M120/lane/raw_i_m6.json --mult 1`).
- (i), 19:55, mod p (CLAIM): on the lines (a, b, g) = s (1,0,1), (1,1,1), (2,-1,3) no form phi(kappa, s) lies in the
  ideal up to degree 16 (Singular; `scratch/lane/i/*_D*.log`; `lane/iprobe.sh`), and none at 17 on (1,1,1) (luprobe:
  dim I_17 = 21054/21007 of 40431/40439). Degree 18 is running in Singular (`scratch/lane/i/L111_D18.log`, `L101_D18.log`).
  dim I_16 per parity: 12100/12090 on the two generic lines, 12051/12052 on (1,0,1) (b = 0).
- 20:22: everything of this evening is written up in `result.md` (items 6, 7; "Pending cluster jobs"; "Ideas") and
  in `cluster/README.md` (LUCERT18/19/20, ILINE6/7). New options: `maccert.py --cols` (pivot columns from luprobe),
  `--newvars z`; lines `aff:g=C` (g = C kappa, not through the origin; no z-parity there: one piece per degree);
  `luprobe.py --mult linear | r2,t2j1,..`, `--sizes`; `lucert_auto.py` (one job: probe, target, certificate, check).
  Running on the workstation: `scratch/lane/aff/aff_g1_D17.log`, `aff_g1_D18.log` (Singular, K_D on the line
  g = kappa at stage 17; luprobe says K = 0 there at degrees 14, 15, 16). If K_18 = 0 on this line, then
  K_18 = 0 for the universal ideal (a universal form restricts to every line): LUCERT18 will say `K_D = 0`.
- `lane/luprobe.py` (19:55): the probe by elimination mod p in `dixon_abcd.c` (probe mode: all columns, targets last,
  column skipping). It reproduces Singular's dim I_D on (i) lines at degrees 14 and 16 (3679/3690, 12100/12090) in
  2 s and 15 s (Singular: 82 s at 16). Memory 8 bytes x (rows - triangular) x (columns - triangular): 2.9 GB at
  degree 17 on an (i) line, about 8 GB at 18 (so Singular is used for 18 on the workstation).

Part (a) is done (13:00): "Exact results", item 0, and `PROOF_A.md`. What is left is part (b): the first target at
every real (h0, g0) with h0 != 0, g0 != 0. Pending on the cluster (all mod p probes; `swarm/sw jobs M120`, logs in
`rounds/R13/cluster_out/M120_<request>/`):

- **UNIVPURE7** (30972319): universal STAGE-17 ideal (`lane/raw_m7.json`), degrees 18 and 19; keeps
  `lm_m7_univ_D*_p2147483647.txt`. This is the main probe.
- **UNIVCERT7** (requested 14:43, to start after UNIVPURE7): `lane/univcert_auto.py` reads the UNIVPURE7 logs,
  takes the monomial kappa^a b^i g^c with the smallest power of b in K_18 (else K_19), builds the certificate with
  `maccert.py univ .. --solver abcd` and checks it with `certcheck.py`. If its log ends with `CERTIFICATE OK`:
  part (b) is done; write `PROOF_B.md` on the model of `PROOF_A.md` (statement: nr2 = 0 on J_17(h0, g0, 0) for all
  g0 != 0 [and h0 != 0 if the monomial has a power of b; then h0 = 0 is PROOF_A]; system `lane/raw_m7.json`,
  sha256 0242d497..; certificate sha256 from the log; both checkers).
- **UNIVPURE7B** (30979417) -> **UNIVCERT7B** (30980546, after it; 760 GB): the same pair at degree 20. The
  workstation says the universal stage-17 slices are empty up to degree 17 (on b = g they collapse at 16, two below
  the raw degree 18), so degree 20 is the likely one. `CERTIFICATE OK` in UNIVCERT7B's log = part (b) done.
- **UNIVPURE8** (30978787): plan B, the stage-19 system (M = 8) on b = g and universal. Partial at 19:33: line
  b = g: nothing at 16, 17, the same 14 forms at 18 as at stage 17; universal degree 17: `dimension 0`; universal
  degree 18 running since 17:49.
- **EXPORTER2** (30980545): FINISHED: `47 of 47 selected equations are identical to those of raw_m7.json (ALL)`
  (392 s, 9.8 GB; `rounds/R13/cluster_out/M120_EXPORTER2/`).
- The table in `result.md` ("Unfinished runs and pending requests") says what each answer decides.
- Workstation runs cut by the suspension of 15:10 (restart if wanted): `lane/linechain.sh g8 g/8`,
  `linechain.sh g4 g/4`, `linechain.sh mg2 -g/2` (stage-17 certificates on the special lines 16 h0 + g0 = 0,
  8 h0 + g0 = 0, g0 = 4 h0; 45 min each, one at a time: the certificate step needs 4 GB); the line b = -g/4:
  probe done (`scratch/lane/line2/probe18.log`: the same 14 monomials as on b = g), certificate
  `scratch/lane/line2/` (rerun the maccert.py command of `line2/run.sh` if `check.log` is missing); the universal
  stage-17 slice at degree 18 (`scratch/lane/univ_probe_m7_univ_slice3_D18.txt`; needs about an hour, so it sits at
  the workstation's limit).
- **UNIVPURE** (30964529), **UNIVPURE2** (30968180): universal stage-15 ideal, degrees 18-19 and 20-21; expected
  `dimension 0` (the stage-15 universal slices are empty up to degree 18).
- **LINEPURE** (30965684): FINISHED: stage-15 lines b = g and b = -g/4: K_D = s^4 times all forms of degree D - 6
  in (kappa, s) at D = 19, 20, 21 (14, 15, 16 monomials; dim I_19 per parity 56876/57078). So the stage-15 line
  degree is 19 (`rounds/R13/cluster_out/M120_LINEPURE/`).
- After the reboot (19:22) no workstation run of the lane is alive; `scratch/lane/line2/cert.log` stops inside the
  LU, `scratch/lane/line_g8/` has only the generated system.

What to do with the answers:
1. **Some universal degree D has `K_D: dimension N > 0`.** Read the forms (`forms_D*.txt`, coefficients mod
   2147483647 over the monomials kappa^a b^i g^c). Wanted: forms phi_1, .., phi_m in K_D whose common zeros in the
   projective plane avoid {kappa g != 0, real}; the per-line lines of the log ("a power of x") show this on nine
   lines. Monomials kappa^a b^i g^c are the best case: with b-powers they cover b != 0 only, and b = 0 is part (a).
   Non-monomial forms need integer coefficients: reconstruct them from the mod p values (small rationals), then
   check phi_i * r2 mod a second prime with `lane/pure_deg.py univ ..`.
   Then request, for each chosen phi (one job each; 32 cores, 380 GB or a larger node, 48 h):
   `python3 swarm/M120/lane/maccert.py univ D "<phi>*r2" OUT.cert --lm <lm_univ_D..txt> --prime 2147483647 --threads 32 --solver abcd --batch 500 --work WORKDIR && python3 swarm/M120/lane/certcheck.py OUT.cert`
   (for degrees 18-19 there is no LM file: leave out `--lm`, the job computes it; add `--timeout 150000 --mem 200`).
   Memory: 8 bytes x (rows - triangular) x (pivots - triangular); the log line `abcd: .. dense part ..` appears
   before the allocation. Estimates: 150 GB at degree 20, 450 GB at 21. A verified certificate for each phi_i plus
   the exact check that the phi_i have no common zero with kappa g != 0 (a Groebner basis over Q in three
   variables) proves the first target of (ii-a) on b != 0; with part (a): everywhere. Write it up like `PROOF_A.md`.
2. **`dimension 0` up to degree 21.** The universal degree is 22 or more: out of reach of this route with Singular
   (the degree-22 basis mod p needs more than 48 h) unless the pivot columns come from the LU itself (see
   `result.md`, ideas). Then look at LINEPURE: if a line has `dimension > 0` at degree D <= 21, a line certificate
   (`maccert.py B1:B0 D "k^a*s^c*r2" .. --solver abcd`) is a cluster job of 30-200 GB; but lines one by one do not
   give the plane.
3. **M = 7 (stage 17): the main route since 13:35.** `lane/raw_m7.json` = the exporter's selection with cutoff
   M = 7 at a = 0 (`lane/sysgen7.py 7`, 4 min, 6 GB; sha256 0242d497..): 47 equations = the 29 of raw29.json
   (identical strings) + 18 of group 7; unknowns + b6, i7, r7, t7j1. They are necessary for jets in J_17 (M112
   PROOF.md Sec. 2 is written for a general cutoff M; `verify.equations` only hard-codes a count check for M <= 6,
   which sysgen7.py bypasses by reading the same Singular output).
   - Mod p, line b = g (`sysgen7.py 7 b=g` -> `scratch/lane/raw_m7_bg.json`; `univ_probe.py 18 .. --line 0:1 --raw ..`):
     K_18 has dimension 14: kappa^a s^c r2 in the degree-18 piece for a = 0..13 (also s^16 r2). With M = 6: K_18 = 0.
     Dimension 38439 (parity 1), triangular 18881, dense block 25439 x 19558 = 3.7 GB: a certificate on this line fits
     the workstation (`maccert.py 0:1 18 "k^13*s^3*r2" OUT --raw scratch/lane/raw_m7_bg.json --lm scratch/lane/lm_m7_bg_D18.txt --prime 2147483647 --solver abcd`).
   - Universal (26 variables; 181k monomials per parity at degree 18): probe running here
     (`scratch/lane/univ_probe_m7_univ_D18.txt`, may hit the 1 h limit) and requested as UNIVPURE7 (degrees 18, 19).
     If K_18 or K_19 is good (item 1 above with `--raw swarm/M120/lane/raw_m7.json`), ONE certificate job settles
     the first target of (ii-a) on the whole plane at stage 17. Estimated dense block at degree 18: about 40 GB,
     LU 40 min on 8 cores.
   - For M = 6 the universal slices are empty up to degree 18 (`scratch/lane/univ_probe_slice3_18.txt`), so the
     universal degree with 29 equations is probably >= 22: UNIVPURE and UNIVPURE2 will most likely say `dimension 0`.

## Where things stand (12:15)

### Exact results
0. **Part (a): h0 = 0, every g0 != 0: nr2 = 0 on J_15(0, g0, 0).** kappa^11 s^5 r2 lies in I^h on the line b = 0
   (weighted degree 18): DEN * kappa^11 s^5 r2 = sum of 25388 terms NUM_i m_i F_{j_i} over Z, DEN of 27480 bits.
   At kappa = 1: g^5 r2 lies in the ideal of the 29 equations at b = 0, in Q[g, 19 unknowns]; no exceptional set.
   - Certificate: `scratch/lane/h0/h0_k11s5r2.cert` (176 MB, not in git), sha256
     aae06976cd2c694ca97af53db60d28ab9cea59fb58378324ca1d8122c377b399. Log: `lane/h0cert_local.txt`.
   - Regenerate (17 min, SW_MEM_GB=6, 8 cores):
     `swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 18 "k^11*s^5*r2" OUT --lm LMFILE --threads 8 --solver abcd`
     (the first 8 min are Singular's Groebner basis mod p for the pivot columns; `--lm` caches them).
   - Checks: (i) `maccert.py`, exact integer arithmetic on all 60217 columns; (ii)
     `python3 swarm/M120/lane/certcheck.py OUT` (4 s; standard library only, polynomials rebuilt from raw29.json by its
     own code): `CERTIFICATE OK`.
   - Evidence level: exact (a certificate checked by two programs; internally checked; one exporter).
0b. **The line g0 = -2 h0 (b = g), stage 17: nr2 = 0 on J_17(h0, -2 h0, 0) for every h0 != 0.** kappa^13 s^3 r2
   lies in the ideal of the 47 stage-17 equations on the line b = g (weighted degree 18): 27649 terms, DEN of 45909
   bits. Certificate `scratch/lane/line1/m7_bg_k13s3r2.cert` (319 MB), sha256 fc2e6b09..; log and checker line:
   `lane/line_bg_m7_cert.txt`. System: `lane/raw_m7_bg.json` (the exporter with M = 7 and b = g; equal, polynomial
   by polynomial, to `lane/raw_m7.json` with b -> g: checked). Rebuild (18 min, SW_MEM_GB=6):
   `swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 18 "k^13*s^3*r2" OUT --raw swarm/M120/lane/raw_m7_bg.json --lm swarm/M120/lane/lm_m7_bg_D18_p2147483647.txt --prime 2147483647 --threads 6 --solver abcd --batch 500`;
   check: `python3 swarm/M120/lane/certcheck.py OUT swarm/M120/lane/raw_m7_bg.json` (11 s). Exact, two checkers,
   relative to the exporter at cutoff M = 7. A generic line: the method is not special to h0 = 0.
1. **h0 = 0, jets with t_{2,1} = t_{3,1} = 0: nr2 = 0 for every g0 != 0.** kappa^10 s^3 r2 lies in I^h + (t2, t3)
   (weighted degree 15). Two proofs: (i) truncated Groebner basis over Q, 874 elements, 2563-bit coefficients,
   Buchberger check in Singular (`lane/exact_chain.py ... --extra t2j1,t3j1 --targets ..`, 31 min; summary in
   `scratch/lane/leafA/summary.txt`); (ii) an explicit identity DEN * T = sum of 2277 terms NUM * m * F_j
   (`lane/cert_leafA_15.txt`, 1.5 MB, in git; `python3 swarm/M120/lane/certcheck.py swarm/M120/lane/cert_leafA_15.txt`
   takes 0.3 s). Exact, relative to the exporter.
2. **h0 = 0: no jet has nr2 = 3 (any g0, also g0 = 0).** kappa^15 lies in I^h + (r2 - 3 kappa^2), degree 15, explicit
   certificate (9919 x 9919 system, 6200-bit numerators; 10 MB, `scratch/lane/cert/slice3_15.txt`, sha256 cf8cecad..;
   regenerate: `swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 15 "k^15" OUT --extra "r2-3*k^2"`, 5 min, 5 GB).
   An instance only; shows the method.

### Part (c), partly: a second implementation of the exporter (15:00)
`lane/exporter2.py` (python-flint; written from the formulas (2)-(5) and Sec. 2 of M112's PROOF.md, not from
verify.py's Singular program) recomputes the selected equations:
- M = 6, every unknown kept (levels up to 11): all 29 polynomials equal those of raw29.json (32 s);
  `swarm/sw run M120 swarm/M120/lane/exporter2.py 6 swarm/M120/lane/raw29.json`.
- M = 7 with the unknowns of level > 7 set to 0 (`--low`): all 47 equal those of raw_m7.json (2 min, 5 GB).
  With every unknown kept it needs more than 5 GB: cluster request EXPORTER2.
- M = 4: 8 of 8.
So the stage-15 system has two independent programs (Singular, python-flint) from the recursion on. It is NOT the
brief's full (c) (a derivation from the statement's definitions, T and D directly): the recursion of PROOF.md
Sec. 1 is still taken from M112 (reviewed there). `raw29.json` itself is reproduced bit for bit by the exporter.

### The statement behind item 0 (first seen mod two primes; now exact)
**kappa^11 s^5 r2 lies in the degree-18 piece of I^h on the line b = 0** (also (a, c) = (3,13), (5,11), (7,9),
(9,7); not (10,6), (13,3)): `scratch/lane/pd_b0_I_17_18.txt` (p = 2^31 - 1), `pure18_b0_p2.txt` (p = 2147483629).
Nothing at degree <= 17. Degree 18, odd parity: 60217 monomials, dim I^h_18 = 34184, 40233 rows m * F_j.
This is a PURE statement (no saturation): one linear system over Q with integer entries < 2^34.

### Structure found (mod p unless marked)
- I^h (line b = 0) is contained in the ideal a of S = {r = i = t = 0} (exact, trivial). The chain results say that
  the saturation by kappa s is a itself: r2 * kappa^a s^c lies in I^h (not only a power of r2).
- The hyperplane kappa = 0 carries a large part of V(I^h) (the truncated basis of I^h + (kappa) has 26 elements up
  to degree 13): this is why truncated computations need saturation steps, and why no "full rank" statement (which
  would transfer from one prime to Q) is available.
- Slices: for a FIXED number c != 0, kappa^15 lies in I^h + (r2 - c kappa^2) at pure degree 15 (c = 3, -1/8, -1/32;
  nothing at degree 14). On the line b = g the same needs degree 17. As a family in c the certificate has high
  degree in c (bigraded probe `lane/slice_probe.py`: nothing with c-degree <= 5).
- Degree schedule: saturating by (kappa, s) at degree bound 11 (4 rounds) and then one pure step at degree 15 gives
  kappa^8 s^5 r2 (`lane/sched_modp.py`, `scratch/lane/sched_11.txt`); bound 9 or 10 is not enough up to 15.
- Not found: raw targets up to degree 17; homogeneous Rabinowitsch (z r2 = kappa^3) up to 17; the bihomogeneous
  blow-up chart (`lane/blowbi.py`) up to 18; the (sigma, beta) chart (`lane/chart_pure.py`): unfinished.

### Why the exact saturation chain was dropped
Coefficients of the reduced truncated bases over Q grow about five-fold per round: D = 12: 1375, 7414 bits;
D = 11: 672, 3534 bits, round 2 exceeded 3 GB in the lift. Four rounds at D = 13 would need bases of 2000 elements
with coefficients of 10^5 bits and an exact Buchberger check on them. The pure statement at degree 18 avoids all of
this: Dixon lifting finds the cofactors (heights 2600 bits at degree 15, 6200 on the slice), and the proof is one
exact multiplication.

### Tools written in this continuation (`lane/`)
- `dixon_abcd.c` (used by `maccert.py --solver abcd`): the rows whose leading monomials are multiples of the
  generators' leading monomials are triangular (17065 of the 34184 pivots at degree 18); only the Schur complement
  (23168 x 17119) is dense: in-place LU mod p with lazy 64-bit arithmetic (65 s on 8 cores), Dixon lifting in
  batches (0.19 s per step, 1800 steps), no library. Polynomial targets and the universal ring are supported.
- `maccert.py`: explicit cofactor certificate for a monomial in a graded piece (pivot columns from a Groebner basis
  mod p, independent rows by FLINT rref, Dixon solve, exact check in Python integers). `certcheck.py`: independent
  checker (standard library, own polynomial code).
- `exact_chain.py`: leaf mode (`--extra`, `--targets`, `--newvars`, `--system blow:..`), generators above the degree
  bound are carried along.
- Probes mod p: `pure_deg.py` (pure degrees of targets; extra generators; new variables), `pure18.py` (dimensions),
  `mono_probe.py`, `sched_modp.py`, `slice_probe.py`, `blowbi.py`, `chart_pure.py`, `univ_probe.py`.

## Part (b): what is known and what to try
- Line b = g: the degree-18 probe is in `scratch/lane/pure18_b1.txt` (see below when finished).
- A certificate for the universal ideal (kappa, b, g free) would settle the whole plane with no exceptional set; the
  request UNIVPURE measures its degree and size mod p.
- Otherwise: lines b = beta g one by one (each a job like H0CERT if its pure degree is 18), and the family in beta
  needs an explicit exceptional set (the brief's one-parameter template).

## Findings of the first agent (07:20-10:05; CLAIM unless marked exact)

1. **Weighted homogeneity (exact, `lane/hom.py`).** With kappa = d_x d_y chi(0) restored (normalised to 1 by (N2)),
   the 29 selected stage-15 equations at a = 0 are weighted-homogeneous: kappa, b, g of weight 1; r_k, i_k, b_k, t_k1
   of weight k. Degrees 4..12 (the step k of Delta P_k). Reason: chi_lambda(p) = chi(lambda p)/lambda keeps (N1) and
   multiplies degree-k data by lambda^k. Each equation also has a z-parity (b, g, i_k, b_k, t_k odd).
   So the (h0, g0)-plane at kappa = 1 is the chart kappa != 0 of P^2 = {(kappa : b : g)}; lines through the origin
   of the (b, g)-plane are the cheap direction (the line coordinate is a grading variable). Write I^h for the
   homogeneous ideal in Q[kappa, b, g, 19 unknowns].
2. **No guard is needed (CLAIM, msolve mod 65521 and 65519, `lane/ms_raw.py`, `scratch/lane/pt_test*.py`).** On the
   raw 29 equations, Rabinowitsch target r2 gives `[1]` at (kappa, b, g) = (1,1,0), (1,0,0), (1,0,1), (1,1,1), (1,1,8),
   (1,-1,4), (0,1,1), (0,1,0), (0,0,1), (0,1,-3), (0,2,7), (0,1,8), (0,1,-1), (0,0,0): also at g = 0 and at infinity
   (kappa = 0). t2j1 is `[1]` at all of these except (0,0,1). At (1,1,1) all 15 deviations r_k, i_k, t_k are in the
   radical. Conjecture: r2 lies in the radical of I^h outright.
3. **Weights make lines trivial for F4.** Raw line b = 0 (kappa = 1, g an unknown, no guard), target r2: unweighted
   msolve is killed at 3 GB; with the Kummer substitution v -> v^weight it is `[1]` in 0.7 s and 0.05 GB (F4 matrices
   at most 4318 x 5635). Lines b = g and b = -g/3: `[1]` in 2.9 s and 1.6 s. The whole plane (b and g unknowns)
   with weights: killed at 3.5 GB after 150 s: not a result.
4. Linearisation along the symmetric family S = {r = i = t = 0}: the 29 x 15 Jacobian has rank 15 at generic points
   of S (rank 12 = full for levels <= 5 from groups <= 5) (`scratch/lane/lin_rank.py`).
5. At infinity (kappa = 0, b and g free): r2^4 is in the ideal already in weighted degree 8 (Singular mod 32003,
   `lane/radprobe.py --fix k=0`).
6. **M = 5 (stage 13) is not enough everywhere:** with the 16 equations of groups <= 5, r2 is `[1]` at (1,1,1),
   (1,0,1), (0,1,1) and on the line b = 0, but NOT on the line g = 0, and generic lines are much slower than with
   M = 6. M = 4: not `[1]` at finite points.
7. **Blow-up chart (`lane/blowup.py`).** Every f_j lies in the ideal of S, so F_j = f_j(r2, r2 v')/r2 are polynomials
   (v' = the other deviations divided by r2). Zeros of the f_j with r2 != 0 = zeros of the F_j with r2 != 0; at r2 = 0
   the F_j are the linearisation applied to (1, v'). The ideal (F_j) is `[1]` mod p WITHOUT a Rabinowitsch variable at
   (1,1,1), (1,0,1), (1,1,0), (1,0,0), (1,2,0), (0,1,1), (0,1,0) and on the lines b = 0 and b = g; not `[1]` at
   (0,0,1) and (0,0,0) (there: r2 = 0 and b2 = .. = 0, all v' free: the linearisation degenerates) and on the line
   g = 0 at isolated b.
8. **The saturation chain reaches 1 (mod p).** Homogeneous line b = 0 (variables k, s = g, 19 unknowns), rounds of
   [reduced Groebner basis up to degree D; divide every element by the powers of k, (s,) r2 dividing it]
   (`lane/chain_modp.py`): D = 13, sat (k, s, r2): 1 after 4 rounds (bases 470, 1540, 1998, 1317 elements);
   D = 13, sat (k, r2): 1 after 6 rounds; D = 14, sat (k, s, r2): 3 rounds; D = 12: stops without 1.
   Dehomogenised (kappa = 1) Singular run with r2-divisions only: 1 at degBound 14 (`lane/r2sat.py`), the quotients
   are monomials: g t2, g t3, t2^2, i2 t2, ... then t2, t3, g^3, t4, t5, r2, then 1: so r2^3 in I on that line.

## The exact method that works (`lane/exact_chain.py`)

Per round: reduced truncated Groebner bases mod many 31-bit primes (Singular), CRT and rational reconstruction in
Python, then exact checks in characteristic 0: (a) generators reduce to 0 mod G, (b) Buchberger criterion up to
degree D (std(G) under degBound, every element reduces to 0), (c) leading monomials = those mod p. For a
weighted-homogeneous ideal with integer generators this proves <G>_d = J_d for d <= D (dimension count:
dim_Q J_d >= rank mod p = dim <G>_d >= dim J_d). Then divide by k, s, r2 and repeat. If 1 appears, (k s r2)^N is in
I^h(line): r2 = 0 on every jet over every point of the line with g != 0.
Tested: line b = 0, D = 12, round 0: 100 primes, 255 elements, coefficients up to 1368 bits, mod p and lift 48 s,
verification 47 s, VERIFIED (`scratch/lane/ec4_0_1_D12/`). D = 12 does not reach 1; D = 13 does (mod p).
Why not Singular over Q directly: std over Q with degBound 11 on the dehomogenised line did not finish in 5 min
(mod p: 1 s); the reduced basis has coefficients of 1400 bits already at D = 12.

## Dead ends (with scope)
- Homogeneous truncated std (raw system, saturation by kappa and g only): nothing divisible up to degree 14.
- Singular `lift` mod p (cofactor supports), in the brief's chart (dp) and in the weighted ring with a Rabinowitsch
  row: more than 1.4 GB / 2 GB, killed. So no pure Macaulay certificate (M112's shape) for a line was built.
- Filtered Macaulay matrix at degree 14 on the line b = 0 (`lane/mac.py`, `lane/chain.py`): 3844 x 9276 per parity,
  rank 3620; r2 g t2 etc. are NOT in its row space: Singular's inhomogeneous degBound uses degree drops (mutants),
  the pure degree is higher (not found up to 17: `scratch/lane/pure_deg_b0.log`).
- Transfer from one prime by properness ("a projective scheme empty mod p is empty over Q", equivalently: a
  homogeneous Macaulay matrix of full column rank mod p has full column rank over Q): needs a projective
  formulation. The blow-up chart removes S, but the weighted compactification has solutions at "deep infinity"
  kappa = b = g = 0 (b4, b5 and the v' free), so emptiness mod p fails there. Not pursued further.
- Rank-drop / minors by interpolation mod p for one-parameter families of line certificates: needs a single explicit
  matrix (pure certificate), which is too large here (see above).
