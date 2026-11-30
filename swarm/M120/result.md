Last updated 2026-11-29 21:55 by M120 (Claude Fable 5.2)

**The lane ends on 29 Nov at 23:30 (or at the orchestrator's "wrap up") and is not resumed.** Cluster jobs of the
lane are still running or queued then: the section "Pending cluster jobs" says how to read each of them without
the lane. `PROOF_B.md` is a conditional write-up for the case that one of them ends with `CERTIFICATE OK`.

# M120 result (part (a) exact; part (b): exact on two lines and, on the whole plane, for the jets with all t_k1 = 0; in general open: the universal degree is at least 19, probably 21, and cluster jobs decide; part (c) partly; part (i): exact on one line of the plane h0 = 0 at stage 17; two more line certificates pending)

Notation: the 29 selected stage-15 equations of `swarm/M112/astra/PROOF.md` Sec. 2 at a = 0 (s0 = 0), in b = -h0,
g = g0/2 and the 19 unknowns r_k, i_k (k = 2..6), b_k (k = 2..5), t_k = t_{k,1} (k = 2..6); file
`lane/raw29.json` (the exporter's output, sha256 48762baa..). I^h = the ideal of their homogenisations with an
extra variable kappa (weights: kappa, b, g: 1; x_k: k), on the line b = 0 with s = g. Every statement "T lies in
I^h" is, at kappa = 1, a polynomial identity in the original ring; the grading is only the way the identity was
found. All results are relative to the exporter's equations (two implementations agree on them: item 5; the
recursion behind them is M112's).

## Results

1. **Part (a), h0 = 0: exact.** For every g0 != 0 (complex too) every chi in J_15(0, g0, 0) has nr2 = 0; no
   exceptional set. Proof and how to check it: `PROOF_A.md`.
   - The identity: DEN * kappa^11 s^5 r2 = sum of 25388 terms NUM_i m_i F_{j_i} over Z (weighted degree 18, DEN of
     27480 bits); at kappa = 1: g^5 r2 lies in the ideal of the 29 equations at b = 0.
   - Certificate: `scratch/lane/h0/h0_k11s5r2.cert` (176 MB, not in git), sha256
     aae06976cd2c694ca97af53db60d28ab9cea59fb58378324ca1d8122c377b399; log `lane/h0cert_local.txt`; rebuilt in 17 min by
     `swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 18 "k^11*s^5*r2" OUT --lm LMFILE --threads 8 --solver abcd`.
   - Checked in exact integer arithmetic by `lane/maccert.py` and by the independent `lane/certcheck.py` (standard
     library, own polynomial code; tampered files fail).
   - Evidence level: exact (a certificate checked by two programs of this lane; no referee yet); one exporter.
   - Degree 18 is minimal mod p (`scratch/lane/univ_probe_line0_17.txt`); the degree-18 forms phi(kappa, s) with
     phi r2 in the ideal are spanned by kappa^a s^c, (a, c) = (3,13), (5,11), (7,9), (9,7), (11,5).
1b. **A generic line, exact at stage 17: g0 = -2 h0.** For every h0 != 0 every chi in J_17(h0, -2 h0, 0) has
   nr2 = 0. kappa^13 s^3 r2 lies in the ideal of the 47 selected stage-17 equations (`lane/raw_m7.json`: the
   exporter with cutoff M = 7; its first 29 are raw29.json) on the line b = g, weighted degree 18; 27649 terms, DEN
   of 45909 bits; certificate `scratch/lane/line1/m7_bg_k13s3r2.cert` (319 MB, sha256 fc2e6b09..), log and
   checker line `lane/line_bg_m7_cert.txt`; rebuilt in 18 min (command in `NOTES.md`, exact result 0b).
   Exact (two checkers), relative to the exporter at M = 7. With the 29 stage-15 equations this line has nothing
   at degree 18: **the stage-17 system is the one to use off h0 = 0.**
1c. **A second line, exact at stage 17: g0 = 8 h0 (b = -g/4).** For every h0 != 0 every chi in J_17(h0, 8 h0, 0)
   has nr2 = 0: kappa^13 s^3 r2 lies in the ideal of the 47 stage-17 equations on the line b = -g/4 (degree 18;
   27507 terms, DEN of 48328 bits). Certificate `scratch/lane/line2/m7_b-g4_k13s3r2.cert` (not in git), sha256
   c237dd595a9f32626defc5919a22f269e86026033cd7b0cf94f719fa50ec0be6; system `scratch/lane/line2/raw_m7_b-g4.json`
   (the exporter with b = -g/4; sha256 d074541e..); logs `scratch/lane/line2/cert.log`, `check.log`
   (`CERTIFICATE OK`); rebuilt in 33 min by the last two commands of `scratch/lane/line2/run.sh`. Exact, two
   checkers, relative to the exporter at M = 7. Both lines 1b and 1c lie in D_ell,0 = {g0 (g0 - 4 h0) > 0}.
1d. **The whole plane, exact, for the jets with t_{2,1} = t_{3,1} = .. = t_{6,1} = 0 (stage 15).** For every real
   or complex (h0, g0) with g0 != 0, every chi in J_15(h0, g0, 0) whose plane data t_{k,1}, k = 2..6, vanish has
   nr2 = 0; no exceptional set. kappa^2 g^13 r2 lies in the universal ideal (kappa, b, g free) of the 29 stage-15
   equations with t_2 = .. = t_6 = 0, weighted degree 17: 15893 terms, DEN of 19079 bits.
   Certificate `scratch/lane/lu/m2_cert/cert_D17_k_2_g_13_r2.cert` (77 MB, not in git), sha256
   dd8e66052f4f86791aa72bfede80b3e023971b543cbdcfebe372b2c20435fd78; log with the checker's line:
   `lane/model_allt0_univ_cert.txt`. Rebuilt in 3 min (5 GB, no Singular):
   `SW_MEM_GB=5 swarm/sw run M120 swarm/M120/lane/lucert_auto.py univ 17 OUT --raw swarm/M120/lane/raw29.json --zero t2j1,t3j1,t4j1,t5j1,t6j1 --threads 6 --batch 300`
   (probe by elimination, target, certificate, `certcheck.py`). Exact, two checkers, relative to the exporter.
   This is the universal certificate of part (b) for a sub-family of jets: the proof of concept of the route
   (and of `luprobe.py`, `maccert.py --cols`, `lucert_auto.py`), not a step of the theorem.
2. **Exact: h0 = 0, jets with t_{2,1} = t_{3,1} = 0 have nr2 = 0 (every g0 != 0).** kappa^10 s^3 r2 lies in
   I^h + (t2, t3), degree 15.
   - Certificate in git: `lane/cert_leafA_15.txt` (2277 terms, 2559-bit denominator); check:
     `python3 swarm/M120/lane/certcheck.py swarm/M120/lane/cert_leafA_15.txt` (0.3 s, standard library).
   - Second engine: truncated Groebner basis over Q with an exact Buchberger check in Singular
     (`lane/exact_chain.py 0:1 15 DIR --sat k,s,r2 --extra t2j1,t3j1 --targets "k^10*s^3*r2,k^9*s^4*r2"`, 35 min;
     `scratch/lane/leafA/summary.txt`).
   - Evidence level: exact (certificate checked by two programs; internally checked, no referee yet).
3. **Exact (an instance): on h0 = 0 no jet has nr2 = 3, for any g0 (also g0 = 0).** kappa^15 lies in
   I^h + (r2 - 3 kappa^2), degree 15; certificate of 6212 terms (10 MB, `scratch/lane/cert/slice3_15.txt`, sha256
   cf8cecad73f7629bd68a27849065be9ab99ed4189e42c8746e36591fdd40bbfd; regenerate:
   `swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 15 "k^15" OUT --extra "r2-3*k^2"`, 5 min, SW_MEM_GB=5).
4. **Part (b): open; the route is a universal stage-17 certificate.** Mod p (CLAIM, one prime each, p = 2^31 - 1):
   - Lines through the origin of the (h0, g0)-plane, 47 equations (stage 17): the forms phi(kappa, s) with phi r2 in
     the degree-18 piece are s^3 times all forms of degree 13 on b = g and on b = -g/4 (14 monomials), and
     kappa^2 s^3 times all forms of degree 11 on b = 0; nothing at degrees 16, 17 (b = g, b = 0).
     29 equations (stage 15): nothing at 18 on b = g; at degrees 19, 20, 21 on b = g and b = -g/4: s^4 times all
     forms of degree D - 6 (cluster job LINEPURE). 72 equations (stage 19, cutoff M = 8) on b = g: nothing at 16,
     17, the same 14 forms at 18 (cluster job UNIVPURE8): one more stage does not lower the line degree again.
   - Consequence for the universal ideal (kappa, b, g free), if the tested lines are generic: a universal form
     restricts to every line, so there is none below degree 18 at stages 17 and 19 and none below 19 at stage 15,
     and every universal form phi lies in (b, g)^3 (order 3 at b = g = 0). Best case: kappa^13 g^3 r2 at degree 18.
     UNIVPURE8 found `dimension 0` at universal degree 17 (stage 19), as this predicts.
   - Universal slices r2 = 3 kappa^2: nothing up to degree 17 at stage 17 (on b = g they collapse at 16), nothing
     up to 18 at stage 15.
   - Universal ideal, stage 17, degree 19, z-parity 1 (the parity of kappa^a g^3 r2): no form (LUCERT19, 21:38;
     dim I_19 = 154635 of 290737 monomials); parity 0 was still running.
   - **Universal ideal, stage 17, degree 18: no form** (cluster job LUCERT18, 20:52: `K_D = 0 at degree 18`, both
     parities; dim I_18 = 88909 (parity 0) and 89076 (parity 1) of 181548 and 181442 monomials; the probe took
     1000 s per parity on 32 cores). So the universal degree at stage 17 is at least 19 (mod p).
   - **Models show a gap of about 3 between the line degree and the universal degree** (workstation,
     `luprobe.py .. --zero ..`; a model = the ideal plus some unknowns, so its K_D contains the real K_D):
     all t_{k,1} = 0, stage 15 and stage 17 alike: lines b = 0, b = g: first forms at degree 14 (s^2 times forms
     of degree 10 on b = g); universal: nothing at 14, 15, 16; at 17: 121 (123) of the 136 forms, among them
     kappa^12 g^3, kappa^12 b g^2, kappa^12 b^2 g and kappa^2 g^13.
     t_{2,1} = t_{3,1} = 0: lines: first forms at 15 (stage 15 and 17; s^3 times forms on b = g); universal:
     nothing at 15, 16, 17; at 18: 136 of the 153 forms, 116 monomials, among them kappa^2 g^14 (cluster jobs
     MODELA, stage 17, and MODELB, stage 15; 21:13; 5 min each).
     Both models: universal degree = line degree + 3. If the real system (lines: 18) follows them, its universal
     degree is 21, not 19 or 20: LUCERT19 and LUCERT20B would say `K_D = 0`, and LUPROBE21B decides.
   - The line g = kappa (g0 = 2, all h0; not through the origin; `--line aff:g=1`): no form phi(kappa, b) up to
     degree 17 (luprobe 14-16, Singular 17; degree 18 was stopped unfinished after 66 min of Singular). So lines
     that avoid b = g = 0 are not cheaper.
   - The universal degree D at stage 17 is still NOT known beyond D >= 19. Degrees 19 and 20 are decided by
     LUCERT19 and LUCERT20B (a `CERTIFICATE OK` there proves part (b): `PROOF_B.md`); degree 21 by LUPROBE21B
     (probe, mod p; running since 21:28) and, if that finds a target, CERT21B (the exact certificate; one or two
     runs of 48 h).
   - Any single rational line through the origin is a workstation job at stage 17 (`lane/linechain.sh NAME EXPR`,
     45 min, 6 GB): done exactly for b = g and b = -g/4 (items 1b, 1c).
   - On b = g at stage 17 the line ideal has no element that is linear in the unknowns (coefficients forms in
     kappa, s) up to degree 17 (`luprobe.py 1:1 D --raw lane/raw_m7.json --mult linear`): no other linear target
     (t_{2,1}, ..) is cheaper than r2, so a chain through other targets does not start below degree 18 either.
5. **Part (c): partly.** `lane/exporter2.py`, a second implementation of the selected equations in python-flint,
   written from the formulas of M112's PROOF.md Sec. 1-2 (not from verify.py's Singular program), gives exactly
   the 29 polynomials of raw29.json (M = 6, every unknown kept, 32 s) and the 47 of raw_m7.json (M = 7, with the
   unknowns of level > 7 set to 0 on the workstation; with every unknown kept on the cluster: EXPORTER2, 392 s,
   `47 of 47 .. (ALL)`, `rounds/R13/cluster_out/M120_EXPORTER2/`). So the systems the
   certificates use have two independent programs from the recursion on (exact comparison of polynomials). Not
   done: a derivation from the statement's definitions (T and D directly); the recursion (2)-(5) is M112's,
   reviewed there.

6. **Tools for the universal problem without a Groebner basis (new, 29 Nov 20:00).** Singular's truncated basis
   mod p was the bottleneck (no universal run at degree >= 18 ended within 6 h). `lane/luprobe.py` builds the
   Macaulay matrix of all products m F_j of one degree and z-parity, puts the target columns last, takes out the
   triangular block and eliminates the dense rest mod p with column skipping (`lane/dixon_abcd.c`, probe mode). It
   prints dim I_D and K_D and writes the pivot columns; `lane/maccert.py --cols` builds the certificate from them;
   `lane/lucert_auto.py` chains probe, choice of the target, certificate and `certcheck.py`.
   Tests: dim I_D equal to Singular's on (i) lines at degrees 14, 16, 17 (2 s, 15 s, 67 s for both parities;
   Singular 82 s at 16, 334 s at 17); K_D equal to Singular's on a small universal case (38 forms at degree 10);
   `CERTIFICATE OK` through the whole chain on that case and on the line b = 0 with t2 = t3 = 0 at degree 15.
   At full size: item 1d (an exact universal certificate, 3 min) and LUCERT18 (the real universal ideal at
   degree 18: 1000 s per parity on 32 cores, where Singular had not finished in 7 h).
   `dixon_abcd.c` (20:25) eliminates in blocks of 64 pivots with delayed updates, tile by tile (`eliminate`), for
   the probe and for the LU of the certificate: the same pivots as the plain loop (same ranks, same K_D,
   bit-identical certificates on three test chains; `ABCD_BLOCK=1` gives the plain loop); it reads the matrix once
   per block instead of once per pivot, which matters when the block is hundreds of GB (LUCERT20B, LUPROBE21).
   Later the same evening, for the degree-21 jobs: `ABCD_S32=1` stores the probe's dense block in 32 bits
   (`eliminate32`; same rank, K_D and pivot columns as 64 bits on three cases); `maccert.py` checkpoints the lifting
   every hour and the same command continues from the checkpoint (a run killed after 900 of 1500 steps and
   restarted gave the bit-identical certificate); the digits of the solution are kept per batch and put together
   lazily (before, r * S^2 big-integer work in Python: 0.3 ms per entry and group at 30000 steps);
   `lucert_auto.py --probe-only` / `--reuse-probe` split probe and certificate into two jobs; `model_probe.sh`.
   Evidence level of the probe: CLAIM (one prime); of a certificate it leads to: exact.
7. **Part (i), probes with the same method (CLAIM, mod p; the exact result is item 8).** `lane/raw_i_m6.json` (sha256
   ce2507bf..): the exporter at cutoff M = 6 with a = -2 s0 kept: 29 equations in a, b, g and 20 unknowns (b6 is
   new). They are weighted-homogeneous with a of weight 1 and odd z-parity (exact: the assertions of
   `maccert.line_generators`). `maccert.py`, `certcheck.py`, `univ_probe.py`, `luprobe.py` take lines
   (a, b, g) = s (A, B1, B0), written `A:B1:B0`; the target of (i) is a monomial kappa^x s^y in the ideal
   (`--mult 1`).
   - Stage 15: on the lines (1,0,1), (1,1,1), (2,-1,3) no form phi(kappa, s) lies in the ideal up to degree 16;
     none at 17 on (1,0,1) and (1,1,1) (Singular and luprobe agree: dim I_17 = 21054/21007 of 40431/40439
     monomials per parity on (1,1,1)).
   - Stage 17 on the line (1,1,1) (`scratch/lane/i/raw_i_m7_L111.json`, the exporter with a = g, b = g): nothing
     up to degree 17 (luprobe; dim I_17 = 22711/22636 of 44957/44969).
   - Stage 15, degree 18 (Singular, 15 min each): still nothing on (1,0,1) and on (1,1,1) (dim I_18 =
     35727/35722 of 63628/63619 on (1,1,1)). So the pure degree of (i) on these lines is at least 19 at stage 15
     and at least 18 at stage 17: HIGHER than for the first target of (ii-a), against my expectation.
   - No element of the line ideal on (1,1,1) is linear in the unknowns (coefficients forms in kappa, s) up to
     degree 17 (`luprobe.py --mult linear`); none of the form phi(kappa, s) r2 up to 16; with a homogeneous
     Rabinowitsch variable (z s = kappa^2, `--extra "z*s-k^2" --newvars z`) nothing but the multiples of that
     generator up to degree 14.
   - msolve (weights by the substitution v -> v^w, Rabinowitsch target s, kappa = 1; `lane/ms_i.py`) gives the
     unit ideal on the line (1,1,1) in 1.3 s and 0.1 GB (p = 65521): the 29 equations have no zero with s != 0 there
     (mod p). So (i) holds on the line and F4 sees it with tiny matrices, while the pure degree is 19 or more: the
     degree drops (divisions by kappa) do all the work.
   - **Stage 17, degree 19 (cluster job ILINE7, 20:35, mod p): kappa^a s^(19-a) lies in the ideal on the line
     (1,1,1) for a = 1, 3, .., 13** (parity 0: K_19 of dimension 7; dim I_19 = 64906). Stage 15: nothing at 19
     (ILINE6). So one more stage lowers the pure degree for (i) as it did for (ii-a), and (i) on this line is a
     pure statement of degree 19 at stage 17; its exact certificate (target kappa s^18) was being lifted when this
     was written: the end of ILINE7 decides (table below).
   - `lane/exporter2.py --afree` (the second implementation with a kept; only U_1 changes: U_{1,z} = (a - c) x)
     reproduces all 29 equations of `raw_i_m6.json` with every unknown kept (70 s, 6 GB:
     `SW_MEM_GB=6 swarm/sw run M120 swarm/M120/lane/exporter2.py 6 swarm/M120/lane/raw_i_m6.json --afree`:
     `29 of 29 .. (ALL)`). So the stage-15 system of (i) has two implementations from M112's recursion on. The
     stage-17 system on the line (`raw_i_m7_L111.json`) has ONE exporter: not compared.
   - Cluster jobs ILINE6, ILINE7 (requested 20:15) try degrees 19-21 (stage 15) and 18-20 (stage 17) on the line
     (1,1,1) and build the certificate if a form appears: see "Pending cluster jobs".
   - The universal problem for (i) (kappa, a, b, g free; 24 variables at stage 15) has dense blocks of 86 GB at
     degree 17 and 267 GB at degree 18 (`luprobe.py --sizes`), about 700 GB at 19: with a line degree of 19 or more
     a universal pure certificate for (i) is out of reach of this method.

8. **Part (i), EXACT on a line of the plane h0 = 0, at stage 17 (cluster job ILINE7C, 21:46).** For every real or
   complex s != 0: J_17(h0, g0, s0) is empty at (s0, h0, g0) = (s, 0, 2s). kappa^4 s^14 lies in the ideal of the 47
   selected stage-17 equations with a = -2 s0 kept, on the line (a, b, g) = s (-2, 0, 1), weighted degree 18:
   DEN * kappa^4 s^14 = sum of 26233 terms NUM_i m_i F_{j_i}, DEN of 34235 bits. At kappa = 1: g^14 lies in the
   ideal, so the equations have no common zero with g != 0 on that line.
   - System: `lane/raw_i_m7_Lm201.json` (sha256 beddb56da14394cab223d8c3c6f3f33266b6994fa37c03b976076398fd8e9494;
     `sysgen7.py 7 a=-2*g b=0`: the exporter at cutoff M = 7 with a = -2 g and b = 0 set inside it). Its groups 2-6
     (29 polynomials) equal `raw_i_m6.json` restricted to the line (checked here, polynomial by polynomial), and
     `raw_i_m6.json` has two implementations (item 7); group 7 (18 polynomials) comes from the exporter alone.
   - Certificate: on the cluster, `../out/M120/ILINE7C/D18/cert_D18_k_4_s_14.cert`, sha256
     16a2326cde4e635b93ec07800ecdaed15ef38612e4ff8ffee8a9540a1f6b84e4 (the job's lines are in `INBOX.md`, 21:46).
     Check: `python3 swarm/M120/lane/certcheck.py CERT swarm/M120/lane/raw_i_m7_Lm201.json`. Rebuild:
     `python3 swarm/M120/lane/lucert_auto.py 0:1 18 OUT --raw swarm/M120/lane/raw_i_m7_Lm201.json --mult 1 --threads 32 --parity-order 0,1`
     (25 min on 32 cores; the probe's dense block is 10 GB, so not on the workstation).
   - Evidence level: exact (certificate checked by `maccert.py` and by `certcheck.py` in the job; no referee yet),
     relative to the necessity of the selected equations with a kept (`swarm/M112/astra/PROOF.md` Sec. 1-2) and
     to the exporter at M = 7. Write-up: `PROOF_A.md`, Theorem I.
   - This is the first exact statement on (i) over h0 = 0 (M112 has two points with h0 != 0 and a Zariski-open
     set that is not explicit). On this line the pure degree is 18; on the line of ILINE7 it is 19.

## What this says about the structure (heuristic unless marked)

- I^h lies in the ideal a of the symmetric family S = {r = i = t = 0} (exact: every monomial of every equation
  contains a deviation). On b = 0 the saturation of I^h by kappa s is a itself (mod p): r2 times a monomial in
  kappa, s lies in I^h, not only a power of r2. So over h0 = 0 the scheme of the 29 equations is the reduced
  family S, for every g0 != 0.
- The hyperplane kappa = 0 carries a large part of V(I^h) (the truncated basis of I^h + (kappa) has 26 elements up
  to degree 13). Consequences: truncated Groebner computations need saturation steps (degree drops); no
  "full column rank" statement, which would transfer from one prime to Q, is available; Hilbert-function arguments
  with the free bound I^h in a never close.
- The statement is nevertheless a PURE one at a moderate degree (18): one linear system with small integer entries.
  Its solution is short (2600 bits at degree 15, 6200 bits on a slice), far below the Hadamard bound, so Dixon
  lifting with early termination finds it quickly, and the proof is one exact multiplication.
- b = 0 is special: slices collapse at degree 15 there and at 17 on b = g.
- On a generic line through the origin of the (b, g)-plane the forms phi with phi r2 in the ideal are exactly the
  multiples of s^3 (stage 17, degree 18; s^4 at stage 15, degree 19): the scheme of the equations has a component
  over b = g = 0 on which r2 does not vanish, of order 3 (4) along every line. A universal certificate has to pay
  for it with a form in (b, g)^3, and it needs extra degree as well: none exists at degree 18 (LUCERT18), and in
  the models the universal degree is the line degree plus 3 (item 4). Why 3 is not understood; in the model with
  all t = 0 the universal forms at degree 17 include kappa^2 g^13 r2, so the extra degree is not a power of
  kappa, and the cofactors of its certificate use every power of b up to 13.
- For part (i) the same picture one degree later: on the line of M112's point nothing at stage 15 up to degree 19,
  and at stage 17 forms kappa^a s^(19-a) at degree 19 with s-order 6 (mod p).
- Stage 17 lowers the line degree from 19 to 18; stage 19 does not lower it further (line b = g).

## What failed, with scope

- **Exact saturation chain (the first agent's method; `lane/exact_chain.py`).** Shown: every round can be verified
  over Q (round 0 at D = 12: 255 elements, 1375 bits; rounds 0-1 at D = 11: 159 and 399 elements, 672 and 3534
  bits). Failed: the coefficients of the reduced bases grow about five-fold per round (D = 12, round 1: 7414 bits,
  killed at 5 GB in the lift; D = 11, round 2: killed at 3 GB). Four rounds at D = 13 are out of reach on the
  workstation and probably on the cluster. Might still work: nothing I would spend time on, since the pure
  statement replaces it on b = 0.
- **Universal chain mod p at D = 13** (saturation by kappa, g, r2): stops without 1 (`scratch/lane/cm_univ_D13_kgr2.txt`).
- **Low pure degree for the raw ideal**: nothing up to 17 for r2^n (n <= 6), r2 t2, r2 t3 and others
  (`scratch/lane/pd_b0_I*.txt`); homogeneous Rabinowitsch z r2 = kappa^3: nothing up to 17; bihomogeneous blow-up
  chart of S (`lane/blowbi.py`): no monomial up to 18; saturation at bound 9 or 10 followed by a pure step up to 15:
  nothing (bound 11 then 15 works).
- **Slices as a family.** For fixed c the slice r2 = c kappa^2 is a small exact problem, but as a family in c the
  certificate has high degree in c (nothing with c-degree <= 5 at weighted degree 15, `lane/slice_probe.py`); an
  explicit exceptional set in c would need the rank-drop locus of a 10^4 x 10^4 polynomial matrix. Not pursued.
- **(sigma, beta) chart with i2..i6 eliminated** (`lane/chart_pure.py`): on beta = 0 the target appears at chart
  degree 20, where the chart ring has 336218 monomials: larger than the raw problem (60217 per parity).

## Pending cluster jobs: how to read each of them without the lane

Commands and sizes: `cluster/README.md`. Logs: `rounds/R13/cluster_out/M120_<request>/`; `swarm/sw jobs M120`.
All probes are mod p = 2147483647 (CLAIM level). A certificate is exact whatever led to it.
Notation: K_D = the forms phi(kappa, b, g) of degree D - 2 with phi r2 in the degree-D piece of the universal ideal
of the 47 stage-17 equations (`lane/raw_m7.json`).

| request (job) | what it is | how to read its end |
| --- | --- | --- |
| LUCERT18 (31008770), probe FINISHED 20:52 | `lucert_auto.py univ 18`: probe by elimination, both parities | **`RESULT: K_D = 0 at degree 18 (mod 2147483647; parities probed: 2 of 2)`**: no universal form at degree 18 at stage 17 (mod p). dim I_18 = 88909 / 89076 (parity 0 / 1): UNIVPURE7's degree-18 lines must show the same two numbers |
| **LUCERT19** (31008777), running. At 21:38: parity 1 done: `K_D: dimension 0`, dim I_19 = 154635 of 290737 monomials (4785 s); parity 0 running | `lucert_auto.py univ 19`: probe by elimination (parity 1 first; dense block 159.4 GB), then certificate and check if K_19 has a monomial | **`CERTIFICATE OK: .. (k^A*b^I*g^C*r2) .. line univ .. degree [19]` = part (b) PROVED** (exact; `PROOF_B.md` says what follows and what a referee checks). `RESULT: K_D = 0 at degree 19 (.. parities probed: 2 of 2)` = no universal form at 19 (mod p): look at LUCERT20B. `RESULT: K_D has dimension N .. but no monomial` = see "If a probe finds forms but no monomial" below. Anything else (kill, `FAIL`, status of luprobe) = not a result |
| **LUCERT20B** (31010842, submitted 20:32; 760 GB; replaces LUCERT20) | the same at degree 20 (dense block 444.4 GB) with the blocked elimination (`dixon_abcd.c` of 20:25, 4-5 h per elimination by my estimate; probe, LU and about 15 h of lifting should fit 48 h) | the same endings as LUCERT19, with degree [20]. If it is killed by the time limit after `RESULT parity ..` lines: those lines stand (mod p), and the certificate alone is the `maccert.py .. --cols ..` command printed in its log (48 h, 380 GB). Cancel it when LUCERT18 or LUCERT19 ends with `CERTIFICATE OK` |
| LUCERT20 (31008779) | CANCELLED 20:32 (preempted after 7 min; replaced by LUCERT20B) | no result |
| UNIVPURE7 (30972319), running | the same question as LUCERT18/19 through Singular: K_18, K_19 | `K_D: dimension N`, `monomials mu with mu * r2 in the ideal: ..`, `parity p: .. dim I_D = ..` per degree. Its dim I_D must equal the `dim I_D` of the LUCERT job of that degree (two independent computations of a rank mod p); a difference means one of the two programs is wrong |
| **UNIVCERT7** (30978786, after UNIVPURE7) | certificate for the monomial UNIVPURE7 finds (degree 18, else 19) | `CERTIFICATE OK` = part (b) proved, as for LUCERT18. `RESULT: no monomial target in the probe logs` = nothing new |
| UNIVPURE7B (30979417), UNIVCERT7B (30980546) | CANCELLED 21:31 (the same question as LUCERT20B through Singular; memory) | no result |
| UNIVPURE8 (30978787), running | stage-19 system (72 equations): line b = g done (nothing at 16, 17; the 14 forms at 18); universal 17 done (`dimension 0`); universal 18 running since 17:49 | `K_D: dimension N > 0` at universal degree 18 while LUCERT18 says K_18 = 0: stage 19 has a universal form where stage 17 has none; the job to run is then `lucert_auto.py univ 18 OUT --raw <raw_m8.json of that job>` (the system is in its output directory). `dimension 0`: nothing new |
| ILINE6 (31009628), running; at 20:35: D = 19: `K_D = 0`, D = 20 running | part (i), stage 15, line (a, b, g) = s (1,1,1) [(s0, h0, g0) = (-s/2, -s, 2s); M112's point is s = 1]: `lucert_auto.py 1:1:1 D .. --mult 1` for D = 19, 20, 21 | `CERTIFICATE OK: .. DEN * (k^X*s^Y) = .. line 1:1:1 .. degree [D]` = EXACT: s^Y lies in the ideal of the 29 equations with a kept, so J_15(-s, 2s, -s/2) is empty for every s != 0: part (i) on that line (one exporter; relative to M112's equations with a). `RESULT: K_D = 0 at degree D` for all three degrees: the pure degree on the line is above 21; (i) is then not a pure-degree statement of moderate size ("Part (i)" in "Ideas") |
| **ILINE7** (31009630), running | the same line at stage 17 (`lane/raw_i_m7_L111.json`, line written `0:1`), D = 18, 19, 20. At 20:35: D = 18: `K_D = 0`; **D = 19, parity 0: K_D of dimension 7: kappa s^18, kappa^3 s^16, .., kappa^13 s^6 lie in the ideal (mod p)**; the certificate for kappa s^18 was in its lifting phase (rank 32949 dense) | as ILINE6 with J_17: `CERTIFICATE OK: .. DEN * (k^1*s^18) = .. line 0:1 .. degree [19]` = EXACT: part (i) at stage 17 on the whole line (s0, h0, g0) = (-s/2, -s, 2s), s != 0 |
| **ILINE7C** (31014238), `CERTIFICATE OK` at 21:46 | part (i) at stage 17 on the line (s0, h0, g0) = (s, 0, 2s) of the plane h0 = 0 (`lane/raw_i_m7_Lm201.json`) | **EXACT: kappa^4 s^14 lies in the ideal (degree 18; 34235-bit DEN, 26233 terms; sha256 16a2326c..): item 8** |
| ILINE7B (31014237), running | the same on the line (s0, h0, g0) = (-s/2, 0, 2s) (`lane/raw_i_m7_L101.json`), D = 18, 19, 20 | `CERTIFICATE OK: .. DEN * (k^X*s^Y) = .. line 0:1 .. degree [D]` = EXACT: J_17(0, 2s, -s/2) is empty for every s != 0 (as item 8). `K_D = 0` at all three degrees: no pure statement up to 20 on that line |
| MODELA (31013481), MODELB (31013482), FINISHED 21:13 | universal probes of the model with t_{2,1} = t_{3,1} = 0 at stage 17 and stage 15 | both: `MODEL: a form at degree 18`: K_17 = 0, K_18 of dimension 136 (66 + 70), target kappa^2 g^14 r2. The model's lines have forms at 15: gap 3. For the real ideal this only repeats K_17 = 0 |
| **LUPROBE21B** (31014721; 700 GB), running since 21:28 | `ABCD_S32=1 lucert_auto.py univ 21 --probe-only`: the real universal stage-17 ideal at degree 21, dense block stored in 32 bits (598.5 GB per parity; about 10 h per parity by my estimate); parity 1 first | `K_D: dimension N ..; .. target chosen: k^A*b^I*g^C*r2 (degree 21 ..)`: mod p (CLAIM) the first target of (ii-a) holds at every (h0, g0) with g0 != 0 (h0 != 0 if I > 0) with no exceptional set, as ONE identity of degree 21; the exact certificate is then a job of known size that no pending job runs ("Ideas", 1). `RESULT: K_D = 0 at degree 21`: universal degree >= 22: out of reach of this route. `FAIL` or `inconsistent pivot`: not a result (then run LUPROBE21 of `cluster/README.md`, 64 bits, 1300 GB). Cancel it if LUCERT19 or LUCERT20B finds K_D != 0 |
| **CERT21B** (31015961; 1000 GB; pinned at d21cfd0; starts after LUPROBE21B if that found a monomial target (afterok); it replaced CERT21 (31015395, cancelled), whose older `maccert.py` had 30 h of avoidable big-integer work) | `lucert_auto.py univ 21 <LUPROBE21B's directory> --reuse-probe`: the exact certificate for LUPROBE21B's target (LU block 380-560 GB, lifting 8-29 h; checkpoints every hour) | **`CERTIFICATE OK: .. (k^A*b^I*g^C*r2) .. line univ .. degree [21]` = part (b) PROVED** (exact; `PROOF_B.md`). Killed by the time limit: SUBMIT THE SAME COMMAND AGAIN, it continues from its checkpoint (`cluster/README.md`, CERT21). `FAIL`, a failed exact check, a kill for memory: not a result |
| LUPROBE21 (31013483; 1300 GB) | CANCELLED 21:24 while pending (replaced by LUPROBE21B) | no result |
| **MODELCERT** (31014723, submitted 21:24) | `lucert_auto.py univ 18 .. --raw lane/raw29.json --zero t2j1,t3j1`: probe, target, certificate, check for the model at stage 15 | `CERTIFICATE OK: .. DEN * (k^2*g^14*r2) = .. line univ, zero ['t2j1', 't3j1'] .. degree [18]` = EXACT: for every real or complex (h0, g0) with g0 != 0, every jet of J_15(h0, g0, 0) with t_{2,1} = t_{3,1} = 0 has nr2 = 0; no exceptional set (extends result 2 from h0 = 0 to the plane and result 1d from "all t = 0" to "t_2 = t_3 = 0") |

Finished: EXPORTER2 (30980545; `47 of 47 .. (ALL)`: item 5), LINEPURE (30965684; item 4). Cancelled: H0CERT (30963876;
item 1 was computed on the workstation), UNIVPURE (30964529) and UNIVPURE2 (30968180) (stage-15 universal probes,
superseded; no result).

Cross-checks only (cancel when memory is needed): UNIVPURE7 and UNIVCERT7 (UNIVPURE7's degree-18 lines should say
`K_D: dimension 0` and dim I_D = 88909 / 89076: a second computation of LUCERT18's ranks by another algorithm; its
degree 19 duplicates LUCERT19); UNIVPURE8 (its universal degree 18 at stage 19: expected `dimension 0`).

If LUCERT19 or LUCERT20B chooses a target but is killed by the time limit before `CERTIFICATE OK` (they run the
`maccert.py` of 20:06: no checkpoint, and big-integer work in Python that grows with r * S^2): finish the
certificate from a checkout at b52a9c7 or later with
`python3 swarm/M120/lane/lucert_auto.py univ <D> ../out/M120/<LUCERT19 or LUCERT20B> --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe`
(it reuses the probe logs and pivot columns of that directory, checkpoints the lifting, and can be resubmitted).

What the ends add up to:
- A `CERTIFICATE OK` from LUCERT19, LUCERT20B, CERT21B or UNIVCERT7: part (b) of the brief is proved at stage 17,
  with part (a) the first target of (ii-a) holds at every (h0, g0) with g0 != 0, exactly, relative to the
  exporter's equations. Cancel the other jobs. Keep the certificate file; record its sha256 from the log.
- K_18 = 0 is known. If also K_19 = K_20 = 0 (LUCERT19, LUCERT20B; expected from the models): the universal degree
  at stage 17 is at least 21. LUPROBE21B says whether it is 21 (mod p); if so, CERT21B builds the exact
  certificate (resubmit it, from the same checkout, if the time limit kills it), and its `CERTIFICATE OK` proves
  part (b).
  If LUPROBE21B says `K_D = 0 at degree 21`: the degree is 22 or more and part (b) stays open; what is exact is
  part (a), the lines 1b, 1c and the sub-family 1d (and MODELCERT's sub-family, if it verifies).

### If a probe finds forms but no monomial

K_D is then spanned by forms phi_1, .., phi_N (file `forms_D<D>_p<parity>.txt`, coefficients mod p over the monomials
kappa^a b^i g^c). All of them vanish to order 3 at b = g = 0 (expected: phi = g^3 times something, or products with
a form Delta(b, g)). What is needed: forms in K_D whose common zeros in {kappa = 1, g != 0, real} are empty, or a
finite set of lines b = beta g.
1. Reconstruct integer coefficients (they should be small rationals mod p; `fractions` and a rational
   reconstruction with bound 10^4), check the candidate with a second prime (`luprobe.py .. --prime 2147483629`).
2. One certificate per chosen form: `maccert.py univ D "<phi>*r2" OUT --raw swarm/M120/lane/raw_m7.json --cols
   <cols_D<D>_p<parity>.txt of the probe> --prime 2147483647 --threads 32 --solver abcd --batch 500`, then
   `certcheck.py OUT swarm/M120/lane/raw_m7.json` (polynomial targets with integer coefficients are supported).
3. The common zeros of the chosen forms with g != 0: a computation in Q[kappa, b, g] (three variables). Each real
   exceptional line b = beta g with rational beta is one run of `lane/linechain.sh NAME "beta*g"` (45 min, 6 GB;
   it stops if kappa^13 s^3 is not in K_18 of that line). An irrational beta needs the line certificate over a
   number field: not built.

## Lessons that would change a future decision

- The degree at which a target appears on lines says little about the degree of the two-parameter (universal)
  certificate: in two models the universal degree is the line degree plus 3. Measure the universal degree in a
  model first (the ideal plus a few unknowns: minutes on the workstation, and `K_D = 0` there is a rigorous lower
  bound for the real problem), then size the cluster jobs. I sized them from the lines and lost half a day.
- A probe of a graded piece mod p does not need a Groebner basis: all products m F_j, the triangular block taken
  out, the rest eliminated with column skipping (`lane/luprobe.py`). At 181000 columns this took 17 min on 32
  cores where Singular's truncated basis had not ended after 7 h; it also gives the pivot columns the certificate
  needs. Eliminate in blocks once the dense block exceeds the memory bandwidth's reach.
- F4 with weights proves these statements on lines in a second while the pure degree is 18-19: the degree drops
  carry the proof. A certificate that follows them (a chain of small steps) is the route to try before a pure
  certificate of degree 21 ("Ideas", 2).

- Before building an exact Groebner chain, test whether the target is a pure-degree statement at a slightly higher
  degree: here degree 18 pure replaces four saturation rounds at degree 13, and its certificate is short.
- For a monomial target in a graded piece, an explicit cofactor certificate by Dixon lifting (`lane/maccert.py`) is
  far cheaper than a verified Groebner basis over Q: 4 s against 35 min at degree 15, and the proof is checkable
  with the standard library. The pivot columns come free from a Groebner basis mod p.
- In a Macaulay matrix half of the pivots are free: the products m F_j with distinct leading monomials form a sparse
  triangular block. Taking it out (`lane/dixon_abcd.c`) made the degree-18 system (34184 unknowns) a 9-minute job in
  4 GB on the workstation; FLINT's dense route needed about 50 GB. FLINT's `nmod_mat_lu` allocates temporaries of
  the size of the matrix; a plain in-place LU with lazy 64-bit reduction was faster here.
- The rational solutions are short: 27480 bits at 34184 unknowns, 40 times below the Hadamard bound. Lift in
  batches and stop when the reconstruction passes the exact check; never lift to the a priori bound.
- Homogenising with an extra variable is free for any weights; what matters is how thin the hyperplane at infinity
  is. Here it is fat, which explains the degree drops.
- Singular's `deg` and `degBound` ignore zero weights in `a(..)` and matrix orderings (they return the total
  degree): a weight-zero parameter cannot be truncated that way.
- `argparse` reads `--line -1:4` as an option; write `--line=-1:4`.

## Ideas not pursued, and what I would try next

1. **If the universal degree is 21 (LUPROBE21B positive) and CERT21B fails for size.** CERT21B is sized from
   estimates (LU block 380-560 GB, 20000-35000 lifting steps); it checkpoints the lifting and can be resubmitted.
   If it still does not fit: 32-bit storage for the LU as well (`eliminate32` exists for the probe; the lifting
   already packs the pivot rows to 32 bits), which halves the block; a checkpoint of the LU itself (now it is
   recomputed at every restart, 3-7 h); the exact check and `certcheck.py` hold one big integer per column (about
   50 GB at degree 21: fine on the cluster, not on the workstation).
   Cheaper, if it exists: understand the gap of 3. The universal piece of degree D is only 2.6 times the line
   piece; the cost is the three extra degrees (4 times per line). In the model with all t = 0 the universal forms
   at 17 include kappa^2 g^13 r2, so the extra degrees are not powers of kappa, and the cofactors of its
   certificate use every power of b up to 13; the universal ideal of that model has elements linear in the
   unknowns r_k, i_k from degree 16 on, one degree before the r2-forms (none at 15).
2. **Part (i).** The pure-degree method is a poor fit as it stands (item 7: line degree >= 19; universal blocks of
   hundreds of GB). What the probes suggest instead: F4 with weights proves (i) on a line in a second mod p, so
   an exact certificate should follow F4's shape: a chain of small exact steps, each "kappa^e f_new = sum of
   multiples of the generators and the earlier f's" at low degree (a saturation by kappa in steps), ending in a
   monomial kappa^x s^y. The first agent's exact chain did this with verified Groebner bases and died of
   coefficient growth (5-fold per round); done with one cofactor certificate per NEW element (Dixon lifting, as in
   `maccert.py`) only the few elements that are used need exact coefficients. Needed: a solver for generators with
   large integer coefficients (`dixon_abcd.c` takes 78 bits; FLINT's `fmpz_mat.solve` at sizes of a few thousand
   would do), and the choice of the elements (from a traced F4 run, or from the kernel of mu -> kappa mu on
   R_{D-1}/I_{D-1} -> R_D/I_D, which `luprobe.py` can compute with the kappa-divisible columns as targets). The
   same idea would shrink the (ii-a) certificates and is the natural route to two parameters. 2-4 days.
3. **Lines one by one**: exact, 45 min each at stage 17 (`lane/linechain.sh`), but lines do not give the plane.
   The certificates cut by the suspension of 15:10 (b = -g/4, g/8, g/4, -g/2) were not rerun.
4. **Fixed-slice family**: the exceptional values of c = r2/kappa^2 are the non-zero roots of the last invariant
   factor of a polynomial matrix; heavy; not started.
5. **Part (c) in full**: a derivation of the 29 (or 47) polynomials from the statement's definitions (T and D
   directly), or a proof that they follow from the stage-15 (17) conditions. The certificates only need these
   polynomials, so this upgrades every result above at once.
