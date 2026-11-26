Last updated 2026-11-26 09:09 by M96 (Claude Fable 5.2)

# M96 notes: anatomy of stage 10 of (AX)(i)

**Status (2026-11-26 08:58):** started 08:45. Reading done. First experiment (e1) confirms the structure behind the rigid
layer at points; now proving it (exact on M56's Q-model + hand argument), then H off E_T, then E_T.

## Working picture (mine, unrefereed; evidence level per item in the log below)

Notation: y an invariant stage-9 jet over (h,g,s), hgs != 0; M(y) = M40's 28 x 32 odd system; xi(y) the re-centring
vector; R: the nine z-type rows of Phi_6 -> the nine stage-9 odd rows, (a,b,c) -> (a,b,c-1) with factor c;
re-centring identity (d23b8cb5): M xi = R Phi_6, pi(xi) = v = (q+4hs, -q+(g-4h)s).

1. (T1) The six level-8 odd columns of M are non-zero only on the three z-free stage-9 rows 500, 320, 140, with
   rank 3 there (first-generation transfer T_9: z-free for every 2-jet). So Theta := pi o M^-1 kills these rows,
   and the c = 1 rows of Phi_6 (the only place where F5 lives) never reach (P, u11): this is "nu_5 = 0".
2. (T2) Theta(311) = Theta(131): the re-centring image of the even fibre direction K is an odd vector eps_K with
   pi = 0 and M eps_K = 13440 h (e_311 - e_131) mod z-free rows.
3. (T3) Theta does not depend on the point of the 5-dim free family: dM/d(level-8 free) lives on z-free rows;
   dM/d(e7_4) lives on z-free rows and on rows 311, 131 with opposite entries.
4. Hence f = Theta R is a fixed 2 x 9 matrix with f.(A z + b) = v for all z: f.A = 0, so f in span(l1..l4)
   (no z^1 rows): v = N(y) (F1..F4), a 2 x 4 identity; its sum is g s = nu.F.
5. Quotient form: the six rows c >= 2 modulo the two fibre columns (K, X0) = k^4 (coordinates l1..l4); the odd
   tangent vectors of stage 8 of levels <= 7 modulo F^odd_7, eps_K, eps_X0 = k^4 (two of them P, u11):
   (F1..F4) = Mbar(y) xibar(y), a square 4 x 4 system; H = {det Mbar = 0}; E_T = {xibar's pi-part parallel to
   pi(ker Mbar)}; on E_T two more collinearity conditions (the non-pi part of xibar) and F5 (the level-8 block).

## Log

- 2026-11-26 08:58 e1_fibre.py, runs/e1_3_5_7_p65521.txt (exact mod 65521, orbits of degree 1 and 4 of (3,5,7); CLAIM, one
  engine): Theta e_k = 0 exactly for k = 500, 320, 140 (both components); Theta(311) = Theta(131) (both components);
  M changes with e8_6 only in rows 500, 320, 140 and columns Pp, q11; with e7_4 only in rows 500, 320, 140, 311, 131
  and columns Pp, o3_3, q11; not at all with e8_0, e8_2, e8_5; Theta is the same at the base point, at unit steps and
  at a random fibre point.

- 2026-11-26 09:09 q1_fibre_exact.py, q2_exact.py (runs/q1_fibre_exact.txt, runs/q2_exact.txt): (T1), (T2), (T3), (F) are
  polynomial identities over Q on M56's Q-model (exact; one engine). theorem.md written: Lemma 1 (the three facts),
  Lemma 2 (the free family changes M only by columns in Z = span(e_500, e_320, e_140, e_311 - e_131), which C
  contains), Theorem 1: for every kappa in the left kernel of C,
  (kappa.c_P) v_P + (kappa.c_u) v_u = 5 kappa_104 F1 + 4 kappa_113 F2 + 3 kappa_122 F3 + 2 kappa_311 F4 (no rank
  assumption, no F5); corollaries S v = L F with the strata rank S = 2 / 1 / S v = 0, quadruple zeros lie in E_T,
  (i) at stage 10 = three functions on E_T. Proof rests on d23b8cb5 (b), M40 Lemma 1, f306189d (all ACCEPTED) and
  Lemma 1.
- 2026-11-26 09:09 m96lib.py, e2_cramer.py: the unified test S v = L F per orbit. (23,26,11) mod 43: holds at the 3 orbits of
  degree <= 6, the E_T orbit has mu = (5, 10, 12, 9) as in the prior test (runs/e2_p43_23_26_11.txt).
- 2026-11-26 09:09 scan_H.sh: line scans for H at p = 11, 13 running in the background (two processes, 1.65 GB each; four at
  once exhausted memory and swap, two were killed by PID at 09:07; p = 17, 19 not run). First H points off E_T:
  (1,1,1) and (4,7,10) mod 13: mu.F = 0, sigma = (row of L).F != 0, v not in Pi (runs/scanH_p13_*.txt).
- Dead end / reading: the pitchfork's next order is not a stage-10 statement. Along a solution's axis the odd part
  is l tau n + O(l^3) and the even part e_0 + l^2 e_2; the branch equation a(e) + c t^2 = 0 enters the odd rows at
  order l^3 (stage 12, through the left null vector), the order-l^2 conditions are even rows (stage 11). Re-centring
  at stage 10 is used up by (RC), which is an equivalence (d23b8cb5).

## Next steps

- q1: exact check of (T1), (T3) on M56's Q-model (swarm/M56/runs/qmodel.pkl; not in git, regenerable by
  swarm/M70/qmodel.py).
- e2: the full 2 x 4 identity and the 4 x 4 form at points; H points on lines at small primes (Test B, C of
  prior/cramer.py off E_T); E_T: the residual triple at the two F_p-points.
- theorem.md, result.md.
