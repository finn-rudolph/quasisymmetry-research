Last updated 2026-11-27 18:55 by the batched short referee of R12 (Claude Opus 5.5)

# Review of X43

The lane X43 is paused and unrefereed; its referee adds its own sections here. This file holds only the short
referee of X43's prior-art check.

## Check

Batched short referee (`rules/ORCH.md`, "A lane's life" 2) of `PRIOR_ART.md` and its first test (`prior/`), with M93,
M107, M108 and M109; 27 Nov 18:30-18:48 on cores 0-3 (under M93's ID). X43 is paused: nothing of X43 was written
but this file; the reruns read X43's inputs, copied them to a scratch directory outside the repository and wrote
there, so no referee script or log is in git (the commands and outputs are below). No Stacks citations in the files.

### Verdicts

1. **Stratum (n) of M83's skeleton is void on the region R = {h0 g0 (8h0 + g0) != 0} mod 65521 and 65519** ((n1): the
   23 chart-N stage-10 rows on nr2 = 0, (h0, g0) unknowns, guard zg h0 g0 (8h0 + g0) - 1, `[1]`). `gen43.py n1` builds
   M83's `work/n1_plane.py` system (same rows, same guard; read line by line); the Kummer weights keep `[1]`
   (7ec0b7a5). Rerun at 65521: input regenerated from `swarm/M83/scratch/plane_N10.ms` (sha256 ea0af13d) with weights
   (a2v, a3v, s1v, nr3, zg) = (4, 8, 2, 4, 4), sha256 d3c7500b = the check's k2 g4 file; msolve `[1]` with `-l 44`
   (8.5 s) and exact `-g 2` (8.6 s); **second engine**: Groebner.jl (deterministic F4 over GF(65521), the file read as
   text, no qslib, no msolve) `[1]` in 52 s. Singular `std` (dp) unfinished at 600 s (0.65 GB). 65519 not rerun (the
   check's `-l 44`; X43's lane reran both primes with exact linear algebra, `swarm/X43/n1.txt`, internal).
   **CLAIM, two engines at 65521**, one at 65519.
2. **a3vwt's (T1f) with D = 1 on all of R mod 65521** (J_2 = I + tau^2 + guard with (h0, g0) ring variables, tau in
   J_2). Rerun of `a3vwt_plane_g1.ms` (sha256 a90f4ea3): msolve 407 elements, 64 s, 1.7 GB, Singular `reduce(tau)` = 0;
   **second engine**: Groebner.jl, 407 elements, normal form of tau zero, 163 s. **CLAIM (mod p), two engines.**
3. **utP on g0 = 6 at zg^4: D(t) = 1 for theta = T U** (`cert43.py`). Rerun of `utP_g6line_g4.ms` (sha256 12acef75):
   752 elements in 17 s at 0.82 GB, D of degree 0, `reduce(D T U, G)` = 0. **CLAIM** (one basis engine, Singular for
   the reduction). The certificate's reading through Lemma C' with the input's localisation rows is right.
4. **Cost table of the guard weight** (Sec. 4.2-4.4: neutral on easy families, decisive for X2 and utP, vtP and
   nr2wt at order 4 unfinished at 3 GB). **Measurements**, consistent with K70; timings reproduced for (n1) and utP.
5. **Bs over F_p(h0, g0)** (16 elements, vdim 20). **CLAIM**, not rerun.
6. **The E_A route moves the wall** (Sec. 2.2). **Accepted in outline** (K88, 634ee970).
7. **Price, odds (15-20 % for R, about 10 % for f55883cb) and the recommendation** (a gated phase-1 Astra lane).
   **Heuristic; the recommendation was sound** and followed (X43, paused since 27 Nov 06:34).

### Errors and overstatements

1. Sec. 2.1: (T2f) of every order-1 wt-unit on the plane "follows from the line's (T2f) by a flat base change"; the
   text says the lemma is unwritten. It is a proposal, not a result. Minor.
No error found in the measurements checked.

### Graph changes

- 80ed3538 "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0": a note on the plane's one-prime route (verdicts 1, 2).
  Status unchanged. `swarm/sw facts check` passes.

### Knowledge changes

- `attempts.md`, (ii-a) first target: new line for the check (X43's lane results stay out until its referee).
- K84 (`methods.md`): Scope gains the plane's mod-p probes (verdicts 1-3).
- `review_log.md`: section "Batched short referee (R12)".

### Ideas

R12 I65 (being tried by X43): state names this section.

### Commands (scratch directory S outside the repository)

    swarm/sw run M93 swarm/X43/prior/gen43.py n1 swarm/M83/scratch/plane_N10.ms $S/n1_k2g4.ms --w a2v=4,a3v=8,s1v=2,nr3=4,zg=4
    swarm/sw run M93 swarm/X43/prior/run43.py $S/n1_k2g4.ms ref --mode g1 --linalg 44 --pairs 300 --threads 4  # and --mode g2
    swarm/sw run M93 $S/gb_unit.py gb_unit.jl $S/n1_k2g4.ms            # Groebner.jl: GBSIZE 1 UNIT true seconds 52.3
    swarm/sw run M93 swarm/X43/prior/run43.py $S/a3vwt_plane_g1.ms ref --mode g2 --threads 4; memb43.py ... tau
    swarm/sw run M93 $S/gb_unit.py gb_memb.jl $S/a3vwt_plane_g1.ms tau  # GBSIZE 407, MEMB tau true, 163.4 s
    swarm/sw run M93 swarm/X43/prior/run43.py $S/utP_g6line_g4.ms ref --mode g2 --threads 4; cert43.py ... 'T*U' 1
