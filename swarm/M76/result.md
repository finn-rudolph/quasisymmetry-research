Last updated 2026-11-23 09:42 by M76 (Claude Opus 5.5)

# M76 result: the v_s0 = 0 half of J11 on the five removed lines, exactly (I50); the chart off finitely many points (I49)

Scope of every statement: first order along the symmetric jets L, stage <= 11, the edge s0 = 0 of fact 5dcb6653;
nothing here decides (i) at a point of D_ell. Lines: g0 = c h0 (c = -16, -8, 2, 8) as (h0, g0) = (tau, c tau),
h0 = 0 as (0, tau), tau != 0; chart: X41's D != 0 in M75's scaled coordinates r = g0/h0, z = 1/h0^2.
Proofs: `theorem.md` (written proofs with exact computer steps in python-flint). Not refereed; every check below is
internal.

## 1. Answer

**Part A (the five lines): exact, footing qexp's J alone.** For every tau != 0 and every background a, J11
restricted to v_s0 = 0 is injective on the four guard lines, and on h0 = 0 its kernel is exactly the span of the
tail -8 e_s7 + e_ni8 (`theorem.md` Sec. 2, Theorem). This makes the line part of 5dcb6653 exact (today CLAIM, two
primes). X41's five line reductions are replayed exactly from qexp's J by this lane's own code (Sec. 4), so the
footing is qexp's J alone.

**Part B (the chart): exact off a finite set.** There is a finite set F of chart points (r, z), explicit as the
common zeros of the multipliers of eight pivot orders, such that the half is injective at every background over every
chart point not in F (`theorem.md` Sec. 5, Theorem B). This sharpens f835a25f ("off a curve d = 0") to "off finitely
many points". F is not located exactly, so the chart part of 5dcb6653 stays CLAIM at the points of F (M75/LEAVES, two
primes). Mod 65521, F has 30 F_p-rational points for U1 (17 on r = 1 and 3 on r = -4, lines decided exactly), and
Prop. 1 holds at all 30.

| Statement | Evidence | Files |
|---|---|---|
| Lines g0/h0 = -16, -8, 2, 8: injective at every tau != 0, every background | exact (relative to qexp's J) | `theorem.md` Sec. 2, `runs/uelim_g_m16_K2.txt`, `runs/uelim_lines_K2.txt`, `runs/rootcheck_lines.txt` |
| h0 = 0: kernel = span of the tail at every tau != 0, every background | exact (same) | same |
| X41's five line reductions equal an independent replay from qexp's J (all pivots units; all pivot rows and residual row sets equal) | exact | `replay.py`, `runs/replay.txt` |
| Lines, second engine: Singular quotient(Mac_2, e_u) over F_p[tau] is a pure power of tau on all five lines, every u, p = 65521, 65519 | CLAIM (two primes; independent engine) | `sing_quot.py`, `runs/sing_quot_modp.txt` |
| Chart: injective at every background off a finite set F | exact (relative to qexp's J and X41's chart reduction, ACCEPTED) | `theorem.md` Sec. 5, `chart2_elim.py`, `runs/chart2_common.txt`, `runs/chart2_common_s0-7.txt` |
| Chart curves r = 3, z = 24 - 7r, z = 18r^2 - 30r + 16 (M75's cylinder; the three common factors of all eight orders) and lines r = -4 (M75's other cylinder), 1, 4, 5, 40, -6, 4/5, 20/3: injective at every chart point and background | exact | `runs/uelim_chartcands.txt`, `runs/uelim_cylinders.txt`, `runs/uelim_chartlines.txt`, `runs/uelim_chartlines2.txt`, `runs/rootcheck_chart*.txt`, `runs/rootcheck_cylinders.txt` |
| Size of F mod 65521: U1 with four orders a candidate r-polynomial of degree 5234 (237 F_p-points, Prop. 1 at all); with eight orders degree 46, 46, 47 for U1, U2, U3 (30, 32, 30 F_p-points, Prop. 1 at all) | CLAIM (one prime) | `fmeasure.py`, `runs/fmeasure_U1_s0-3.txt`, `runs/fmeasure_U{1,2,3}_s0-7.txt` |
| Chart slices r = 5/7, -11/3, 13, 1/9, -29/5: Singular quotient is the unit ideal (no exceptional z, z = 0 included) | CLAIM (mod 65521, independent engine) | `runs/sing_quot_chartlines.txt` |

## 2. The method (new; why it worked)

K77 with the lowest background a2 linearised too. On a line, the Macaulay rows a2^k row_i (k <= K) of the
linearised matrix N(tau, a2) are vectors over Q[tau]; K = 2 suffices (K = 1 on h0 = 0). K77's Lemma then runs over
Q[tau]: every content is a polynomial in tau alone, and two irreducible polynomials over Q either coincide or have no
common root, so the exceptional tau of several pivot orders are read off by comparing factors (no resultants). The
few common factors (degree <= 2 in tau on the lines) are decided by an exact rank test over Q(tau0) (regular
representation). Eliminations take 1-3 s, root checks 0.1-2 s. On the chart, (r, z) stay parameters and only a2 is
linearised (K = 2, 153 rows, 2-3 min per order): "no factor common to all orders" already means a finite exceptional
set, and the common curves (three) are decided by the same one-parameter method along them. The brief's route
(exact resultants of bivariate contents in (tau, a2), candidate sets of degree ~3300) was not needed.

## 3. What failed or stayed unfinished

- Singular quotient over Q on g0 = -16 h0 (the second engine, exact): stopped at its 600 s cap (1 GB), unfinished;
  mod p the same computation takes 0.3 s.
- Chart with r the only parameter (Macaulay rows z^j a2^k row_i, KZ = 6, KA = 3, 1428 x 5220, rank 975 mod p): the
  exact elimination over Z[r] was stopped by me at 15 CPU-min / 2.15 GB, still in phase 1; the Singular quotient of
  the same module mod 65521 gave no answer in 900 s. Unfinished, not a result.
- Locating F exactly: not attempted beyond timing; the factors reach (deg_r, deg_z) = (93, 50), so resultants of
  factor pairs have r-degree up to ~9000 (one pair of a degree-(89, 48) factor with a small one: 0.1 s; large pairs
  not timed).
- K77 directly on qexp's raw J (a third derivation of Part A): stage 2 (high normals) clean; stage 1 keeps a common
  factor of degree 130 for some targets at K = 5 and 6 (a bookkeeping artefact: the Singular quotient mod p is
  t^8-t^9 at K = 6). Not pursued after the replay was exact. Seed 101 (random pivot among all rows) stopped by me
  after 6 CPU-min; lines r = r0 with r0 of degree 2 (`load_chart_line_alg`, 306 rows) stopped after 10 min.
No cluster requests.

## 4. Next steps

1. Close the chart exactly (makes 5dcb6653 exact except at the guard lines, which Part A covers). Best route: r as
   the only parameter (`chart_elim.py 6 3 <seed>`): every multiplier is a polynomial in r, so the exceptional set is
   a finite set of r-lines, each decided by the line method in seconds (`m76lib.load_chart_line[_alg]`, `uelim.py`,
   `rootcheck.py`). Needs a C-level fraction-free elimination (or Singular/Magma Hermite form over Q[r]) of a
   1428 x 5220 sparse matrix over Z[r]; my Python run used 2.15 GB in 15 min of phase 1. Cluster: 1 core, 16 GB,
   a few hours per order, two orders.
   Alternative: more orders of `chart2_elim.py` (2-3 min each; F mod p fell from degree 5234 to 46 between four and
   eight orders), then exact resultants only for the factor pairs that the mod-p measurement (`fmeasure.py`) shows
   to matter, then the surviving r-lines by the line method. 1-3 h locally if few pairs survive.
2. Referee: `theorem.md` Secs. 1-5 (Lemmas 1-4 and 2', Theorem, Theorem B), `replay.py`, `uelim.py`,
   `chart2_elim.py`, `rootcheck.py`. An exact Singular check over Q of one line (quotient over Q[tau], > 600 s
   locally) could run on the cluster.
3. Reuse: the one-parameter K77 (`uelim.py`, `rootcheck.py`) applies to any K77 setting with one parameter left after
   Macaulay-linearising the others: other halves of J11, stage-10 questions on lines.

## 5. What this says about the structure

(heuristic) On every line, and on random chart lines, the intrinsic exceptional polynomial (Singular quotient mod p)
is a pure power of the line parameter or the unit ideal: the v_s0 = 0 half is injective "with room", and every
exceptional factor met in this lane (degree-3322 candidate sets, the degree-54 curve, the cylinders, the factors and
points here) was an artefact of pivoting and content bookkeeping. Once a2 is linearised to Macaulay degree 2 the half
is plain linear algebra over the remaining parameters (a2-degree <= 6 in N, a2-cofactors of degree <= 2 suffice). On
the raw J the high normals need a second stage and the Macaulay degree rises to 4-9: X41's unit pivots remove exactly
the part of the system that makes the raw module hard.

## 6. New ideas and unexplained observations

- Idea: "linearise all parameters but one" is a general way to make K77 exceptional sets exact (univariate factors,
  no resultants); the price is the Macaulay size (lines 150 rows; the chart with r alone 1428 rows).
- Idea: the Singular quotient of the Macaulay module over F_p[t] is a 0.3 s, pivot-independent measurement of the
  intrinsic exceptional polynomial of a one-parameter K77 problem; use it to choose K and to spot structural factors
  before exact runs.
- Idea: K77's Lemma with per-row factor sets (`uelim3.py`, `chart2_elim.py`) is strictly sharper than the global
  content list (about 50 instead of 130-150 factors per final row on the raw J).
- Unexplained: on the guard lines the quotient is t^8-t^10, on random chart lines the unit ideal.
- Unexplained: three chart curves are common to all eight pivot orders (r = 3, 7r + z - 24 = 0 (also in M75's e50
  test list), 18r^2 - 30r - z + 16 = 0 (M75's cylinder)), yet Prop. 1 holds on all of them; at several points (r = 4
  on the cylinder, two points on r = 1, 4, 5 lines) the Macaulay rank drops to 95 without any failure.
- Unexplained: on the raw J the minimal Macaulay degree leaves a structural factor of degree ~130 (quotient degree
  138-139 mod p at K = 5) that disappears at K + 1.
