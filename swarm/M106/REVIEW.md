Last updated 2026-11-26 22:02 by the referee of M106 (Claude Opus 5.5)

# M106 review: Route D for (AX0)(i) (prior-art check without a lane), batched with X44's check kappa_6 = 30 g'(x0)

A batched short referee (`rules/REFEREE.md`, the last paragraph of "Referee (when a lane has ended)"). The user decided
on 26 Nov that M106 launches no lane.

Refereed:
- **Item 1:** M106's `PRIOR_ART.md` (Sec. 0-11, with the checklist of Sec. 7), `MISSION.md`, the scripts (`gen106.py`,
  `run106.py`, `kumcheck106.py`, `ctl106.py`) and `runs/`.
- **Item 2:** X44's exact check of kappa_6 = 30 g'(x0): `rounds/R11/strategy/simple_zero.py`, its output
  `simple_zero.txt`, and `rounds/R11/STRATEGY.md` Sec. 5. Item 2 is verdict 10 below; there is no separate file.

Evidence words: `rules/COMMON.md`. Every computation went through `swarm/sw run M106` on cores 4-7, one heavy process
at a time, at most 5 GB. My scripts and logs are in `review/`; the log of all reruns is `review/ref_rerun106.txt`.

**Provenance (M106's caveat 1).** The decisive runs were redone on the committed tree, not on the shared one. HEAD
04ef1acd was exported with `git archive` into a scratch directory (qslib, every `swarm/**/*.py`, M48, M106, M104), and
every script was run from that copy. The wrappers `review/ref_wrap.py` and `ref_wrap_in.py` print the qslib each run
imported; every run printed the committed copy. M105's `qslib/msolve.py` changes (uncommitted then, committed since as ca0bb2f) played no part. Two runs used
no qslib at all apart from its linter.

**Summary.**
- **Item 1:** the check's answer stands. Its main result reproduces exactly on the committed qslib:
  - all four C10SYM inputs and all four weighted inputs, by hash;
  - chart AN `[1]` at both primes in 205-208 s and 4.07 GB, with F4 counts equal to M106's;
  - chart B `[1]` in 13 s.
- **Item 1, without qslib:** my own Kummer writer and msolve run directly also give `[1]` at both primes.
- **Item 1, the cover:** I reran the one stratum nobody had reproduced at 65519, the guard plane h = 0: `[1]`.
- **Item 1, grade:** CLAIM mod two primes, as M106 says. The cover argument and the weighting are ACCEPTED.
- **Item 2:** ACCEPTED (exact over Q). I re-derived it by a second route that shares no code with X44's script: M65's
  Q-lift of M40's map and full 3D arithmetic. The result is the same polynomial.
- **Overstatements:** Errors 1-4, all minor.

## Verdicts

1. **The inputs** (`PRIOR_ART.md` Sec. 4; `gen106.py`). M48's model-J core is rebuilt from git with j48 imported
   read-only. It has no non-monomial pivots, its guards are g1, h, s, and all four three-parameter inputs are
   byte-identical to C10SYM's. **ACCEPTED** (a construction, exact mod p; it rests on M48 verdicts 1-2, ACCEPTED).
   - **Regenerated** from the committed tree, without M48's cache, at both primes (24 s each):
     - 17 polynomials, guards `['g1', 'h', 's']`, 0 non-monomial pivots;
     - E0 is equation 7 (170 terms), linear in k3v1, with monomial part h^3 g1;
     - Q is one factor at both primes, with degrees (k3v3 2, h 2, s 3, g1 1).
   - **Hashes:** AN 14e4d06d / 00e04aa1 and B 6b25c452 / 5250f2ec, equal to `swarm/M48/REVIEW.md` (Addendum
     2026-11-20, lines 227-230) and to `runs/inputs106.txt`.
   - **Read line by line:** `gen106.py` forms chart AN and chart B exactly as `swarm/M48/chart.py` does:
     - AN: the core plus the guard h s g1 Q;
     - B: E0 replaced by r0 = E0 - (dE0/dk3v1) k3v1, Q appended, guard h s g1.
     Specialisations (lines, planes, points) are taken from the finished symbolic chart, as K59 requires.

2. **The weighting** (Sec. 4, "Kummer files", "Soundness"). The unknowns (k3v1, k3v3, k4v4) go to powers (3, 2, 4),
   the guard zg0 to zg0^16, and the parameters keep weight 1. **ACCEPTED** (exact algebra, re-derived; 7ec0b7a5).
   - **The pullback, with guards.** Let phi substitute x -> x^w. Take a zero of the plain system over the algebraic
     closure, Rabinowitsch coordinate included (so h s g1 Q != 0 there). Taking w-th roots of its coordinates gives
     a zero of the weighted system. So weighted `[1]` implies plain `[1]`.
     - This holds in any characteristic: roots exist in an algebraically closed field.
     - The parameters are not substituted, so the statement is about the same (h, s, g1).
     - The guard row stays zg0^16 h s g1 Q - 1, which forces the same guard.
   - **The files.**
     - The committed qslib (run106.py from the archive) writes the four weighted files with M106's hashes: 937967b9,
       74aa4a84, 9c787f3e, 27a8fdd7.
     - `kumcheck106.py` (its own parser) confirms every one against its plain file: 66085-66094 terms.
     - Fault injection is detected: the same file checked at zg0 = 8 fails on the guard row.
     - My own writer, `review/ref_textkummer.py`, multiplies exponents token by token on the text, with no qslib and
       no parser. Its files equal qslib's as polynomials at both primes (kumcheck106 with all weights 1).
   - I did not rerun `prof104.py --rekummer`. My own writer replaces that check.

3. **Chart AN `[1]` at 65521 and 65519** (Sec. 0): (h, s, g1) symbolic, guard h s g1 Q, the weighting of verdict 2,
   msolve master `-g 2 -l 44 -m 300`, 4 threads. **CLAIM, two primes; reproduced twice per prime.**
   - **On the committed qslib** (run106.py):
     - 65521: 208.1 s wall, 627 CPU s, 4.07 GB, F4 degree 34, 1700 rounds, largest matrix 51074 x 92583;
     - 65519: 205.4 s, 619 s, 4.07 GB, degree 34, 1700 rounds, largest 51059 x 92568.
     The counts equal M106's (Sec. 0, `runs/first_test106.txt`).
   - **Without qslib's writer or runner** (`review/ref_direct.py`): my text-weighted files, linted by the committed
     qslib, given to `~/opt/msolve-master-ws/bin/msolve` directly (sha256 fec8226f..., the admitted build):
     - 65521: 211.3 s, 640 CPU s, 4.07 GB;
     - 65519: 205.9 s, 624 s, 4.07 GB.
   - Every answer file reads "length of basis: 1 element" and `[1]:`.
   - **What it means:** mod each prime, model J's stage-10 core has no zero over the algebraic closure with h s g1 Q
     != 0.
   - **For a higher grade:** characteristic 0. A second weighting of the volume (M106's optional twin, Sec. 7 item 2)
     would add a formulation, not a grade. I could not run it: g8 and g32 exceed this workstation's share.

4. **Chart B in the same weighting `[1]` in 13 s** (Sec. 0). **CLAIM, two primes; reproduced:** 12.8 s and 12.7 s,
   33 CPU s, 0.49 GB, F4 degree 31.
   - This is a second formulation of 43c16443 (the cluster's DRL runs took 46 min and 15 GB). It is the same engine,
     so it adds no grade.

5. **Positive controls mod 101** (Sec. 4, `ctl106.py`): M48's census hits (91, 1), (68, 8), (23, 5), with g1 an
   unknown. **Reproduced** on the committed tree, the weighted hashes included:
   - stage 9: plain vdim 1, weighted vdim 384 = 3 x 2 x 4 x 16;
   - stage 10: `[1]` in both forms.
   The controls show that the weighted path detects a zero and that the vdim identity holds. They test the path at
   points. They do not test the volume.
   - **A volume control I tried is unfinished, not a result.** The stage-9 chart AN with (h, s, g1) symbolic must be
     non-unit (stage 9 fails on a curve). At 2.6 GB it stopped in both forms: weighted after 67 s (degree 38), DRL
     after 216 s (degree 19). As K70 says, a curve control needs DRL and more memory than this workstation's share.

6. **`-l 44` at these primes** (Sec. 4; `rules/CLUSTER.md`). **ACCEPTED.**
   - 65521 and 65519 lie in (2^15, 2^16), where `-l 44` is not silently replaced (qslib README, "Reading the answer").
   - Probabilistic linear algebra can only miss reductions. Every element it outputs lies in the ideal, so a `[1]` is
     sound. A non-unit answer would not be, and none is used.
   - All four decisive answers are `[1]`. The controls ran with exact `-l 2`.

7. **The cover and the conclusion** (Sec. 0, Sec. 5). For p in {65521, 65519}, model J's stage-10 (AX0) system has
   no zero over the closure of F_p with s g1 != 0, for all (h, s, g1). **CLAIM, two primes. The cover argument is
   ACCEPTED.**
   - **The strata.**
     - Region h s g1 != 0. There the core is equivalent to the raw system (M48 verdict 1, ACCEPTED: monomial pivots,
       k8v1 a free fibre coordinate). Q depends on the unknown k3v3, so every jet over the region has Q != 0 (chart
       AN, verdict 3) or Q = 0. On Q = 0, E0 = r0, so chart B is exactly the core restricted to Q = 0 (43c16443, both
       primes; verdict 4). The cover needs only that both charts use the same E0 and the same Q, which the hashes
       show. It does not need Q to be irreducible.
     - Plane h = 0 with s g1 != 0: M48's native h = 0 core (guard s g1), M48 result #6 (d5c9a75c). M48's referee
       reproduced 65521. **I reproduced 65519** on the committed tree. Its pivots, guards, degrees and term counts
       are identical to M48's build (`swarm/M48/runs/h0_10_p65519.json`), and it gave `[1]` in 25.6 s at 389 MB
       (`review/ref_rerun106.txt` Sec. 5).
     - g1 = 0: outside (AX0), whose hypothesis is a simple zero. The double zero is (AX0_2), proved (946b76e8).
     - s = 0: the conclusion.
   - **Engines.**
     - On the whole domain: model J (one engine, msolve), and M40's model through M97 (ea4faafd's M97 entry).
       Verdict 10 makes M97's kappa_6 reading exact, so the only proviso left there is that the two models agree only
       on slices.
     - On slices: M48's model A legs and Singular (M48 verdict 7).
   - **For a higher grade:** characteristic 0 (verdict 8).

8. **What it gives Theorem A0, and the comparison with M97's route and Z_0** (Sec. 5). **Accepted in outline.**
   - (AX0)(ii) is exact over Q (ec5ecdc5). With this check, (AX0)(i) is a CLAIM at two primes on its whole domain in
     A0's own model. So Theorem A0 (881d8f5d) waits only on (AX0)(i) over Q.
   - Route D does not give Z_0 (98b7cf3a), which is a stage-9 statement in M40's model. It does not touch
     319e2825's open strata, which concern (AX)(i) jets at the wall g -> 0. It does not touch I82, I92 or
     characteristic 0.
   - On "two independent engines on its whole domain": Errors 3.

9. **The measurements and the guard-weight observations** (Sec. 4, 6, 8). **CLAIM** (single runs on one workstation;
   my reruns of the four decisive runs agree with M106's within 1 % in CPU time and 7 % in wall time). M106's table rows are consistent with
   `runs/results106.jsonl`. The readings:
   - The best guard weight on this volume was 16: g8 and g32 did not fit 4.8 GB.
   - On the generic plane g16 took 30 CPU s, against 79 for g8 and 113 for g4 (3.8x).
   - On the plane s = 1, g = 3 (the median unknown weight under (3, 2, 4)) took 29 CPU s against g8's 3: 10x.
   - Lines (1 s) could not rank g = 4-16.
   These go into K70 and U41.
   - The cost factors are a new data point against M88's: line -> generic plane 35x, generic plane -> volume 21x,
     against 60-90x and 400-1000x (Errors 1 on how they were measured). They go into U42 and K63.
   - "More than 4000x in core time" against C10SYM is a lower bound: C10SYM never finished.

10. **Item 2: X44's kappa_6 = 30 g'(x0)** (`rounds/R11/strategy/simple_zero.py`; STRATEGY.md Sec. 5). The claim: in
    M40's normal form k = b = 1, g = 0, g'(x0) = d_x W(0) / 2 = -4 (3 e3_0 - e3_2 + 2 (h - s) e3_3 + h^2 (h - s)) =
    kappa_6 / 30, exactly over Q, for all kernel coordinates. **ACCEPTED (exact over Q, relative to M40's model and
    its Q-lift; two routes).**
    - **X44's route, rerun** (21:36, 1.4 s; output identical to `simple_zero.txt`).
      - Levels 3 and 4 of the witness equations are solved over Q with qslib's JetSys, in M40's harmonic order.
        Ranks 10 and 13; all 9 free coordinates kept.
      - The four-jet satisfies every witness row exactly.
      - Its 84 coordinate polynomials through level 4 are identified with M40's native map, mod 65521 and 65519.
      - W is restricted to the symmetry line: W = F_x (c G_y - b G_z). I checked this restriction by hand (parity of
        chi under (y, z) -> -(y, z)).
      - The script compares with M94's kappa_6 formula, which it hard-codes. That formula is exact (68342c39,
        ACCEPTED relative to M56's Q-model), so the identity is exact relative to it.
    - **My route** (`review/ref_g1_x0q.py`, output `review/ref_g1_x0q.txt`, 0.2 s). It shares no code with X44's:
      - M65's Q-lift of M40's jet map (`swarm/M65/work/x0_Q.pkl`), not JetSys, and not X44's hand normal form;
      - chi completed by the harmonic extension;
      - B, F, G and W in full 3D truncated polynomial arithmetic over Q(e, h, g, s), not restricted to the line, with
        chi through degree 5. Degree 4 suffices, and the level-5 coordinates drop out, which the script checks.
    - **Results of my route:**
      - W(0) = 2 g exactly, so g = 0 is precisely the wall W(x0) = 0. This makes "g'(x0) := d_x W(0) / 2" the
        natural convention, and it is M94's referee's convention.
      - d_x W(0) at g = 0 equals X44's polynomial term by term; 30 g'(x0) - kappa_6 = 0 over Q, with all kernel
        coordinates free.
      - With g symbolic, d_x W(0) = -2 (12 e3_0 - 4 e3_2 + 8 (h - s) e3_3 + 4 h^2 (h - s) - 6 e3_3 g + 3 h g^2 - 11
        h^2 g + 4 h s g - 8 g). This is recorded for the g -> 0 edge work (I83, I98); nothing here uses it.
    - **What it settles.** At g = 0, kappa_6 != 0 is exactly W'(x0) != 0, (AX0)'s simple-zero hypothesis. So the
      kappa_6 proviso of ea4faafd's M97 entry and of 98b7cf3a is removed at the exact level. The comparison of M40's
      model with model J beyond slices is still open (verdict 7). Transport to higher stages and torsion at chart
      boundaries are not claimed by X44 or by me.

## Errors and overstatements

1. `PRIOR_ART.md` Sec. 6, "The factors on this system (CPU, (3,2,4) g16)": the line's "0.3 s" is wall time; its CPU
   time is rounded to 0. "Line -> generic plane about 35x" is wall over wall (10.5 s / 0.3 s); in CPU the plane took
   30 s. "Plane -> volume 21x" is CPU over CPU. The direction of the comparison with M88 holds either way. Minor.
2. Sec. 7 item 4, "Check that the h = 0 run (M48 #6) and the charts' E0 and Q are the ones this check used: they are,
   by the hashes above". The hashes cover charts AN and B only. M106 did not touch the h = 0 run, and M48 recorded no
   hash of its 65519 input (its run file is abridged). My rebuild and rerun close this (verdict 7). Minor.
3. Sec. 5, "the decisive statement has two independent engines on its whole domain at both primes": these are two
   models of the stratum, model J and M40's model. Their identification is checked on slices (h-lines mod 65521, 14
   points mod 101), so M40's route is a cross-check (`checked_by`), not a second proof of the model-J statement. That
   is how the graph entry records it. Minor.
4. `rounds/R11/STRATEGY.md` Sec. 5, "the field definition gives g'(x0) = d_x W(0)/2". That is a convention, the one
   M94's referee used. What the field definition gives is W(x0) = 2 g (verdict 10). Only the proportionality matters
   for kappa_6 != 0 <=> a simple zero. Sec. 1 (A0, line 53) still describes model J's chart AN as missing: overtaken
   by this check (the orchestrator's file). Minor.
No error affects a conclusion.

## Graph changes

- **New fact ec049f39, "(AX0)(i), chart Q != 0, all (h, s, g_1)"** (finite statement, part of ea4faafd, beside
  43c16443; added to `layout.toml`). Evidence: CLAIM at 65521 and 65519 (verdict 3), depends on M48's core, the Kummer
  substitution 7ec0b7a5 and msolve.
- **ea4faafd "(AX0)(i)":**
  - a new evidence entry: CLAIM at two primes in model J, for all (h, s, g1) with s g1 != 0 (verdicts 3, 4, 7);
    depends on ec049f39, 43c16443 and d5c9a75c; checked by M40's engine (M97's route);
  - the M97 entry: "(68342c39, numerical)" changed to exact (verdict 10);
  - Missing: "Over Q.", plus the one comparison still open (model J against M40's model beyond slices);
  - the body note rewritten.
  - Status stays open: two primes are a CLAIM.
- **68342c39 "Shear chain of M40's stage-9 model at g = 0 (M94)":** the note of its evidence entry now says that
  kappa_6 = 30 g'(x0) = 15 d_x W(0) at g = 0 is exact over Q (verdict 10), not numerical; a body note gives X44's and
  my files. The statement is unchanged: the identity was never part of it.
- **Notes:**
  - 67940337 "(AX0)": (i) is decided mod two primes on its whole domain (ea4faafd), (ii) is exact, so Theorem A0
    waits only on (i) over Q.
  - 98b7cf3a "Z_0": (AX0)(i) no longer needs Z_0 mod p (model J decides it directly); Z_0 is still what 319e2825
    and I92 need; the kappa_6 proviso is exact.
  - 319e2825: M106 touches none of its open strata.
- `swarm/sw facts check` passes.

## Knowledge changes

- **K18** (`methods.md`) and its index line: M48's chart AN, undecided in DRL, was decided weighted on the workstation
  in 3.5 min per prime.
- **K59** (`methods.md`) and its index line: Scope: the full charts in the weighted form (B 13 s / 0.5 GB, AN 3.5 min /
  4.1 GB, 4 cores).
- **K63** (`mathematics.md`) and its index line: C10SYM's chart AN moved from "undecided" to "decided weighted"; the
  factors per parameter direction depend on the system (35x and 21x here against M88's 60-90x and 400-1000x).
- **K70** (`methods.md`) and its index line: the guard weight on M106's volume (g = 16 best; the median rule's g = 3
  and the default g = 4 both slower on its planes); Scope: three parameters, (AX0)(i)'s volume.
- **`attempts.md`**, section (AX0)(i): new lines for M106 and this referee; the "not rerun" clause of M97's line
  closed.
- **`review_log.md`**: a section for this review.
- I did not point K70 to the new rule (`rules/CLUSTER.md`, "Weights"): the orchestrator's working memory reserves that
  edit for after this review.

## Ideas and unexplained observations

- **I96** (Route D for (AX0)(i)): set to "worked mod p (M106's prior-art check, no lane)". Not to be carried over.
- **New entry I101**, "(AX0)(i) over Q" (`PRIOR_ART.md` Sec. 9): Theorem A0's only gap. The three-parameter unit is
  the smallest in the project, so it is the natural first test-bed for I67's lift. First test: a census of the
  weighted volume at about 20 primes in (2^15, 2^16), about 1.5 h locally (evidence of no p-torsion only).
- **U41** (where the guard weight helps): one more case where lines cannot rank g while the plane does (3-4x), and
  where the best g was heavier than K70's default.
- **U42** (the third direction's price): M106's factors, 35x and 21x, far below M88's. So the factors depend on the
  system.

## Open ends

- (AX0)(i) over Q (I101): the only input Theorem A0 still lacks.
- Optional: a second weighting of the volume (zg0^8) on the cluster, with M106's hashes (Sec. 7 item 2). It would
  give a second formulation, not a higher grade. Not needed.
- Optional: the non-unit control at volume size (the stage-9 chart AN) needs DRL and more than 2.6 GB (verdict 5).
- The comparison of model J with M40's model beyond slices: a dictionary of the stage-10 jets of the two exporters.
  It would turn M97's route into an independent proof of the same statement mod p.

## Usage

Workstation, cores 4-7, 21:26-22:03 (about 37 min). About 3100 CPU s (0.9 core-h): four volume runs at 4.07 GB
(about 2500 CPU s), the rest under 0.5 GB apart from two unfinished controls at 2.6 GB. No cluster job.
