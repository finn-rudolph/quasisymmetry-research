Last updated 2026-11-22 14:47 by the referee of M70 (Claude Opus 5.5)

# M70 review (round 10): E_T as the container of (AX)(i)'s failure set

What I read: `MISSION.md`, `PRIOR_ART.md` (and `prior/`: `ext10_check.py`, the T1-T4 logs), `result.md`, `NOTES.md`;
the scripts `qmodel.py`, `rankC_cert.py`, `oddcore_q.py`, `evencore_q.py`, `cores_summary.py`, `crosscheck.py`,
`et_line2.py` (parts), `et_newton.py`, `h0_chart.py`, `h0_rigid.py`, `h0_census.py`; `runs/` and `cluster/`; M40
`theorem.md` (all), `result.md` Sec. 1-2, `REVIEW.md`; M56 `REVIEW.md`; M65 `s12_jetsys.py`; the facts ae63ff29,
0e3b3ff8, accd84a5, 45dd7b17, 13aaadad, ca81d136, 344bb284, 388e24d8, b7c9bea6, 773c608c, c9108d5f, 73f54d5f, 73a41666.

How I checked (scratch copy by `git archive` of HEAD: `swarm/{M70,M56,M40,M46,M21,M16,M63,M65}`, `qslib`, CORE10's
cluster file; cores 4-7, `ulimit -v` 3 GB; all processes ended). Commands and times: `review/ref_reruns.txt`.
- Reruns from git: the Q-model (66 s; canonical sha256 88ab5152..., as the lane's and as M56's stored pickle, which I
  hashed too),
  `oddcore_q.py` (28 s), `rankC_cert.py` (0.5 s), `evencore_q.py` (10 s), `--compose` (20 s), `cores_summary.py` (7 s;
  EC9 a9099964..., composed N 88922cc7...), `h0_chart.py` (4 s), `h0_rigid.py` (2 s), 13 census points of h = 0 mod 31,
  M40's stage-10 test at (23, 26, 11) mod 43, both Newton branches with the degree-125 test (92 s, 91 s) and the
  finder's control at the bound. Every log is identical to the lane's up to timings.
- My own scripts (`review/`): `ref_rankC.py` (S1 by sympy minors, and M40's engine at a fresh prime against the
  Q-model), `ref_jetsys.py` (second engine: M36's JetSys, written from the definition, mod p at F_p-rational stage-9
  jets), `ref_dictionary.py` (nr2 against CORE10 with a control), `ref_k45.py` (the composition, entry by entry),
  `ref_branch.py` (the Newton branches by flint's `compose`, and the Jacobian at the start).

## Verdicts

1. **(S1) rank C <= 26 at every jet and every (h, g, s)** (`result.md` Sec. 1.1, 1.4; `rankC_cert.py`). **ACCEPTED
   (exact, computer-assisted, on M56's Q-model of M40's engine).**
   - The argument is complete: o8_0 occurs in no row; level 8 occurs only in rows 19, 20, 23, where B8 is
     parameter-only; the eight other rows that see level 7 have a parameter-only block A7 on o7_0..o7_4. At any point
     a non-zero x in ker A7 extends by y (B8 y = -J7 x) when rank B8 = 3, so dim ker C >= 1 + 2 + 1; if rank B8 < 3,
     dim ker C >= 1 + 3. The four explicit vectors are checked as C k = 0 over Q[jet, h, g, s] (rerun).
   - Independent check (`ref_rankC.py`, 10 s): sympy expands all 56 5 x 5 minors of A7: all identically zero; A7 x = 0
     for x = (2h + s, s, 6s, -20s, 6s). M40's engine rebuilt mod 33554393 (not a CRT prime) equals the Q-model in all
     521 odd entries, the 28 even conditions and the 8 extras. At random points there: rank C = 26 and the four
     vectors are independent kernel vectors; rank 25 at h = 0 and at h = s = 0; 26 at s = 0 and g = 0.
   - Second engine (`ref_jetsys.py`, CLAIM, mod p): in JetSys rank C = rank A_odd - sum_L rank T_L equals 26 at 16
     F_p-rational stage-9 jets of 8 slices (37, 43, 53, 65521; both known E_T points among them) and 25 at 4 jets over
     h = 0 mod 31; its kernel coordinates of levels 3-8 number 30, as in M40's model. (At random invariant jets that
     solve nothing JetSys's count is 27, `ref_jetsys_random.txt`: JetSys keeps redundant rows (68 odd cokernel rows
     against M40's 28), presumably dependent through identities such as div [u, B] = u.grad Lap chi - B.grad div u
     only where the residuals vanish. So only stage-9 jets are comparable.)
   - Consequence (M56 REVIEW verdict 2): the gap "ker S(y*) = Pi(y*) needs rank C(y*) = 26" is closed, not only its
     "identity half": M56 certified det C_{J,I} != 0 on the box (26 columns of full rank), and S1 gives rank C <= 26,
     so span C = span C_I and ker S = Pi at y* and y**. M56's result 2 ("v(y*) is not in Pi(y*)", and the same at y**)
     is now **ACCEPTED (exact, computer-assisted, on M56's Q-model)**.
2. **(S2) the odd core N** (Sec. 1.2): on h s != 0, rank C = 22 + rank C', rank M = 22 + rank N, Pi(y) = (dP, du11)
   (ker N(y)). **ACCEPTED (exact, computer-assisted, on M56's Q-model).**
   - The 22 pivots are integers times h^a s^b and every removed content is an integer or a monomial in h, s (log
     reread); each row operation is invertible on h s != 0, the pivot rows form a triangular block with non-zero
     diagonal, and the six remaining rows are zero on the pivot columns; the four zero columns are read off. Rerun:
     identical log and sha256.
   - Cross-checks, and how independent they are (K57):
     - M40's full M (lane, 99 orbits, free coordinates random): same engine and model; it tests the lane's elimination
       and composition code, not the model.
     - M16's full Jacobian (lane, 22 F_p-rational jets): no kernel coordinates, so it tests the reduction to kernel
       coordinates; it shares the equation writer with M40's model (M56 REVIEW verdict 6), so not an independent
       engine.
     - JetSys (mine, 16 jets + 4 over h = 0): written from the definition (Laplace, div, bracket, dot rows); M40's X0
       only transports the jet, and JetSys checks it (all rows of levels <= 8 vanish, the level-9 rows are solvable,
       the normal form and parity hold). rank C, dim Pi and "v in Pi" agree with N at all 20 jets: the independent
       engine. CLAIM (mod p, sample jets), as cross-checks are.
     - CORE10 is independent too but sees only the even sector (verdict 3).
3. **(S3) EC9, K45 closed for Pi on h g s != 0, and v = (-2 e3_3, 2 e3_3 + g s)** (Sec. 1, 1.4). **ACCEPTED (exact,
   computer-assisted, on M56's Q-model).**
   - EC9: 23 pivots integer x h^a g^b s^c, each substitution multiplied by a monomial power, contents monomial
     (rerun, identical). Free: e7_4, e8_0, e8_2, e8_5, e8_6.
   - K45: the composed N contains only the five core unknowns (rerun). Entry by entry (`ref_k45.py`, 5 s, mod
     33554393, 3 random points): composed N = raw N x the logged row scale, and the raw N at the substituted point does
     not change when e7_4, e8_* change. So Pi, "v in Pi" and E_T are constant on every free family where h g s != 0.
   - v: u2_200 = -e3_3 - 2hs in the Q-model (printed), so q = -2 e3_3 - 4hs and v = (-2 e3_3, 2 e3_3 + g s).
   - EC9's jets = CORE10's stage-9 jets through nr2 = -e3_3 - 2hs, ni2 = -e3_1 (equal characteristic polynomials of
     nr2 + 7 ni2) at 14 slices: CLAIM (mod p, slices). Control (`ref_dictionary.py`, 8 s): at (3, 5, 7), (2, -3, 5)
     mod 65521 and (23, 26, 11) mod 43, -2hs matches and M40's -2s does not. M40's two identification checks were at
     (1, 6, 0) and (1, 6, 1), where both forms agree (Errors 1).
   - Bad primes {2, 3, 5, 7} (pivot integers, contents, row scales; rerun): accepted. 53 is good for these cores.
4. **The container reading** (`MISSION.md`, "The question"; `result.md` Sec. 5; `PRIOR_ART.md` (1)). **ACCEPTED
   (proved).** It is M40's "reduction of the support" (theorem.md Sec. 5; M40 REVIEW Errors 3), a corollary of Theorem
   2 and Corollary 2.1 (a): an invariant stage-10 jet over (h, g, s) with g s != 0 truncates to an invariant stage-9 jet
   y with v(y) != 0 in Pi(y). Hence (i) holds iff no E_T jet is the truncation of an INVARIANT stage-10 jet. Precisions:
   - "extends" must mean "to an invariant stage-10 jet": Theorem 2 also covers non-invariant extensions, so "no E_T jet
     extends to any stage-10 jet" implies (i), but (i) does not imply it.
   - h0 = 0 is covered: Theorem 2 has no hypothesis on h, and the model is polynomial in h (denominators 2, 3, 5 only).
   - The five free coordinates do not enlarge E_T on h g s != 0 (verdict 3); at h = 0 the K45 argument does not apply
     (verdict 5), so E_T at h = 0 must carry e7_5 as an unknown, as ET0 does.
   - Against the facts: it does not use (R) (refuted, accd84a5, 45dd7b17), so M40 Theorem 3 (0e3b3ff8) is not
     involved; the three known E_T points (M65's real one, 13aaadad; (1, 3, 39) mod 53; (23, 26, 11) mod 43) are all
     excluded by stage 10, so the container is strictly larger than the failure set where tested; ca81d136 and 388e24d8
     are unaffected. Graph: new lemma dd5bb762.
5. **The h = 0 chart** (Sec. 4; `h0_chart.py`, `h0_rigid.py`, `h0_census.py`).
   - Structure: **ACCEPTED (exact, computer-assisted, on M56's Q-model), on h = 0, g s != 0**: even 17 pivots
     (integer x g^a s^b), 11 equations in 10 unknowns, six free coordinates; odd 16 pivots (integer x s^b), a 12 x 11
     core N0 with five zero columns, so rank C <= 25 and Pi = (dP, du11)(ker N0); the composed N0 contains e7_5 (rerun,
     identical). JetSys agrees at 4 C0-points mod 31 (rank C = 25, dim Pi = 0; `ref_jetsys.txt`).
   - "K45 fails at h = 0" is an overstatement (Errors 4): what is shown is that N0 contains e7_5; that Pi changes with
     e7_5 is not shown (rank N0 was constant in e7_5 at all 26 census jets).
   - Counts: "C0 is a curve", "ET0 is expected empty", "the non-rigid jets are finite": heuristic (equations against
     unknowns).
   - Census of h = 0 mod 31 (900 points, 26 with jets, each exactly one jet over the algebraic closure, all rigid, M40's
     M agrees): **CLAIM** (one prime; 13 points rerun). It decides nothing about (i) beyond F_31-points (M41's census
     already has stage 10 there); it is the positive control that C0 is non-empty for ET_H0.
   - Reading: if ET0 is inconsistent, (AX)(i) holds on h0 = 0 at stage 10 by dd5bb762 and this chart: right, because
     ET0 has e7_5 and all nine w's as unknowns (no rank assumption) and the guard g s z = 1.
6. **E_T at its two known F_p-points: smooth, transversal to h = const, on components of degree >= 126** (Sec. 2.2;
   `et_newton.py`). **ACCEPTED (exact mod 43 and mod 53, relative to M40's engine)**; over C it is a CLAIM.
   - The logic is sound: if the component through the point had degree d <= 125 in (h, g, s), its image under
     (h, g, s) -> (h, g + 7s) would be a plane curve of degree <= d, and its equation would vanish on the branch; the
     nullity is monotone in the degree, so the single test at total degree 125 (8001 unknowns, 8192 conditions)
     suffices. A general plane then meets that component in >= 126 points.
   - Checks: both runs reproduced (Jacobian rank 11, residual 0 mod t^8192, nullity 0 at 125); both branches checked
     to t^8192 by another code path (flint `compose` of the eleven equations, about 8 min each; `ref_branch.txt`),
     each with a control that a changed coefficient fails at its order; the Jacobian rank 11 by
     flint's derivatives; the relation finder found a planted curve of degree 125 at 125 and not at 124 (mine; the
     lane's control was at 120).
   - Scope: only the components through the two known points (Errors 3). Over C: if 43 and 53 are primes of good
     reduction for E_T, there is a component of degree >= 126 over Q-bar; good reduction is not shown.
   - The lane's committed p43 log lacks its first lines (start point and Jacobian rank; it holds a stray process
     line); `review/ref_etnewton.txt` has the full rerun.
7. **The gate (item 2): measured walls** (Sec. 2.1, `runs/etl_*`, `runs/etp_*`, `runs/h0_ET0_p65521.txt`).
   **Accepted as measurements**, with one gap: `runs/etl_ker_23_26_t_p43.txt` ends in a Python traceback of the logging
   code (`run.rss`), so the stated outcome (F4 degree 12 done, 80k x 270k, death at degree 13) is in no committed file
   (Errors 5); the prior check's 3 GB SIGSEGV on the same line (`prior/et_line_23_26_t_p43_3gb.txt`) and the chart form
   (SIGSEGV 2.7 GB, F4 degree 14) stand. Plane h = 23 mod 43: SIGSEGV at 2.7 GB in F4 degree 14; ET0 mod 65521: SIGSEGV
   after 536 s in F4 degree 9: logged. The weighted-order statements (no weight vector puts every unknown into a top
   form; vdim times about 3e4) are reasoning from `et_line2.py --wsearch`, not a logged run: heuristic. Gate (a) failed
   locally in every F4 form tried: right. The three cluster requests are well-formed (generator rebuilt with equal
   sha256 by the lane; controls named), with one weakness for ET_H0 (Open ends).
8. **A second-prime E_T point** (`PRIOR_ART.md` T3; `prior/ext10_check_p43.txt`): (R_A) fails at (23, 26, 11) mod 43
   (one F_43-rational jet with dim Pi = 1, v in Pi) and stage 10 excludes all 536 jets there. **CLAIM (one prime)**;
   rerun (73 s), and JetSys confirms the E_T membership (dim Pi = 1, v in Pi). It is the second-prime point M40's
   referee asked for (M40 REVIEW verdict 8).
9. **Readings and assessments** (Sec. 1.3, 5-7). The staircase table of Sec. 1.3 is right (checked against the pivot
   logs: odd 1/3/0, 3/1/0, 5, 5, 5/0/1, 3/0/3; even 1/3/0, 3/2/0, 5, 6, 5/0/1, 3/0/4); its explanation and the
   correspondence of the five even core unknowns with CORE10's (s1, s2, nr2, nr3, ni2) beyond nr2, ni2 are heuristic.
   The exactness assessment (Sec. 6) is reasonable; its sizes follow from verdict 6 and are estimates.

New in this lane (not on record before): S1 as an exact identity with explicit kernel vectors (M40 had it mod p at
random points; M56 named it as its gap); the exact odd and even cores of M40's engine and K45 closed for Pi; the
corrected dictionary nr2 = -e3_3 - 2hs; the h = 0 chart (rank C <= 25, a sixth free coordinate e7_5 in N0, the ET0
system); the first size of E_T (smooth points mod p, components of degree >= 126) and the Newton-branch degree probe;
the census of h = 0 mod 31 (every F_31-rational jet rigid). Not new: the container reading (M40 Sec. 5) and "E_T is a
curve" as a count (M40 Sec. 5; the prior check's censuses).

## Errors and overstatements

1. M40 `result.md` Sec. 2 (l. 23), M40 `NOTES.md` (l. 86), M63 `MISSION.md` (l. 85): "nr2 = q/2 = -e3_3 - 2s". In the
   model u2_200 = -e3_3 - 2hs, so nr2 = q/2 = -e3_3 - 2hs; -2s is its value at h = 1 (verdict 3). M40's checks were
   at h = 1 and s = 0, and the scripts compute q from u2_200, so no result changes. M70's own `crosscheck.py`
   docstring (l. 7) still says -2s; its code uses -2hs.
2. `result.md` l. 20 ("closes the identity half of M56's gap ... the lower bound 26 holds at generic jets, mod p"):
   the gap closes in full at y*, y**, because M56 certified the lower bound there (verdict 1).
3. `result.md` l. 48 ("each of these components ... has degree >= 126"), l. 210 and Sec. 7 ("degree >= 126 per
   component"), l. 216: only the components through the two known points were tested; the statement is mod 43 and mod
   53, a CLAIM over C (verdict 6). Sec. 5's table, "an explicit determinantal curve": E_T's dimension is shown locally
   at two F_p-points only.
4. `result.md` l. 55, 175, 203 and Sec. 7 ("K45 fails at h = 0", "Pi depends on the free coordinate e7_5"): shown is
   that N0 contains e7_5 (verdict 5).
5. `runs/etl_ker_23_26_t_p43.txt`: a traceback, not the msolve outcome that `result.md` Sec. 2.1 and NOTES 13:23
   attribute to it (verdict 7). The selftest at degree 120 has no log in git (mine at 125: `review/ref_etnewton.txt`).
6. `result.md` l. 35-39: the cross-check counts are 99 Galois orbits (not 95), 22 F_p-rational jets (not 25), and 11
   non-generic orbits, the 2 E_T points and 9 other H points (not "both E_T points and 11 H points"); from the logs.
7. `result.md` l. 202 (Sec. 5, "rank C' < 4 ... E_T's kernel form misses it by construction"): the kernel form keeps
   such E_T jets, as positive-dimensional fibres in w (as `cluster/README.md` says for L43); a zero-dimensional answer
   on a line or plane shows there are none there.

## Graph changes

New facts (`knowledge/graph/`; group and order in `layout.toml`):
- bcdabf6c "rank C <= 26 at every jet (M70)" (lemma, Q2 invariant jets): proved, exact | ACCEPTED (verdict 1).
- e5f61417 "Odd core N of M40's model (M70)" (lemma, Q2 invariant jets): proved, exact | ACCEPTED (verdict 2).
- 176699ef "Even core EC9 and K45 for Pi (M70)" (lemma, Q2 invariant jets): proved, exact | ACCEPTED (verdict 3);
  checked by CORE10.
- dd5bb762 "Support of (AX)(i) at stage 10 is E_T (M40 Theorem 2)" (lemma, Q2): proved, proved | ACCEPTED (verdict 4).
- 841e645a "M40's model on the guard plane h = 0 (M70)" (lemma, Q2 invariant jets): proved, exact | ACCEPTED
  (verdict 5).
- 29d8475f "E_T mod 43, 53: smooth points on components of degree >= 126 (M70)" (side result, Q2): proved, exact mod p
  | ACCEPTED (verdict 6); the note says that over C it is a CLAIM.
Changed facts:
- b7c9bea6 "At the non-rigid real jets v is not in Pi (M56)": new entry exact | ACCEPTED (verdict 1, the closed gap),
  depends on 773c608c and bcdabf6c; the old entry kept.
- 388e24d8 "M40's engine": two CLAIM entries (EC9 = CORE10's stage-9 jets through nr2 = -e3_3 - 2hs at 14 slices, with
  the -2s control, verdict 3; JetSys agreement at 20 F_p-rational jets, verdict 2); the note records the corrected
  nr2 formula.
- c9108d5f "(R) fails at exceptional parameters": CLAIM entry, (23, 26, 11) mod 43 (verdict 8).
- 344bb284 "(AX)(i) on the guard locus h0 = 0": `missing` names the route (ET0 inconsistent, M70/ET_H0, then a second
  engine) and the local measurement; notes point to dd5bb762, 841e645a.
`swarm/sw facts check`: 0 errors, 1 known warning (0e3b3ff8 assumes the refuted accd84a5).

## Knowledge changes

- K45 (`methods.md`, index line, pitfall line "Reading jets"): rewritten: the free family is now exact for Pi on
  h g s != 0 (S3); at h = 0 the family has six members and e7_5 enters N0, so a pointwise test there must keep e7_5 as
  an unknown.
- K42 (`methods.md`, index line): scope extended: M40's engine has the same monomial-pivot structure in both sectors
  (exact cores in about 3 min).
- K63 (`mathematics.md`, index line): rewritten: the E_T formulations (kernel, chart, reduce_ff; lines and the plane
  h = 23 mod 43) die at 3 GB too; E_T's components have degree >= 126 (mod p), so reducing (i) to E_T does not make a
  plane small; ET_LINES / ET_PLANES are the cluster's test.
- K73 (new, `methods.md`, index line; next free K74): Newton branches mod p and a linear-algebra relation finder bound
  the degree of a curve without F4, with a planted-curve control at the bound.
- `attempts.md`, (AX)(i): an M70 line (the container, the exact cores, E_T's size, the walls, ET_H0 / ET_PLANES
  pending); the guard-locus line names ET0; the open leads list I39-I41, U20.
- `review_log.md`: a section "Review of M70".

## Ideas and unexplained observations

Set in `rounds/R10/IDEAS.md`: I34 (tried by M70: partly). New: I39 ((i) on h0 = 0 by Theorem 2 alone: ET0; requested
as M70/ET_H0), I40 (Newton branches as a degree probe for other exceptional loci), I41 (stage 10 along an E_T branch:
t-adic valuations of F1..F5), U20 (E_T's degree >= 126 on a two-condition locus of a 536-sheeted cover; at h = 0 the
odd staircase halves and every C0-point carries exactly one jet).

## Open ends

Pending cluster requests (rows in `rounds/R10/JOBS.md`); what each outcome would mean and need:
- **ET_LINES.** L43 (s-line (23, 26, t) mod 43): zero-dimensional with t = 11 among the solutions validates the kernel
  form (gate (a)); further t are further E_T points, each to be tested at stage 10; empty means a writer or guard
  error; positive-dimensional means E_T jets with rank C' < 4 on the line (Errors 7). L31 (generic line mod
  2147483647): empty is expected (a curve misses a generic line) and is evidence only. Time and memory say whether the
  planes can finish.
- **ET_PLANES.** P43 counts only if (u, t) = (11, 26) is among its zeros; its vdim is the number of E_T points of
  h = 23 mod 43. Verdict 6 bounds a general plane; for the pencil h = c only Dh + Dl >= 126 is shown (the lane), so a
  count below 126 would not contradict it. P31 gives every E_T jet over h = 1 mod 2147483647;
  stage 10 at each Galois orbit (result.md Sec. 3; orbits with irrational (g, s) need M40's engine with (g, s)
  symbolic, evaluated in the orbit field) would decide (i) on the plane h = 1 mod p off g s = 0: CLAIM, one prime, the
  first stage-10 plane (K63); a second prime and a second engine for the stage-10 test (CORE10's F1..F5 or M41's) are
  needed before a fact changes. A positive-dimensional answer: a rank guard on C' is needed.
- **ET_H0.** ET0 [1] at 65521 and 65519 with the control (the even core alone) not [1]: (AX)(i) on h0 = 0 at stage 10,
  CLAIM (two primes), by dd5bb762 and 841e645a. The control is weak: it tests the even part only; ask for
  `h0_chartA_p65521.ms` (Pi != 0 at all, expected finite and non-empty) as the control of the N0 part of the writer
  (K64). A second engine before 344bb284 changes: e.g. JetSys or M40's full M at the points of chartA, or the census of
  h = 0 at a second prime. ET0 not [1]: its points are finitely many E_T jets at h = 0; test each at stage 10.
- Smallest next steps: (a) the chartA control above; (b) I41 at the two known branches (seconds); (c) a third Newton
  point at a 31-bit prime (from P31's answer) for the degree bound at a large prime.
