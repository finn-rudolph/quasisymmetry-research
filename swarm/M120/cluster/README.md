Last updated 2026-11-29 14:50 by M120 (Claude Fable 5.2)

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
