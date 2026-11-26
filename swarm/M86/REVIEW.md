Last updated 2026-11-26 00:05 by the referee of M86 (Claude Opus 5.5)

# M86 review (lane stopped 25 Nov 22:39, brief answered; rules/LANE.md item 7(a))

Referee: Claude Opus 5.5, fresh context, 25 Nov 22:41 - 26 Nov 00:06, cores 0-3 (`swarm/sw run M86`).
Read: `MISSION.md`, `result.md`, `theorem.md` (all, line by line), `NOTES.md`, `cluster/README.md`, `cluster/job.sh`,
the scripts `work/lib86.py`, `badpts.py`, `k1c.py`, `sheet2.py`, `vert.py`, `vert2.py` and the logs in `runs/`; M85's
`result.md`, `theorem.md`, `REVIEW.md`, `cluster/README.md` (FRECON, FRECON2, FRECON3); M83's `theorem.md` Sec. 2-3, 9
and `REVIEW.md` verdicts 1-11; the chart specs (`swarm/M83/work/units.sh`, `chartlib.py`); M83's
`runs/trecon_nr2wt_k4.txt`, `trecon_nr3wt_k5.txt`; facts 3bf648c8, 80ed3538, f55883cb, cec55bc5, 2e47fe33; K84;
`attempts.md` "(AX)(ii-a) first target"; R11 IDEAS I65-I68, U31; the cluster logs and JOBS rows of verdict 11.
Own checks (`review/`; commands and times in `review/checks.txt`): `reflib.py` is my own chart transform from the exact
rows over Q[t] (`swarm/M83/scratch/g6_N10_Q.json`, sha256 248c1ead32914174), written without `chartlib.py` or
`lib86.py`; `ref_bb.py`, `ref_vert.py`, `ref_sheet.py`, `ref_t3fib.py` run Singular alone (no msolve) on it,
`ref_vert_ms.py` msolve plus Singular.

Summary.
- **The new mathematics is correct.** Lemma L (L1, L2, Theorem L, Corollaries R and T), Proposition K with Lemmas B,
  D, M', M'', Lemma S with (K3), and Proposition V with Lemma G_Lambda, Corollary V0, Lemma V2 and Lemma W: ACCEPTED
  (verdicts 1-5). The workhorse is Lemma L1 (p-torsion is seen at the associated primes of the special fibre) in its
  transfer form, through M83's Lemma N; the length comparison of Theorem L (I66 proper) is proved but was neither
  needed nor tested on this line.
- **The decisive mod-p steps reproduce with a second engine.** BB, (B1) and (K1) for cut and cvt at 65521 and 65519
  in Singular alone on my transform (12 s each): the same D, the same 4 + 8 bad points, (B1) and (K1) hold
  (verdict 6). (B2), a sheet of the e-divisor through each bad point, rests on Lemma S's one exact pipeline (my
  direct saturation did not finish in 1500 s); its escaping values reproduce the bad points at both primes, which a
  wrong characteristic polynomial would not do. Corollary V0 for nr2wt reproduces: my transform writes the lane's
  msolve input byte for byte, and msolve plus Singular find no (t - 3)-torsion (the same engine pair; Singular alone
  did not finish the family's basis in 900 s or 55 min). The 2-dimensional fibre components over Q at t = 3 of a3vwt,
  utT and vtT lie on a3v = -(2/9) a2v^2, exactly (verdict 12), as the lane guessed.
- **Cluster-result checks pass** for FRECON3 utT, FRECON2 a2vwt, FRECON2 Z2, VERT and VERT2 (verdict 11): input and
  exact-row hashes, the pinned checkouts, the reading. VERT2's "+dirty": the cluster worktree's dirty files are other
  lanes' run outputs; the M86, M85, M83 and qslib files there are byte-identical to the committed ones.
- **Item 3 is decided, at CLAIM level, at 65521: yes** (verdict 10). Stratum (a) is empty over the class t = 3 mod v;
  the ten units cover it (M83's cover, ACCEPTED). With strata (u) and (n), which 3bf648c8 already holds at 65521 for
  every t, and since (c1)-(c3) do not occur in this class, the first target on g0 = 6 holds for every algebraic h0
  integral at a place v above 65521 with h0 = 3 mod v, h0 = 3 itself included (CLAIM, one prime).
- **What keeps it at CLAIM:** one prime for the statement; (T1f) of Z2 rests on one engine at 65521, those of nr2wt,
  nr3wt on single cluster certificates (in outline); M83's bases over Q(t) for nr2wt, nr3wt are accepted in outline;
  VERT/VERT2 (nr3wt) are one engine pair. The 65519 runs are consistency checks of the mod-p steps, not a statement at
  65519 (its (T1f) certificates do not exist for nr2wt, nr3wt, Bs, Z2).
- **FRECON2 nr3wt (30370912)** is still running; its log already excludes the case "65521 dropped" (Open ends 1).

## Verdicts

1. **Lemma L1, Lemma L2, Theorem L, Corollaries R and T** (`theorem.md` Sec. 1). **ACCEPTED (proved).** Corollary
   S: **accepted in outline** (standard; not used). Read line by line.
   - L1: Gamma ∩ pi M = pi Gamma (if pi m is torsion so is m), so Gamma/pi Gamma embeds in M/pi M and its associated
     primes are among those of M/pi M; "<=" by Nakayama on Gamma_q and an associated prime of Gamma_q/pi Gamma_q.
     Correct.
   - L2: Supp(M_P) ∩ V(pi) = {P} by minimality; for Q' != P in Supp(M_P), pi is not in Q', B/(Q' + pi) has finite
     length, so dim B/Q' = 1 (Krull) and Q' is minimal; chi(Y) = l(Y/pi Y) - l(Y[pi]) is additive (snake lemma) and,
     on a prime filtration, chi(B/m) = 0, chi(B/Q) = l(B/(Q + pi)), and Q occurs l(M_Q) times. Correct; it is the
     associativity formula for e(pi; M_P) in dimension <= 1 (Remark 6).
   - Theorem L: L2 gives l(M_P/pi M_P) >= e_P >= the bound, hence M_P[pi] = 0; (L1) makes these all associated primes
     inside q; L1 ends it. The converse is L2. Corollary R is M85's Lemma R (2e47fe33, ACCEPTED) with c = 1.
     Corollary T is L1.
   - Corollary S: a quotient of a smooth algebra by c elements with independent differentials in the special fibre is
     smooth, hence flat; the phrase "generically reduced complete intersections lift" is loose. Not used.
   - The examples (Remarks 1-4) are right, in particular Remark 4: (L1) is sufficient, not necessary (two disjoint
     lines that meet mod p). Remark 6's "iff" overstates: Errors 2.
2. **Sec. 2, how the hypotheses are checked.** Correct as recipes (not results). Item 3(a) is M83's Lemma G (its
   normal-form half); item 4 is Lemma G_Lambda (verdict 5); item 5 (Route C) is a plan.
3. **Lemma B, Lemma D, Proposition K, Lemma M, Lemma M', Corollary M''** (Sec. 3). **ACCEPTED (proved).**
   - Lemma B: 1 - T a - U c is a unit at a corner point. Lemma D: with (B1), z_i = y_i - T a_i lie in (Jbar : T), so
     c = (U, z_1, ..., z_4) is a prime with O/c a DVR in T, and (Jbar : T) is c + (T^n); n = infinity iff T is not
     nilpotent modulo Jbar iff a component of V(Ibar + U) through q leaves T = 0; then Jbar = (Ibar + T) ∩ c. Checked.
   - Proposition K: E = p-saturation of (I + U)_q; its image mod p lies in c by (K3); C = (I + T)_q ∩ E has no
     p-torsion by (K2), reduces into (Ibar + T) ∩ c = Jbar, and Lemma N (M83, ACCEPTED) gives C = (I + T U)_q. Correct,
     and it needs neither reducedness nor the embedded primes of Ibar + T.
   - Lemma M' ((b) => (a)): (Jbar : T) = e + (U) with e = (Ibar : T), U - T a in e, a in c, U (1 - T a') in e.
     Correct. Corollary M'': membership is local; at q in Z it is (c) of Lemma M'. Correct; the second form
     ((Ibar + T^2) : T U) + pZ = (1) is (b) at every point of Z.
4. **Lemma S and (K3) from B_s** (Sec. 3). **ACCEPTED (proved)**, given their stated hypotheses.
   - The chart identity the proof needs, checked from the specs (`units.sh`): on T != 0, u~ is a2 = T^-2, a3 = V T^-4,
     n = T U, sig = R T^-2, m = Q T^-1 over B_s, so the U-exponent of a jet monomial in u~ equals its n-exponent in
     B_s (both -e3 + e4 - e5) and the chart rows differ by powers of T; S(u~)[1/T] = S(B_s)[1/a2][T]/(T^2 - 1/a2),
     free of rank 2. The same for v~ (rank 4, a3 = T^-4, a2 = Up T^-2). The deck maps fix every raw coordinate.
   - Lemma S: a root c of the characteristic polynomial at t0 is the residue of f_4 at a point x of the generic
     boundary family; v(1/a2(x)) = 0 gives case (i), > 0 gives a zero of Ibar + U with T != 0 specialising to a corner
     point with Q^2 = c, which lies in BB and carries (B2). Correct; using chi (monic) instead of the minimal
     polynomial is right, since (S1) for chi gives integrality.
   - (K3): with a finite B_s fibre over t0 a prime P of the sheet with T not in P dominates the line, and M83's Lemma G
     over A_(p) for J_1(B_s) ((G1), (G2) checked by M85 and its referee at both primes, M85 REVIEW verdict 5) gives
     p-regularity at its image; the free extension carries it to u~. Correct (the fibre over 3 has 18 points; over
     6 and 19300, 19: `runs/sheet2b_utT_65521.txt`).
5. **Lemma G_Lambda, Proposition V, Corollary V0, Lemma V2, Lemma W** (Sec. 4). **ACCEPTED (proved).**
   - G_Lambda is M83's Lemma G' over Lambda = A_(p); S_P = Lambda[x]_P for a dominating P. It asks nothing at any t0:
     the roots of the leading coefficients (t - 3 for nr2wt and nr3wt) are units of Lambda.
   - Proposition V: L1; a vertical associated prime contains theta (it contains Jbar_k), so (V2) is (N1) of Lemma N at
     P for C = I + theta and (V3) is (N2); then J_P = (I + theta)_P. Correct. V0 is the case without vertical primes.
   - Lemma V2: Ass(Sbar/Jbar) ∩ V(s) = Ass(Gamma) (Sbar/Sat has no s-torsion), and ((Jbar : B0) ∩ Sat)/Jbar =
     Hom(Sbar/B0, Gamma). Correct.
   - Lemma W: the substitution (tau_3, y2', ys', yn2', yn3') = (tau/rho, y2/rho^2, ys/rho, yn2/rho, rho^-2), rho^4 = y3,
     identifies S(nr3wt)[1/y3][rho] with S(a3vwt)[1/yn3'][rho]; both charts use the weights wt, so a row's shift is the
     same in both and the rows differ by the unit rho^s; tau = rho tau_3. (T2f) of a3vwt (M85 REVIEW verdict 2,
     ACCEPTED) holds at every prime above p, so p-torsion of S(a3vwt)[1/yn3']/(I_3 + tau_3) vanishes, and faithful
     flatness carries it down. Correct.
   - In the application to nr3wt, "y2 is a nonzerodivisor on Gamma" already implies the TEST line (every associated
     prime of Gamma contains the prime of W, so y2 not in P gives y3 not in P and B0 not in P); the two lines agree.
6. **cut and cvt at t = 3 mod v (65521).** **Accepted in outline** as unit closures (because of (B2), below); the
   mod-p computations BB, (B1), (K1): **ACCEPTED (exact mod 65521 and 65519, two engines).**
   - Second engine (`review/ref_bb.py`, Singular alone, own transform, 11-12 s per case,
     `review/logs/ref_bb_{utT,vtT}_{65521,65519}.txt`): J2 196 / 256 elements (another variable order than the lane's
     189 / 252; dim 2, mult 70 / 94 agree), Qb = (J2 : T) of vdim 16 / 32, D the lane's degree-9 polynomial at both
     primes, the bad points over t0 = 3 exactly the lane's (cut: R = 0, V = -2/9, Q^2 = -4278 or -20080 at 65521, one
     point of degree 4 at 65519; cvt: R = 0, Up^2 = -9/2, four points of degree 2 at 65521, two of degree 4 at 65519),
     (B1) holds (reduced and (Qb : (t - 3)) + B = (1)), K'' = J2 and T U in K'' (T not): (K1) holds, all four cases.
   - (B2) by Lemma S: `runs/sheet2c_*` read: (S1) holds for every function, the fibre of B_s over 3 has 18 points
     and its Q^2 (resp. Up Q^2) values do not contain the bad values, so case (i) is excluded and the two escaping
     roots land on the two deck orbits of bad points, at both primes. One pipeline (Singular normal forms, flint
     Faddeev-LeVerrier with the Cayley-Hamilton check); the lane's elimination (`runs/sheet_utT_65521.txt`) agrees for
     T^2, V, R; the escaping Q^2 values coincide with the bad points found by two other engines, including the
     orbit structure at 65519 (one point of degree 4, an irreducible quadratic in Q^2), which a wrong characteristic
     polynomial would not reproduce. The lane's thickenings (`runs/thickn.txt`: local length m - 1 per bad point of
     ((Ibar + T U + s^m) : T), m <= 7) bound n >= 6 in Lemma D, consistent with n = infinity. My direct test (the
     saturation (Ibar + U) : T^infinity with t a variable, `review/ref_sheet.py`) gave no answer in 1500 s
     (unfinished). So (B2) rests on one exact pipeline plus strong consistency: **accepted in outline**.
   - (K2): cut by FRECON3 (verdict 11), cvt by M85's vtT basis (M85 REVIEW verdict 2, ACCEPTED); (K3): verdict 4 with
     M85 REVIEW verdict 5. Off BB, theta = T with the same (K2): every corner point over t0 = 3 is covered.
   - Footing: cvt's (T1f) with theta = T off BB (M85 REVIEW verdict 3: its D on one engine, in outline) is now Lemma B
     with BB and D recomputed by a second engine at both primes.
7. **nr2wt at t = 3 mod v (Corollary V0).** **Accepted in outline** (footing: M83's basis over Q(t) and its D = 1,
   M83 REVIEW verdict 9, in outline). The test (Jbar_4 : (t - 3)) = Jbar_4 (`runs/vert_nr2wt_*.txt`, both primes):
   reproduced at 65521 (`review/ref_vert_ms.py`, `review/logs/ref_vert_ms_nr2wt_65521.txt`): my transform from the
   exact rows over Q, in the lane's variable order, writes the lane's msolve input byte for byte (sha256
   e7614fdc580219b5; so the two transforms agree on this chart), msolve 0.11.0 gives 189 elements (484 s, 2 threads),
   Singular finds (Jbar_4 : (t - 3)) = Jbar_4 (6 s). A second engine did not finish: Singular's std of Jbar_4 with t
   a variable, degrevlex 900 s, block order 3300 s (`review/logs/ref_vert_nr2wt_65521*.txt`, unfinished); msolve with
   tau as the first variable was stopped by me after 10 min. M83's basis (`swarm/M83/runs/trecon_nr2wt_k4.txt`) has
   no denominator divisible by 65521 or 65519, (G'1), (G'2) in Singular over Q(t), and 65521 is a validation prime,
   which gives (G'3) there (M83 REVIEW verdict 2). The leading coefficient t - 3 of that basis is harmless at the
   generic point (verdict 5).
8. **nr3wt at t = 3 mod v (Proposition V with VERT, VERT2, Lemma W).** **Accepted in outline** (footing as in
   verdict 7: `trecon_nr3wt_k5.txt`, D = 1 by cluster job 30349429, M83 REVIEW verdict 9; VERT and VERT2 one engine
   pair, two primes, not rerun: the degrevlex basis needs 4.9 GB). VERT: torsion over 3 supported on
   W = {t = 3, tau = yn2 = 0, y2^2 = -(9/2) y3} (one minimal prime, at both primes); VERT2: Sat = (Jbar_5 : (t - 3)),
   e = 1, TEST (V2) 1 and y2 a nonzerodivisor on Gamma, at both primes. So every vertical associated prime has
   y2, y3 != 0, order 1 there, and Lemma W gives (V3). nr3wt is used only on its axis (M83's cover), where this
   applies.
9. **a2vwt and Z2 at t = 3 mod v.** a2vwt (k = 4 at the boundary points with yn2 = 0): **accepted in outline**
   ((T2f) FRECON2, verdict 11, exact over Q relative to Singular; (T1f) D = 1 localised, M83 REVIEW verdict 9, in
   outline; at every class, not only 3). Z2 (theta = T at its triple corner): **CLAIM** ((T2f) FRECON2, verdict 11, at
   every class; (T1f) D = 42 t^2 - 108 t - 5 up to a unit, D(3) = 49 != 0, cluster job 30349452, one engine at 65521
   only, M85 REVIEW addendum).
10. **Item 3: the class t = 3 mod v at 65521.** **CLAIM** (decided: yes; the decisive mod-p steps M86 added also at
    65519).
    - Statement decided: for every algebraic t integral at a place v above 65521 with t = 3 mod v, the rows of chart N
      over (t, 6) have no zero, non-integral at v, with nr2 != 0 (stratum (a) of M83's skeleton on that class).
    - Coverage: M83's cover (M83 REVIEW verdict 6, ACCEPTED) sends every such zero to a boundary point of one of the
      ten units, at the locus where that unit is used (a2vwt at yn2 = 0, nr3wt on its axis, the corners at T = U = 0,
      Z2 at its triple corner), or to the two corners that are empty over the whole line (ZN; Z3 with W = 0, t a
      variable, so t = 3 included). Each unit is closed over t0 = 3: a3vwt, crt, Bs (M85 REVIEW verdicts 3, 5), Bn void
      (verdict 6 there), cut and cvt (verdict 6: theta = T off BB, theta = T U by Proposition K at BB), nr2wt
      (verdict 7), nr3wt (verdict 8), a2vwt and Z2 (verdict 9). Nothing is missing.
    - With strata (u) (the line's mod-p UNIT with t a variable, M61 REVIEW verdict 7) and (n) (empty mod 65521, M83
      REVIEW verdict 7), and since t = 3 mod v is integral and not a guard residue ((c1)-(c3) do not occur), the
      first target on g0 = 6 holds for every algebraic h0 in that class, h0 = 3 (g0 = 2h0) included. This is a
      statement at one prime; it does not cover any other class.
    - Grade: the weakest inputs are Z2's (T1f) (one engine, one prime), the in-outline footing of verdicts 7-9, and
      (B2)'s single pipeline. Every one of them is an exact computation mod p or over Q; none is a numerical step.
11. **Cluster-result checks** (`rules/REFEREE.md`; logs in `rounds/R11/cluster_out/`, rows in `rounds/R10/JOBS.md`
    and `rounds/R11/JOBS.md`).
    - **FRECON3 utT 30380457.** Pinned worktree mhd_m85e at 7e66195 (SUB row 11-24 15:33); the log's checkout
      7e66195a, no restart; `frecon.py`, `ffam.py`, `units85.sh`, `job.sh` at 7e66195 equal HEAD. Input 65521
      1ac4ce6cdf43872d, exact rows 248c1ead32914174 (= local). 75 primes, one leading-monomial set, none dropped;
      hold-outs 65521, 65519, 1000003; 72-prime reconstruction, failures 0, 634 bits, validated at the hold-outs;
      no denominator divisible by 65521 or 65519; Singular over Q 22610 s: G0 1, G2 0 of 25, G1 1 both ways; (G'3) at
      both primes by Singular alone (0 of 172, GB 1 1, 0 of 25). **ACCEPTED (exact over Q, relative to Singular):**
      (T2f) of utT with theta = T at every maximal ideal above 65521 and 65519.
    - **FRECON2 a2vwt 30372107** (k = 4, block order). Pinned mhd_m85c at 1d479b1 (SUB row 11-24 13:50; resubmission
      of 30370916 after a bad node); three starts, every one at 1d479b1f; the M85 scripts at 1d479b1 differ from HEAD
      only in header lines (and job.sh by the later `rad` mode). Hashes as above. 31 primes, none dropped; 28-prime
      reconstruction, failures 0, 321 bits; denominators clean; Singular over Q 7808 s, G0 1, G2 0 of 25, G1 1/1;
      (G'3) at both primes clean. **ACCEPTED (exact over Q, relative to Singular).**
    - **FRECON2 Z2 30370917** (k = 1, degrevlex). Same worktree and checkout at all three starts; hashes as above;
      75 primes, none dropped; 72-prime reconstruction, failures 0, 150 elements, 517 bits; denominators clean;
      Singular over Q 23449 s, G0 1, G2 0 of 25, G1 1/1, DIM 2 mult 74; (G'3) at both primes clean.
      **ACCEPTED (exact over Q, relative to Singular).**
    - **VERT 30489653 (65521), 30489655 (65519)** (degrevlex). Checkout 9fe1779a+dirty (SUB row: 9fe1779; not
      pinned); `vert.py`, `lib86.py` at 9fe1779 equal HEAD. Inputs 1ac4ce6cdf43872d / 0f09dbe751965591; the four
      msolve inputs (daeb5bd28a033bf8, d4086d8e674961d6; 8bab56d1b35a570b, eef77d6ccadd298d) regenerate locally byte
      for byte. msolve 0.11.0 (the cluster's v3 / znver4 builds), 120 elements, 4.88 GB. Reading: "(t - t0)-torsion: 0"
      and A0 + BB1 not the unit ideal mean Corollary V0 does not apply and the torsion meets the axis set-theoretically;
      the lane read it so and asked VERT2. **CLAIM (two primes, one engine pair).** 30489654, 30489656 (block order)
      were cancelled as duplicates: no result.
    - **VERT2 30492525, 30492526.** Checkout bb7d8684+dirty (SUB row: bb7d868); `vert2.py`, `vert.py`, `lib86.py`,
      `cluster/job.sh` at bb7d868 equal HEAD; the cached msolve answers were reused only after a byte comparison of
      the regenerated input. "+dirty": read-only on the cluster (25 Nov 23:0x) the worktree is at 0769c4dd, updated only
      by fast-forward pulls; its 2295 dirty entries are other lanes' run files (M48, M70, X34, X36, X41 JSON and
      untracked `.time` files); none under `swarm/M83`, `M85`, `M86`, `qslib` or `swarm/ORCH`, and those files hash
      equal to the local ones. **CLAIM (two primes, one engine pair)**; the reading is right (verdict 8).
    - **FRECON2 nr3wt 30370912**: running (Open ends 1).
12. **The structural reading** (`result.md` Sec. 6). The two-dimensional components of the fibre over Q at t = 3
    (M85 REVIEW verdict 8) lie on a3v = -(2/9) a2v^2: **exact over Q** (`review/ref_t3fib.py`, Singular minAssGTZ over
    Q, own transform; logs `review/logs/ref_t3fib_*.txt`, 0 s, 32 s, 354 s): a3vwt {tau = yn2 = 0, 2 y2^2 + 9 = 0}
    (a3v/a2v^2 = 1/y2^2); utT {T = R = 0, 9 V + 2 = 0}; vtT {T = R = 0, 2 Up^2 + 9 = 0}. Together with the lane's bad
    points of cut, cvt, nr3wt's W and Z2's triple corner (V = -2/(3t)) every special object found at t = 3 lies on
    3 h0 a3v + 2 a2v^2 = 0. Why: **heuristic / unexplained** (Ideas, U34).
13. **Beyond item 3: cut at t0 = 6 and 19300 (65521).** **CLAIM** (read, not rerun): (B1) `runs/badpts_other.txt`,
    Lemma S `runs/sheet2b_utT_65521.txt` (the escaping Q^2 = 0 resp. -3752 are not fibre values; B_s fibre of 19
    points, so (K3) applies), (K1) `runs/k1c_other.txt`. Only the unit cut is closed there (crt and the e-divisor units
    have their own classes at 6 and 19300). At 27/5 (B1) fails (a double point): Lemma D does not apply as stated;
    correctly reported as unfinished.
14. **Costs, failures, evidence words.** The lane's wording is careful: "closed" is CLAIM, unfinished runs are
    unfinished, nothing is called DEAD. The cost table (`result.md` Sec. 5) matches the logs. Its estimates for the
    plane probes (Next steps 3) are reasonable; see Open ends 5.

## Errors and overstatements

1. **`result.md` line 26 (Sec. 0):** "Its 'first test' on this line is Sec. 2." The first test of I66 (lengths at the
   minimal primes of the corner locus mod p against multiplicities over Q) was not run; Sec. 2 closes cut and cvt by
   Proposition K, i.e. by Lemma L1 in transfer form through Lemma N, and `theorem.md` Sec. 3 itself says that (L1) at
   the bad points is not known. Correct: Theorem L is proved and not tested on this line; Lemma L1 is what is used.
2. **`theorem.md` line 113 (Remark 6):** "Theorem L says: M is flat at q ... iff the special fibre ... is the
   specialisation of its generic fibre as a cycle at every minimal prime, and nothing is hidden at embedded primes."
   Theorem L is a sufficient condition; flatness implies the cycle condition (L2) but not (L1) (Remark 4). Read
   "if" for "iff", or name the embedded primes' condition as "p-regular there", which is Lemma L1.
3. **`result.md` Sec. 1, "What rests on one prime or one run":** it lists the D-certificates of nr2wt, nr3wt, Bs, Z2
   as "accepted in outline or ACCEPTED". Z2's D (30349452) is **CLAIM** (one engine, one prime; M85 REVIEW addendum),
   which makes Z2 the weakest unit of item 3 (verdict 9).
4. **`result.md` Sec. 1 (after the table) and `NOTES.md`:** "Every mod-p step it added holds at 65521 and 65519"
   is right, but the 65519 runs do not make any unit closed at a class mod 65519 (the (T1f) certificates of nr2wt,
   nr3wt, Bs, Z2 exist at 65521 only). Say "consistency at 65519".
5. **`result.md` Sec. 1, "If FRECON2 nr3wt disagrees":** "'65521 dropped' ... would mean" — the job's log already
   shows the 31 families with one leading-monomial set, none dropped, and the reconstruction validated at 65521 and
   65519 (read 25 Nov 23:0x). What is left: HOLDS, an unfinished Singular step, or a G1/G2/(G'3) line other than
   expected; a (G'3) failure at 65521 would mean that msolve's and Singular's mod-p bases disagree, which would also
   put VERT/VERT2 (msolve) in doubt (Open ends 1).
6. **`sheet_summary.txt`:** "escaping = the roots of chi_f(t0, X) that are not values of f on the fibre" does not say
   whether the difference is of sets or of multisets. For the values used it does not matter (the bad values are not
   fibre values at all), but Lemma S needs the set version: say so.
7. **`result.md` lines 27-29 (Sec. 0, by-product):** "... or when its vertical associated primes have order 1: M83's
   bases over Q(t) ... suffice (Proposition V)". Order 1 at a vertical prime is (V2) only; Proposition V also needs
   (V3), p-regularity of I + theta there, which on this line came from another chart (Lemma W, a3vwt's basis over Q
   with t a variable). Correct: bases over Q(t) suffice when the family mod p has no vertical associated prime at t0;
   otherwise the vertical primes need order 1 plus (T2) with k = 1 from somewhere.

## Graph changes

`swarm/sw facts check` passes (0 errors; its one warning, 0e3b3ff8 assuming the refuted accd84a5, is not from this
review). Changed:
- **New 0ccb5a02 "Lemma R with lengths: p-torsion is seen at the associated primes of the special fibre (M86)":** kind
  lemma, group "(AX)(ii-a)", status proved. Statement: Lemmas L1, L2, Theorem L, Corollaries R, T in general form.
  Evidence proved, ACCEPTED (verdict 1).
- **New 0a191581 "Corner and thick units at one residue: Propositions K and V (M86)":** kind lemma, group
  "(AX)(ii-a)", status proved. Statement: Lemma B, Proposition K, Corollary M'', Proposition V, Lemma G_Lambda,
  Corollary V0, Lemma V2 with their hypotheses. Evidence proved, ACCEPTED (verdicts 3, 5); depends on 0ccb5a02,
  2e47fe33, cec55bc5. Lemma S, (K3) and Lemma W (chart identities of the line) are in its note and verdict 4.
- **3bf648c8 "(AX)(ii-a) first target on g0 = 6":** new evidence entry (CLAIM, grade CLAIM; verdict 10 with 6-9):
  stratum (a) over the class t = 3 mod v at 65521, all ten units; with (u) and (n) the first target on the class,
  h0 = 3 included. `missing` rewritten: the other classes (roots of the D of cut, cvt, crt, Z2; Bs, Bn at residues of
  degree > 1), (c1)-(c3), the plane, the step from one prime. Status stays open.
- **2e47fe33:** body note: Lemma R generalised by 0ccb5a02 (no change of statement or evidence).
- `knowledge/graph/layout.toml`: the two new facts after 2e47fe33.
Not changed: 80ed3538, f55883cb (status and level unchanged; 3bf648c8 stays open).

## Knowledge changes

- **K84** (`knowledge/methods.md`) rewritten (and its index line): at a genuine special residue the route closes
  without a basis over Q with t a variable for most units: (T2f) at q is decided at the associated primes of the
  special fibre (0ccb5a02): dominating ones by bases over Q(t), vertical ones by transfer (Lemma N at order 1, or a
  neighbouring chart); at corner points where theta = T fails, theta = T U by Proposition K with three mod-p tests of
  seconds to a minute (where the certificate for T U needed more than 128-380 GB). Costs; Singular alone does the
  corner J2 in 5 s. "Reopen if" updated.
- `knowledge/attempts.md`, "(AX)(ii-a) first target": an M86 line.
- `knowledge/review_log.md`: section "Review of M86 (25 Nov)".

## Ideas and unexplained observations

In `rounds/R11/IDEAS.md`:
- **I66** state: tried by M86: worked, partly. Lemma L proved in general form (0ccb5a02, ACCEPTED); its length test
  was not needed (Proposition K and V close the units by transfer, Lemma L1) and not run on this line.
- **I67** state: unchanged (open), with the pointer: the lifting step it needs is now 0ccb5a02 (Theorem L or
  Corollary T).
- **I68** state: partly: M86's Lemma S treats the e-divisor across B_s and the corner charts (characteristic
  polynomials over F_p(t) of the deck-invariant coordinates); the one-scheme cover is not built.
- **I65** first test updated: item 3 closed; the lane's cost estimates for the three plane probes.
- New **I80**: a certificate polynomial for (T2f) (`theorem.md` Sec. 4 Remark 3; `result.md` Sec. 7): the residues
  where a unit's family mod p has vertical torsion, from one saturation; then Proposition V on the plane, stratified
  by the image of the associated primes (dominating / over a curve / over a point).
- New **I81**: Lemma D for a double bad point (cut at t0 = 27/5) and the other roots of D on the line by Proposition
  K (lane's Next steps 2), crt at the roots of its D with theta = T Z (CERTP rtP: D = 1 at both primes).
- New **U34**: at t = 3 on g0 = 6 everything special lies on 3 h0 a3v + 2 a2v^2 = 0 (verdict 12; exact over Q for the
  fibre components). Pointer from U31.

## Open ends

1. **FRECON2 nr3wt 30370912** (running; restart 3 since 11-25 14:58 on node1425, worktree mhd_m85c at 1d479b1f; at
   23:0x: 31 families, none dropped, 62-element reconstruction from 28 primes, failures 0, 355 bits, validated at
   65521, 65519, 1000003, no denominator divisible by either; Singular over Q under way). Its cluster-result check:
   HOLDS = (T2f) of nr3wt at every class, a second method for verdict 8 (then nr3wt rests on M83's D = 1 and this
   basis, like a2vwt); a time-out or G1/G2 failure = unfinished, nothing changes; a (G'3) failure at 65521 = an
   msolve/Singular disagreement mod 65521: then recheck VERT/VERT2 with Singular alone before relying on verdict 8.
2. **Second engines that would lift grades** (cluster, small): VERT/VERT2 with Singular alone on my transform
   (`review/ref_vert.py nr3wt 5 65521 3 y2`; the msolve basis took 4.9 GB, so Singular may need 10-30 GB); Z2's
   (T1f) certificate in Singular (the msolve run took 22 GB); (B2) directly, from RADP's cached basis of
   Ibar + T U at 65521 (862 elements, `../out/M85/RADP/scr_utP_65521`, 10700 s and 57 GB to build): Singular
   (G : T^infinity) and whether the four bad points lie on it (Lemma D (3)); the same for vtP if its basis exists
   (RADP 30376053 ended out of memory, possibly after the basis). I did not submit them (referees do
   not submit); the orchestrator may request them.
3. **The step from one prime.** Item 3 closes the class t = 3 mod v at 65521 only. A statement for all t on the line
   needs every other residue class at 65521 (the roots of the D of cut, cvt, crt, Z2; Bs and Bn at residues of
   degree above 1; (c1)-(c3)), each by the same tools (I81).
4. **The plane** (I65): the three probes of `swarm/M85/REVIEW.md` Open ends 3, with the lane's cost estimates
   (`result.md` Next steps 3). What item 3 adds to the cost model: bases over Q with the parameter a variable were
   needed only for units whose boundary jumps mod p at the special value (a3vwt, utT, vtT, a2vwt, Z2); the corner
   points and the thick units cost mod-p computations of minutes plus bases over the function field. M85's referee's
   estimate (15-20 % that the route proves f55883cb on the whole plane, given item 3) stands; I would not raise it on
   this lane alone, because the expensive parts (two-parameter mod-p families, (c1)-(c3), the plane chart AN for (u))
   are untouched.
5. **Next step of the lane that I endorse:** the remaining classes of the line at 65521 by the same route (a day,
   workstation), before any plane run, because it tests Proposition K at roots where (B1) fails (27/5).
