Last updated 2026-11-29 22:05 by M120 (Claude Fable 5.2)

**State at the end of the lane (29 Nov, 22:05).** The sections are in the order of the requests and are kept as
they were written, so that each job can be read against the text it was submitted with. `result.md`, Section 6, is
the current table (which jobs are running, finished or cancelled, and how to read each end). Still live:
LUCERT19 (section "LUCERT18, LUCERT19, LUCERT20"), LUCERT20B, LUPROBE21B and MODELCERT ("LUPROBE21B, MODELCERT"),
CERT21B (read "CERT21" and then "CERT21B"), ILINE6 and ILINE7 ("ILINE6, ILINE7"), and the cross-checks UNIVPURE7,
UNIVCERT7, UNIVPURE8. Everything else has ended or was cancelled. Checkouts: jobs submitted from 20:25 on need
`dixon_abcd.c` with `eliminate` (b0c2fce); LUPROBE21B needs cf96f2f (32-bit storage); CERT21B needs b52a9c7
(checkpoints and the lazy assembly of the solution); a resubmission of CERT21B must use the same checkout.

# M120 cluster requests

All commands run from the repository root of a checkout at the commit that contains this file, in the conda env
`qs` (python-flint, Singular on PATH). No msolve. The 29 equations are read from `swarm/M120/lane/raw29.json` (the
output of the astra-AX exporter `swarm/M112/astra/verify.py`; sha256 pinned in `lane/sysgen.py` and written into
every certificate), so the jobs do not rebuild them.

The earlier drafts H0CHAIN, UNIVPREVIEW and UNIVCHAIN (the exact saturation chain) were never registered and are
withdrawn: the chain's coefficients grow by a factor of about 5 per round (672, 3534, .. bits at D = 11), and the
universal chain at D = 13 stops without 1 mod p.

## H0CERT

**13:00: no longer needed.** The same certificate was computed on the workstation with a leaner solver
(`lane/dixon_abcd.c`; `NOTES.md`, exact result 0). If the job is still pending it may be cancelled; if it has run,
its output is a second computation of the certificate by FLINT's solver (another row selection, so another file).

Priority: high; decisive for part (a) of the brief (h0 = 0, every g0 != 0, exact).

```bash
mkdir -p ../out/M120/H0CERT && python3 swarm/M120/lane/maccert.py 0:1 18 "k^11*s^5*r2" ../out/M120/H0CERT/h0_k11s5r2.cert --threads 16 --timeout 40000 --mem 8 2>&1 | tee ../out/M120/H0CERT/h0cert.log && python3 swarm/M120/lane/certcheck.py ../out/M120/H0CERT/h0_k11s5r2.cert 2>&1 | tee ../out/M120/H0CERT/certcheck.log; sha256sum ../out/M120/H0CERT/h0_k11s5r2.cert
```

Resources: 16 cores, 160 GB, 24 h (one process; FLINT may use the threads).

What it does (`lane/maccert.py`, top of the file): the Macaulay matrix of the weighted-homogeneous ideal of the 29
selected stage-15 equations on the line b = 0 (variables kappa, s = g and the 19 unknowns) in weighted degree 18,
z-parity odd: 40233 rows, 60217 columns, integer entries below 2^34, about 63 non-zero entries per row. Mod two
primes (Singular on the workstation, `scratch/lane/pure18_b0_p2.txt`, `pd_b0_I_17_18.txt`) the monomial
kappa^11 s^5 r2 lies in this graded piece, whose dimension mod p is 34184. The job (1) takes the 34184 pivot
columns from a Groebner basis mod p (Singular, about 15 min, 0.7 GB), (2) row-reduces a 34184 x 40233 matrix mod p
to choose independent rows (FLINT; 12 GB for the matrix, twice that at the peak), (3) solves the 34184 x 34184
integer system by Dixon lifting (FLINT; the matrix is 9.3 GB, a few times that inside the solver), (4) checks the
resulting identity DEN * kappa^11 s^5 r2 = sum NUM_i m_i F_{j_i} on all 60217 columns in Python integers and writes
the certificate. `lane/certcheck.py` then re-checks the file with the standard library only and its own code for
the polynomials.
Measured on the workstation with the same program: degree 15 with t2 = t3 = 0 (3860 x 3860): 20 s in all; degree 15
on the slice r2 = 3 kappa^2 (9919 x 9919): row reduction 98 s, Dixon 219 s, numerators of 6200 bits. Cubic scaling
gives about 1.2 h + 2.5 h here; the certificate file should be 50-300 MB.

Expected last lines: `[..] RESULT: CERTIFICATE VERIFIED: k^11*s^5*r2 lies in the ideal over Q (degree 18); ...` and
`CERTIFICATE OK: ...` from the checker. Meaning: an explicit identity over Z; hence r2 = 0 on every complex zero of
the 29 polynomials with kappa = 1, b = 0, g != 0: nr2 = 0 for every chi in J_15(0, g0, 0), every g0 != 0, with no
exceptional set. Exact, a certificate checked by two programs, relative to the exporter. Please keep the
certificate file (it is the evidence; too large for git) and send me its sha256, size and both logs.
Other endings:
- `RESULT: no certificate (the exact check failed)` or `the rows do not have the rank ...`: not a result; tell me.
- killed for memory in step 2 or 3: rerun with 380 GB.
- a FLINT error or ZeroDivisionError in step 3 (the square matrix singular over Q although regular mod p cannot
  happen; so this would be a bug): tell me.

## UNIVPURE

Priority: medium; it prices part (b). Mod p only (a CLAIM-level probe).

```bash
mkdir -p ../out/M120/UNIVPURE && for D in 18 19; do python3 swarm/M120/lane/univ_probe.py $D ../out/M120/UNIVPURE/forms_D$D.txt --mem 300 --timeout 150000 > ../out/M120/UNIVPURE/univ_D$D.log 2>&1 & done; wait; tail -n 25 ../out/M120/UNIVPURE/*.log
```

Resources: 4 cores, 380 GB (more if a node has it), 48 h. Two Singular processes, each capped at 300 GB by the
script; if the node has less than 600 GB run D = 18 alone first.

What it does (`lane/univ_probe.py`): the truncated Groebner basis mod 2147483647 of the universal ideal (kappa, b, g
and the 19 unknowns: the whole (h0, g0)-plane at once) up to weighted degree D, then the space K_D of forms phi in
(kappa, b, g) of degree D - 2 with phi * r2 in the ideal. Unknown size: on the workstation degree 16 took 4 min and
0.7 GB (3061 elements); expect one to a few hours and 5-50 GB per degree step.
Each log ends with `K_D: dimension N` and the list of the monomials kappa^a b^i g^c in K_D, then the dimension of the
graded piece per parity (the size of an exact certificate) and, for the lines b = beta g with
beta = 0, 1, -1, 1/2, -1/2, 2, -2, 1/4, 3, whether K_D restricted to the line contains a non-zero form.
Meaning: if K_D contains kappa^a g^c, the first target holds mod p on the whole plane with one identity, and the
size printed says whether an exact certificate of the kind of H0CERT is affordable. If K_D is non-zero only on some
lines, those lines are the next exact targets and the others need a higher degree. `K_D: dimension 0` at both
degrees: the universal pure degree is above 19.

Note of 12:27: on the workstation the line b = g has K_18 = 0 (`scratch/lane/univ_probe_line1_18.txt`), so the
universal K_18 is 0 too (a non-zero form would restrict to a non-zero form on a generic line); UNIVPURE's degree 18
will say `dimension 0`. Its degree 19 and the sizes it prints are still wanted.

## LINEPURE

Priority: medium; mod p only (a CLAIM-level probe). The pure degree of the first target on lines other than b = 0.

```bash
mkdir -p ../out/M120/LINEPURE && for L in 1:1 -1:4; do for D in 19 20 21; do python3 swarm/M120/lane/univ_probe.py $D ../out/M120/LINEPURE/forms_${L/:/_}_D$D.txt --line=$L --mem 60 --timeout 160000 > ../out/M120/LINEPURE/line_${L/:/_}_D$D.log 2>&1 & done; done; wait; tail -n 8 ../out/M120/LINEPURE/*.log
```

Resources: 8 cores, 380 GB, 48 h (six Singular processes, each capped at 60 GB by the script).
On the workstation degree 18 on the line b = g took 13 min and 1.1 GB (6336 basis elements); each further degree
costs about four times more time and three times more memory.
Each log ends with `K_D: dimension N`, the monomials kappa^a s^c with kappa^a s^c r2 in the degree-D piece of the line
ideal, and the dimension of that piece per parity. Meaning: the first D with N > 0 is the degree at which the line
has an explicit certificate of the kind of H0CERT, and the dimension is the size of its linear system (34184 on
b = 0 at degree 18; a dense solve is affordable up to about 10^5). `dimension 0` at all three degrees: the line
needs degree 22 or more, and a certificate of this kind is out of reach there without sparse exact linear algebra.
The lines: b = g (beta = 1) and b = -g/4 (beta = -1/4, inside the part -1/2 < beta < 0 of D_ell,0).
A run that ends by the time limit or the memory cap is unfinished: report which.

## UNIVPURE2

Priority: high for part (b) (the first target of (ii-a) at every (h0, g0)); mod p only (a CLAIM-level probe).

```bash
mkdir -p ../out/M120/UNIVPURE2 && for D in 20 21; do python3 swarm/M120/lane/univ_probe.py $D ../out/M120/UNIVPURE2/forms_D$D.txt --lm-out ../out/M120/UNIVPURE2/lm_univ_D${D}_p2147483647.txt --mem 180 --timeout 170000 > ../out/M120/UNIVPURE2/univ_D$D.log 2>&1 & done; wait; tail -n 25 ../out/M120/UNIVPURE2/*.log
```

Resources: 4 cores, 380 GB, 48 h (two Singular processes, each capped at 180 GB by the script).
The same probe as UNIVPURE, two degrees higher, and it keeps the leading monomials (the `lm_univ_*` files: please
keep them on the cluster; a certificate job would read them). Extrapolation from the workstation (the universal
ideal with one extra generator: 79 s, 231 s, 631 s at degrees 15, 16, 17; 1.2 GB at 17): a factor 3 in time and 2.5
in memory per degree, so about 6 h and 20 GB at degree 20, 18 h and 50 GB at degree 21. The last step of the script
(counting the dimension per parity in Python) may take another hour or two; the lines `K_D: ...` come before it.
Meaning of the answers:
- `K_D: dimension N > 0` and, for the lines listed, `a power of x`: the forms of K_D (file `forms_D*.txt`) are the
  targets of universal certificates; I then check that their common zeros avoid kappa g != 0 and request the exact
  certificate (`maccert.py univ D .. --solver abcd`, which needs 8 bytes times (rows - triangular) x (pivots -
  triangular): 150-450 GB at these degrees). That would settle the first target of (ii-a) on the whole plane.
- `dimension 0` at both degrees: the universal pure degree is above 21; a certificate of this kind then needs
  either degree 22 or more (beyond a 48 h Groebner run in Singular) or another formulation.
- A run that ends by the time limit or the memory cap is unfinished: report which, and the last `SIZE` line if any.

## UNIVPURE7

Priority: HIGH (now the main route to part (b)); mod p only (a CLAIM-level probe).

```bash
mkdir -p ../out/M120/UNIVPURE7 && for D in 18 19; do python3 swarm/M120/lane/univ_probe.py $D ../out/M120/UNIVPURE7/forms_m7_D$D.txt --raw swarm/M120/lane/raw_m7.json --lm-out ../out/M120/UNIVPURE7/lm_m7_univ_D${D}_p2147483647.txt --mem 180 --timeout 170000 > ../out/M120/UNIVPURE7/univ_m7_D$D.log 2>&1 & done; wait; tail -n 30 ../out/M120/UNIVPURE7/*.log
```

Resources: 4 cores, 380 GB, 48 h (two Singular processes, each capped at 180 GB by the script).
The same probe as UNIVPURE, for the stage-17 system: `lane/raw_m7.json` = the 29 stage-15 equations and the 18
selected equations of group 7 (the exporter with cutoff M = 7; `lane/sysgen7.py`; sha256 0242d497..), 26 variables.
Why: with these 47 equations the line b = g has the forms kappa^a s^c (a = 0..13) with kappa^a s^c r2 in the ideal
already at degree 18 (workstation, `scratch/lane/univ_probe_m7_bg_D18.txt`: 16 min, 1.2 GB), where the 29 equations
have none; and for the 29 equations the universal slices are empty up to degree 18, so their universal degree is
probably 22 or more (UNIVPURE2 will say). Expected here: degree 18 about 1-2 h and 5 GB, degree 19 about 4-6 h and
15 GB (three times the line's cost per extra parameter, three times per degree).
Each log ends with `K_D: dimension N`, the monomials kappa^a b^i g^c in K_D, the per-line lines, the name of the
leading-monomial file (keep it on the cluster) and the dimensions per parity.
Meaning: `dimension N > 0` at degree 18 or 19 with forms whose common zeros avoid kappa g != 0: one certificate job
(`maccert.py univ D "<phi>*r2" OUT --raw swarm/M120/lane/raw_m7.json --lm <file> --prime 2147483647 --solver abcd`,
about 40 GB at degree 18) settles the first target of (ii-a) on the whole plane at stage 17. `dimension 0` at both
degrees: the universal stage-17 degree is 20 or more; I then ask for degree 20.

## UNIVCERT7

Priority: HIGH. The decisive job for part (b); it runs AFTER UNIVPURE7 (job 30972319) has ended: please submit it
with `--dependency=afterany:30972319` (or submit it by hand when UNIVPURE7 is over).

```bash
mkdir -p ../out/M120/UNIVCERT7 && python3 swarm/M120/lane/univcert_auto.py ../out/M120/UNIVPURE7 ../out/M120/UNIVCERT7 --threads 32 2>&1 | tee ../out/M120/UNIVCERT7/univcert.log
```

Resources: 32 cores, 380 GB, 48 h. Needs python3 with python-flint (used only to speed up big-integer products; the
script works without it) and a C compiler with OpenMP (`cc`; the script compiles `lane/dixon_abcd.c` into its work
directory). No Singular if UNIVPURE7 left its `lm_m7_univ_D*_p2147483647.txt` files; otherwise it computes the
leading monomials itself (Singular, 1-4 h).

What it does (`lane/univcert_auto.py`): reads the UNIVPURE7 logs for degrees 18 and 19; in the first one that lists
monomials mu = kappa^a b^i g^c with mu r2 in the universal stage-17 ideal mod p it takes the one with the smallest
power of b and builds the explicit certificate DEN * mu * r2 = sum NUM_i m_i F_{j_i} over Z
(`maccert.py univ D .. --raw swarm/M120/lane/raw_m7.json --solver abcd`), then runs `certcheck.py` on it.
Sizes at degree 18: 98821 rows, 181548 monomials per parity, 193 terms per row; expected dense block about
54000 x 45000 (20 GB), LU 20-40 min, then lifting (about 1 s per step, a few thousand steps; a reconstruction
attempt every 500). At degree 19 about three times the block and ten times the LU.

Endings and what they mean:
- `RESULT: CERTIFICATE VERIFIED: <mu>*r2 lies in the ideal over Q (degree D)` and `CERTIFICATE OK ...`: exact. With
  mu free of b: nr2 = 0 on J_17(h0, g0, 0) for every (h0, g0) with g0 != 0: the first target of (ii-a) everywhere,
  at stage 17, no exceptional set. With mu = kappa^a b^i g^c, i > 0: the same for h0 != 0; h0 = 0 is `PROOF_A.md`
  (stage 15). In both cases part (b) of the brief is done (relative to the exporter at cutoff M = 7). Please keep
  the certificate file and send me its sha256, its size and the logs.
- `RESULT: no monomial target in the probe logs`: K_18 and K_19 contain no monomial (the script prints their
  dimensions). If a dimension is positive, the forms are in `../out/M120/UNIVPURE7/forms_m7_D*.txt`: send me that
  file; I choose forms by hand. If both are 0, the universal stage-17 degree is 20 or more: I ask for degree 20.
- `FAIL rank`, `no certificate (the exact check failed)`, a compile error, or a kill for memory: not a result; send
  me the log (for memory: the line `abcd: .. dense part ..` gives the block; rerun on a larger node).

## UNIVPURE8

Priority: medium (plan B for part (b), in case UNIVPURE7 finds no universal form at degrees 18-19); mod p only.

```bash
O=../out/M120/UNIVPURE8; mkdir -p $O && python3 swarm/M120/lane/sysgen7.py 8 b=g out=$O/raw_m8_bg.json > $O/gen_bg.log 2>&1 && (for D in 16 17 18; do python3 swarm/M120/lane/univ_probe.py $D $O/forms_m8_bg_D$D.txt --line 0:1 --raw $O/raw_m8_bg.json --mem 60 --timeout 100000 > $O/line_m8_bg_D$D.log 2>&1 & done; python3 swarm/M120/lane/sysgen7.py 8 out=$O/raw_m8.json > $O/gen.log 2>&1 && (for D in 17 18; do python3 swarm/M120/lane/univ_probe.py $D $O/forms_m8_D$D.txt --raw $O/raw_m8.json --lm-out $O/lm_m8_univ_D${D}_p2147483647.txt --mem 100 --timeout 160000 > $O/univ_m8_D$D.log 2>&1 & done; wait); wait); sha256sum $O/raw_m8*.json; tail -n 12 $O/*.log
```

Resources: 8 cores, 380 GB, 48 h. Needs Singular (the exporter `swarm/M112/astra/verify.py` runs through
`lane/sysgen7.py`, which pins its sha256) and python3.
What it does: the selected equations with cutoff M = 8 (stage 19; the exporter's own selection rule; `sysgen7.py`
skips only the count check that `verify.equations` hard-codes for M <= 6), on the line b = g and with b, g free;
then the probe `univ_probe.py` on the line (degrees 16-18) and on the universal ideal (degrees 17, 18).
Unknown size: for M = 7 the generation took 1 min (line) and 4 min, under 6 GB (b, g free); expect ten times that.
The universal probe at degree 18 took over an hour here for M = 7.
Each probe log ends with `K_D: dimension N`, the monomials, and the dimensions. Meaning: going from M = 6 to M = 7
moved the line b = g from "nothing at degree 18" to "everything at degree 18"; this run says whether M = 8 lowers the
degree again (line at 16 or 17; universal at 17 or 18). A universal `dimension N > 0` with monomials makes
`maccert.py univ D .. --raw raw_m8.json` the certificate job (please keep `raw_m8.json`, its sha256 and the lm
files). If the generation fails or is killed: say at which step (`gen_bg.log`, `gen.log`).

## UNIVPURE7B

Priority: medium (insurance: only needed if UNIVPURE7 finds nothing at degrees 18 and 19); mod p only.

```bash
mkdir -p ../out/M120/UNIVPURE7B && python3 swarm/M120/lane/univ_probe.py 20 ../out/M120/UNIVPURE7B/forms_m7_D20.txt --raw swarm/M120/lane/raw_m7.json --lm-out ../out/M120/UNIVPURE7B/lm_m7_univ_D20_p2147483647.txt --mem 350 --timeout 170000 > ../out/M120/UNIVPURE7B/univ_m7_D20.log 2>&1; tail -n 30 ../out/M120/UNIVPURE7B/univ_m7_D20.log
```

Resources: 2 cores, 380 GB, 48 h (one Singular process, capped at 350 GB by the script).
The universal stage-17 probe at degree 20. Measured on the workstation for this system: degree 16 takes more than
17 min and 1.3 GB, degree 18 more than 59 min (cut by the limit at 2.4 GB); with a factor 3 per degree: degree 20
about 20-30 h and 30-60 GB. If it does not end in 48 h, that is an answer too (report the last line).
Cancel it if UNIVCERT7 verifies a certificate.
Meaning as for UNIVPURE7: `K_D: dimension N > 0` with monomials -> `univcert_auto.py ../out/M120/UNIVPURE7B .. --degrees 20`
(it expects the log name `univ_m7_D20.log` and the lm file name used here).

## EXPORTER2

Priority: medium, cheap. Part (c) of the brief, completed for the stage-17 system.

```bash
mkdir -p ../out/M120/EXPORTER2 && python3 swarm/M120/lane/exporter2.py 7 swarm/M120/lane/raw_m7.json 2>&1 | tee ../out/M120/EXPORTER2/exporter2_m7.log
```

Resources: 2 cores, 128 GB, 6 h (one python-flint process; no Singular).
`lane/exporter2.py` is a second implementation of the equations (written from the formulas of
`swarm/M112/astra/PROOF.md` Sec. 1-2, in python-flint). On the workstation it reproduces all 29 polynomials of
raw29.json (M = 6, every unknown kept, 32 s) and all 47 of raw_m7.json with the unknowns of level > 7 set to 0
(2 min); with every unknown kept, M = 7 needs more than 5 GB (113 variables), hence this job: expected 10-40 GB,
under an hour.
Expected last line: `RESULT: 47 of 47 selected equations are identical to those of raw_m7.json (ALL)`. Meaning: two
independent programs (Singular / python-flint) give the same stage-17 polynomials, and the selected coefficients do
not involve the unknowns of level > 7. Any other count: send me the log (it names the groups that differ).

## UNIVCERT7B

Priority: HIGH if UNIVCERT7 ends with `no monomial target` (likely: on the workstation the universal stage-17
slices are still empty at degree 17, which points to degree 20). It runs AFTER UNIVPURE7B: please submit it with
`--dependency=afterany:<job of UNIVPURE7B>`; cancel it if UNIVCERT7 verifies a certificate.

```bash
mkdir -p ../out/M120/UNIVCERT7B && python3 swarm/M120/lane/univcert_auto.py ../out/M120/UNIVPURE7B ../out/M120/UNIVCERT7B --degrees 20 --threads 32 2>&1 | tee ../out/M120/UNIVCERT7B/univcert.log
```

Resources: 32 cores, 760 GB if a node has it (else 380 GB), 48 h.
The same as UNIVCERT7 at degree 20. Sizes: about 460000 monomials per parity; the dense block is printed by the
log line `abcd: .. dense part ..` before its allocation (estimate 130000 x 120000 x 8 bytes = 125 GB; LU 2-7 h on
32 cores; lifting 5-10 s per step, some 10^4 steps: it may need most of the 48 h). Endings and meanings as for
UNIVCERT7. If it is stopped by the time limit during the lifting, tell me the last `abcd: N lifting steps` line.

## LUCERT18, LUCERT19, LUCERT20 (requested 20:10; the lane ends tonight: these sections are written for whoever reads the logs)

Priority: HIGH. Part (b) of the brief by a route that needs no Groebner basis (so no Singular): one job per degree,
each does the probe AND, if the probe finds a target, the certificate and its independent check.

```bash
# LUCERT18: 32 cores, 380 GB, 48 h
mkdir -p ../out/M120/LUCERT18 && python3 swarm/M120/lane/lucert_auto.py univ 18 ../out/M120/LUCERT18 --raw swarm/M120/lane/raw_m7.json --threads 32 --all-parities 2>&1 | tee ../out/M120/LUCERT18/lucert.log
# LUCERT19: 32 cores, 380 GB, 48 h
mkdir -p ../out/M120/LUCERT19 && python3 swarm/M120/lane/lucert_auto.py univ 19 ../out/M120/LUCERT19 --raw swarm/M120/lane/raw_m7.json --threads 32 2>&1 | tee ../out/M120/LUCERT19/lucert.log
# LUCERT20: 32 cores, 760 GB, 48 h
mkdir -p ../out/M120/LUCERT20 && python3 swarm/M120/lane/lucert_auto.py univ 20 ../out/M120/LUCERT20 --raw swarm/M120/lane/raw_m7.json --threads 32 2>&1 | tee ../out/M120/LUCERT20/lucert.log
```

Needs python3 with python-flint (imported by `maccert.py`) and `cc` with OpenMP (the scripts compile
`lane/dixon_abcd.c` into the output directory). No Singular, no msolve. The three jobs are independent.
Cancel LUCERT19 and LUCERT20 when LUCERT18 ends with `CERTIFICATE OK`; cancel LUCERT20 when LUCERT19 does.
They also make UNIVPURE7 -> UNIVCERT7 and UNIVPURE7B -> UNIVCERT7B redundant (same question through Singular);
those may run on as a cross-check (`dim I_D` per parity must agree) or be cancelled once the LUCERT job of the same
degree has ended with a `RESULT` line.

What a job does (`lane/lucert_auto.py`; the system is the 47 selected stage-17 equations `lane/raw_m7.json`, sha256
0242d497.., homogenised with kappa; universal ideal: kappa, b = -h0, g = g0/2 are variables):
1. `lane/luprobe.py univ D` mod p = 2147483647, z-parity 1 first, then 0: the Macaulay matrix of all products
   m F_j of degree D, eliminated with column skipping. Prints `RESULT parity p: .. dim I_D = .. K_D: dimension ..`
   and the monomials mu = kappa^a b^i g^c with mu r2 in the ideal. CLAIM level (one prime).
   Sizes (per parity, measured with `luprobe.py --sizes`; memory = 8 bytes x the dense block):
   degree 18: 99026 rows, 181442 columns, dense block 54527 x 136943 = 55.6 GB;
   degree 19: 175507 rows, 290737 columns, dense block 99601 x 214831 = 159.4 GB;
   degree 20: 306507 rows, 460035 columns, dense block 179239 x 332767 = 444.4 GB.
   Time: on the workstation a block of 13117 x 29922 took 32 s on 5 threads; scaled by pivots x rows x columns:
   about 1 h, 4.5 h, 23 h per parity on 5 threads, so on 32 cores my guess is 10-30 min, 1-2.5 h, 5-12 h per parity.
2. If a monomial is found: the one with the smallest power of b (then of kappa) is the target, and
   `lane/maccert.py univ D "<mu>*r2" .. --cols <pivot columns of step 1> --solver abcd` builds the identity
   DEN * mu * r2 = sum NUM_i m_i F_{j_i} over Z and checks it in exact integer arithmetic; `lane/certcheck.py`
   checks the file again (independent code, standard library). Dense block of this step: 20-25 GB at degree 18,
   about 90 GB at 19, about 235 GB at 20; lifting: a few thousand to 10^4 steps of 1-5 s.
   At degree 20 the whole chain may not fit 48 h; the probe's `RESULT` lines are then still valid, and the
   certificate alone is the `maccert.py` command printed in the log (it reuses `cols_D20_p<parity>.txt`).

Endings and what they mean:
- `CERTIFICATE OK: <n>-bit DEN * (k^a*b^i*g^c*r2) = sum of .. terms NUM * m * F_j; line univ, .. degree [D]; sha256 ..`
  (exit status 0): EXACT. kappa^a b^i g^c r2 lies in the universal ideal of the 47 stage-17 equations, so at
  kappa = 1: nr2 = 0 on J_17(h0, g0, 0) for every (h0, g0) with g0 != 0 (if i > 0: with h0 != 0 as well; h0 = 0
  is `PROOF_A.md`, stage 15). This is part (b) of the brief, the first target of (ii-a) at every real (and
  complex) point, relative to the exporter's stage-17 equations (two implementations agree on them: EXPORTER2).
  The write-up is `PROOF_B.md` (conditional on this line; it says what to fill in). Keep the `.cert` file.
- `RESULT: K_D = 0 at degree D (..; parities probed: 2 of 2)`: mod p, no universal form at this degree: the universal
  degree is larger. Not a failure.
- `RESULT: K_D has dimension N at degree D but no monomial`: forms phi(kappa, b, g) with phi r2 in the ideal exist
  (file `forms_D<D>_p<parity>.txt`, coefficients mod p) but none is a monomial. Next step by hand: `result.md`,
  Section 6 ("If a probe ends with .. but no monomial").
- `RESULT: luprobe.py ended with status ..`, `FAIL ..`, `no certificate (the exact check failed)`, a kill for memory
  or time: not a result. For memory: the line `abcd probe: .. dense block .. GB` or `abcd: .. dense part ..` gives
  the size; rerun on a larger node.

Tests of this chain on the workstation (29 Nov, 20:00): `luprobe.py` reproduces Singular's dim I_D on (i) lines at
degrees 14, 16, 17 and K_D on a small universal case (38 forms at degree 10 with 14 unknowns set to 0);
`lucert_auto.py` ends with `CERTIFICATE OK` on that case and on the line b = 0 with t2 = t3 = 0 at degree 15, and
with the two other `RESULT` endings at degrees 8 and 7.

## ILINE6, ILINE7 (requested 20:20; part (i) on one line, exact if a certificate comes out)

Priority: medium. Part (i) of (AX) with the lane's method, on the line (a, b, g) = s (1, 1, 1), that is
(s0, h0, g0) = (-s/2, -s, 2s): it contains M112's point (h0, g0, s0) = (-1, 2, -1/2) (s = 1).

```bash
# ILINE6 (stage 15, the 29 equations with a kept): 32 cores, 380 GB, 48 h
mkdir -p ../out/M120/ILINE6 && for D in 19 20 21; do python3 swarm/M120/lane/lucert_auto.py 1:1:1 $D ../out/M120/ILINE6/D$D --raw swarm/M120/lane/raw_i_m6.json --mult 1 --threads 32 --parity-order 0,1 2>&1 | tee ../out/M120/ILINE6/lucert_D$D.log; grep -q "^CERTIFICATE OK" ../out/M120/ILINE6/lucert_D$D.log && break; done
# ILINE7 (stage 17, 47 equations, generated on this line): 32 cores, 380 GB, 48 h
mkdir -p ../out/M120/ILINE7 && for D in 18 19 20; do python3 swarm/M120/lane/lucert_auto.py 0:1 $D ../out/M120/ILINE7/D$D --raw swarm/M120/lane/raw_i_m7_L111.json --mult 1 --threads 32 --parity-order 0,1 2>&1 | tee ../out/M120/ILINE7/lucert_D$D.log; grep -q "^CERTIFICATE OK" ../out/M120/ILINE7/lucert_D$D.log && break; done
```

Systems: `lane/raw_i_m6.json` (sha256 ce2507bf..: `sysgen7.py 6 a=free`, the astra-AX exporter at cutoff M = 6 with
a = -2 s0 kept; 29 equations, parameters a, b, g, 20 unknowns) and `lane/raw_i_m7_L111.json` (sha256 7158d21d..:
`sysgen7.py 7 a=g b=g`, cutoff M = 7 with a = b = g set inside the exporter; 47 equations; its only parameter is g,
so the line is written `0:1`). No Singular. Dense blocks (8 bytes per entry; `luprobe.py --sizes`): stage 15:
21.6 GB at degree 19, 55.9 GB at 20, about 140 GB at 21; stage 17: 27.5 GB at 19, about 70 GB at 20.
Known on the workstation (mod p): no form phi(kappa, s) in the ideal up to degree 18 at stage 15 and up to 17 at
stage 17; msolve (weights, Rabinowitsch) says the 29 equations have no zero with s != 0 on this line, so a form
exists at some degree.

Endings, per degree D:
- `CERTIFICATE OK: <n>-bit DEN * (k^X*s^Y) = sum of .. terms NUM * m * F_j; line 1:1:1 (or 0:1), .. degree [D]`:
  EXACT. At kappa = 1: s^Y lies in the ideal of the selected equations on the line, so they have no common zero
  with s != 0: J_15 (ILINE6) or J_17 (ILINE7) of (h0, g0, s0) = (-s, 2s, -s/2) is empty for every real or complex
  s != 0. This is (i) on that line, relative to the exporter's equations with a kept (M112 PROOF.md Sec. 1-2; ONE
  exporter: `lane/exporter2.py` was compared at a = 0 only). The loop stops there.
- `RESULT: K_D = 0 at degree D`: no form at this degree (mod p); the loop goes on to the next degree.
- All degrees end with `K_D = 0`: the pure degree of (i) on this line is above 21 (stage 15) or 20 (stage 17):
  the pure-degree method is then the wrong tool for (i); see `result.md`, P4 and Section 9.

## LUCERT20B (requested 20:30): LUCERT20 with the blocked elimination; it REPLACES LUCERT20

Priority: HIGH if LUCERT18 and LUCERT19 find no certificate. Same question and same endings as LUCERT20.

```bash
# LUCERT20B: 32 cores, 760 GB, 48 h; needs a checkout at commit b0c2fce or later (the blocked `eliminate` in dixon_abcd.c)
mkdir -p ../out/M120/LUCERT20B && python3 swarm/M120/lane/lucert_auto.py univ 20 ../out/M120/LUCERT20B --raw swarm/M120/lane/raw_m7.json --threads 32 2>&1 | tee ../out/M120/LUCERT20B/lucert.log
```

Why: LUCERT20 (31008779) runs the code of 20:06, whose elimination reads the whole 444 GB block once per pivot
(about 170000 pivots). With the zero multipliers skipped I estimate 27-55 h for ONE elimination there, and the chain
needs two or three (probe parity 1, perhaps parity 0, then the LU of the certificate): it will probably be killed at
48 h without a result. The code of 20:25 (`eliminate`: 64 pivots per block, delayed updates applied tile by tile)
reads the block once per 64 pivots: about 4-5 h per elimination by memory traffic, so probe + LU + lifting
(about 15 h) should fit 48 h. On the workstation the two codes choose the same pivots (same rank, same K_D, and
bit-identical certificates on three test chains); the gain there is only 1.4 at 2.9 GB on 2 threads, because the
workstation is not bound by memory bandwidth at that size.
Please cancel LUCERT20 (31008779) when LUCERT20B has started. LUCERT18 and LUCERT19 stay as they are (their blocks
are 8 and 2.8 times smaller). Cancel LUCERT20B when LUCERT18 or LUCERT19 ends with `CERTIFICATE OK`.
The log shows `PROBE pivot N at dense column C of 332767 time T` every 10000 pivots: the rate tells early whether
the 48 h suffice.

## MODELA, MODELB, LUPROBE21 (requested 21:05; after LUCERT18 said K_18 = 0)

Why: the universal degree at stage 17 is at least 19, and small models say the gap between the line degree and the
universal degree is about 3: with all t_{k,1} set to 0 the lines have forms at degree 14 and the universal ideal
first at 17 (stage 15 and stage 17 alike; workstation); with t_{2,1} = t_{3,1} = 0 (stage 15) the lines have forms
at 15-16 and the universal ideal none up to 17. For the real system (lines: 18) this points to 21.
A model = the real ideal plus some variables; its ideal CONTAINS the real one, so `K_D = 0` for a model implies
`K_D = 0` for the real universal ideal (mod p).

```bash
# MODELA (stage 17, t2 = t3 = 0): 32 cores, 380 GB, 48 h          [dense block 277.6 GB at degree 21]
swarm/M120/lane/model_probe.sh ../out/M120/MODELA swarm/M120/lane/raw_m7.json t2j1,t3j1 17 21 32
# MODELB (stage 15, t2 = t3 = 0): 32 cores, 380 GB, 48 h
swarm/M120/lane/model_probe.sh ../out/M120/MODELB swarm/M120/lane/raw29.json t2j1,t3j1 18 21 32
# LUPROBE21 (the real universal ideal at degree 21, probe only): 32 cores, 1300 GB (a 1.5 TB node), 48 h
#   submit with --dependency=afterok:<MODELA>  (MODELA exits 0 only if the model has a form at some degree <= 21)
mkdir -p ../out/M120/LUPROBE21 && python3 swarm/M120/lane/lucert_auto.py univ 21 ../out/M120/LUPROBE21 --raw swarm/M120/lane/raw_m7.json --threads 32 --probe-only 2>&1 | tee ../out/M120/LUPROBE21/lucert.log
```

All three need a checkout at commit b0c2fce or later (blocked elimination), python3, `cc` with OpenMP; no Singular.
- `model_probe.sh` probes D = 17 (18) .. 21 and stops at the first degree with a form. Last line and exit status:
  `MODEL: a form at degree D` (0), `MODEL: K_D = 0 for D = ..21` (1), `MODEL: the probe at degree D failed` (2: not
  a result). Reading: every `RESULT: K_D = 0 at degree D` of MODELA holds for the real stage-17 universal ideal
  too; the first degree with a form is a LOWER bound for the real universal degree. MODELB the same for the real
  stage-15 ideal.
- LUPROBE21: dense block 314921 x 510127 = 1196.9 GB per parity (`luprobe.py --sizes`); by memory traffic about
  20 h per parity with the blocked elimination (the log prints `PROBE pivot N .. time T` every 10000 pivots).
  Parity 1 first (in the models the forms kappa^a g^3 times r2 have parity 1). Endings:
  `K_D: dimension N (..); .. target chosen: k^A*b^I*g^C*r2 (degree 21, parity p)`: mod p (CLAIM) that monomial times
  r2 lies in the universal stage-17 ideal at degree 21: the first target of (ii-a) then holds at every (h0, g0)
  with g0 != 0 (h0 != 0 if I > 0) mod p, with NO exceptional set, and the exact proof is one certificate of that
  size (`maccert.py univ 21 "<target>" .. --cols ..`; it is the job CERT21B below; `result.md`, Section 6 and
  Section 9, item 1);
  `RESULT: K_D = 0 at degree 21`: the universal degree is 22 or more: out of reach of this route.
  Cancel LUPROBE21 if LUCERT19 or LUCERT20B ends with `CERTIFICATE OK`, or finds `K_D` of positive dimension
  (then the universal degree is 19 or 20), or if MODELA ends with `MODEL: K_D = 0 for D = 17..21`.

## ILINE7B, ILINE7C (requested 21:16): part (i) at stage 17 on two lines of the plane h0 = 0

Priority: medium. As ILINE7, on lines with b = 0 (h0 = 0, where no exact result on (i) exists).

```bash
# ILINE7B: (a, b, g) = s (1, 0, 1), i.e. (s0, h0, g0) = (-s/2, 0, 2s): 32 cores, 128 GB, 24 h
mkdir -p ../out/M120/ILINE7B && for D in 18 19 20; do python3 swarm/M120/lane/lucert_auto.py 0:1 $D ../out/M120/ILINE7B/D$D --raw swarm/M120/lane/raw_i_m7_L101.json --mult 1 --threads 32 --parity-order 0,1 2>&1 | tee ../out/M120/ILINE7B/lucert_D$D.log; grep -q "^CERTIFICATE OK" ../out/M120/ILINE7B/lucert_D$D.log && break; done
# ILINE7C: (a, b, g) = s (-2, 0, 1), i.e. (s0, h0, g0) = (s, 0, 2s): 32 cores, 128 GB, 24 h
mkdir -p ../out/M120/ILINE7C && for D in 18 19 20; do python3 swarm/M120/lane/lucert_auto.py 0:1 $D ../out/M120/ILINE7C/D$D --raw swarm/M120/lane/raw_i_m7_Lm201.json --mult 1 --threads 32 --parity-order 0,1 2>&1 | tee ../out/M120/ILINE7C/lucert_D$D.log; grep -q "^CERTIFICATE OK" ../out/M120/ILINE7C/lucert_D$D.log && break; done
```

Systems: `lane/raw_i_m7_L101.json` (sha256 faef6a85..: `sysgen7.py 7 a=g b=0`) and `lane/raw_i_m7_Lm201.json`
(sha256 beddb56d..: `sysgen7.py 7 a=-2*g b=0`): the exporter at cutoff M = 7 with a and b set inside it, 47
equations each, the only parameter is g (line written `0:1`). Dense blocks as for ILINE7: 10 GB at degree 18,
27.5 GB at 19, about 70 GB at 20 (hence 128 GB). msolve says (mod 65521) that both systems have no zero with
g != 0. Expected from ILINE7: `K_D = 0` at 18, forms at 19, then the certificate (an hour or two).
Endings as for ILINE7: `CERTIFICATE OK: .. DEN * (k^X*s^Y) = .. line 0:1 .. degree [D]` = EXACT: J_17(0, 2s, -s/2)
(ILINE7B) or J_17(0, 2s, s) (ILINE7C) is empty for every real or complex s != 0: part (i) on that line of the plane
h0 = 0, relative to the exporter's stage-17 equations with a kept (one exporter).

## LUPROBE21B, MODELCERT (requested 21:25; after MODELA and MODELB)

MODELA and MODELB (21:13): the model with t_{2,1} = t_{3,1} = 0 has its first universal forms at degree 18 (K_18 of
dimension 136, 116 monomials, among them kappa^2 g^14; K_17 = 0), at stage 15 and at stage 17. Its lines have forms
at 15. So both models show universal degree = line degree + 3; for the real system (lines: 18) that predicts 21.
LUCERT19 and LUCERT20B will then say `K_D = 0`, and the degree-21 probe is the decisive job.

```bash
# LUPROBE21B: 32 cores, 700 GB, 48 h; REPLACES LUPROBE21 (31013483, 1300 GB, still pending): cancel that one
mkdir -p ../out/M120/LUPROBE21B && ABCD_S32=1 python3 swarm/M120/lane/lucert_auto.py univ 21 ../out/M120/LUPROBE21B --raw swarm/M120/lane/raw_m7.json --threads 32 --probe-only 2>&1 | tee ../out/M120/LUPROBE21B/lucert.log
# MODELCERT: 32 cores, 128 GB, 24 h
mkdir -p ../out/M120/MODELCERT && python3 swarm/M120/lane/lucert_auto.py univ 18 ../out/M120/MODELCERT --raw swarm/M120/lane/raw29.json --zero t2j1,t3j1 --threads 32 2>&1 | tee ../out/M120/MODELCERT/lucert.log
```

Both need a checkout at the commit of this request or later.
- LUPROBE21B = LUPROBE21 with the dense block stored in 32 bits (`ABCD_S32=1`: `eliminate32` in `dixon_abcd.c`,
  written 21:20): 314921 x 510127 x 4 bytes = 598.5 GB per parity instead of 1196.9 GB, and half the memory traffic
  (about 10 h per parity by my estimate). On the workstation it gives the same rank, the same K_D and the same
  pivot columns as the 64-bit code on three cases (the largest: 14883 x 24031). Endings and cancel rules as for
  LUPROBE21 (above). If it prints `FAIL` or `inconsistent pivot`: not a result; run LUPROBE21 (64 bits, 1300 GB).
- MODELCERT: the exact universal certificate of the model at stage 15: probe at degree 18 (dense block 11.9 GB),
  target (expected kappa^2 g^14 r2), certificate, check. `CERTIFICATE OK: .. DEN * (k^2*g^14*r2) = .. line univ,
  zero ['t2j1', 't3j1'] .. degree [18]` = EXACT: for every real or complex (h0, g0) with g0 != 0, every jet of
  J_15(h0, g0, 0) with t_{2,1} = t_{3,1} = 0 has nr2 = 0 (no exceptional set; relative to the exporter's 29
  equations). It extends E5 of result.md from h0 = 0 to the whole plane, and E4 (Theorem A''' of PROOF_A.md) from
  "all t_{k,1} = 0" to "t_{2,1} = t_{3,1} = 0". Keep the certificate file and its sha256.

## CERT21 (requested 21:30): the exact certificate at degree 21, AFTER LUPROBE21B (afterok)

Priority: HIGH if LUPROBE21B finds a monomial target (it then exits with status 0; otherwise 3, and CERT21 must not
run). With LUPROBE21B this is the complete route to part (b) if the universal degree is 21.

```bash
# CERT21: 32 cores, 1000 GB, 48 h; --dependency=afterok:<LUPROBE21B>; checkout at the commit of this request or later
python3 swarm/M120/lane/lucert_auto.py univ 21 ../out/M120/LUPROBE21B --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe 2>&1 | tee -a ../out/M120/LUPROBE21B/cert21.log
```

It runs in LUPROBE21B's output directory: it reads the probe logs there (no new probe for a parity that has its
`RESULT` lines), takes the target LUPROBE21B chose, and runs `maccert.py univ 21 "<target>" .. --cols
cols_D21_p<parity>.txt --solver abcd`, then `certcheck.py`.
**If the job is killed by the time limit, submit the same command again** (as often as needed): the lifting writes
a checkpoint every hour (`work_cert_*/abcd.ckpt`: the steps done, the rows, the partial solution, the residual), and
the same command continues from it after computing the LU again (tested on the workstation: a run killed after 900
of 1500 steps and restarted gave the bit-identical certificate).
Sizes (estimates; the rank is known only after the probe): LU block (rows - triangular) x (rank - triangular)
x 8 bytes = 314921 x (150000 to 220000) x 8 = 380 to 560 GB, LU 3-7 h with the blocked elimination; lifting
20000-35000 steps of 1.5-3 s (8-29 h); Python (reconstruction, exact check with one big integer per column,
writing a certificate of about 40 GB): 5-10 h and up to 100 GB. So one or two runs of 48 h.
Endings: `CERTIFICATE OK: .. DEN * (k^A*b^I*g^C*r2) = .. line univ .. degree [21]` = part (b) PROVED (exact;
`PROOF_B.md`). `FAIL ..`, `no certificate (the exact check failed)`: not a result. A kill for memory: the line
`abcd: .. dense part N` gives the block (8 bytes x (rows - triangular) x N); rerun on a 1.5 TB node.

## Note on progress lines (21:35)

The jobs LUCERT20B, LUPROBE21B, MODELCERT, ILINE7B, ILINE7C run `luprobe.py` as it was before 21:35: it drops the
`PROBE pivot ..` progress lines of the blocked elimination (a filter that expected multiples of 10000), so their
probe logs show nothing between `abcd probe: .. dense block ..` and `PROBE rank=..`. That is not a hang. CERT21 and
later checkouts print the progress lines.

## CERT21B (requested 21:35): REPLACES CERT21 (31015395; cancel that one, it is still waiting on LUPROBE21B)

Same command, same resources, same dependency (afterok: LUPROBE21B, 31014721), same endings and the same rule
("killed by the time limit: submit the same command again"); only the checkout must be at commit b52a9c7 or later:

```bash
# CERT21B: 32 cores, 1000 GB, 48 h; --dependency=afterok:31014721; checkout at b52a9c7 or later
python3 swarm/M120/lane/lucert_auto.py univ 21 ../out/M120/LUPROBE21B --raw swarm/M120/lane/raw_m7.json --threads 32 --reuse-probe 2>&1 | tee -a ../out/M120/LUPROBE21B/cert21.log
```

Why: in the checkout of CERT21 (9fc27c2) `maccert.py` adds every batch of lifting digits into r growing integers:
r * S^2 big-integer work, measured 0.3 ms per entry and group at 30000 steps: about 30 h of Python for r = 400000
unknowns, with the C program idle. From b52a9c7 on the digits are kept per batch and put together only for a
sample of 40 entries at each attempt and once in full at the end (pairwise, python-flint): about half an hour in
all. Same certificates (bit-identical on four test chains, also after a kill and a restart). The checkpoint files
of the two versions do not mix: a restart must use the same checkout (b52a9c7 or later).
Estimate for the whole job now: LU 3-7 h, lifting 8-29 h, Python (digits, reconstruction, exact check, writing)
3-5 h. The certificate file may reach 100 GB (one line of up to 250000 hex digits per term): it needs that much
disk in `../out/M120/LUPROBE21B/`; `certcheck.py` on it needs about 100 GB of memory and 2 h.


## REFCHK1 (requested 29 Nov, 22:20, by M120's referee): an independent check of the two certificates that exist only on the cluster

Priority: medium (no lane waits on it; it upgrades two results from "the job's own checkers passed" to "checked by
the referee": ILINE7, part (i) on the line through M112's point, and MODELCERT). Written by the referee, not by the
lane. NOT registered with `swarm/sw ask`, because that commits `swarm/M120/` and the referee does not commit: the
orchestrator registers it, commits `swarm/M120/review/refcheck.py` with the review, and submits from a checkout that
contains that file. (ILINE7B and ILINE7C need no cluster check: the referee rebuilt both certificates on the
workstation, bit-identical to the cluster files, and checked them; `swarm/M120/REVIEW.md`, verdicts 7-8.)

`swarm/M120/review/refcheck.py` is the referee's checker, written from the certificate format and `PROOF_A.md`, not
from `lane/certcheck.py`: it rebuilds the F_j from the system file, assembles one cofactor per generator and tests
DEN * target = sum_j C_j F_j with python-flint (fmpz_mpoly), and it also refuses negative multiplier exponents,
generator indices out of range and a variable list that does not fit the system. On the workstation it agrees with
`certcheck.py` on all eight local certificates and fails on three corrupted copies.

```bash
# REFCHK1: 2 cores, 32 GB, 2 h; checkout containing swarm/M120/review/refcheck.py; python-flint (qs env)
mkdir -p ../out/M120/REFCHK1 && for spec in \
  "ILINE7/D19/cert_D19_k_1_s_18.cert swarm/M120/lane/raw_i_m7_L111.json" \
  "MODELCERT/cert_D18_k_3_g_13_r2.cert swarm/M120/lane/raw29.json"; do
  set -- $spec; echo "== $1"; sha256sum ../out/M120/$1 $2
  python3 swarm/M120/review/refcheck.py ../out/M120/$1 $2; echo "refcheck exit $?"
  python3 swarm/M120/lane/certcheck.py ../out/M120/$1 $2; echo "certcheck exit $?"
done 2>&1 | tee ../out/M120/REFCHK1/refchk.log
```

Expected: for each file its sha256 as logged by the job (ILINE7 9e6054b8.., MODELCERT d3df0f38..), the system's
sha256 (7158d21d.., 48762baa..), then a line `REFCHECK OK: DEN * (<target>) = sum_j C_j F_j exactly (fmpz_mpoly) ..`
with exit 0, and `CERTIFICATE OK ..` with exit 0. Memory: about three times the file (the ILINE7 file is about
0.6 GB). What each answer means:
- `REFCHECK OK` and `CERTIFICATE OK`: the ILINE7 line and MODELCERT are ACCEPTED as exact identities
  (`swarm/M120/REVIEW.md`, verdicts 6 and 9).
- `REFCHECK FAILED` with `CERTIFICATE OK` (or the reverse): one of the two checkers is wrong; the result stays at
  "accepted in outline" until the disagreement is understood (a referee compares the two on this file).
- a sha256 that differs from the logged one: the file changed after the job; the result is not checked.
Later certificates of M120's pending jobs (LUCERT19, LUCERT20B, CERT21B, ILINE6, UNIVCERT7): the same two commands on
the file and the system that `result.md`, Section 6, names; a degree-21 universal certificate may need about 3 times
its size in memory (up to several hundred GB).
