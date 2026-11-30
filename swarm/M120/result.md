Last updated 2026-11-29 22:10 by M120 (Claude Fable 5.2)

# M120 result: the first target of (ii-a) at finite stages, and first exact line results on (i)

The lane ended on 29 Nov 2026 at 22:10 and is not resumed. Three agents worked on it (07:20-10:05, 10:08-15:10,
19:35-22:10). Ten cluster jobs of the lane were still running or queued at the end: Section 6 says how to read
each of them without the lane.

In one paragraph. Part (a) of the brief (h0 = 0) is proved exactly. Part (b) (all h0) is proved exactly on two
lines and, on the whole (h0, g0)-plane with no exceptional set, for the jets whose plane data t_{k,1} vanish; in
general it is open. The route to it is one polynomial identity ("universal certificate"); mod p it does not exist
at degree 18, two models predict degree 21, and a probe at degree 21 with a certificate job behind it is running.
Part (c) (a second exporter) is done from M112's recursion on, not from the statement's definitions. Part (i),
which the user added in the evening, is proved exactly on two lines of the plane h0 = 0 at stage 17.

## 0. How to read this file

**The problem** (`BRIEF.md`; `statements/AX.md`, part (ii-a), first target): for every real (h0, g0) with g0 != 0
there is a stage L with nr2 = 0 on every jet of J_L(h0, g0, 0). Wanted: (a) h0 = 0; (b) every h0, with every
exceptional set explicit; (c) a second exporter of the equations. Part (i): J_L(h0, g0, s0) is empty for s0 != 0.

**The equations.** `swarm/M112/astra/PROOF.md` Sec. 1-2 turns a jet into a common zero of "selected equations":
polynomials in b = -h0, g = g0/2, a = -2 s0 and the unknowns r_k = nr_k, i_k = ni_k, b_k, t_k = t_{k,1}. Cutoff
M = 6 is stage 15 (29 equations), M = 7 is stage 17 (47 equations), M = 8 is stage 19 (72 equations). The files:

| file (in `lane/` unless a path is given) | content | sha256 |
| --- | --- | --- |
| `raw29.json` | stage 15, a = 0; b, g free; 19 unknowns | 48762baa..6487 |
| `raw_m7.json` | stage 17, a = 0; b, g free; 23 unknowns | 0242d497..71b6 |
| `raw_m7_bg.json` | stage 17, a = 0, b = g | f71b0ca9..35d0 |
| `scratch/lane/line2/raw_m7_b-g4.json` | stage 17, a = 0, b = -g/4 | d074541e..76a1 |
| `raw_i_m6.json` | stage 15 with a kept; a, b, g free; 20 unknowns | ce2507bf..4509 |
| `raw_i_m7_L111.json`, `raw_i_m7_L101.json`, `raw_i_m7_Lm201.json` | stage 17 with (a, b) = (g, g), (g, 0), (-2g, 0) | 7158d21d.., faef6a85.., beddb56d.. |

All are outputs of M112's exporter `swarm/M112/astra/verify.py` (through `lane/sysgen.py`, `lane/sysgen7.py`).
Result C1 says how far a second program confirms them.

**The method.** Give weight 1 to a new variable kappa (written k in the files) and to a, b, g, and weight j to r_j,
i_j, b_j, t_j: the equations become weighted-homogeneous (exact; a, b, g, i_j, b_j, t_j are odd under a z-parity).
A statement "T lies in the ideal" is then looked for in one graded piece, as an identity

    DEN * T = sum_i NUM_i * m_i * F_{j_i}      over Z,                                           (*)

with F_j the homogenised equations scaled to integer coefficients, m_i monomials, NUM_i and DEN integers. At
kappa = 1, (*) is an identity in the original ring: T = kappa^a g^c r2 gives r2 = 0 where g != 0. A line through
the origin of the parameter space is written with one variable s: (b, g) = s (B1, B0) is the line `B1:B0`;
(a, b, g) = s (A, B1, B0) is `A:B1:B0`. "Universal" means that b and g stay variables: one identity for the plane.

**Evidence levels used here.**
- *exact*: an identity (*) stored in a certificate file and verified in exact integer arithmetic by two programs
  of this lane: `lane/maccert.py` (when it writes the file) and `lane/certcheck.py` (standard library only, its own
  parser and its own construction of the F_j). No referee has checked them yet. Everything that finds a
  certificate (Singular, the elimination mod p, the p-adic lifting) only proposes; if it were wrong, (*) would fail.
- *mod p (CLAIM)*: a rank or membership computed modulo p = 2147483647, one prime unless said otherwise.
- Every exact result is *relative to*: the necessity of the selected equations (M112, reviewed there) and the
  exporter's polynomials (C1).

**To check a certificate:** `python3 swarm/M120/lane/certcheck.py CERTFILE [SYSTEMFILE]` (SYSTEMFILE if it is not
`lane/raw29.json`); it prints `CERTIFICATE OK: <n>-bit DEN * (<target>) = sum of <N> terms ..; line .., zero ..,
extra .., degree [D]; sha256 of the file ..` and exits with status 0 only if (*) holds. On 29 Nov, 21:57, the final
`certcheck.py` printed this line for the six certificates on the workstation (E1-E6); E7 and E8 are on the cluster. The certificates are too
large for git; they are in `swarm/M120/scratch/lane/` on the workstation, and each entry gives the command that
rebuilds it.

**Other files of the lane:** `PROOF_A.md` (the exact statements written out: Theorems A, A', A'', A''', I, I'),
`PROOF_B.md` (a CONDITIONAL write-up of part (b), valid only if a pending job prints `CERTIFICATE OK`),
`cluster/README.md` (every cluster request with its command), `NOTES.md` (history of the three agents).

## 1. Exact results

**E1. Part (a): h0 = 0.** For every real or complex g0 != 0, every chi in J_15(0, g0, 0) has nr2 = 0. No
exceptional set. (`PROOF_A.md`, Theorem A.)
- Identity: DEN * kappa^11 s^5 r2 = sum of 25388 terms, on the line b = 0 of `raw29.json`; degree 18; DEN of
  27480 bits.
- Certificate: `scratch/lane/h0/h0_k11s5r2.cert` (176 MB), sha256
  aae06976cd2c694ca97af53db60d28ab9cea59fb58378324ca1d8122c377b399; log `lane/h0cert_local.txt`.
- Check: `python3 swarm/M120/lane/certcheck.py swarm/M120/scratch/lane/h0/h0_k11s5r2.cert` (4 s).
- Rebuild (17 min, 8 cores, 6 GB, needs Singular):
  `SW_MEM_GB=6 SW_TIMEOUT=3500 swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 18 "k^11*s^5*r2" OUT --lm LMFILE --threads 8 --solver abcd`.

**E2. Part (b) on the line g0 = -2 h0, stage 17.** For every h0 != 0, every chi in J_17(h0, -2 h0, 0) has nr2 = 0.
(`PROOF_A.md`, Theorem A'.)
- Identity: DEN * kappa^13 s^3 r2 = sum of 27649 terms, system `lane/raw_m7_bg.json` (b = g); degree 18; DEN of
  45909 bits.
- Certificate: `scratch/lane/line1/m7_bg_k13s3r2.cert` (319 MB), sha256
  fc2e6b097798d07ca672016ab38acd329eb99069aa9e359634705eab9db854f0; log `lane/line_bg_m7_cert.txt`.
- Check: `python3 swarm/M120/lane/certcheck.py swarm/M120/scratch/lane/line1/m7_bg_k13s3r2.cert swarm/M120/lane/raw_m7_bg.json` (11 s).
- Rebuild (18 min, 6 GB): the command in `PROOF_A.md` under Theorem A'.

**E3. Part (b) on the line g0 = 8 h0, stage 17.** For every h0 != 0, every chi in J_17(h0, 8 h0, 0) has nr2 = 0.
(`PROOF_A.md`, Theorem A''.)
- Identity: DEN * kappa^13 s^3 r2 = sum of 27507 terms, system `scratch/lane/line2/raw_m7_b-g4.json` (b = -g/4);
  degree 18; DEN of 48328 bits.
- Certificate: `scratch/lane/line2/m7_b-g4_k13s3r2.cert` (334 MB), sha256
  c237dd595a9f32626defc5919a22f269e86026033cd7b0cf94f719fa50ec0be6; logs `scratch/lane/line2/cert.log`, `check.log`.
- Check: `python3 swarm/M120/lane/certcheck.py swarm/M120/scratch/lane/line2/m7_b-g4_k13s3r2.cert swarm/M120/scratch/lane/line2/raw_m7_b-g4.json`.
- Rebuild (35 min, 6 GB, needs Singular): `scratch/lane/line2/run.sh`.
- Both lines E2 and E3 lie in the region D_ell,0 = {g0 (g0 - 4 h0) > 0} that Theorem 1 uses.

**E4. Part (b) on the whole plane for the jets with t_{2,1} = .. = t_{6,1} = 0, stage 15.** For every real or
complex (h0, g0) with g0 != 0, every chi in J_15(h0, g0, 0) whose plane data t_{k,1}, k = 2..6, vanish has nr2 = 0.
No exceptional set. (`PROOF_A.md`, Theorem A'''.)
- Identity: DEN * kappa^2 g^13 r2 = sum of 15893 terms in the universal ring (kappa, b, g and 14 unknowns), system
  `raw29.json` with t_2 = .. = t_6 = 0; degree 17; DEN of 19079 bits.
- Certificate: `scratch/lane/lu/m2_cert/cert_D17_k_2_g_13_r2.cert` (77 MB), sha256
  dd8e66052f4f86791aa72bfede80b3e023971b543cbdcfebe372b2c20435fd78; log `lane/model_allt0_univ_cert.txt`.
- Check: `python3 swarm/M120/lane/certcheck.py swarm/M120/scratch/lane/lu/m2_cert/cert_D17_k_2_g_13_r2.cert`.
- Rebuild (3 min, 5 GB, no Singular):
  `SW_MEM_GB=5 swarm/sw run M120 swarm/M120/lane/lucert_auto.py univ 17 OUT --raw swarm/M120/lane/raw29.json --zero t2j1,t3j1,t4j1,t5j1,t6j1 --threads 6 --batch 300`.
- What it is: the universal certificate of part (b) for a sub-family of jets. It shows that the route works end to
  end; it is not a step of the theorem (the vanishing of the t_{k,1} is an extra hypothesis).

**E5, E6. Two earlier, smaller certificates on h0 = 0 (both implied by E1 where g0 != 0; kept as tests).**
- E5: kappa^10 s^3 r2 lies in the ideal of the 29 equations at b = 0 together with t_2, t_3 (degree 15): jets over
  h0 = 0 with t_{2,1} = t_{3,1} = 0 have nr2 = 0. Certificate in git: `lane/cert_leafA_15.txt` (2277 terms,
  2559-bit DEN, sha256 cb70424a..bab4); check `python3 swarm/M120/lane/certcheck.py swarm/M120/lane/cert_leafA_15.txt`
  (0.3 s). A second engine proved the same: a truncated Groebner basis over Q with an exact Buchberger check in
  Singular (`lane/exact_chain.py`, summary `scratch/lane/leafA/summary.txt`).
- E6: kappa^15 lies in the ideal of the 29 equations at b = 0 together with r2 - 3 kappa^2 (degree 15): no jet over
  h0 = 0 has nr2 = 3. Certificate `scratch/lane/cert/slice3_15.txt` (10 MB, 6212 terms, 6182-bit DEN, sha256
  cf8cecad73f7629bd68a27849065be9ab99ed4189e42c8746e36591fdd40bbfd); rebuild in 5 min:
  `SW_MEM_GB=5 swarm/sw run M120 swarm/M120/lane/maccert.py 0:1 15 "k^15" OUT --extra "r2-3*k^2"`.

**E7. Part (i) on a line of the plane h0 = 0, stage 17.** For every real or complex s != 0, J_17(h0, g0, s0) is
empty at (h0, g0, s0) = (0, 2s, s). (`PROOF_A.md`, Theorem I.)
- Identity: DEN * kappa^4 s^14 = sum of 26233 terms, system `lane/raw_i_m7_Lm201.json` (a = -2g, b = 0; s = g);
  degree 18; DEN of 34235 bits.
- Certificate: on the cluster, `../out/M120/ILINE7C/D18/cert_D18_k_4_s_14.cert`, sha256
  16a2326cde4e635b93ec07800ecdaed15ef38612e4ff8ffee8a9540a1f6b84e4 (cluster job ILINE7C, 31014238, ended 21:45).
- Check: `python3 swarm/M120/lane/certcheck.py CERT swarm/M120/lane/raw_i_m7_Lm201.json`.
- Rebuild (25 min on 32 cores; the probe needs 11 GB):
  `python3 swarm/M120/lane/lucert_auto.py 0:1 18 OUT --raw swarm/M120/lane/raw_i_m7_Lm201.json --mult 1 --threads 32 --parity-order 0,1`.
- Caveat on the evidence: the job ran both checkers and printed `CERTIFICATE VERIFIED` and `CERTIFICATE OK`; the
  lane saw these two lines as the orchestrator relayed them (`INBOX.md`, 21:46), not the file. A referee should run
  the check on the file.
- This is the first exact statement on (i) over h0 = 0 (M112 has two points with h0 != 0 and a Zariski-open set that
  is not explicit).

**E8. Part (i) on a second line of the plane h0 = 0, stage 17.** For every real or complex s != 0, J_17(h0, g0, s0)
is empty at (h0, g0, s0) = (0, 2s, -s/2). (`PROOF_A.md`, Theorem I'.)
- Identity: DEN * kappa^8 s^10 = sum of 28767 terms, system `lane/raw_i_m7_L101.json` (a = g, b = 0; s = g);
  degree 18; DEN of 32311 bits.
- Certificate: on the cluster, `../out/M120/ILINE7B/D18/cert_D18_k_8_s_10.cert`, sha256
  9bde771b3369d41d788213fdfd93944de08dc3bf5ee05dd76ab509c01f8f25e7 (cluster job ILINE7B, 31014237; `INBOX.md`, 21:58).
- Check: `python3 swarm/M120/lane/certcheck.py CERT swarm/M120/lane/raw_i_m7_L101.json`. Rebuild: the command of E7
  with `raw_i_m7_L101.json`.
- The same caveat as for E7: the lane saw the job's two lines, not the file.

## 2. Part (c): how far the equations are confirmed (exact comparisons of polynomials)

**C1.** `lane/exporter2.py` is a second implementation of the selected equations, in python-flint, written from the
formulas of M112's PROOF.md Sec. 1-2 and not from `verify.py`'s Singular program. It reproduces, polynomial by
polynomial:
- the 29 equations of `raw29.json` (M = 6, every unknown kept; 32 s);
- the 47 equations of `raw_m7.json` (M = 7, every unknown kept; cluster job EXPORTER2: `47 of 47 .. (ALL)`);
- the 29 equations of `raw_i_m6.json` with a kept (`--afree`, every unknown kept; 70 s, 6 GB: `29 of 29 .. (ALL)`).
The line systems are the general ones restricted to the line (checked on 29 Nov): `raw_m7_bg.json` and
`raw_m7_b-g4.json` equal `raw_m7.json` with b = g and b = -g/4 (47 of 47 each); groups 2-6 of the three
`raw_i_m7_L*.json` equal `raw_i_m6.json` on their lines (29 of 29 each).
Not confirmed by a second program: group 7 (18 polynomials) of the three `raw_i_m7_L*.json`, which E7 and E8 use.
Not done: the brief's full (c), a derivation of the polynomials from the statement's definitions (T and D
directly). Both programs start from M112's recursion (2)-(5).

## 3. Results mod p (CLAIM; one prime unless said otherwise)

Notation: K_D = the forms phi in the parameters, of degree D - 2, with phi * r2 in the degree-D piece of the ideal.

**P1. Lines through the origin of the (h0, g0)-plane, first target.**

| system | line | first degree with a form | K at that degree |
| --- | --- | --- | --- |
| stage 15 | b = 0 | 18 (two primes) | kappa^a s^c, (a, c) = (3,13), (5,11), (7,9), (9,7), (11,5) |
| stage 15 | b = g, b = -g/4 | 19 (cluster job LINEPURE) | s^4 times all forms of degree 13; the same shape at 20, 21 |
| stage 17 | b = 0 | 18 | kappa^2 s^3 times all forms of degree 11 |
| stage 17 | b = g, b = -g/4 | 18 | s^3 times all forms of degree 13 (14 monomials) |
| stage 19 | b = g | 18 (cluster job UNIVPURE8) | the same 14 monomials as at stage 17 |

Nothing below these degrees (stage 17: degrees 16, 17 on b = 0 and b = g). So stage 17 lowers the degree of a
generic line from 19 to 18, and stage 19 does not lower it again. On b = g at stage 17 the line ideal has no element
that is linear in the unknowns up to degree 17 (`luprobe.py .. --mult linear`): no other linear target is cheaper
than r2. On the line g = kappa (g0 = 2, every h0; `aff:g=1`), which avoids b = g = 0: nothing up to degree 17.

**P2. The universal ideal of the 47 stage-17 equations.**
- Degree 18: K_18 = 0, both z-parities (cluster job LUCERT18: dim I_18 = 88909 and 89076 of 181548 and 181442
  monomials).
- Degree 19, z-parity 1 (the parity of kappa^a g^3 r2): K = 0 (LUCERT19 at 21:38: dim I_19 = 154635 of 290737).
  Parity 0 was still running.
- Stage 19, degree 17: K_17 = 0 (UNIVPURE8).
- Every universal form restricts to every line, so by P1 (if the tested lines are generic) it lies in (b, g)^3.
- Universal slices r2 = 3 kappa^2: nothing up to degree 17 (stage 17), up to 18 (stage 15).

**P3. Models: the universal degree is the line degree plus 3.** A model is the ideal plus some unknowns; its K_D
contains the real K_D, so `K_D = 0` for a model implies `K_D = 0` for the real ideal.

| model | lines b = 0, b = g | universal ideal |
| --- | --- | --- |
| all t_{k,1} = 0, stage 15 and stage 17 | first forms at 14 | nothing at 14, 15, 16; at 17: 121 (stage 15) and 123 (stage 17) of 136 forms; E4 is the exact certificate for one of them |
| t_{2,1} = t_{3,1} = 0, stage 15 and stage 17 | first forms at 15 | nothing at 15, 16, 17; at 18: 136 of 153 forms, among them kappa^2 g^14 (cluster jobs MODELB, MODELA) |

If the real system (lines: 18) follows the models, its universal degree is 21. This is a prediction, not a result.

**P4. Part (i) on lines (a, b, g) = s (A, B1, B0); target: a form phi(kappa, s) in the ideal.**
- Stage 15 (`raw_i_m6.json`): nothing up to degree 18 on (1,0,1) and (1,1,1), up to 16 on (2,-1,3), and nothing at
  19 on (1,1,1) (cluster job ILINE6).
- Stage 17: on (1,1,1), the line of M112's point (h0, g0, s0) = (-1, 2, -1/2): nothing up to 18; at 19:
  kappa^a s^(19-a) for a = 1, 3, .., 13 (cluster job ILINE7; its certificate was being lifted at the end). On
  (-2,0,1) and on (1,0,1): degree 18 (exact: E7, E8).
- msolve with the weights (substitution v -> v^w), Rabinowitsch target s, kappa = 1 (`lane/ms_i.py`, p = 65521):
  the unit ideal in about 1 s on (1,0,1), (1,1,1), (2,-1,3) at stage 15 and on the three stage-17 line systems. So
  (i) holds on these lines mod p, and F4 sees it with tiny matrices while the pure degree is 18-19.
- On (1,1,1) at stage 15: no element linear in the unknowns up to degree 17; with a homogeneous Rabinowitsch
  variable (z s = kappa^2) nothing but multiples of that generator up to 14.
- The universal problem for (i) (kappa, a, b, g free) has dense blocks of 86 GB at degree 17 and 267 GB at 18
  (stage 15): with line degrees of 18-19 and a gap of 3 it is out of reach of this method.

**P5. Findings of the first agent** (msolve mod 65521 and 65519; details in `NOTES.md`, "Findings of the first
agent"): with the Rabinowitsch target r2 the raw 29 equations give the unit ideal at 14 parameter points, including
points with g = 0 and with kappa = 0; with the weights, whole lines take seconds; the plane (b, g both unknown) was
killed at 3.5 GB; with the 16 equations of stage 13 the line g = 0 fails. A saturation chain (divide by kappa, s,
r2 after each truncated basis) reaches 1 at degree bound 13 in 4 rounds on b = 0.

## 4. Tools (all in `lane/`)

- `maccert.py`: builds a certificate (*) for a target in one graded piece: pivot columns from Singular's leading
  monomials (`--lm`) or from `luprobe.py` (`--cols`), Dixon lifting in `dixon_abcd.c` (`--solver abcd`), exact check,
  file. It checkpoints the lifting every hour (`abcd.ckpt` in the work directory); the same command run again
  continues (tested: a run killed after 900 of 1500 steps and restarted gave the bit-identical certificate).
- `certcheck.py`: the independent checker (standard library).
- `dixon_abcd.c`: the triangular block of the Macaulay matrix (rows with distinct leading monomials) is taken out,
  the dense rest is eliminated mod p in blocks of 64 pivots (`eliminate`), then Dixon lifting. Probe mode: all
  columns, column skipping, rank and pivot columns; `ABCD_S32=1` stores the probe's block in 32 bits
  (`eliminate32`). The blocked and the 32-bit code choose the same pivots as the plain loop (same ranks, same K_D,
  bit-identical certificates on the test chains).
- `luprobe.py`: K_D and dim I_D mod p by that elimination, without a Groebner basis. It agrees with Singular on
  every case compared (dim I_D on (i) lines at degrees 14, 16, 17; K_D on a universal case with 38 forms) and
  did the real universal degree 18 in 17 min per parity on 32 cores, where Singular had not ended after 7 h.
- `lucert_auto.py`: probe, choice of a monomial target, certificate, check, in one job (`--probe-only` and
  `--reuse-probe` split it in two). `model_probe.sh`: the universal degree of a model.
- `univ_probe.py` (the same probe through Singular), `sysgen7.py` (the exporter for any cutoff, with substitutions
  and `a=free`), `exporter2.py` (C1), `ms_i.py` (P4), `linechain.sh` (a stage-17 line certificate in 45 min),
  `exact_chain.py` and the mod p scripts of the first two agents (`NOTES.md`, "Tools").

## 5. What this says about the structure (heuristic unless marked)

- The ideal lies in the ideal of the symmetric family S = {r = i = t = 0} (exact: every monomial of every equation
  contains a deviation). On b = 0 its saturation by kappa s is that ideal itself (mod p): r2 times a monomial in
  kappa, s lies in it, not only a power of r2.
- The hyperplane kappa = 0 carries a large part of the zero set. So truncated Groebner computations need degree
  drops, and no "full column rank" statement, which would transfer from one prime to Q, is available.
- The first target is nevertheless a pure statement of moderate degree on lines (18), with short solutions
  (27000-48000 bits for 34000-38000 unknowns, far below the Hadamard bound).
- On a generic line the forms phi with phi r2 in the ideal are the multiples of s^3 (stage 17): the scheme has a
  component over b = g = 0 on which r2 does not vanish, of order 3 along every line.
- The two-parameter statement costs three more degrees than the lines in both models (P3), and at least one more
  in the real system (P2). Why is not understood. In the model with all t = 0 the universal forms at degree 17
  include kappa^2 g^13 r2, so the extra degree is not a power of kappa; the cofactors of E4 use every power of b up
  to 13; that model's universal ideal has elements linear in the r_k, i_k from degree 16 on, one degree before the
  r2-forms.
- Part (i) behaves like the first target one degree later, and one more stage helps there too (P4).

## 6. Pending cluster jobs: how to read each of them

Commands and sizes: `cluster/README.md`, section named after the request. Logs: `rounds/R13/cluster_out/M120_<request>/`
when a job has ended; `swarm/sw jobs M120`. All probes are mod p = 2147483647 (CLAIM). A certificate is exact
whatever led to it. State below: 29 Nov, 22:00.

**Part (b).** K_D here is that of the universal stage-17 ideal (`lane/raw_m7.json`).

| request (job) | what it does | how to read its end |
| --- | --- | --- |
| LUCERT19 (31008777), running; parity 1 done (P2), parity 0 running | probe at degree 19, then certificate and check if K_19 has a monomial | `CERTIFICATE OK: .. (k^A*b^I*g^C*r2) .. line univ .. degree [19]`: **part (b) proved** (`PROOF_B.md`). `RESULT: K_D = 0 at degree 19 (.. parities probed: 2 of 2)`: no universal form at 19 (expected) |
| LUCERT20B (31010842), submitted 20:32; 760 GB | the same at degree 20 (dense block 444 GB) | the same two endings with degree [20]; `K_D = 0` is expected |
| LUPROBE21B (31014721), running since 21:28; 700 GB | probe only, degree 21, 32-bit storage (599 GB per parity; my estimate 10 h per parity); parity 1 first | `K_D: dimension N ..; .. target chosen: k^A*b^I*g^C*r2 (degree 21 ..)` and exit status 0: mod p, the first target holds on the whole plane with no exceptional set, as one identity of degree 21; CERT21B then starts. `RESULT: K_D = 0 at degree 21`: the universal degree is 22 or more; this route ends. `FAIL` or `inconsistent pivot`: not a result |
| CERT21B (31015961), waits on LUPROBE21B (afterok); 1000 GB | the exact certificate for LUPROBE21B's target (LU block 380-580 GB; lifting about 20000-35000 steps) | `CERTIFICATE OK: .. degree [21]`: **part (b) proved** (`PROOF_B.md`). Killed by the time limit: SUBMIT THE SAME COMMAND AGAIN from the same checkout; it continues from its checkpoint (`cluster/README.md`, CERT21 and CERT21B). `FAIL`, a failed exact check, a kill for memory: not a result |
| UNIVPURE7 (30972319) with UNIVCERT7 (30978786) behind it; UNIVPURE8 (30978787) | the same questions as LUCERT18/19 through Singular (stage 17, degrees 18, 19); stage 19, universal degree 18 | cross-checks only. UNIVPURE7's degree-18 lines should say `K_D: dimension 0` and dim I_D = 88909 / 89076 (the ranks of LUCERT18 by another algorithm); a different number means one of the two programs is wrong. UNIVPURE8: `dimension 0` expected. Cancel them when memory is needed |

- Any `K_D` of positive dimension at degree 19 or 20 would contradict the prediction of P3 and make the certificate
  much cheaper than at 21; the jobs then go on to the certificate by themselves.
- If LUCERT19 or LUCERT20B chooses a target but is killed by the time limit before `CERTIFICATE OK` (they run the
  `maccert.py` of 20:06, without checkpoints): finish from a checkout at b52a9c7 or later with
  `python3 swarm/M120/lane/lucert_auto.py univ <D> ../out/M120/<LUCERT19 or LUCERT20B> --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe`.
- The logs of LUCERT20B and LUPROBE21B show no progress lines between `abcd probe: .. dense block ..` and
  `PROBE rank=..` (a filter in the `luprobe.py` they run drops them). That is not a hang.
- If a probe ends with `RESULT: K_D has dimension N at degree D but no monomial`: the forms are in
  `forms_D<D>_p<parity>.txt` of its directory (coefficients mod p over the monomials kappa^a b^i g^c). Then:
  (1) reconstruct integer coefficients (small rationals expected) and check the candidate with a second prime
  (`luprobe.py .. --prime 2147483629`); (2) one certificate per chosen form:
  `maccert.py univ D "<phi>*r2" OUT --raw swarm/M120/lane/raw_m7.json --cols <cols_D<D>_p<parity>.txt> --prime 2147483647 --threads 32 --solver abcd --batch 500`
  (polynomial targets with integer coefficients are supported), then `certcheck.py`; (3) the common zeros of the
  chosen forms with g != 0 are a computation in three variables; a real exceptional line b = beta g with rational
  beta is one run of `lane/linechain.sh NAME "beta*g"`; an irrational beta needs a number field: not built.

**Sub-family and part (i).**

| request (job) | what it does | how to read its end |
| --- | --- | --- |
| MODELCERT (31014723), running since 21:31 | probe, target, certificate, check for the model t_{2,1} = t_{3,1} = 0 at stage 15, degree 18 | `CERTIFICATE OK: .. (k^2*g^14*r2) .. line univ, zero ['t2j1', 't3j1'] .. degree [18]`: EXACT: for every (h0, g0) with g0 != 0, every jet of J_15(h0, g0, 0) with t_{2,1} = t_{3,1} = 0 has nr2 = 0 (E4 with a weaker hypothesis; E5 on the whole plane) |
| ILINE7 (31009630), running: degree-19 certificate | part (i), stage 17, line (s0, h0, g0) = (-s/2, -s, 2s) (`raw_i_m7_L111.json`) | `CERTIFICATE OK: .. DEN * (k^1*s^18) = .. line 0:1 .. degree [19]`: EXACT: J_17(-s, 2s, -s/2) is empty for every s != 0 (as E7; this line contains M112's point) |
| ILINE6 (31009628), running: degree 19 gave `K_D = 0`, degree 20 running | part (i), stage 15, line (s0, h0, g0) = (-s/2, -s, 2s) (`raw_i_m6.json`, line `1:1:1`), degrees 19, 20, 21 | `CERTIFICATE OK: .. line 1:1:1 .. degree [D]`: EXACT: J_15(-s, 2s, -s/2) is empty for every s != 0. `K_D = 0` at 20 and 21: stage 15 has no pure statement up to 21 on this line |

For each `CERTIFICATE OK` of these three: keep the `.cert` file, record its sha256 from the log, and run
`certcheck.py` on it with the system file named in the row. The (i) statements are relative to the exporter with a
kept (C1: group 7 has one exporter).

**Finished** (results above): EXPORTER2 (C1), LINEPURE (P1), LUCERT18 (P2), MODELA and MODELB (P3), ILINE7C (E7),
ILINE7B (E8).
**Cancelled, no result:** H0CERT (E1 was computed on the workstation), UNIVPURE and UNIVPURE2 (stage-15 universal
probes through Singular), LUCERT20 (replaced by LUCERT20B), LUPROBE21 (replaced by LUPROBE21B), CERT21 (replaced by
CERT21B), UNIVPURE7B and UNIVCERT7B (degree 20 through Singular).

## 7. What failed, with scope

- **Sizing the universal problem from the lines (my error, third agent).** At 19:45 I gave odds of 20 %, 15 %, 20 %
  for universal degrees 18, 19, 20. Degree 18 is excluded, and the models say 21. The jobs for 18-20 cost half a
  day of cluster time; the model probes that correct the estimate take minutes.
- **Exact saturation chain** (first agent's method, `lane/exact_chain.py`). Shown: every round can be verified over
  Q (round 0 at degree bound 12: 255 elements, 1375 bits; rounds 0-1 at bound 11: 159 and 399 elements, 672 and
  3534 bits). Failed: the coefficients of the reduced bases grow about five-fold per round (bound 12, round 1:
  7414 bits, killed at 5 GB; bound 11, round 2: killed at 3 GB). Four rounds at bound 13 are out of reach on the
  workstation and probably on the cluster. Might still work in another form: Section 9, item 2.
- **Universal chain mod p at bound 13** (saturation by kappa, g, r2): stops without 1.
- **Low pure degree for the raw ideal on b = 0, stage 15:** nothing up to 17 for r2^n (n <= 6), r2 t2, r2 t3 and
  others; homogeneous Rabinowitsch z r2 = kappa^3: nothing up to 17; the bihomogeneous blow-up chart of S
  (`lane/blowbi.py`): no monomial up to 18.
- **Slices as a family.** For a fixed number c the slice r2 = c kappa^2 is a small exact problem (E6), but as a
  family in c the certificate has high degree in c (nothing with c-degree <= 5 at degree 15). Not pursued.
- **The (sigma, beta) chart with i2..i6 eliminated** (`lane/chart_pure.py`): on beta = 0 the target appears at chart
  degree 20, where the chart ring has 336218 monomials: larger than the raw problem.
- **Lines that avoid b = g = 0** (g = kappa): not cheaper (nothing up to 17), and without the z-parity the pieces
  are twice as large.
- **Part (i) as a pure statement at stage 15:** nothing up to degree 19 on the line of M112's point (P4).
- **Singular for the universal probes:** no truncated basis mod p at degree >= 18 ended within 7 h (UNIVPURE,
  UNIVPURE2, UNIVPURE7, UNIVPURE7B); replaced by `luprobe.py`.

## 8. Lessons that would change a future decision

- The degree at which a target appears on lines says little about the degree of the two-parameter certificate: in
  two models it is the line degree plus 3. Measure the universal degree in a model first (the ideal plus a few
  unknowns: minutes, and `K_D = 0` there is a lower bound for the real problem), then size the cluster jobs.
- A probe of a graded piece mod p does not need a Groebner basis: all products m F_j, the triangular block taken
  out, the rest eliminated with column skipping. At 181000 columns: 17 min on 32 cores against more than 7 h of
  Singular; it also gives the pivot columns the certificate needs.
- For a monomial target in a graded piece, an explicit cofactor certificate by Dixon lifting is far cheaper than a
  verified Groebner basis over Q (4 s against 35 min at degree 15), and it is checkable with the standard library.
  Lift in batches and stop when the reconstruction passes the exact check; the solutions are 40 times shorter than
  the Hadamard bound.
- Do not add each batch of p-adic digits into the growing integers: that is r * S^2 big-integer work (0.3 ms per
  entry and group of 16 steps at 30000 steps). Keep the batches and assemble pairwise at the end.
- F4 with weights proves these statements on lines in a second while the pure degree is 18-19: the degree drops
  carry the proof. A certificate that follows them is the thing to try before a pure certificate of degree 21.
- Before building an exact Groebner chain, test whether the target is a pure-degree statement at a slightly higher
  degree: on b = 0, degree 18 pure replaces four saturation rounds at bound 13.
- Singular's `deg` and `degBound` ignore zero weights in `a(..)` and matrix orderings. `argparse` reads
  `--line -1:4` as an option: write `--line=-1:4`. `pkill -f PATTERN` inside a shell command kills that shell.

## 9. Ideas not pursued, and next steps (time and resources)

1. **If LUPROBE21B finds a target and CERT21B does not fit** (it is sized from estimates). 32-bit storage for the LU
   of the certificate as well (`eliminate32` exists for the probe; the lifting already packs the pivot rows):
   halves the block. A checkpoint of the LU itself (now recomputed at every restart, 3-7 h). The exact check and
   `certcheck.py` hold one big integer per column: about 100 GB at degree 21, and the certificate file may reach
   100 GB. Two to four days of work; a 1.5 TB node for some days.
2. **A certificate that follows F4's degree drops** (for part (b) if the universal degree is 22 or more, and for
   (i) beyond lines). A chain of small exact steps, each "kappa^e f_new = sum of multiples of the generators and
   of the earlier f's" at low degree, ending in the target. The first agent's exact chain did this with verified
   Groebner bases and died of coefficient growth; with one cofactor certificate per NEW element only the elements
   that are used need exact coefficients. Needed: a solver for generators with large integer coefficients
   (`dixon_abcd.c` takes 78 bits; FLINT's `fmpz_mat.solve` at sizes of a few thousand), and the choice of the
   elements (from a traced F4 run, or from the kernel of multiplication by kappa between graded pieces, which
   `luprobe.py` can compute with the kappa-divisible columns as targets). Unknown outcome; 3-5 days to a first test
   on b = 0, on the workstation.
3. **Understand the gap of 3** (Section 5). A model where everything is computable in minutes exists (all t = 0:
   lines 14, universal 17, certificate E4). If the gap has a structural reason, a formulation without it would
   bring the real problem back to degree 18-19, where every job of this lane takes under an hour. 1-3 days of
   thinking with the workstation.
4. **More of part (i) by lines.** Each line is `sysgen7.py 7 a=..g b=..g` (2 min) and one job like ILINE7C (25 min,
   32 cores, 128 GB). Lines do not add up to the three-parameter region; the universal problem for (i) is out of
   reach (P4).
5. **More of part (b) by lines:** `lane/linechain.sh NAME EXPR` (45 min, 6 GB, workstation). The certificates for
   b = g/8, g/4, -g/2 (the special lines 16 h0 + g0 = 0, 8 h0 + g0 = 0, g0 = 4 h0) were cut by the suspension of
   15:10 and not rerun.
6. **Part (c) in full:** the 29 (47) polynomials from the statement's definitions, T and D directly. The
   certificates only need these polynomials, so this upgrades every exact result above at once. Not started.
