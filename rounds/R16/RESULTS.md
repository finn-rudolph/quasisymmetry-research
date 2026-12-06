Last updated 2026-12-05 22:05 by the record drafter of round 16 (Claude Opus 5.5), with the corrections of
`RESULTS_REVIEW.md`

# Round 16: what we understand now

Round 16 runs from the last merge 39d6525 (3 Dec 21:22) to 125726a (5 Dec 21:09). The lanes are in
`rounds/R16/LANES.md`. Late referees of the round also count: M132, M136 and M138 (cluster answers), X76 (4 Dec), X78
(4 Dec, two; 5 Dec), the X73 and X75 addenda of 5 Dec, X84 `REVIEW_3` addenda 1-4, and the X86 `REVIEW_1` addendum
of 5 Dec (verdicts 11, 12; c4e3d6f). Grades come from the reviews.
Shorthand: "X84 R3 v5" is verdict 5 of `swarm/X84/REVIEW_3.md`; "X84 v1" is verdict 1 of `REVIEW.md`. For X87,
R1 and R2 are the reviews of sessions 1 and 2, and "X87 v1" is verdict 1 of `REVIEW.md` (session 3). "add." is an
addendum, dated where needed; "M142 s4" is step 4 and "M142 L6" the Link 6 table of `swarm/M142/REVIEW.md`. Fact ids
are those before this round's graph merge unless marked new; the ids of new facts are in `RESULTS_REVIEW.md` Sec. 3.
After the merge, (N) [2f15dd88], (N_sigma) [7f470209] and [b8ef555f] are proved, and (T) [a6f912ca] is partial, with
its new part (T) at h_F != 0 [a282cf5c] proved.

**In one paragraph.** (N) [2f15dd88] is proved on the review grades of 5 Dec. No exactly QS vacuum field has a closed
elliptic axis in Euclidean space, and with it come (N_sigma) [7f470209] and the conclusion of Theorem 1 [c288533e]
without (AX). Two steps gave this:
- (T) [a6f912ca] holds at every complex profile with w_0 h_F != 0, in the guarded form (M142), at ACCEPTED in both
  halves (X84 R3 add. 4);
- the referee of M142 (Astra) accepted the composition "(T) at h_F != 0 => (N)" with "nothing mathematical missing".

The route was the strategy's P3 (`rounds/R16/STRATEGY.md`): a finite case tree of valuations at polar primes, uniform
in the constants. Its exclusions rest on leading parts with the constants symbolic; where leaves eliminate, it is over
the rates and three profile combinations (X86 `REVIEW_1`, What it answers), not over the whole parameter space. The
user then removed (AX) from the main open questions (b9a3bef).

Off this line:
- The area condition was reduced to two functions on the axis, in vacuum (X80) and with pressure (X82).
- The pressure hierarchy gained the first pieces of the vacuum chain, one level higher: constant curvature excluded
  at level 5 (X85), the level-6 recovery, and for real profiles every bounded curvature pole on an algebraic lower
  orbit excluded at level 6 (X87), all on X28's branch (eta nu != 0).
- Q6 for tokamaks narrowed to one sector on reflected members (two-prime; X81).
- The dense jet route to an exact (AX)(i) at stage 11 is a NO-GO (M138, accepted; the degrees are CLAIM).

## 1. What changed in the picture

### 1.1 (N) through (T) at h_F != 0 (X83, X84, X86, X88, X78 addenda, M142)

- **The composition** (M142 s1-s9, ACCEPTED). A real C^2 pair gives W != 0 and h_F < 0 (s1-s2). For real data
  K Kb != 0, and Q and Qb vanish together; on arcs where they do, the field is Killing by [5c076437] or [8af2d63b]
  (s4). On the rest the solution is a level-5 orbit, and there are three cases:
  - a stationary orbit has constant curvature;
  - a moving algebraic orbit is excluded by [c398917b];
  - a moving transcendental orbit has a closure of dimension >= 2 that (T) excludes.

  Constant curvature on a closed axis is impossible ([90f798f4], [9a2c8571]; s9). Closedness is used for the tube
  (s1-s2) and for the final contradiction (s9); everything in between is local.
- **(T) at fixed complex profile, h_F != 0.** Every leaf and its grade are in the M142 L6 table.
  - Dimension: dim S <= 3 at every complex profile, h_F = 0 included (X88 v1).
  - Surfaces (X84 v1, ACCEPTED as a fact once its inputs were: X83 v1, the X75 and X73 add. of 5 Dec; X84 R3 add. 4).
  - Threefolds: each dominates, and one generic position prime is enough (X78 v1, add. 5 Dec). The cases at that
    prime:
    - p < 1, and m = p > 0: X78 v4 (add. 5 Dec). Only m = p = 1 at omega_F = 4 survives, and X84 v2 excludes it.
    - p = 1, m <= 0: C7 (X78 add. 4 Dec).
    - p = 1, 0 < m < 1: X84 R3 v3; the rate branches F_0 = 0, r != 1 by X84 R3 v6 (V1-V5), the rest by X86
      (`REVIEW_1.md` with its addendum, using V6, V7 of R3 add. 2; `REVIEW.md` v1-4), every K_0; the boundary
      K_0 != 0 at m >= 2/3 on r = 1 only in M142 L6.
    - p > 1: the forced tie (X84 v5(a), R2 v1, R3 v1); the unforced conics (X84 R3 v1, v2, v4, v5, add. 1, 3, 4);
      the case m < p, p - m_+ < 1/2 with omega_F != 4 is elementary (X78 v4, add. 5 Dec; M142 L6).
  - On the h_F != 0 tree the open nodes fell from 5 to 3 (X84 v1-5), then to 1 (R3), then to 0 (X86 `REVIEW.md`).
    This took about 20 h, from X83's launch (4 Dec 22:25) to X84 R3 add. 4 (5 Dec 18:12).
- **Surprises.**
  - The pace. The strategy gave P3 20-25 % for (T) at all constants within three rounds.
  - One observation decided the scope. (N) needs only h_F != 0, because a closed axis is elliptic iff h_F < 0
    (X83 review, Premise). The user then put X84 on that tree.
  - The sign. The dilation that sets delta = 1 turns the physical h_F < 0 into a positive or non-real normalized
    h_F. So a theorem on real negative h_F in the chart would not apply, and the tree had to hold at all complex
    h_F != 0 (M142 Link 4). "Prove less" (STRATEGY 0.3) paid by dropping h_F = 0, not by restricting to real data.
  - No exceptional constants had to be located. R15 had framed the remaining difficulty as uniformity in the
    constants: an exceptional set not yet located (X78 add. 3 Dec), and an eliminant along a line (R15 observation 3).
    Leading parts at the polar prime, with all 13 profiles symbolic, went around it.
- **Wrong or overstated.**
  - X83 stopped on P3's failure test, but the test fired inside h_F = 0 (X83 review, Stop criterion).
  - X84's stop at the stationary conic was premature (X84 R2).
  - REVIEW_3 stipulated K_0 = 0 on the singular charts. The X86 lane caught this as a real gap (X86 `REVIEW_1.md`,
    What it answers), and session 2 closed it. Inferring K_0 = 0 "would have lost precisely the case" (M142 L6).
  - [4033d044] and X73's brief count twelve profile coefficients; there are thirteen. The audit's "every link is
    ACCEPTED" came before any referee had read the composition (M142, Errors).

### 1.2 Killing is decided on the axis (M139, X80, X82)

- **Two independent lanes on one statement** (`statements/area_condition_vacuum.md`). Both proved B, by different
  methods, and both left A open:
  - M139: Newton polygons along closed u-orbits, any holonomy (Theorem B ACCEPTED);
  - X80: Saint-Venant compatibility at the axis, needing neither closed fibres nor W != 0 (v1 ACCEPTED).
- **The axis reduction** (X80 v2-v3, v5, ACCEPTED). On a flat analytic QS vacuum tube, u is Killing iff L_u g = 0 on the
  axis. This holds iff kappa and sigma are constant there, and iff the axial strain vanishes to order >= 4 at one
  point. X80 also gives (N) for axes containing an arc of a real algebraic curve (v6, ACCEPTED). By M139 Prop. 7
  (ACCEPTED), a constant strain angle forces L_u g = 0 on the axis.
- **With pressure** (X82 (a)-(c), ACCEPTED):
  - B holds on analytic flat full-profile filled tubes;
  - the propagation coefficient is -m Hess Psi(L, L)/F_0, which is never 0;
  - [5c4e1065] on analytic Euclidean filled tubes is equivalent to kappa and Hess Psi(N, L) being constant on the
    axis;
  - (AX_p)(i) says sigma'(0) = 0 at every crossing.

  There is no single-point test with pressure yet. Separately, X76 add. v12: a(p) = C exp(-int D/C), and, for
  C != 0 on regular shells with |B| nonconstant on a dense set of tori, A_p's Killing field is a constant multiple of
  X76's K.

### 1.3 Pressure: the vacuum chain one level higher (X85, X87, M141)

- **Premise corrected.** Pressure (R5) is false at level 5 ([1c5c866f]), so the chain must run at level 6. The X85
  brief and X82's open question 5 had placed it at level 5 (X85 review, Important).
- **(CC_p)** (X85 v1, ACCEPTED, exact, third exporter). On X28's particular branch (eta nu != 0), constant curvature on
  an arc forces every level-5 germ to be Killing, at all constants, over C. X87 R1 v1-4 (ACCEPTED, second engine):
  level 6 has orbit rank 7 on real varying-curvature orbits, and level 6 is the constancy of seven rational functions.
- **The pole table** (X87 R2 and `REVIEW.md`).
  - At bounded poles, level 5 leaves r = -1 and -1/2.
  - Level 6 excludes r = -1/2 (R2 v1, ACCEPTED), and r = -1 for real profiles (X87 v1, ACCEPTED, exact: a rational
    Macaulay certificate at X != 0, a standard basis [1] over Q at X = 0). This closes the bounded type on algebraic
    lower orbits for real profiles; for complex profiles X = 0, +-1 and the paired case are excluded in outline
    (X87 v2-4), the generic case is CLAIM (v6).
  - Both controls (M23's class, X31's point) pass level 5 and fail level 6.
  - Open: fast speed, divergent spin, unbounded tilt 0 < a <= 2.
- **M141.** P*'s pressure deformation is a 3-dimensional non-Killing helical level-4 family that dies at level 5
  (ACCEPTED, exact). The census at p = 7, 11, 13 is CLAIM per prime and not decisive. The referee's p-curvature lemma
  replaced the lane's mechanism ("rank <= p" is false): survivors lie where X^[p] is parallel to X, artefacts have
  dimension (17 - p)/2, and a prime decides only if p > 2(d - m) + 1, here p >= 19. After the review, C19 found no
  non-Killing survivor (orders <= 40) outside X31's and the helical family at p = 19 (JOBS, 5 Dec 02:12-14:56). C17b
  finished at 5 Dec 21:18 (continuation C17b2): 944 non-Killing survivors outside the two families at p = 17. Neither
  is refereed; their late referee is running (87baa3e).

### 1.4 Q6, the jet route, the symmetric censuses

- **X81** ([cb872ec6] open).
  - The straight-isotropic subfamily [5362666b] exists (v1, ACCEPTED). Its members are regular (v2, v3: accepted in
    outline, by the footing [54ffed61], [8e514852] (a) and v2's Sec. 4).
  - The spherical family through X19's field at k^2 = 1/11 (v4(a), ACCEPTED) is force-free, carries a non-Killing
    mode at every member, and has no elliptic axis.
  - Symmetric isodynamic fields have infinite-dimensional V(B) (v8(a), ACCEPTED).
  - On reflected members only strict invariant shear at a non-round Hessian is left (two-prime). That sector defeated
    msolve at 348 GB (X79's SHU1/2 on X79's universal system, R15), at 344 GB twice (HSH1/2) and at 1.28 TB (HXL1),
    the last three on X81's hodograph rows.
- **M138.** The NO-GO is ACCEPTED, D_P = 41 is CLAIM, and D_H >= 34 is CLAIM (v12, mod 65521).
- **M140.** (SI_w) gives nothing below order 5 (ACCEPTED at order 3; order 4 through the reversal parity, accepted
  in outline; new [43a6f663]). (E'_J) is the exact finite form of complex (R5) on the guarded chart (both
  implications ACCEPTED); that its first rung (E'_4) holds is heuristic. (SI) was not attempted: no negative to
  record.
- **Late cluster answers.** M136's ST2 and S1R3 gave no answer at either prime, and no verdict changes (add. 5 Dec).
  M132's twisted census found exactly the two predicted reductions of P*'s conjugate (gam^2 = 3) at 53 and none at 61
  (CLAIM per prime; M132 add. 5 Dec, verdict 16), which completes all seven primes in both charts.

## 2. What the theorems still need

| Statement | State after R16 | Open input | Where it lives |
|---|---|---|---|
| (N) [2f15dd88], (N_sigma) [7f470209], Theorem 1's conclusion [c288533e] | proved on the 5 Dec grades (M142, ACCEPTED) | none mathematical; merged in this close (new fact [aaa52484]) | M142 "Proposed graph text"; the restricted (T) in "Proposed statement for the merge" |
| (T) at h_F = 0; complex (R5) [4033d044] | needed by no main theorem | surfaces at h_F = 0 with a log-regular prime and transcendental centre residue; threefolds at h_F = 0 (the leaves are uniform there by M142 L6; not graded); real h_F = 0; complex K Kb = 0 and one-sided Q | M142 Important; X84 open question 2; X83 `tree.md` (R nodes 0 < w < 1, w = 1); X88 open question 1 (N = 0, Next lanes) |
| A, vacuum area condition | open | my reading (unrefereed): on elliptic axes A follows from M142's local real (R5) at h_F != 0 and X80 v2-v3; needs a referee before it is quoted | `swarm/X80/REVIEW.md` open question 1; M142 Important |
| A0 [881d8f5d], degenerate axes | unchanged; (N) needs a definite Hessian | (AX0)(i) on D(h, s) = 0 [67940337]; Q3 [1c24dc9b] | `rounds/R11/RESULTS.md` Sec. 1.3 |
| A_p [190c9e49], [5c4e1065], Q4 [4b61b244] | (AX_p) [5120c321] unchanged; [5c4e1065] on analytic filled tubes = two axis functions (X82) | a pressure (R6) on X28's branch would give it: fast speed, divergent spin, unbounded tilt; (T_p); the complex deficient stratum (complex germs only); does every tube lie on the branch?; single-point test. Off the branch, non-analytic fields, shells: no lane | X87 Next steps 1-2, X87 R1 open question 4, X82 open questions 3, 5; Next lanes (pole table, dimension question, deficient locus, single-point test) |
| Q6 [f67de93b], tokamak item [cb872ec6] | narrowed (X81) | strict invariant shear at a non-round Hessian; asymmetric exceptional loci | X81 open questions 1-2, Next steps 1, 3; Next lanes (X81 follow-up) |
| (AX)(i) [f785685f], (R5_sigma) [e4580e3d], [7e390078] | no longer needed for (N_sigma) | (AX)(i) exact at stage 11: only by M93's characteristic-0 lift or a new idea (the dense route is a NO-GO); (R5_sigma): the finite set of S_2 and codim >= 3 in S_1, beyond plain F4 at 380 GiB | M138 Verdict on the lane, What it answers; M136 add. 5 Dec; [7e390078], new [a728cf66] |

## 3. Observations across lanes

1. **Leading parts at a prime beat every elimination again** (R15 observation 2; STRATEGY Sec. 1.2).
   - The decisive all-constants exclusions of the round are valuation or leading-face arguments with the constants
     symbolic: the (T) tree, X87's poles, X88's projected tangent plane at infinity.
   - Every top elimination ended without an answer: X81's HXL1 at 1.28 TB, M136's ST2 at 380 GiB and its rung-3
     system S1R3 at 380 GiB or msolve's 44 h timeout (332 GiB at 65537) (M136 add. 5 Dec). M138's dense certificates
     are priced out: the next h0 = 0 probe, D = 34, needs a 1.2 TiB block (M138 v12).
   - Exact units came cheaply from small systems. X87's rational Macaulay certificate by modular pivot selection took
     1-200 s where Singular over Q hit 6600 s (X87 Tools 2); it turned a two-prime CLAIM into a certificate. X81's
     valuation-at-p device turns modular minors into characteristic-0 statements for every value of one free
     parameter (X81 Tools; used in v11(a), proposed for the two-prime screens in Next steps 2).
2. **R15's stationary-scalar pattern closed for k in vacuum, and reappears with pressure.** R15 observation 1: each
   route closed the stationary case of its scalar, and the moving case stayed open. In vacuum, the moving case of k on
   transcendental orbits is now closed at h_F != 0. R15 observation 5 (Q = 0 untouched) is settled for real orbits by
   M142 s4. With pressure the scalar is kappa again: on analytic Euclidean tubes with a closed elliptic axis whose
   germ lies on X28's branch with eta nu != 0, [5c4e1065] reduces to kappa constant on an arc (X85 v5, ACCEPTED as a
   conditional statement; for every tube it needs X82 open question 5). (CC_p) closes the stationary case, and the
   moving case is open. The vacuum pieces map one to one: (CC_p) to [90f798f4], X87's pole table to [58f63063] and
   [c398917b], (T_p) to (T). The vacuum tools are templates: X75's six units for the fast-speed type (Next lanes),
   the X83/X84 tree for (T_p), X88's tangent-plane argument (X88 Tools).
3. **Unexplained: the complex deficient stratum at both pressure levels.** On varying-curvature orbits the ranks drop
   (5 of 6 at level 5, 6 of 7 at level 6) only where -sigma +- i/kappa^2 is constant, a stratum not known to be
   nonempty (X85 v3, X87 R1 v3; X85 open question 2, X87 R1 open question 2). This has the form of the vacuum slope
   g/K = x + i omega/kappa^2 (M142 s9). X73's one-slope theorem excludes a constant vacuum slope, complex case
   included (X73 add. 5 Dec). If `swarm/X73/one_slope.md` transfers, it settles the Next lanes item "deficient
   locus". The analogy and the possibility that `swarm/X73/one_slope.md` transfers are my own unrefereed heuristic,
   untested.
4. **Stops and stipulations were reversed within hours:** X83's stop and X84's conic stop by those sessions' own
   referees (X83 review, Stop criterion; X84 R2), and REVIEW_3's K_0 = 0 by the X86 lane ("which the lane caught",
   X86 `REVIEW_1`, What it answers). Four premises from briefs also failed:
   - X85: the chain at level 5;
   - M140: the brief's count missed the symmetric stratum, so its "Z_J empty for J >= 4" ((E_4)) is false, and the
     referee replaced the lane's target (E_5) by the weaker (E'_4) (M140 v5, Important);
   - X81: "X19 rigid at k^2 = 1" depended on the selected mode;
   - M141: that the census at p = 7, 11, 13 could decide (M141 Premise check). "rank <= p" was the lane's own
     mechanism (Sec. 1.3), not the brief's.

   What worked was one referee per session, with forks that re-derived each node in their own engine (X84 R3, X86).
5. **Reality and closedness entered at the ends, and reality worked as a reduction more than as a sign.** M142 uses
   reality in s2-s4, s6 and s9, in the original physical units in s4 and s9 (M142 Link 4), and closedness in s1-s2
   and s9; the middle is complex algebra at all profiles. M140 found that, in the weak form, they supply one critical
   point of k and nothing up to order 4. X87 used reality at complex places (J-parity) to cut the decisive system to
   one that is exactly decidable (X87 Tools 1). STRATEGY 0.3 had proposed using both to prove less; in the proof that
   worked, they did not carry the weight.
6. **Three unexplained specials in finite computations.** They may be artefacts.
   - M141's leftovers at p = 13 on nu^2 k0^2 = 3 mod 13: all 312 T-constant ones (T0 = -nu k0^2) and 296 of the
     392 T-varying ones, 608 of 704 (M141 Important 3).
   - X88's excess length at embedded points of the conics, the obstruction to a uniform N = 0 (open question 1).
   - M140's Z_4^sigma points far out in the constants, with a small ninth equation: a possible point at infinity
     (open question 3).

## 4. Also in this round

- **Process.**
  - Ran in the repository: X81-X88 (Astra), M140 and M141 (Opus).
  - Independent, on the area condition: M139 (Fable) and X80 (Astra).
  - M138 had its final turn. M142, the Theorem 1 chain audit, ran on API credits (Opus) with an Astra referee.
  - X82, X83, X85 and X88 ended by themselves within 23-31 min; X84 ran three sessions, X86 two and X87 three.
  - A suspension (4 Dec 12:45) and a network outage cost about an hour. M141's first census jobs were lost to a
    quoting bug.
  - From 5 Dec 13:45, referees ran on API credits.
- **Rules.** Session numbering result_<n>/REVIEW_<n> (70a45c3, 034278d); Next lanes kept clean (18c75cb); the
  truncated-series pitfall (5bcacca); cluster node exclusions and pinning (9b2adef, 89aa2a8), `run_slices.sh`
  (7e6a1a4), how to write a cluster job (7af8e7d).
- **Carried into R17.**
  - Cluster: C17b (finished 5 Dec 21:18) and C19, unrefereed; their late referee is running (87baa3e).
  - Repairs: X81's `diagonal_exact.py` is broken at HEAD (X81 Important 2). M139's `run_checks.sh` silently skips the
    D, D', E checks: `angleD_sym_2.pkl` is not committed (M139 Important).
  - Tooling: `swarm/sw run` rejects the ID T1R, so M142's `review/interfaces.py` never ran (M142, Evidence). X87's
    `linear_check` should move into `qslib` (X87 Next steps 3).
  - Lane candidates: `rounds/R16/LANES.md`, Next lanes.
