Last updated 2026-11-23 10:30 by the referee of M76 (Claude Opus 5.5)

# Referee report: M76 (Claude, Opus): the v_s0 = 0 half of J11 exactly: the five lines, then the chart's exceptional set (I50, I49)

Computational lane, stopped at its checkpoint (`result.md` with "Next steps"). Read: `MISSION.md`, `PRIOR_ART.md`,
`result.md`, `NOTES.md`, `theorem.md` (all, line by line), the bulletin lines 111-121 of `rounds/R10/BULLETIN.md`, the
scripts the results rest on (`m76lib.py`, `replay.py`, `uelim.py`, `rootcheck.py`, `chart2_elim.py`, `combine2.py`,
`sing_quot.py`, `chart_elim.py`, `chart_mac_test.py`), in outline `fmeasure.py`, `minors_p.py`, `uelim2.py`,
`uelim3.py`, and the logs in `runs/`; for the footing `swarm/M75/theorem.md`, `swarm/M75/REVIEW.md`,
`swarm/X41/REVIEW.md` Verdicts 1-2, `swarm/X41/guard_reductions.md`; facts 5dcb6653, f835a25f, b1f6d4ba, a43ac028,
812095de; knowledge K75, K77, K78; `swarm/M76/cluster/README.md` and the M76/CHARTELIM row of `rounds/R10/JOBS.md`.

Referee runs (cores 4-7, 3 GB per process, one at 6 GB; the lane's scripts on a scratch copy of `swarm/M76`,
`swarm/M75` and X41's data files with their recorded sha256; own scripts and logs in `review/`):
- `replay.py` (all five lines): output identical to `runs/replay.txt`, 6.8 s, 140 MB (`review/rerun_lines.txt`).
- `uelim.py <line> 2 0,1,2,3` (g_m16 also seeds 101, 102; hzero at K = 1 and 2): every elimination ends in e_u, the
  common factors are the lane's; all six factor files are byte-identical to the sha256 in `runs/SHA256.txt`; 239 s
  (g_m16 with the two random-among-all seeds), 21-32 s (g_m8, g_2, g_8), 5 s and 10 s (hzero)
  (`review/rerun_lines.txt`).
- `rootcheck.py` at the 14 common factors: all pass with the lane's ranks (95, 96, 108, 95, 91), 0.3-2.4 s each
  (`review/rootchecks.txt`, first part).
- Independent engine for the root checks, `review/indep_rootcheck_sing.py` (own sympy construction of N from X41's
  residual rows; Singular over the number field Q[a]/(f), not a regular representation): all 14 factors pass with the
  same ranks, 0.1-0.3 s each; negative controls at K = 0, 1 fail as they must (`review/rootchecks.txt`, second part).
- Independent elimination, `review/indep_lines.py` (own parser of X41's residual rows, own Macaulay rows, own
  fraction-free elimination over Z[tau] with PER-ROW factor sets, a different column order (all non-target columns
  mixed) and pivot rule (sparsest row; seeds >= 10 random among the three best), every division asserted exact):
  every final row is a constant times e_u; the factors common to all of the referee's orders are none on g0 = -16h0
  (3 orders), -8h0 and 8h0 (6 orders), 18 tau^2 + 1 on g0 = 2h0 (ni2, ni3, s1v; none for s2v; 6 orders) and
  3 tau^2 - 4 on h0 = 0 (K = 2, 6 orders); both pass the Singular root check (`review/indep_lines.txt`,
  `review/indep_lines_more.txt`, `review/indep_rootcheck_own.txt`; 9-186 s per line).
- `review/tail_check.py` (3 s): the h0 = 0 tail identity on all 87 rows of qexp's J with own code; control -7 fails in 4
  rows; ni8 occurs only in the pivot rows of nr8 and s7v, in no residual row (`review/tail_check.txt`).
- `sing_quot.py` mod p (claim (c)): reproduced at 65521 and, new, at 32003: pure powers of tau on all five lines at
  K = 2 (`review/sing_quot_rerun.txt`). Over Q on h0 = 0 at K = 2: no answer (a first run under ulimit -v 3 GB hit
  K31's Singular pitfall, "no more memory" at 285 MB after 163 s; a second at 6 GB timed out at 1500 s, 1.0 GB;
  `review/sing_quot_Q_hzero.txt`).
- Chart: `chart2_elim.py 2 0,1,2,3` (655 s, 255 MB): factor sets and flags identical to the lane's files for all 12
  (seed, target) runs; `uelim.py` on r = 3, z = 24 - 7r, the conic and r = -4 (factor files byte-identical) and
  `rootcheck.py` at their 18 non-unit common factors (all pass); the further lines r = 1, 4, 5, 40, -6, 4/5, 20/3
  (`review/rerun_chart.txt`). Common factors of all eight orders recomputed by a GCD test
  (`review/chart_common_gcd.py`; `review/chart_common_gcd.txt`). Independent derivation `review/indep_chart.py` (own
  Macaulay rows from M75's N, own elimination with per-row factor sets, another pivot rule and column order, GCD
  test; three orders, 904 s): `review/indep_chart.txt`; on the three lines it leaves, `review/indep_lines.py
  chart:<r0>` (six orders each, 62-72 s): `review/indep_chartlines.txt`.
- `chart_mac_test.py r 6 3` (the cluster request's Macaulay degrees, mod 65521 at a random r): (KZ, KA) = (6, 3) is
  the first pair at which all three e_U lie in the row space (1428 x 5220, rank 975), 24 s
  (`review/chart_mac_test.txt`).

Summary. **Part A is ACCEPTED (exact, relative to qexp)**: for every tau != 0 and every background the v_s0 = 0 half of
J11 is injective on g0/h0 = -16, -8, 2, 8, and on h0 = 0 its kernel is the span of the tail. Everything reproduces
byte for byte, and an independent derivation (own construction, own elimination with other pivot orders, Singular over
number fields for the root checks) reaches the same conclusion with different exceptional candidates. The footing is
qexp's J alone: the lane's replay of X41's five line reductions reproduces. **Theorem B** (the chart part is exact off
a finite set F of (r, z), F not located) is **ACCEPTED (exact, relative to qexp and X41's chart reduction)**: the
reruns reproduce, and the referee's own eliminations (another pivot rule) leave only the lines r = 3, -4, 4/5, on
which the referee's one-parameter runs leave nothing, so the finiteness is re-derived independently. The Singular
quotient mod p (claim (c)) is CLAIM, reproduced and extended to a third prime. New facts eae5508f (the lines) and
b10530d6 (the chart off F); f835a25f superseded. 5dcb6653 is now exact everywhere except at the finitely many chart
points of F, where it stays CLAIM (two primes, M75/LEAVES).

## Verdicts

1. **Footing: X41's five line reductions replayed from qexp's J** (`theorem.md` Sec. 4, `replay.py`,
   `runs/replay.txt`): on each line (h0, g0) = (tau, c tau), c = -16, -8, 2, 8, and (0, tau), the 17-18 recorded pivots
   are single monomials c tau^k in their columns (asserted), every pivot row and the set of residual rows equal X41's
   after normalisation by a rational and a power of tau (49, 51, 55, 51, 46 rows); with the equivalence argument of
   `swarm/X41/guard_reductions.md` (unit multipliers on the punctured line, pivot rows kept, reverse reconstruction) the
   v_s0 = 0 system on each punctured line is M(tau, a) u = 0 plus the pivot rows. **ACCEPTED (exact, relative to
   qexp).** Read line by line: own loader of the raw J (all 22 columns, s0 kept), row update c tau^k R - d P, canonical
   comparison; only the pivot sequence (normal, row label) is taken from X41. Rerun identical (6.8 s). Referee checks:
   the 87 row labels of J are distinct (the replay keys rows by label, so no row is lost); the columns of J split
   exactly into s0, X41's pivots, the active normals and, on h0 = 0, ni8 (`review/indep_lines.txt`, header lines);
   the tail identity J11|_(h0=0) (-8 e_s7 + e_ni8) = 0 on all 87 rows, with a failing control, and ni8 occurs only in
   the pivot rows of nr8 and s7v (`review/tail_check.txt`). This upgrades X41's line reductions (read "in logic only",
   `swarm/M75/REVIEW.md` verdict 4 (c), 5 (a)) to exact relative to qexp's J; the a8 column that X41's writer drops
   occurs in no residual row (the replayed rows equal X41's).

2. **Lemmas 1-4 and Prop. 1 on a line** (`theorem.md` Secs. 0-1). **ACCEPTED (proved).** Lemma 1: the identity
   c(tau) e_(0,u) = sum q_ik(tau) a2^k row_i holds coordinatewise in Q[tau][a2]^#Y; the evaluation (e, k) -> a2_0^e e_k
   is linear and sends e_(0,u) to e_u, so dividing by c(tau0) gives e_u in the row space of N(tau0, a2_0). Lemma 2
   (K77's Lemma over Z[tau]): the multiplier of a rho - b pi is c1 c2 whatever a, b are; tau-power divisions are not
   recorded, which is right only on the punctured line (the Theorem says so). Lemma 3: an algebraic number has one
   minimal polynomial, so common roots of products of irreducibles sit on common irreducibles. Lemma 4: correct; note
   that `rootcheck.py` uses the ROWS of p(C_f) (block row a of an F-row x is (coord_a(x_j tau^b))_(j,b)), which is the
   transpose of the convention in the proof; the conclusion holds for it too: the Q-row space of the block rows of x is
   Phi(F x) for the injective Q-linear map Phi(z) = (lambda(z_j tau^b))_(j,b), lambda = any nonzero functional (trace
   form), and the span of e_c (x) I_d is Phi(F e_c); the proof's parenthesis "both are regular representations in
   suitable bases" covers this. Prop. 1 transfers verbatim from `swarm/M75/theorem.md` (ACCEPTED there, verdict 2).

3. **Part A, Theorem (the five lines)** (`theorem.md` Sec. 2): for every tau0 != 0 and every background a,
   (i) on g0 = c h0, c in {-16, -8, 2, 8}, J11(tau0, c tau0, a) restricted to v_s0 = 0 is injective; (ii) on h0 = 0 the
   kernel of J11(0, tau0, a) on v_s0 = 0 is exactly the span of the tail -8 e_s7 + e_ni8. **ACCEPTED (exact, relative to
   qexp).** Evidence: (a) eliminations `uelim.py` (K = 2; K = 1 and 2 on h0 = 0), every last pivot row asserted to be a
   nonzero constant times e_(0,u), factors compared after FLINT's primitive normalisation; common factors 1, 3, 6, 1
   on the guard lines and none common to the eight h0 = 0 runs; (b) the 14 common factors (degree <= 2) by Lemma 4,
   all pass at the generic ranks. Rerun: identical, factor files byte-identical (`review/rerun_lines.txt`,
   `review/rootchecks.txt`). Code read: `clean` divides by the gcd of the row (exact) and records its non-tau
   irreducible factors; the multiplier bookkeeping is global (every content of the run), which is conservative;
   targets are the zero-mu keys, one per active normal on every line (3, 3, 4, 3, 2). Independent re-derivation (the
   decisive cross-check, rules/COMMON.md): own construction of N (sympy; same 49/51/55/51/46 rows and 29/29/36/29/28
   Y-columns as `m76lib.load_line`), own elimination with per-row factor sets, other column orders and another pivot
   rule: on g0 = -16h0, -8h0, 8h0 no factor is common to the referee's orders at all (so no root check is needed
   there); on g0 = 2h0 only 18 tau^2 + 1 (X41's recorded s2v coefficient in row T[2,1,0]) for ni2, ni3, s1v; on
   h0 = 0 (K = 2) only 3 tau^2 - 4; both pass in Singular over the number field (rank 108, 91), as do the lane's 14
   factors (`review/indep_lines*.txt`, `review/indep_rootcheck_own.txt`, `review/rootchecks.txt`). The two derivations
   share only qexp's J (through X41's residual rows, which the replay ties to it), python-flint's polynomial arithmetic,
   and M75's Prop. 1. Step (0) of Sec. 0 (u = 0 forces the pivot normals to vanish, on h0 = 0 up to v_ni8): the pivot
   rows are triangular with unit pivots (replay), and the tail lies in the kernel (exact), so (ii) is "exactly the
   span". Scope: first order along L, stage <= 11, the edge s0 = 0; nothing about a point of D_ell.

4. **Theorem B (the chart off a finite set F)** (`theorem.md` Sec. 5): there is a finite set F of chart points (r, z)
   such that for every (h0, g0) with D != 0 and (g0/h0, 1/h0^2) not in F and every background a, J11(h0, g0, a)
   restricted to v_s0 = 0 is injective. **ACCEPTED (exact, relative to qexp and X41's chart reduction).** Read line by
   line. Lemma 2' (per-row factor sets): if c1 rho, c2 pi lie in the module, so does c1 c2 (a rho - b pi), and rho = g
   rho' gives (c g) rho'; right. Lemma 1 holds over Q[r, z]. Step (c): two-variable polynomials without a common factor
   have finitely many common zeros (a curve component V(g), g irreducible, would give g | every c_s' by the
   Nullstellensatz), and an irreducible dividing every c_s' is, by unique factorisation, common to all C_s; the chart
   units are excluded by definition. Footing: M75's scaled N from X41's chart reduction (ACCEPTED, M75 REVIEW verdict 1;
   rebuilt independently by M75's referee). Code read (`chart2_elim.py`): phase 1 eliminates every non-target column,
   phase 2 per target, the final row is asserted to be const * e_U, its per-row set is recorded; every division is exact
   (python-flint's fmpz_mpoly division raises when it is not, which the referee's own script hit once with a wrong early
   break: a silent inexact division cannot occur); factors are FLINT's primitive factors with the sign fixed, so string
   comparison is canonical. Rerun: seeds 0-3 identical to the lane's for all 12 (seed, target) runs; with the lane's
   seeds 4-7 (recorded sha256) the factors common to all eight orders, recomputed by a GCD test instead of strings, are
   r - 3, 7r + z - 24 and 18r^2 - 30r - z + 16 for each of U1, U2, U3 (`review/chart_common_gcd.txt`, 1258 s). The three
   curves: one-parameter eliminations rerun (factor files byte-identical) and all 18 root checks pass
   (`review/rerun_chart.txt`). Independent derivation (the decisive cross-check): the referee's `indep_chart.py` (own
   Macaulay rows from M75's N, own elimination, another pivot rule, GCD test) ends in const * e_U for every U_m in three
   orders, whose factor sets share exactly r - 3, r + 4 and 5r - 4, three lines and neither 7r + z - 24 nor the conic
   (`review/indep_chart.txt`, 904 s); on each of these lines the referee's one-parameter eliminations (six orders each)
   leave no common factor at all (`review/indep_chartlines.txt`). So the referee's code alone also gives injectivity off
   a finite set. What is missing: F is not located; the statement 5dcb6653 is CLAIM there (two primes). The theorem's
   set F depends on the orders; any finite F will do for the statement.

5. **Chart curves and lines decided exactly by the one-parameter method** (`runs/uelim_chartcands.txt`,
   `runs/uelim_cylinders.txt`, `runs/uelim_chartlines*.txt`, `runs/rootcheck_chart*.txt`,
   `runs/rootcheck_cylinders.txt`): at every chart point of r = 3, of z = 24 - 7r, of the conic z = 18r^2 - 30r + 16
   (M75's cylinder) and of the lines r = -4 (M75's other cylinder), 1, 4, 5, 40, -6, 4/5, 20/3, and every A2, the
   hypothesis of Prop. 1 holds. **ACCEPTED (exact, relative to qexp and X41's chart reduction).** Same method and
   scripts as verdict 3, on M75's N with r = r0 (`load_chart_line`) or z = P(r) (`load_chart_curve`); the chart unit
   z (resp. r) is not recorded, and the common factors that are units or z = 0 (r + 8, r - 2, 7r - 24 and
   9r^2 - 15r + 8 on the curves) are rightly set aside. Rerun: r = 3, both curves, r = -4 (factor files byte-identical,
   18 root checks pass) and r = 1, 4, 5, 40, -6, 4/5, 20/3 (factor files byte-identical where the lane recorded a hash,
   the same common factors on 4/5 and 20/3, all 19 root checks pass; `review/rerun_chart.txt`); r = 3, -4, 4/5
   independently by the referee's eliminations (verdict 4). Note (Errors 1): these lines may contain points of F; what
   is proved is that none of their points can fail.

6. **Second engine mod p (claim (c))** (`theorem.md` Sec. 3, `sing_quot.py`, `runs/sing_quot_modp.txt`): Singular's
   quotient(Mac_2, gen(e_(0,u))) over F_p[tau] is a pure power of tau (t^8-t^10; t^5 on h0 = 0) for every target on all
   five lines at p = 65521, 65519; at K = 1 on h0 = 0 it has degree 66 with non-tau factors. **CLAIM (mod p,
   reproduced; a third prime added).** Rerun at 65521 identical, new at 32003 the same powers
   (`review/sing_quot_rerun.txt`, 0.1-0.5 s each). Reading: Singular's `quotient(module, module)` is
   {f : f e_c in M}, a principal ideal of F_p[t]; a power of t means no exceptional tau != 0 mod p at this K. Mod p it
   says nothing for Q by itself (finitely many bad primes), so it corroborates verdict 3 and is not part of its proof;
   it also indicates that the lane's common factors (and the referee's 18 tau^2 + 1, 3 tau^2 - 4) are artefacts of the
   pivot orders, not of the module. Over Q: the referee's exact run on h0 = 0 (K = 2, the smallest line) gave no answer
   in 1500 s at 1.0 GB (`review/sing_quot_Q_hzero.txt`); the lane's on g0 = -16h0 none in 600 s. An exact pivot-free
   second engine is therefore still missing; verdict 3 does not need it (the independent elimination and the
   number-field root checks are the cross-check).

7. **Mod-p measurements on the chart** (`fmeasure.py`, `runs/fmeasure_U*_s0-*.txt`; `minors_p.py`;
   `runs/sing_quot_chartlines.txt`): the candidate r-polynomial of F mod 65521 has degree 5234 with four orders and
   46-47 with eight (30, 32, 30 F_p-points of F for U1, U2, U3, 17 of U1's on r = 1 and 3 on r = -4), Prop. 1's
   hypothesis holds at every F_p-point found; the gcd of three 95 x 95 minors of A_2 on g0 = -16h0 is a power of tau
   mod p; the Singular quotient over F_p[z] is the unit ideal on the chart lines r = 5/7, -11/3, 13, 1/9, -29/5.
   **CLAIM (one prime), read in outline, not rerun.** `fmeasure.py`'s candidate polynomial is a resultant-gcd bound
   that is necessary for a point of F mod p; it counts the F_p-rational points only.

8. **Unfinished runs, correctly labelled as such** (`result.md` Sec. 3): the third derivation on qexp's raw J
   (`uelim2.py`, stage 1 leaves a degree-130 factor common to all orders at K = 5 and 22 of 30 at K = 6), the chart
   with r alone (`chart_elim.py 6 3 0`, stopped at 15 CPU-min, 2.15 GB), Singular over Q on g0 = -16h0 (600 s), the
   algebraic r-lines (`load_chart_line_alg`, 10 min). **No result; none is used.** The raw-J degree-130 factor is the
   same phenomenon as the degree-60 factor on h0 = 0 at K = 1 (verdict 6): at the minimal Macaulay degree the true
   quotient has non-tau factors, at K + 1 it is a power of t.

9. **Structure readings** (`result.md` Sec. 5, 6): "the half is injective with room", "every exceptional factor met
   was an artefact" are labelled heuristic, correctly; the second is borne out by everything rerun here (the referee's
   orders leave other, fewer candidates; the mod-p quotients are tau-powers).

## Errors and overstatements

1. `theorem.md` Sec. 5 Remark (5), l. 192-193: "These lines and r = 3, r = -4 contain no point of F." Not shown, and in
   tension with Remark (4) and `result.md` Sec. 1 (17 of U1's 30 F_p-points of F mod 65521 lie on r = 1, 3 on r = -4).
   F is the common zero set of the multipliers (minus the three curves); the line method proves that Prop. 1's
   hypothesis holds at EVERY point of these lines. Correct statement: "On these lines the conclusion of Theorem B holds
   at every point, points of F included" (so F can be replaced by F minus these lines).
2. `theorem.md` Sec. 0, l. 31 ("46-55 distinct rows, 28-30 columns") and Sec. 2 Remark (1), l. 99 ("261-324
   columns"): g0 = 2h0 has 36 Y-columns (rows/columns 49/29, 51/29, 55/36, 51/29, 46/28 on the five lines, the same in
   the referee's own construction), and A_2 on h0 = 0 has 392 columns (`rootcheck_lines.txt` itself prints 138 x 392).
   Numbers only; nothing depends on them.
3. `result.md` Sec. 4 item 1 (l. 69) and, copied from it, `cluster/README.md` l. 20: the r-lines left by the r-only
   elimination are "each decided by the line method in seconds". True for rational r0 (0.1-2 s here and in the lane's
   runs); for an irreducible factor of degree d >= 2 the line method needs `load_chart_line_alg` (51 d rows before the
   Macaulay step), which the lane stopped after 10 min at d = 2; a common factor of large degree would not be a
   seconds step (Open ends 1).
4. Bulletin 11-23 09:10 (LEMMA: the two cylinders, exact) was posted 13 minutes before its written proof (`theorem.md`
   Sec. 5, commit of 09:23); the runs and the NOTES entry existed. Process only (as M75's Errors 7); the statement is
   accepted here (verdict 5).

## Graph changes

`swarm/sw facts check` passes (its one warning is about 0e3b3ff8, outside this review).
- New eae5508f "The v_s0 = 0 half of J11 on the five lines outside X41's chart (M76)": side result, group "Q2 symmetric
  family", part_of 5dcb6653, status proved; statement = `theorem.md` Sec. 2 Theorem (every tau != 0, every
  background; on h0 = 0 the kernel is the span of the tail); evidence exact, ACCEPTED (verdicts 1-3), depends on qexp,
  python-flint; checked by Singular (number-field root checks; mod-p quotients) and sympy (the referee's own
  construction of N).
- New b10530d6 "The v_s0 = 0 half of J11 is injective off finitely many points of X41's chart (M76)": side result,
  part_of 5dcb6653, supersedes f835a25f, status proved; statement = Theorem B; evidence exact, ACCEPTED (verdicts
  4-5), depends on qexp, python-flint; checked by Singular (M76's chart-slice quotients mod p); `missing`: F not
  located.
- f835a25f "The v_s0 = 0 half of J11 is injective off a curve of X41's chart (M75)": status superseded (by b10530d6);
  evidence unchanged; `missing` and body point to b10530d6.
- 5dcb6653 "The v_s0 = 0 half of J11 along the symmetric jets is injective": statement and evidence unchanged, status
  stays partial; `missing` rewritten (only the finitely many points of F; I49; M76/CHARTELIM); body names the two new
  parts. Its CLAIM entries (M75 verdict 5, M75/LEAVES) stay as the record; the line part they covered is now exact.
- `layout.toml`: the two new facts ordered after 5dcb6653.
Not changed: b1f6d4ba (J10's half; M76 works at stage 11 only), a43ac028, 812095de (M76 uses a43ac028's J11 and
changes neither). The K77 entry in `knowledge/methods.md` cites the new facts.

## Knowledge changes

- K77 (`knowledge/methods.md`, rewritten; index line rewritten): the one-parameter form (Macaulay-linearise all
  parameters but one; univariate contents; exceptional sets exact by factor comparison and number-field rank tests;
  two parameters left: "no common factor" gives a finite set), per-row factor sets, the pivot-order artefacts, the
  Singular mod-p quotient as a pivot-independent measurement, and the walls (r-only chart in Python, Singular over
  Q[t], algebraic r-lines); scope sentence "the special hypersurface needs other methods" replaced.
- `knowledge/attempts.md`, (AX)(i): an M76 line after M75's; the open-leads paragraph records I50 (M76: worked) and I49
  (M76: partly).
- `knowledge/review_log.md`: section "Review of M76 (23 Nov)", two rows.
No new entry: the method lesson fits K77; no approach failed in a way that would change a decision beyond K77's walls.

## Ideas and unexplained observations

In `rounds/R10/IDEAS.md`:
- I50: state "tried by M76: worked" (exact, footing qexp's J), pointers.
- I49: Idea and first test rewritten to the current state; state "tried by M75 and M76: partly worked" (finite F, not
  located; next: M76/CHARTELIM or more orders and targeted resultants).
- I3 and I43: their "left" sentences now point to eae5508f and b10530d6 (the finite set: I49).
- U24 (the conic): its injectivity is now exact at every point; a fourth role (U25).
- New U25: which chart curves survive every pivot order. The lane's eight orders share exactly X41's content curve
  (H = 7r + z - 24 = 0 or r = 3, `swarm/X41/gamma11_finite.md` case table) and M75's conic; the referee's three
  orders (another pivot rule) share r - 3, r + 4, 5r - 4; only r = 3 survives all eleven. The half holds on all six
  curves; the Macaulay rank drops only at isolated points. The lane noticed the commonness (`result.md` Sec. 6); the
  coincidence with X41's content curve and the comparison across pivot rules are new here.
Lane ideas not entered separately, because K77 now records them as method: "linearise all parameters but one", the
Singular mod-p quotient as a measurement, per-row factor sets, reuse of the one-parameter K77 for other halves of J11
and for stage-10 questions on lines (`result.md` Sec. 4 item 3, Sec. 6). Lane observations not entered: the
tau-powers t^8-t^10 of the guard-line quotients against the unit ideal on chart lines (the guard-line rows carry X41's
tau-power normalisations, the chart rows M75's h0-weight scaling; heuristic, not worth a ledger entry); the raw-J
degree-130 factor at K = 5 (the K-dependence of the quotient, also seen at K = 1 on h0 = 0; verdict 8).

## Open ends

1. **Cluster request M76/CHARTELIM** (jobs 30201959, 30201960; `cluster/README.md`; JOBS row of 11-23 09:45).
   The request means what the README says, with four precisions:
   (a) The Macaulay degrees are right: `chart_mac_test.py r 6 3` (referee, mod 65521 at a random r, 24 s) finds
   (K_z, K_A2) = (6, 3) the first pair of its scan at which all three e_(0,0,U_m) are in the row space (1428 x 5220,
   rank 975; `review/chart_mac_test.txt`). So each order should end in const * e_U for every U_m.
   (b) "If for every target U_m the last row is c(r) e_U" should read: the last row is a constant times e_U (the
   script asserts degree 0) and c(r) is the product of the recorded non-unit content factors (a global list over the
   whole run, conservative); then Prop. 1 holds at every chart point with c(r0) != 0, z0 = 0 included. Correct.
   (c) Output: the script writes its factors only to `swarm/M76/scratch/chart_KZ6_KA3_<seed>.json`, at the end of the
   seed; the log prints counts, not factors. `swarm/M76/scratch/` is git-ignored (`swarm/.gitignore`), so it does not
   exist in a fresh checkout. The README's command starts with `mkdir -p swarm/M76/scratch`; the JOBS row shows only
   `python swarm/M76/chart_elim.py 6 3 <seed>`. **The orchestrator must confirm that the submitted command creates the
   directory** (or create it in the checkout now, while the jobs run): otherwise `json.dump` fails after the whole run
   and the factors are lost. The partition is mit_preemptable and the script has no checkpoint: a preemption restarts
   it from zero.
   (d) Feasibility is unmeasured: the lane's local run reached 2.15 GB after 15 CPU-min still in phase 1 (about 975
   pivots over Z[r] to do); "a few hours, 16 GB" is a guess. And the endgame is "seconds" only for rational common
   r-lines (Errors 3): common factors of degree >= 2 in r need the algebraic-line method (stopped at 10 min for d = 2)
   or more orders. If the jobs do not finish in 48 h or leave high-degree common factors, the local alternative (2)
   is the better route.
2. **Locate F (I49), local, Opus, 1-3 h**: more orders of `chart2_elim.py` (2-3 min each; F mod p fell from degree
   5234 to 46 between four and eight orders), then exact resultants only for the factor pairs that `fmeasure.py`
   (mod p) shows to carry F, then each point (rational or of low degree) by the one-parameter method on the line
   r = r0 through it, or Singular over Q(r0, z0). With F located and decided, 5dcb6653 becomes proved.
3. Not done by the referee: an exact pivot-free second engine on a line (Singular's quotient over Q[tau] did not
   finish in 1500 s on h0 = 0; a cluster run of `sing_quot.py <line> 2 86400 0` with 16 GB would settle it, but nothing
   waits on it).
4. Reuse (K77): the one-parameter form applies to other K77 settings with one parameter left after linearising the
   others (other halves of J11, stage-10 questions on lines; the stage-10 half itself fails K77's criterion, K77).
