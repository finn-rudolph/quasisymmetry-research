Last updated 2026-11-24 15:31 by M85 (Claude Fable 5.2)

# M85 result: M83's route on the line g0 = 6: the family form, the residue classes, the class t = 3

The lane stops because its context is nearly used up (`rules/LANE.md` item 7(b)), with five cluster requests still
answering (CERTP, RADP, FRECON, FRECON2, FRECON3). **Sec. 6 says how to put their answers in; two of them decide item 3.** Evidence words of
`rules/COMMON.md`. Nothing here is refereed; "closed" means CLAIM (mod-p halves at 65521, most of them also at
65519; one engine per step unless a second is named; the lemmas of `theorem.md` unrefereed). (ii-a) is NOT proved; no
fact changes. Lemmas: `theorem.md`. Memory: `NOTES.md`. Scripts `work/`, driver `cluster/job.sh`, logs `runs/`.

## 0. Summary

- **The exceptional residue classes of (T2) are an artefact of using Corollary T one arc at a time.** With t as a ring
  variable (family form, `theorem.md` Sec. 1; it is M83's Lemma N in another ring) (T2) reads: p is a nonzerodivisor
  on Z_(p)[t][x]/J_k. One Groebner basis over Q with rational numbers as coefficients (Lemma G'') proves it at every
  t0 at once. Verified in Singular over Q, with 65521 and 65519 as hold-out primes: a3vwt (k = 1), rtT and vtT
  (theta = T, k = 1); utT: see the note in Sec. 2. No residue class is excluded by these.
- **The only classes left come from (T1)**: the roots of M83's certificate polynomial D(t). They are where the order
  of theta jumps in the family, and for the corner units they go away with theta = the product of the boundary
  variables: D = 1 for the r-corner with theta = T Z at 65521 and 65519 (cluster). u-corner, v-corner, Z2: pending.
- **Bs and Bn need no Groebner basis in Q[x, t].** Singular computes the basis of J_1(Bs) over Q(t) from the exact
  rows in 6 s; Lemma E (`theorem.md` Sec. 3) turns it into (T2) at every boundary point where the family is etale
  modulo p. Bs: (T2) holds over t0 = 3, 6, 27/5 and over every F_p-rational root of its leading coefficients, at both
  primes. Bn is void except over the 12 roots of a polynomial e(t).
- **M83's failed reconstructions (Bn, Bs, qtT) were a matter of form, not of size or of a bug**: its minimal elements
  are block-order elements with t a variable, whose tails are polynomial representatives of enormous height
  (Sec. 1).
- **Item 3, the class t = 3 mod v: not closed yet; no obstruction found; the base needs no blow-up.** Closed there:
  a3vwt, Bs, crt; Bn is void. Waiting only for a verification that is running: nr2wt, a2vwt, nr3wt, Z2. **cut and
  cvt** are reduced to two statements modulo p that are on the cluster: D(3) != 0 for theta = T U (CERTP) and
  "the chart ideal modulo p is reduced at the corner points over t0 = 3" (RADP; hypothesis (R1) of Lemma R,
  `theorem.md` Sec. 4, a lemma written here and not yet used). If both hold, the class is closed (CLAIM). If (R1)
  fails over t0 = 3, that is the concrete obstruction: a non-reduced boundary along the corner curve of u~ and v~.
- The Groebner certificate for theta = product is out of reach (rtP: 94 % of 552503 terms not reconstructed at 1116
  bits): the ideal contains the 20-sheet curve of the e-divisor. Lemma R replaces it.

## 1. Item 1: M83's cluster results

| request, job | answer | what it means |
|---|---|---|
| RECON400 Bn 30353966 | RECONSTRUCTION FAILED at 6200 bits, 54435 failures (54449 at 1116 bits) | diagnosed (`runs/diag_recon_Bn.txt`, `runs/diag_recon_Bs.txt`; `work/diag_recon.py`): the 31 local families are one object (same full sets of leading monomials). 20 of the 21 minimal elements have tails of t-degree 143 with about 2870 terms, of which 1-30 are reconstructed at every number of primes from 4 to 28; one element (leading coefficient of degree 131) has ordinary heights. More primes do not help. Superseded by Sec. 3 |
| RECON400 Bs, RECON400 qtT, Z2U fams/recon/t1fam | cancelled at my request (same form; Z2's block-order families ran out of 64 GB) | superseded by the family form |
| QTT cert 30349464 | D of degree 18 for the q~ corner with theta = T, k = 6; roots 3, 270/91, 149/53, -191/60, -98/129, a quadratic and a factor of degree 11 | cqt is a fallback for Bn + Z2 and is not used; t = 3 would be exceptional for it |
| Z2U cert 30349452 (in at the launch) | D = 42t^2 - 108t - 5 modulo 65521 for theta = T | (T1f) of Z2 off its two roots; D(3) != 0 |
| RECON72 utT 30350455, T1HIGH nr2wt t1fam 30349424 | not in when this was written | arc-form (T2) of cut off the roots of its leading coefficients; a cross-check of D = 1 for nr2wt. Neither is needed any more: cut's (T2) with theta = T is Sec. 2, line utT |

## 2. The units in family form (line g0 = 6; p = 65521; second prime 65519 where stated)

(T1f): Lemma C' with M83's certificates. (T2f): Lemma G'' (`work/frecon.py`: full basis with t a variable, CRT and
rational reconstruction, validation at 65521, 65519, 1000003, Singular over Q for (G'1), (G'2), and (G'3) at both
primes in Singular alone), or Lemma E (`work/etale_ms.py`).

| unit | theta, k | (T1f) | (T2f) | status |
|---|---|---|---|---|
| a3vwt | tau, 1 | D = 1 (M83; 65519: `runs/cert_65519.txt`) | **done**: 78 elements (block order), 122 bits, Singular 3 s (`runs/frecon_a3vwt_k1.txt`) | **closed at every t0** |
| nr2wt | tau, 4 | D = 1 (cluster 30349426) | pending: FRECON (block, 72 primes; at 28 primes one element of 75 is not reconstructed, `runs/hprofile_nr2wt_block.txt`) | (T2f) pending |
| a2vwt | tau, 4; (T1) at order 1, localised at yn2 = 0 | D = 1 (M83; 65519: `runs/cert_65519.txt`) | pending: FRECON2 (reconstruction done here: 139 elements, 321 bits, `runs/fstruct_block.txt`; Singular not run, `runs/frecon_a2vwt_k4.txt`) | (T2f) pending |
| nr3wt | tau, 5 | D = 1 (cluster 30349429) | pending: FRECON2 (reconstruction done here: 62 elements, 355 bits; Singular stopped at the local hour, unfinished, `runs/frecon_nr3wt_k5.txt`) | (T2f) pending |
| Bs | n, 1 | D = 1 (cluster 30349430; referee's rerun) | **done by Lemma E** over t0 = 3, 6, 27/5, 1, 2/3, 9/4, 12345, 31962 and every F_p-rational root of the leading coefficients (14 at 65521), both primes (`runs/etale_ms_Bs.txt`, `runs/qt_std_Bs.txt`). Not tested: the roots of seven factors of degree 2, 2, 2, 6, 6, 9, 11 (`runs/satfib2_Bs.txt`, unfinished) | **closed at every t0 in F_p** (guards apart) |
| Bn | n, 1 | D = 1 (M83; 65519: `runs/cert_65519.txt`) | needed only at boundary points with mp = 0, which exist only over the roots of e(t), degree 12 (65521: the residue 2163 and a factor of degree 11): `runs/bn_mp0.txt` (msolve; Singular at t0 = 3, 6, 27/5, 12345). At 2163 (65519: 61008) the point is simple and on a sheet: Lemma E | **void off the roots of e; closed at its F_p-rational root**; the factor of degree 11 is not tested |
| crt | T, 1 | D of degree 8: 6, 27/5 (double) and five roots of residue names (65521: 19300 and two quadratics; 65519: `runs/cert_65519.txt`) | **done**: rtT, 95 elements (degrevlex), 72 primes, 529 bits, Singular 54 s (`runs/frecon_rtT_k1.txt`) | **closed off the roots of D** |
| crt | T Z, 1 | **D = 1** at 65521 and 65519 (cluster 30365376, 30365380; local `runs/cert_rtP_k1_65521.txt`) | Groebner basis out of reach (FRECON 30367045); Lemma R: (R1) pending (RADP) | pending, needed only at the roots of the line above |
| cvt | T, 1 | D of degree 9 (M83): the roots of crt's D and 3 | **done**: vtT, 223 elements, 28 primes, 391 bits (`runs/frecon_vtT_k1.txt`) | **closed off the roots of D** |
| cvt | T W, 1 | pending: CERTP | Lemma R: (R1) pending (RADP) | pending; decides t = 3 |
| cut | T, 1 | D of degree 9 (M83), the same polynomial | pending: FRECON3 (reconstruction done here, verification unfinished) | (T2f) pending |
| cut | T U, 1 | pending: CERTP | Lemma R: (R1) pending (RADP) | pending; decides t = 3 |
| Z2 | T, 1 | D = 42t^2 - 108t - 5 (cluster 30349452) | pending: FRECON2 (degrevlex, 72 primes). Lemma E does not apply (`runs/z2_corner.txt`) | (T2f) pending |
| Z2 | T U Y, 1 | pending: CERTP (Z2P); T, T U, T Y fail and T U Y passes on thickenings at a root (`runs/thick_Z2.txt`) | not requested | needed only at the two roots of D |

Note on utT (cut with theta = T): the degrevlex basis (172 elements, 26121 terms) is reconstructed from 72 primes
without failures (634 bits, validated at 65521, 65519, 1000003), but the Singular verification over Q did not finish
in 3000 s here (`runs/frecon_utT_k1.txt`, **unfinished**; cluster request FRECON3). Until it answers, cut with
theta = T is not closed anywhere, and hypothesis (R2) of Lemma R for cut is not covered.

"Closed at every t0" means: for every algebraic t integral at a place v above 65521 with t mod v not 0 or -3/4, no
zero of the rows over (t, 6) that comes from a jet reduces into the unit's locus. In the family form there is no
further exception.

## 3. Item 2: which values are special, and in which sense

`runs/jump2_65521.txt`, `runs/jump2_65519.txt` (`work/jump.py`: the fibre of J_1 over t0 + s, s^2 = 0, against a
generic t0; nine J_1 families: a3vwt, Bs, Bn, utT, vtT, rtT and the three corners with theta = product), the same at
both primes:

| value | what happens | evidence |
|---|---|---|
| 3 (g0 = 2h0) | the boundary of the wt-charts jumps in dimension (a3vwt, utT, vtT: fibre dimension 2 instead of 1; the corners of u~, v~ carry a curve); Bs and Bn lose two of their 20 points; (T1) with theta = T fails in the family at corner points of u~, v~ (D(3) = 0) while it holds in the fibre | CLAIM (two primes); `runs/thick_t3.txt`. g0 = 2h0 is also a guard of X41's chart (fact b1f6d4ba) |
| 6, 27/5 | one of the 20 boundary points of Bs (Bn) runs into a corner of u~, v~, r~; the families with theta = T are not flat there (6), D has these roots; with theta = product nothing is seen | CLAIM (two primes) |
| 2/3 | one boundary point of a3vwt leaves the chart (25 instead of 26); the family stays flat | CLAIM (two primes) |
| roots of 42t^2 - 108t - 5 | a boundary point runs into the triple corner of Z2 (D of Z2 with theta = T; they are M83's "149/53", "-191/60") | CLAIM (65521) |
| roots of e(t), degree 12 | a boundary point of the e-divisor has s1v/nr3 = 0 (the only place where Bn is needed); "270/91" is one of them modulo 65521 | CLAIM (two primes: one rational root each) |
| 9/4, 21/8, 15/4, 3/4, 27/4, 1 | nothing changes in the nine families: artefacts of M83's bases over Q(t) for these units (27/4, 9/4, 15/4 come from nr3wt and a2vwt at orders 5 and 4, which were not tested here) | CLAIM (two primes) |
| "-98/129" | special at 65521 (the residue 19300) and NOT at 65519: not a rational number of characteristic 0, the name of a residue of an algebraic value | CLAIM |

In the family form "special" has one meaning only: a root of D for the theta in use. With theta = product the list is
empty for crt (two primes) and, if CERTP answers D = 1, for cut and cvt. U31's question (a common explanation of 3, 6,
27/5, 9/4, 2/3, -98/129): three different mechanisms (the wt-top forms degenerate at 3; a point of the e-divisor
reaches a corner at 6 and 27/5; a point leaves a chart at 2/3), and two non-values (9/4, -98/129).

## 4. Item 3: the class t = 3 mod v

No blow-up of the base at (p, t - 3) is needed: t is a coordinate of S, and Lemma N at a maximal ideal of
Z_(p)[t][x] covers every arc through the residue disc. Per unit:
- closed (CLAIM): a3vwt, Bs, crt (theta = T; D(3) != 0 at both primes); Bn is void over t0 = 3;
- (T1f) done, (T2f) is a verification running on the cluster: nr2wt (FRECON), a2vwt, nr3wt, Z2 (FRECON2; Z2 with
  theta = T, D(3) = 49 != 0); and utT (FRECON3), which cut needs for (R2);
- cut, cvt: with theta = T the certificate has D(3) = 0 and the family order really jumps (`runs/thick_t3.txt`: T is
  in the ideal in the fibre and not modulo s^2, at 4 resp. 8 corner points). With theta = T U (T W) the product lies
  in the ideal modulo s^4 (same log); the certificate is CERTP. (T2) for I + (T U): Lemma R; its (R2) is covered
  (Lemma G'' for I + T, Lemma E' for Bs), its (R1) is RADP.
So the answer to "can a genuine special class be closed" is, as it stands: yes for eight of the ten units with the
generic tools (four done, four waiting for a verification), and for cut and cvt it depends on one reducedness
statement modulo p at the corner curve.

## 5. What failed or is unfinished

- Groebner certificates in Q[x, t] for ideals that contain the 20-sheet curve of the e-divisor: Bn (degrevlex: 424
  elements, 279044 terms, 7 % of a sample reconstructed at 59 primes, `runs/hprofile_Bn_drl.txt`), rtP (cluster, 6 %
  at 72 primes). Unfinished as computations; judged out of reach (heuristic: heights of the order of 10^4 bits or
  more, and no Singular verification of such a basis). Replaced by Lemma E and Lemma R.
- Singular over Q(t) for J_1 of Bn: no answer in 600 s (`runs/qt_std_Bn.txt`, unfinished; not needed).
- Singular verifications over Q that did not fit the local hour: nr3wt (stopped after 1 h 02), a2vwt (not run):
  FRECON2.
- Local runs killed by limits (unfinished): the certificate of utP at 3 GB (`runs/cert_utP_k1_65521.txt`); J_1 of
  utP, vtP, Z2 in 140-150 s; the radical of rtP in 165 s; Bs at residues of degree > 1 (`runs/satfib2_Bs.txt`);
  `runs/etale_Bs.txt` (an earlier, slower form of the etale check).
- Z2: Lemma E does not apply (the triple corner point is not an isolated simple boundary point).
- Not addressed: the guard classes t = 0, -3/4 mod v and t not integral (strata (c1)-(c3)); stratum (u); the plane.

## 6. Pending cluster requests: how to put the answers in

Requests and commands: `cluster/README.md`; rows: `swarm/sw jobs M85`. Every answer is a CLAIM until its
cluster-result check.
- **CERTP** (utP, vtP at 65521 and 65519; Z2P at 65521). Line "D(t) of degree d ... certificate ... : 1" and the
  factors. d = 0: (T1f) of the unit with theta = product at every t0. d > 0: (T1f) off the listed roots; for item 3
  only "3 is not a root" matters. "no relation": the order is not 1; rerun with K = 2.
- **RADP** (utP, vtP, rtP at 65521; utP, vtP at 65519). Lines "C = (J : radical) + (...): unit ideal: 1" (the chart
  ideal is reduced at every corner point, every t0) or "over t0 = 3: ... : 1" (reduced at the corner points over 3).
  With CERTP's D(3) != 0, Lemma R then gives (T2f) for cut (cvt) at the corner points over t0 = 3, **provided
  (T2f) of I + T holds for that unit** (cvt: done; cut: the note under the table of Sec. 2). Then cut (cvt) is closed
  at t = 3. "over t0 = 3: ... : 0": (R1) fails there: the obstruction of item 3 (Sec. 0). "no answer": unfinished; a
  lighter test is to compute the minimal primes of the corner locus only.
- **FRECON** nr2wt (rtP failed; utP, vtP cancelled at my request), **FRECON2** nr3wt, a2vwt, Z2 and **FRECON3** utT: the line
  "FRECON <unit> k=<k>: (T2) in family form HOLDS at 65521 and 65519": the unit is closed at every t0 off the roots
  of its D (nr2wt, nr3wt, a2vwt: D = 1; Z2: off the two roots). "RECONSTRUCTION FAILED": unfinished; rerun with 150 in
  place of 72 in the same scratch (nr2wt: one tall element; Z2: unknown heights).
- **When all are in:** if the five verifications hold (nr2wt, nr3wt, a2vwt, Z2, utT), CERTP gives D(3) != 0 for utP and vtP, and RADP gives (R1)
  over t0 = 3 for both: *for every algebraic t, integral at a place v above 65521 with t = 3 mod v, the rows of chart
  N over (t, 6) have no non-integral zero with nr2 != 0* (stratum (a) of M83's skeleton on the class t = 3; CLAIM,
  one prime for some halves, lemmas unrefereed). Item 3 is then answered yes, and the same computations close every
  class of F_p-rational residues on the line except the roots of the D's that remain.

## 7. What this says about the structure (heuristic unless marked)

- The residue classes that looked like the hard part of M83's route were produced by the method (flatness asked on
  every arc). Asked of the total space, (T2) has no special values at all on this line in the units verified
  (exact relative to Singular and the reconstruction; Sec. 2). What a special value does in characteristic 0, a jump of
  the boundary scheme, is (t - a)-torsion, which the family form does not ask to be absent.
- The (T1) classes are where a zero of one boundary divisor runs into another divisor. They belong to the choice
  of theta, not to the system: with the product of the boundary variables the r-corner has none (CLAIM, two primes).
- t = 3 (g0 = 2h0) is the one value on this line where the top forms of M72's weights degenerate (the boundary gains
  a dimension). It is the same line as a guard of X41's chart. Even there the order of the product theta at the
  corners is 1 as far as tested.
- The ghost at infinity has two kinds of pieces: curves (wt-boundary: Groebner bases with t a variable are small,
  100-500 bits) and the finite 20-point family of the e-divisor (its curve over the t-line has degree above 100:
  bases in Q[x, t] are out of reach, the basis over Q(t) takes seconds). The second kind is where every
  reconstruction of M83 failed.
- For the plane: the family form with (h0, g0) as ring variables removes the special loci of (T2) as well; what
  remains are the zero sets of certificate ideals in F_p[h0, g0] and the cost of the bases. Lemma E and Lemma R need
  no basis for the e-divisor pieces. This changes the referee's cost model ("at least a lane per special line").

## 8. New ideas, observations not explained

- (tool) Lemma E and Lemma R are instances of one principle: p-torsion-freeness at q follows from a statement
  modulo p (unramified, or reduced) plus "every component modulo p is a limit of characteristic-0 points". They may
  serve (i)'s Route C and any place where a mod-p UNIT has to be lifted and Groebner bases over Q are too large.
- (idea) Bn is needed only over the roots of e(t); Z2 only at one point per t. A cover in which the e-divisor is
  treated as one scheme (Bs, Bn and the corners as its charts) would be shorter.
- (idea, I62 again) the 20 boundary points of Bs are zeros of the ratio-form rows on nr2 = 0 and probably not of the
  raw core; with the raw core in the ideal the unit Bs might be void modulo p. Not measured.
- (observation) crt's D over Q is (t - 6)(5t - 27)^2 times an irreducible quintic (factor degrees 1+2+2 at 65521 and
  1+1+3 at 65519); cut's and cvt's have t - 3 in addition. Why 27/5 is a double root is not explained.
- (observation) at 65521 the residue 2163 ("270/91") is a root of e(t), of the q~ certificate and of a leading
  coefficient of Bs: one event (a point of the e-divisor at s1v/nr3 = 0) seen in three charts.

## Next steps

1. Put in CERTP, RADP, FRECON, FRECON2, FRECON3 (Sec. 6): an hour once they are in. This answers item 3.
2. If (R1) fails over t0 = 3: look at the non-reduced structure at the corner curve (primary decomposition modulo p
   of the corner locus over t0 = 3; a day), then a blow-up along it with t - 3 among the functions.
3. Referee: `theorem.md` (Proposition F, Lemmas C', G'', E, E', R; two hours); second engines for the mod-p steps
   that rest on msolve alone (the saturations of `work/etale_ms.py`, `work/bn_mp0.py`).
4. Residues of degree > 1 for Bs and Bn (the factors of degree 2-11): the etale check over the closed points, with
   msolve for the bases (`work/satfib2.py` was too slow in Singular); cluster, hours.
5. Global versions modulo p: the ramification locus of the Bs family (where two boundary points collide) and
   torsion-freeness over F_p[t], to replace the pointwise lists of `runs/etale_ms_Bs.txt` by "every t0"; a day.
6. The plane with (h0, g0) as ring variables: (T1f) certificates in F_p[h0, g0], (T2f) for the wt-type units by
   Lemma G'' (the joint grading I60 may cut the cost), Lemma E for the e-divisor. Cluster; a week. Not started, as
   the brief asks.
