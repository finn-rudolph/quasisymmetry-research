Last updated 2026-11-24 16:36 by the referee of M85 (Claude Opus 5.5)

# M85 review (lane stopped 24 Nov 15:31, context; rules/LANE.md item 7(b))

Referee: Claude Opus 5.5, fresh context, 24 Nov 15:35-16:36, cores 12-15 (`swarm/sw run M85`).
Read: `MISSION.md`, `result.md`, `theorem.md`, `NOTES.md`, `cluster/README.md`, `cluster/job.sh` (head), the scripts
`work/frecon.py`, `work/etale_ms.py`, `work/radp.py`, `work/units85.sh`; M83's `theorem.md` (Sec. 0-9), `REVIEW.md`,
`work/units.sh`, `work/chartlib.py` (chart transform), `work/rows_full.py`, `work/t1cert.py` (head); the logs the
tables cite; the cluster logs listed in the addendum. Facts cec55bc5, 80ed3538, f55883cb; K84; `attempts.md` "(AX)(ii-a)
first target"; IDEAS I60-I64, U31. The orchestrator's question on D_ell (24 Nov, during the review): Open ends 4.
Own checks: `review/` (scripts `ref_fam.py`, `ref_bs.py`, `ref_jump.py`, `ref_cert.py`, `ref_direct.py`; logs
`review/logs/`; commands and times in `review/checks.txt`). All of them build the chart ideals from the exact rows
over Q[t] (`swarm/M83/scratch/g6_N10_Q.json`, sha256 248c1ead32914174) with my own chart transform, not with
`chartlib.py` or `rows_full.py`.

Summary.
- **The main finding holds.** The family form of Corollary T (Proposition F, Lemmas C', G'', Proposition P) is
  correct as stated: it is M83's accepted Lemma N and Lemma G' in the rings Z_(p)[t, 1/g][x] and Z_(p)[x, zg, t].
  p-torsion-freeness of the family ring is exactly what Lemma N needs, and it specialises to every arc whose
  t-coordinate is integral at v with g(t) a unit, special values of characteristic 0 included. It does not reach
  non-integral t (stratum (c1)) or guard residues ((c2), (c3)), and the lane does not claim it does.
- **The verifications reproduce** with an independent transform: (T2f) of a3vwt, rtT, vtT over Q and at both primes;
  Bs at t0 = 3 by Lemma E at both primes; Bn void over t0 = 3 at both primes. The genuine character of t = 3 is
  confirmed over Q: a3vwt, utT and vtT have a 2-dimensional fibre at t = 3 (1-dimensional at t = 7), and Bs loses
  two points. a3vwt and Bs are closed there all the same: the family form closes units at a **genuine** special
  value, which M83's arc form could not.
- **Lemma E, E' and R are correct** (ACCEPTED). One precision on how Lemma E is used (Errors 2), one unstated
  hypothesis in the use of Lemma R (Errors 3), and one overstatement: a failure of (R1) is not an obstruction to the
  statement, only to Lemma R (Errors 1).
- **Item 3 (the class t = 3 mod v) is not decided.** Closed there at 65521: a3vwt, crt, Bs; Bn is void. Open: nr2wt,
  nr3wt, a2vwt, Z2 (verifications on the cluster), cut and cvt (CERTP, RADP, FRECON3). No obstruction has been found.
- **Assessment of the route to the plane** (Open ends 3): the special classes, which M83's referee named as the
  deciding risk, are no longer the wall they looked like; the plane program is still large and several strata are
  unstarted. My estimate rises from at most about 10 % to about 15-20 %, conditional on item 3 closing. The
  orchestrator's question (only special loci meeting D_ell) has a negative answer within any one-prime method (Open
  ends 4).

## Verdicts

1. **Proposition F, Lemma C', Lemma G'', Proposition P** (`theorem.md` Sec. 1). **ACCEPTED (proved).** Read line by
   line.
   - Proposition F is Lemma N (M83, ACCEPTED, fact cec55bc5) for C = J_k in the noetherian ring S = A[x],
     A = Z_(p)[t, 1/g]. Lemma N gives f in S \ q with f theta^k in I; for phi: S -> O' with phi(I) = 0 and
     phi^(-1)(m_O') ⊂ q, phi(f) is a unit, so phi(theta) = 0.
   - Arcs: any DVR O above p and any t_O in O with g(t_O) a unit define phi (t -> t_O, zg -> 1/g(t_O)); the value of
     t_O plays no role beyond its residue. So the arcs with t_O = 3, t_O = 3 + p, or t_O algebraic with t_O ≡ 3 mod v
     are all covered by one maximal ideal q over t0 = 3. Non-integral t_O (c1) and v(g(t_O)) > 0 ((c2), (c3)) give no
     such phi and are not covered; the lane says so (`result.md` Sec. 2, 5).
   - Proposition P: the reduction q' = phi^(-1)(m_O') is maximal (S/q' embeds into a residue field algebraic over
     F_p), contains p, theta, the h_j, and not D when D(t0) != 0. Correct.
   - Lemma C' is M83's Lemma C stopped before the specialisation: (D - theta s - sum h_j s_j) is a unit of Sbar_q.
     Correct.
   - Lemma G'' is M83's Lemma G' with Lambda = Z_(p) and the variables (x, zg, t). Monic over Z_(p) needs the
     denominators of G prime to p (Remark 1); `frecon.py` and my `ref_fam.py` check it.
   - The guard: zg is a ring variable with zg g - 1 in J; every maximal ideal over p has g(t0) != 0. The localising
     functions h_j enter only (T1f); (T2f) from Lemma G'' holds at every maximal ideal above p, the corner points
     included.
   - Same ideal in both halves: the certificates (`t1cert.py`) use the generator's rows mod p in M83's transform (the
     inverse row dropped, zg g - 1 added); `frecon.py` uses the exact rows over Q in the same transform with shifts
     from the supports. The one exact coefficient divisible by 65521 (M83 REVIEW verdict 5) leaves the jet supports
     and so the shifts unchanged. My own transform reproduces J and its reduction (verdict 2, Q2 and P c).
   - Remarks 2 and 3 are right: the model I = (theta, (t - 3) y) has (t - 3)-torsion and no p-torsion; M83's model
     (theta^2 - p theta, (t - 3) theta) has p-torsion in S/J_2 and the family form detects its zero theta = p.
   - Credit: M83's Remark 4 of Sec. 2 already names the "plane form" (parameters as coordinates of S); M83 did not
     use it with Lambda = Z_(p). What M85 adds is that this form removes the (T2) classes, and the checks that it
     does so in practice.
2. **(T2f) by Lemma G'' for a3vwt (k = 1), rtT and vtT (theta = T, k = 1).** **ACCEPTED (exact over Q, relative to
   Singular; mod 65521 and 65519).** The bases G are the lane's reconstructions (`scratch/GF_Q_*.json`); I verified
   them against my own J (`review/ref_fam.py`, logs `review/logs/ref_fam_*.txt`): every leading coefficient 1;
   lead(std(G)) = lead(G) over Q; all 25 generators of J reduce to 0 over Q; no denominator divisible by 65521 or
   65519; at both primes G mod q lies in std(J mod q), is a Groebner basis in its order, and J mod q reduces to 0
   modulo it. Times: a3vwt 10 s (78 elements, 122 bits), rtT 59 s (95, 529 bits), vtT 5.5 min (223, 391 bits).
   utT (cut, theta = T): reconstruction done, Singular verification unfinished (`runs/frecon_utT_k1.txt`; FRECON3).
   A direct Singular std over Q of J_1(a3vwt) with t a variable gave no answer in 20 min (`review/checks.txt` item 7):
   the reconstruction is the cheaper road to these bases.
3. **Units closed in family form on g0 = 6 at 65521.**
   - a3vwt, every residue class (guards apart): **ACCEPTED** ((T1f) D = 1, M83 REVIEW verdict 8; (T2f) verdict 2).
   - crt with theta = T, every class off the roots of its D (degree 8; 3 is not a root, at 65521 and 65519):
     **ACCEPTED** (D checked independently by M83's referee, verdict 8; (T2f) verdict 2). This closes crt at t ≡ 3.
   - cvt with theta = T, every class off the roots of its D (degree 9, with the root 3): **accepted in outline**
     (its D rests on one engine, M83 REVIEW verdict 9; (T2f) verdict 2). It does not cover t ≡ 3.
4. **Lemma E and Lemma E'** (`theorem.md` Sec. 3). **ACCEPTED (proved).**
   - Lemma E: unramified at q gives a strict henselisation A^sh/a (EGA IV 18.4.7); (E2) and faithful flatness give a
     prime P' ⊃ a of A^sh over (0) of A_m; the dimension formula for the flat local map A_m -> A^sh and the
     zero-dimensional generic fibre of A^sh give ht P' = 0, so a = 0 (A^sh is a domain), and flatness descends.
   - Lemma E': M83's Lemma G with Lambda = A_(p) makes J and its saturation agree modulo p over F_p(t), so every
     dominating component of the special fibre lies in Y, the closure of the generic fibre, whose components have
     generic points over (0) of A. Correct.
   - "How it is used": (G2a) + (G2b) prove (G2) correctly (an etale point lies on a branch of its own after
     henselisation, so L points on sheets give L generic points). The saturation test of (c) proves "on a sheet".
     One precision: Errors 2.
5. **Bs in family form.** At t0 = 3 at 65521: **ACCEPTED (exact mod 65521 and over Q(t), relative to Singular and
   msolve).** At every F_p-rational class at 65521: **accepted in outline.**
   - My rerun (`review/ref_bs.py`, own transform; 51 s at 65521, 34 s at 65519): the reduced basis over Q(t) has 15
     elements and vdim 20; the basis over F_q(t) has the same 15 leading monomials at both primes ((G2) directly,
     not through (G2a)/(G2b)); every element made monic is q-integral, 0 of 15 failures ((G1), Gauss valuation). At
     t0 = 3 the fibre has length 18, 18 points, and the fibre of the saturation (J_1 mod q : (t - 3)^inf) is the
     same ideal (msolve -e 1 for the saturation, Singular for the rest; Singular's own saturation ran 15 min without
     an answer and was stopped). The same at 6, 27/5, 2163 (19/19/19) at 65521 and at 61008 at 65519.
   - (T1f): D = 1 at 65521 only (cluster 30349430, M83 REVIEW verdict 10, reproduced there). At 65519 only (T2f) is
     shown, so "both primes" in `result.md` Sec. 0 is (T2f) alone.
   - The list of classes rests on the lane's `runs/etale_ms_Bs.txt` (14 F_p-rational roots at 65521, read, not
     rerun) and on the coincidence of these roots with the roots of the mod-p family (Errors 2), which I checked
     against `swarm/M83/runs/lists_65521.txt` line 75. Residues of degree 2-11 (seven factors) are not covered.
6. **Bn void off the roots of e(t).** **ACCEPTED (exact mod 65521 and 65519; Singular, own transform; the lane's
   msolve agrees).**
   - The reduction is right: M83's step 5 sends to B_n only zeros with mp = s1v/nr3 = T of positive valuation, so
     their reductions have mp = 0; a boundary point of B_n with mp != 0 lies in B_s (m mp = 1).
   - The eliminant of J_1(B_n) + (mp) in t, guards not inverted, is t^2 (t + 3/4)^4 e(t) with e of degree 12 at both
     primes: 65521: (t - 2163) times an irreducible factor of degree 11; 65519: (t - 61008) and factors of degree 2,
     4, 5. e(3) != 0 at both primes, and J_1(B_n)(3) + (mp) is the unit ideal (also at 6, 27/5 at 65521). So Bn
     needs nothing over t ≡ 3.
   - At the F_p-rational root (2163; 61008): one simple point with mp = 0; Lemma E there with (E2) taken from Bs
     through the overlap: **accepted in outline** (argument right: Y does not depend on the chart; I did not rerun
     the B_n fibre test).
7. **Lemma R** (`theorem.md` Sec. 4). **ACCEPTED (proved).** The p-power torsion N lies in every prime not containing
   p; by (R2) and (R1) it lies in pM; then N = pN and Nakayama. Its **use for cut and cvt at t0 = 3: accepted in
   outline** with one unstated hypothesis (Errors 3), and with (R1) itself pending (RADP). The (R2) argument is right:
   components of V(Ibar + T U) through a corner point lie in T = 0 (covered by p-torsion-freeness of I + T: minimal
   primes of a p-torsion-free ring avoid p) or in U = 0 off T = 0 (dominating sheets of B_s, covered by Lemma E').
8. **Item 2: the special values** (`result.md` Sec. 3).
   - t = 3, 6, 27/5, 2/3 are genuine: **exact over Q** (`review/logs/ref_jump.txt`, Singular over Q at the rational
     point against t = 7). At t = 3 the fibre of J_1 has dimension 2 instead of 1 for a3vwt, utT, vtT, and Bs has 18
     points instead of 20; at 6 and 27/5 Bs has 19 points (a point of the e-divisor leaves the chart: it runs into a
     corner); at 2/3 a3vwt has multiplicity 25 instead of 26. The fibres at 6, 27/5 are unchanged in a3vwt, utT, vtT.
   - The artefacts 9/4, 21/8, 15/4, 3/4, 27/4, 1: **CLAIM** (two primes, one engine). 27/4, 9/4, 15/4 come from
     nr3wt, a2vwt, which were not tested, as the lane says.
   - "-98/129" is the name of the residue 19300 at 65521 (26410 at 65519, where Bs is generic): **accepted** (a
     rational special value would be special at both primes).
   - In family form most of this no longer matters: only roots of the D in use are exceptional.
9. **Diagnosis of M83's failed reconstructions** (`result.md` Sec. 1; `runs/diag_recon_Bn.txt`). **Accepted in
   outline** (heuristic). 20 of Bn's 21 minimal block-order elements are monic in t with tails of t-degree 143 whose
   reconstructed terms stay at 1-30 from 4 to 28 primes; RECON400 (6200 bits) did not help. The cause is the form of
   the object (block-order elements over Z[t]), not its size over Q(t) (Bs: 15 elements over Q(t) in 6 s), and not a
   bug (one element reconstructs steadily). "Not of size" in `result.md` should read "not of the size over Q(t)".
10. **Item 3, the class t = 3 mod v (65521), per unit.** **Not decided.**

    | unit | at t ≡ 3 | evidence | what is missing |
    |---|---|---|---|
    | a3vwt | closed | verdicts 2-3 (ACCEPTED) | - |
    | crt | closed (theta = T) | verdict 3 (ACCEPTED) | - |
    | Bs | closed | verdict 5 (ACCEPTED at t0 = 3) | - |
    | Bn | void | verdict 6 (ACCEPTED) | - |
    | nr2wt | (T1f) D = 1 | cluster 30349426 (M83 verdict 9) | (T2f): FRECON nr2wt |
    | nr3wt | (T1f) D = 1 | cluster 30349429 | (T2f): FRECON2 nr3wt |
    | a2vwt | (T1f) D = 1 localised | M83 local | (T2f): FRECON2 a2vwt |
    | Z2 | (T1f) D(3) != 0 (theta = T) | cluster 30349452 (addendum) | (T2f): FRECON2 Z2 |
    | cut | theta = T fails (D(3) = 0, genuine) | `runs/thick_t3.txt` | CERTP utP 65521, RADP utP 65521, FRECON3 utT |
    | cvt | theta = T fails (D(3) = 0, genuine) | `runs/thick_t3.txt` | CERTP vtP 65521, RADP vtP 65521 |

11. **The lane's evidence words.** Correct throughout: "closed" is CLAIM in `result.md`, unfinished runs are called
    unfinished, nothing is called DEAD. The cluster requests were well argued and cancelled where the method changed.

## Errors and overstatements

1. **`result.md` Sec. 0 (item 3 bullet), `theorem.md` Sec. 4 (last paragraph), `cluster/README.md` RADP "Answers":**
   "If (R1) fails over t0 = 3, that is the concrete obstruction". (R1) is sufficient for (T2f), not necessary: a
   special fibre that is not reduced is compatible with flatness (Z_(p)[x]/(x^2) is p-torsion-free; M83's boundaries
   are thick on purpose, K84). A "0" from RADP means **Lemma R does not apply** at those corner points. The statement
   is then still open; an obstruction would be p-torsion of S_q/(I + T U)_q (or a failure of (T1f)). Next tools in
   that case: a length version of Lemma R (Ideas, I66), or a blow-up of the corner curve.
2. **`theorem.md` Sec. 3 "How it is used", `work/etale_ms.py` last line:** "at the other t0 that are not roots of the
   higher-degree factors, M83's Lemma G' applies with G". Lemma G' at the residue t0 needs (G'3): J_1 mod p at t0 must
   have the leading ideal <LM(G)>. Off the roots of G's leading coefficients, G mod p at t0 is a monic Groebner basis
   of an ideal that contains J_1(t0), but J_1(t0) can be smaller (extra points mod p). (G'3) holds off the roots of
   the leading coefficients of the **mod-p family** of J_1 as well (Gianni-Kalkbrener and (G2)). `etale_ms.py` adds
   only the roots of G's coefficients to its list. At 65521 the two root sets coincide (14 residues, against M83's
   list (b), `swarm/M83/runs/lists_65521.txt` line 75), so the claim "every F_p-rational t0" stands there; at 65519
   the family's roots were not compared. Correct statement: the classes covered are the F_p-rational residues; Lemma E
   is used at the roots of G's and of the family's leading coefficients, Lemma G' elsewhere.
3. **`theorem.md` Sec. 4, (R2) for components in U = 0:** "is the generic point of a sheet of its boundary family"
   needs that the boundary fibre of B_s over t0 is finite (otherwise a component of the special fibre could lie over
   t0 alone and Lemma E' says nothing about it). Over t0 = 3 it is finite (18 points, verdict 5). State the hypothesis.
4. **`result.md` Sec. 8, observation on crt:** "crt's D over Q is (t - 6)(5t - 27)^2 times an irreducible quintic".
   The certificate D exists only modulo p; the factor degrees at two primes fit that guess. It is a conjecture
   (heuristic), not a statement over Q.
5. **`result.md` Sec. 1:** "a matter of form, not of size or of a bug". The heights are large (above 6200 bits for
   Bn's block-order elements); what is small is the object over Q(t). See verdict 9.
6. **`result.md` Sec. 0, Bs "at both primes":** (T2f) at both; (T1f) (D = 1) at 65521 only (verdict 5).

## Graph changes

`swarm/sw facts check` passes (0 errors). Changed:
- **New 2e47fe33 "Family form of the thick-boundary Nakayama step; etale and reduced-fibre criteria (M85)":** kind
  lemma, group "(AX)(ii-a)", status proved. Statement: Proposition F, Lemmas C', G'', E, E', R with their
  hypotheses. Evidence: proved, ACCEPTED (verdicts 1, 4, 7); depends on cec55bc5.
- **80ed3538 "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0":** new evidence entry (CLAIM, grade CLAIM; verdicts
  2-3, 5-6, 10): the family form on g0 = 6 at 65521 (a3vwt and crt at every class, t ≡ 3 included; cvt off the
  roots of its D; Bs at every F_p-rational class; Bn void off the roots of e(t) and closed at its F_p-rational root).
  `missing` rewritten for the pending pieces. M83's entry is kept: its other units (nr2wt, nr3wt, a2vwt) stand on it.
- **cec55bc5:** body note pointing to the family form (no change of statement or evidence).
Not changed: f55883cb (nothing here is decided for the statement).

## Knowledge changes

- **K84** (`knowledge/methods.md`) rewritten: the (T2) bullet and the residue-class bullet now say that the (T2)
  classes are artefacts of the arc form (family form: one basis over Q with t a variable, or Lemma E / Lemma R where
  that basis is out of reach), that only the roots of the certificate D remain and that theta = the product of the
  boundary variables removes them at a corner (rtP), with the reconstruction diagnosis (block-order heights; bases
  over Q(t) are small) and M85's costs; index line updated.
- `knowledge/attempts.md`, "(AX)(ii-a) first target": an M85 line.
- `knowledge/review_log.md`: section "Review of M85 (24 Nov)".

## Ideas and unexplained observations

In `rounds/R10/IDEAS.md`:
- New I65: the family form on the plane, with (h0, g0) as ring variables: (T1f) as certificates D(h0, g0) mod p;
  (T2f) of the order-1 wt-units from the line by I60's scaling; Lemma E and R globalised mod p for the e-divisor
  pieces (the lane's Next steps 5-6; my cost remarks).
- New I66: Lemma R with lengths instead of reducedness (mine): if the special fibre has no embedded primes at q and,
  at each of its minimal primes, its length equals the characteristic-0 multiplicity, p is a nonzerodivisor. The
  fallback if RADP answers "(R1) fails"; it also makes I61 local.
- New I67: one principle behind Lemma E and Lemma R (the lane's tool idea, `result.md` Sec. 8): p-torsion-freeness
  from a mod-p statement plus liftable components, for any place where a mod-p UNIT must be lifted and bases over Q
  are too large ((i)'s Route C).
- New I68: the e-divisor as one scheme (the lane's idea, `result.md` Sec. 8): Bs, Bn and the corner pieces as charts
  of one boundary family; a shorter cover.
- State changes: I61 partly (Lemma E is its etale, length-1 case; not used as stated); I63 worked, in another form
  (the (T2) classes vanish in family form; what remains is the roots of D); I64 not used; I62 unchanged (the lane's
  remark is recorded there). U31 rewritten: partly explained (three mechanisms; t = 3 genuine over Q; -98/129 a
  residue name), with the lane's two new observations (crt's D, the residue 2163 in three charts).

## Open ends

1. **Pending cluster answers** (`swarm/sw jobs M85`). `result.md` Sec. 6 is a sufficient brief for the follow-up agent,
   with these changes:
   - RADP "over t0 = 3: ... : 0" means Lemma R does not apply (Errors 1), not an obstruction. Next: I66 or a blow-up;
     not a DEAD.
   - RADP "1" is a decisive mod-p step: it needs the second prime (the 65519 jobs) or a second method (for instance
     minAssGTZ of the corner locus) before a fact changes. Singular's radical over F_p with t a variable is the only
     engine there.
   - For every answer: input hash (65521: 1ac4ce6cdf43872d; 65519: 0f09dbe751965591; exact rows 248c1ead32914174),
     the checkout in the log, 65521 not among dropped primes for FRECON*.
   - Bs and Bn need nothing more for t ≡ 3. Z2P (CERTP) and the 65519 runs are not needed for item 3.
2. **The smallest set of answers that decides item 3** (at 65521): CERTP utP and vtP at 65521 (3 not a root of D);
   RADP utP and vtP at 65521 ("over t0 = 3: 1"); FRECON3 utT; FRECON nr2wt; FRECON2 nr3wt, a2vwt, Z2. Nine answers.
   If all are as hoped, item 3 is answered yes (CLAIM at one prime). If FRECON* fail to reconstruct, more primes
   (150) in the same scratch; if RADP fails, I66.
3. **Assessment of the route to the plane** (judgment, not evidence).
   - What changed: M83's referee put the deciding risk in the special residue classes, each needing a local
     mixed-characteristic analysis. In family form a genuine jump of the boundary in characteristic 0 is
     (t - a)-torsion and costs nothing: a3vwt and Bs are closed at t ≡ 3 although their boundaries jump there over Q
     (verdict 8).
     The (T1) classes are where theta is badly chosen, and theta = product removes them at the r-corner. If item 3
     closes, no special line needs a lane of its own.
   - What did not change: the plane program. (u) needs the plane chart AN (M84's runs); (n) the plane run (N1PLANE);
     (c1) parameter infinity and (c2)/(c3) guards that are non-units at v are not started; the e-divisor units need
     Lemma E on the plane, where its pointwise use does not scale (the exceptional residues become curves with
     about p rational points each), so a global mod-p form (etale locus, no vertical components) has to replace it;
     the corner units need Lemma R or I66 on the plane; and (T1f) needs plane certificates mod p (the line's took up
     to 1 h and 22 GB for Z2 with theta = T; utP was killed at 3 GB locally). Bases in Q[x, h0, g0] are not
     credible for k > 1 units; I60's scaling covers the order-1 wt-units only.
   - Estimate: from at most about 10 % (M83's referee) to about 15-20 % that this route proves f55883cb on the whole
     plane, conditional on item 3 closing on the line; about 10 % as before if RADP fails and I66 does not rescue
     it. What keeps it low is not the special classes any more but the volume of unstarted strata and the cost of
     the mod-p steps with two parameters (the line's RADP already needs 256 GB jobs).
   - Next step (before any plane run): finish item 3; then one plane probe per difficulty: the (T1f) certificate of
     a3vwt with (h0, g0) as variables mod p (cluster), I60's scaling check for one unit (minutes), and Bs over
     Q(h0, g0) (Singular std, one run) with a global mod-p etale test. These three give the plane's cost model.
4. **The orchestrator's question: can the special lines outside D_ell be dropped?** Within any method that uses one
   prime (or finitely many), no.
   - The route excludes residue classes at v | p. A real point of D_ell (g0/h0 > 4 or < 0) can lie in the class of
     t = 3 (g0/h0 = 2) at v: p-adic closeness ignores the real geometry. The class must be closed at that prime, or
     the point excluded at another prime; with finitely many primes the points ≡ 3 at all of them form an infinite
     set (CRT; M83 REVIEW Errors 1).
   - Varying the prime with the point needs the route at almost every prime, in particular the UNIT (stratum (u)) at
     almost every prime. That is equivalent to the statement over Q (a Qbar-point is integral at almost every place),
     so it is circular.
   - A sound characteristic-0 version needs an explicit localisation of the failure set F (the (h0, g0) over which a
     jet exists; constructible over Q): if F ⊂ {Delta = 0} for an explicit Delta in Q[h0, g0], only the components
     of Delta = 0 that meet D_ell need work, each as a curve statement, and the route's own special lines play no
     role. Such a Delta comes from a certificate of the generic statement over Q(h0, g0) (a representation of 1;
     Delta = its common denominator) or from an eliminant over Q. The bare fact that the generic statement holds
     gives the existence of a Delta, not Delta, and does not help. Computing the certificate over Q(h0, g0) is the
     plane problem over Q itself (M27's plane runs; the K67 plan), and its Delta would have many components, most of
     them spurious and many meeting D_ell. Height bounds plus many primes would also work in principle; their size
     makes them useless here.
   - On the restriction itself: the line g0 = 2h0 lies outside D_ell, so the statement on that line is not needed.
     But its residue class at p is needed, and closing the class closes the line with it at no extra cost.
   - The good news is the family form: t = 3 is an artefact of the method in the sense the orchestrator suspects, and
     the cure is the family form with a well-chosen theta, not a restriction to D_ell. The special lines outside D_ell
     then cost what any line costs.
5. **Other next steps of the lane that I endorse:** residues of degree > 1 for Bs, Bn (cluster, hours); the
   ramification locus of the Bs family mod p (a day; it is also the plane's question). Not endorsed as stated: a
   blow-up "with t - 3 among the functions" before I66 has been tried.

## Addendum 2026-11-24 16:36: cluster-result checks

Logs in `rounds/R10/cluster_out/M85_CERTP/`, `M85_FRECON/`, `M83_QTT/`, `M83_Z2U/`, `M83_RECON400/`, rows in
`rounds/R10/JOBS.md`, against `swarm/M85/cluster/README.md` and `job.sh`.
- **CERTP rtP 30365376 (65521), 30365380 (65519).** Checkouts 44f643de (the pinned worktree of the SUB row); input
  sha256 1ac4ce6cdf43872d and 0f09dbe751965591, equal to the local files; the command is the README's (theta = T Z,
  localised at T = Z = 0, k = 1). 722 elements, 94 s / 87 s, 1.7 GB. "D(t) of degree 0 ... certificate reduce(D
  theta^k, G) == 0: 1": (T1f) of the r-corner with theta = T Z at every t0, at both primes. **Reproduced at 65521
  in Singular alone** with my own transform (`review/ref_cert.py`: std of Ibar + (T^2 Z, T Z^2) + (zg g - 1),
  degrevlex, t a variable, 769 elements, 522 s; T Z reduces to 0; `review/logs/ref_cert_rtP_65521.txt`). Grade:
  **ACCEPTED (exact mod 65521, two engines)**; at 65519 one engine. Not used for item 3 (crt is closed at t ≡ 3
  with theta = T); it shows that theta = product removes the (T1) classes of a corner.
- **FRECON rtP 30367045.** Checkout 068acae1; inputs as above; 75 families, one structure (722 elements, sha256
  ed61d45f139a5242), none dropped; 519325 of 552503 terms not reconstructed at the 1116-bit bound:
  **unfinished**. The lane's reading (heights of about 10^4 bits, out of reach) is a heuristic; the request was
  correctly not repeated.
- **QTT cert 30349464 (M83).** Checkout 765ee61c; qtT, theta = T, k = 6, localised at Y = 0; 187 elements, 10411 s,
  70 GB; D of degree 18 with roots 3, 149/53, -191/60, 270/91, -98/129 (residue names) and factors of degree 2 and
  11; certificate 1. **CLAIM** (one prime, one engine). cqt is a fallback and not used; t ≡ 3 is exceptional for it.
- **Z2U cert 30349452 (M83).** Checkout 765ee61c; Z2, theta = T, k = 1, localised at U = Y = 0; 156 elements, 3842 s,
  22 GB; D = t^2 + 37438 t + 7800, which is (42 t^2 - 108 t - 5)/42 modulo 65521 (checked), roots 16074 ("149/53")
  and 12009 ("-191/60"); certificate 1. **CLAIM** (one prime, one engine): (T1) of Z2 at its triple corner off two
  classes; D(3) != 0, so t ≡ 3 needs only Z2's (T2f).
- **RECON400 Bn 30353966 (M83).** One preemption, restart from scratch at checkout 78d3fd11; exact rows reproduce;
  400 primes, 21 minimal leading monomials, 54435 failures at the 6200-bit bound: **unfinished**; superseded for Bn
  by verdict 6 (Bn needs no basis in Q[x, t]).
- **NOTE rows** (12:46, 13:50, 14:48): cancellations of RECON400 Bs, qtT, Z2U (block-order families), FRECON hprof
  Bn, Bs and FRECON utP, vtP on M85's word. Consistent with the lane's reasons; no result.
- Not yet answered (not waited for): CERTP utP, vtP, Z2P; RADP (5 jobs); FRECON nr2wt; FRECON2 (3 jobs); FRECON3
  utT; M83's RECON72 utT 30350455 and T1HIGH nr2wt 30349424.
- Graph: the CERTP rtP answer is in the 80ed3538 entry's note (not needed for its covers); attempts ledger: the M85
  line.
