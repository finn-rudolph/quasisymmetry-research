Last updated 2026-11-29 09:45 by M120 (Claude Fable 5.2)

# M120 cluster requests

All commands run from the repository root of a checkout at the commit that contains this file. They need python3
(>= 3.10, standard library only) and Singular on PATH (conda env `qs`); no msolve, no FLINT. The 29 equations are
read from `swarm/M120/lane/raw29.json` (the output of the astra-AX exporter `swarm/M112/astra/verify.py`, sha256
pinned in `lane/sysgen.py`), so the jobs do not rebuild them.

What the chain proves is written at the top of `swarm/M120/lane/exact_chain.py`: every round is checked in exact
rational arithmetic (Singular, characteristic 0); the modular bases only propose the candidate. A run proves its
statement only if its last line is `RESULT: 1 lies in J_...`. Any other end (a time-out, a memory stop, `verification
failed`, `the chain stops without 1`) is not a result. A stopped run can be continued with `--start <round>` in the
same work directory (the generators of each round are kept as `round<l>.gens`).

## H0CHAIN

Priority: high. The exact (ii-a) first target on h0 = 0, for every g0 != 0, at stage 15: part (a) of the brief.

```bash
mkdir -p ../out/M120/H0CHAIN && python3 swarm/M120/lane/exact_chain.py 0:1 13 ../out/M120/H0CHAIN/work --sat k,s,r2 --jobs 30 --mem 340 --timeout 160000 2>&1 | tee ../out/M120/H0CHAIN/h0chain.log
```

Resources: 32 cores, 380 GB, 48 h. Mod p preview on the workstation (`lane/chain_modp.py 0:1 13 --sat k,s,r2`): 1
after 4 rounds, bases of 470, 1540, 1998 and 1317 elements, 2 to 90 s per prime and round. Expected here: 150-400
primes per round (coefficients of 1400 bits at D = 12), so minutes per round for the modular part on 30 cores; the
exact verification is one Singular process per round and is the unknown (47 s for 255 elements at D = 12; hours are
possible for 2000 elements).

Expected last line: `RESULT: 1 lies in J_4: the chain ends at round 3 (every round verified over Q)`. Meaning: a
power of kappa s r2 lies in the homogeneous ideal of the 29 selected stage-15 equations on the line b = 0; hence
nr2 = 0 for every chi in J_15(0, g0, 0), every complex g0 != 0. Exact, one engine (Singular), relative to the
exporter.
`the chain stops without 1 at D = 13`: the preview's prime was unlucky or the bound is too small; rerun with 14.

## UNIVPREVIEW

Priority: high, cheap. Does the chain of the universal ideal (b and g unknowns: the whole plane at once) reach 1, and
at which degree bound? Mod one prime each (a CLAIM); it prices UNIVCHAIN.

```bash
mkdir -p ../out/M120/UNIVPREVIEW && for D in 13 14; do for P in 2147483647 2147483629; do python3 swarm/M120/lane/chain_modp.py univ $D --sat k,g,r2 --prime $P --mem 80 --timeout 80000 > ../out/M120/UNIVPREVIEW/univ_D${D}_p$P.txt 2>&1 & done; done; wait; tail -n 30 ../out/M120/UNIVPREVIEW/*.txt
```

Resources: 4 cores, 380 GB, 24 h (four Singular processes, each capped at 80 GB by the script). On the workstation
D = 13 reached round 2 (bases 712, 1846, ... elements) before the 2.5 GB cap.
Each file ends with `FINAL unit=1 rounds=N` (mod that prime, r2 vanishes on every zero of the 29 equations with
kappa g != 0, over every (b, g): the first target on the whole plane, a CLAIM) or `FINAL unit=0` (the chain stops at
this degree bound: use the next one).

## UNIVCHAIN

Priority: high; the decisive run: parts (a) and (b) of the brief in one certificate.

```bash
mkdir -p ../out/M120/UNIVCHAIN && python3 swarm/M120/lane/exact_chain.py univ 13 ../out/M120/UNIVCHAIN/work --sat k,g,r2 --jobs 30 --mem 340 --timeout 160000 2>&1 | tee ../out/M120/UNIVCHAIN/univchain.log
```

Resources: 32 cores, 380 GB (more if a node has it), 48 h. If UNIVPREVIEW says `unit=0` at D = 13 and `unit=1` at
D = 14, replace 13 by 14.
Expected last line: `RESULT: 1 lies in J_...`. Meaning: (kappa g r2)^N lies in the weighted-homogeneous ideal of the
29 selected stage-15 equations in Q[kappa, b, g, unknowns]; hence nr2 = 0 for every chi in J_15(h0, g0, 0), for every
complex (h0, g0) with g0 != 0: the (ii-a) first target at stage 15 at every parameter point, with no exceptional set.
Exact, one engine, relative to the exporter. Unknown price: the bases are larger than on the line (2481 elements at
round 2 mod p) and so are the coefficients. If a round's verification does not fit 48 h, the result is the list of
verified rounds (they stay valid); say so and I split the Buchberger check over processes.
