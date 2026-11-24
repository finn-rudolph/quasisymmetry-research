Last updated 2026-11-24 11:20 by the referee of M83 (Claude Opus 5.5)

# M83 review (lane ended 24 Nov 10:41)

Referee: Claude Opus 5.5, fresh context, 24 Nov 10:45-11:20, cores 12-15 (`swarm/sw run M83`, up to 6 GB).
Read: `MISSION.md`, `PRIOR_ART.md` (Sec. 3-4), `CHECKPOINT_1.md`, `result_cp1.md` (skimmed), `result.md`, `theorem.md`
(all), `NOTES.md` (all), `cluster/README.md`, `cluster/job.sh`; the scripts `work/units.sh`, `chartlib.py`, `tfam.py`,
`trecon.py`, `t1cert.py`, `corner.py`, `cover.py`, `h0_exact.py`, `joint_grading.py`, `chart72Q.py` (header) and the
generator `swarm/M72/prior/chart72.py` (all of it); the logs the tables cite; the cluster logs of the eleven M83 jobs
that had ended by 11:10 (`rounds/R10/cluster_out/M83_*/`). Facts f55883cb, 80ed3538, b9112a7a, ae723db4, 80e146af,
a4731932; K53, K56; `knowledge/attempts.md` "(AX)(ii-a) first target".
Own checks: scripts and logs in `review/`, commands and times in `review/checks.txt`. My chart transform, corner,
certificate, pointwise and basis checks (`review/indep*.py`) are written independently of the lane's `chartlib.py`
and read the exact rows over Q[t]; the reconstruction and the certificates were also rerun with the lane's own
scripts on regenerated inputs.

Summary. **The lemmas are right as stated (ACCEPTED), and so is the cover of Sec. 9.2 (ACCEPTED).** Every
non-integral zero over the line reduces into one of the ten units or one of the two empty corners. The computations
reproduce: (H0), one certificate with D = 1 (in two engines and at two primes), the Bs certificate of the cluster, a
Lemma G' reconstruction (crt, identical), the empty corners and (n1). Six units are closed: a3vwt, a2vwt, nr3wt,
nr2wt, crt, and cvt (since cluster job 30350456). Four are open: Bs, Bn and cut lack (T2), Z2 lacks both halves.
Three corrections matter:
- the exceptions are residue classes at the place above 65521, not finitely many values of t. Each class holds
  infinitely many rational t, and no finite set of further primes removes them (Errors 1);
- result.md Sec. 5 has one wrong instruction (Errors 2);
- every Lemma G' reconstruction for the e-graded units overflowed (Bs and Bn above 1116 bits on one line).
On the plane, a new observation cuts the characteristic-0 cost for most units: the wt-top forms are jointly
homogeneous with (h0, g0), exactly (verdict 16). It does not touch the hard part: the residue classes of the genuine
special values, which need local mixed-characteristic analysis (Open ends).

## Verdicts

1. **Lemma N, Corollaries T, E, R** (`theorem.md` Sec. 2). **ACCEPTED (proved).** Read line by line.
   - Nakayama on C_q/I_q, with (N2) used exactly once (p s in C_q gives s in C_q).
   - The last clause needs phi^(-1)(m_V) ⊂ q; in the arc form q is the maximal ideal of the reduction point, so this
     holds.
   - Corollary T: a zero of a chart has theta != 0 (theta = tau, T = tau/U or n = 1/s1v), so phi(theta)^k = 0 in a
     domain is the contradiction.
   - Remark 6 (theta^k in I(Pbar)_q iff theta^k in (I + theta^(k+1))(Pbar)_q) is correct, also for theta = T and n:
     the generators of I + theta^(k+1) are the rows with their terms divisible by theta^(k+1) dropped.
   - Remark 2's example (tau^2 - p) is right: (T2) needs characteristic-0 input.
   - The use with (T1) at order 1 and (T2) at order 4 (a2vwt) is correct: (T1) at order k implies (T1) at every
     order k' >= k, and Corollary T needs both halves at one k' only.
2. **Lemmas F, F', G, G'** (Sec. 3). **ACCEPTED (proved).**
   - Lemma G': division by a monic G over Lambda and uniqueness of remainders (G'1) give S = (G)S ⊕ Std and
     LM((Gbar)) = <LM(g_i)>; then (G'2) and (G'3) give (G)S = J + m(G)S, and Nakayama ends the proof.
   - The base change to the arc's O is local, and flatness and the equality at maximal ideals over m survive it
     (CHECKPOINT_1 verdict 2 agrees).
   - The counterexample (x(px - 1), p(px - 1)) is right.
   - How the lane gets (G'3) (`trecon.py`) is sound, and needs less than the lane lists:
     - 65521 is a validation prime, so G mod 65521 equals msolve's minimal family elements at 65521;
     - those lie in the family ideal (zg = 1/guard), so Gbar(t0) ⊂ Jbar(t0) wherever the leading coefficients of G
       and the guard do not vanish at t0;
     - (G'2) gives Jbar(t0) ⊂ (Gbar(t0)), so the two ideals are equal, and (Gbar(t0)) has leading ideal <LM(g_i)>
       by (G'1).
     - Hence part (b) of the exceptional lists (all leading coefficients of the mod-p family of J_k) is not needed
       where part (a) is known (Errors 4).
   - Coefficient check: the leading coefficients of G are monic in t (msolve normalises) with p-integral
     coefficients. By Gauss's lemma, their irreducible factors over Q reduced mod p give exactly the residues where
     G is not monic over Lambda. trecon.py prints "divisible by 65521" for the integer denominators.
3. **Lemma V and Lemma V' with the overlap and empty-corner remarks** (Sec. 4; Sec. 6 item 1). **ACCEPTED
   (proved).**
   - Valuations as stated; mu-covers and the roots U^(omega_c) = u_c are taken in finite extensions.
   - The strict-transform variable T = tau/U^(omega_tau) reduces to 0 as soon as tau does not attain the minimum
     ("only at c" is not needed).
   - The overlap remark: if a coordinate is a unit at the reduction, it attains the extremum, so the zero is integral
     in that chart too.
4. **Lemma C** (Sec. 9.1) **and `work/t1cert.py`.** **ACCEPTED (proved);** the program implements it.
   - The certificate is a reduction to zero modulo msolve's basis, checked in Singular. It is a representation in
     (G), so its soundness rests only on msolve's output lying in J; the minimality of D needs G to be a Groebner
     basis, but soundness does not.
   - The localisation h theta^k and the guard variable zg are used as the proof needs.
   - The chart shifts come from the full mod-p rows, and their jet supports equal those over Q (verdict 5), so the
     mod-p chart ideal is the reduction of the integral one.
5. **Lemma S and (H0) on the line** (Sec. 0). **Lemma S ACCEPTED (proved); (H0) on the line ACCEPTED (exact,
   relative to M52's split core 80e146af).**
   - Lemma S is trivial algebra. Its premise, that chart B is A/LA after eliminating s1v and chart AN is A[1/L], I
     checked in the generator itself (chart72.py step 4): chart B substitutes s1v through L (unit coefficient) into
     the same list of polynomials chart N uses, strips units and dedupes; chart AN puts L into the inverse. Nothing
     else differs.
   - Its inputs are CLAIM: chart B on the plane at two primes (M52, refereed); chart AN on the plane at 65521 is
     M61's unrefereed run and is not in the graph (b9112a7a lists it as missing; Errors 5).
   - (H0) reproduced, with the same hashes (g6_N10_Q 248c1ead32914174, g6_N10_65521 1ac4ce6cdf43872d):
     - the exact rows reduce term by term to the generator's rows at 65521, 65519, 1000003 and 2147483629
       (`review/h0cmp.py`, own code);
     - one exact coefficient is divisible by 65521: row r15, t^8 s1v nr2^3 nr3, -8583251/304 = -131·65521/304.
       That is why the lane's log counts 36698 terms against 36699. The jet support is unchanged, so the chart
       shifts mod 65521 are those over Q (`review/vanish.py`);
     - the necessity half (a jet gives a zero of the rows): the dropped a6v row, the unit-pivot eliminations
       (a4731932), the stripped units and the ratio substitution are all valid where nr2 and the guards do not vanish.
   - **New: (H0) holds on the plane too, exactly.** chart72Q.py without `--line` runs in 5.5 s. Its rows (integral)
     reduce at 65521 and 65519 to the generator's plane rows up to a constant per row, with the same jet supports
     (`review/h0plane.py`, `review/logs/h0plane.txt`).
6. **The cover of stratum (a) on the line** (Sec. 9.2). **ACCEPTED (proved).**
   - Steps 1-5 are an exhaustive case split on which coordinates attain the extremal rates:
     - wt: a3v, then nr2, then a2v, then nr3; otherwise the s1v vertex;
     - the vertex blow-up (1; 2, 4, 2, 1): tau, y2, y3, yn2; otherwise q~;
     - the origin of q~ with (1; 2, 4, 3): T, Up, Vp, R.
   - Each case lands where its unit's (T1) was shown:
     - a2vwt at yn2 = 0 (localised certificate);
     - nr3wt on its axis;
     - cut, cvt, crt at their corners (localised at U, W, Z);
     - Z2 at its triple corner;
     - Bs and Bn on all of n = 0.
   - The corner zeros of Z3 have W != 0, so they lie in Z2; the Z3 corner with W = 0 and the ZN corner are empty.
   - **Referee's check** (`review/cover_ref.py`, `logs/cover.txt`). The 9.2 algorithm on valuation vectors,
     verified against the chart formulas of `work/units.sh`: every chart coordinate integral, theta and the
     localising functions with positive valuation.
     - 346703 vectors (the box [-5, 5]^5 and 200000 random rationals), 0 failures;
     - positive control with two corrupted charts: 236 failures.
   - The lane's `cover.py` tests whole-chart cones, a weaker statement than the loci the text uses, but with the
     same union. It reports 0 uncovered vectors with Z3 and ZN in the box [-4, 4]^5, and 226 (all nr3-dominant)
     without them. So it checks the cones; the text proves the cover.
7. **The empty corners and (n1) on the line.** **ACCEPTED (exact mod 65521; two engines).**
   - Triple corner of ZN: the unit ideal over the whole line. Z3 with W = 0: the unit ideal. Z3's zeros are R = 0,
     W^2 = -3t/2; Z2's corner point is R = 0, V = -2/(3t).
   - Reproduced with the referee's own transform and Singular, at 65521 and 65519, 0.1 s each
     (`logs/indep_corners.txt`).
   - (n1) (rows on nr2 = 0, t an unknown, guards inverted): the unit ideal at 65521 and 65519, msolve and Singular,
     1 s (`logs/n1_line.txt`).
   - Stratum (n) on the line is empty for the same reason: an integral zero with nr2 in the maximal ideal reduces
     to a zero on nr2 = 0.
8. **Units a3vwt and crt.** **ACCEPTED (exact mod 65521 and over Q(t), relative to msolve and Singular).**
   - a3vwt (T1), D = 1:
     - t1cert.py rerun at 65521 and 65519 (27 s each, 157 basis elements);
     - second engine: Singular std over F_65521 with t a ring variable, on the referee's transform of the exact
       rows, has tau in J_2 (40 s, 157 elements, `logs/indep_cert_a3vwt.txt`).
   - crt (T1): the lane's D of degree 8 checked independently: D(t) T in J_2 + (Z T), and T alone not in it (1.9 s,
     `logs/indep_cert_rtT.txt`).
   - crt (T2): trecon.py rerun from regenerated inputs (about 5 min); the output is identical (24 leading monomials,
     387 bits, sha 78dd37b02eda0e2b, the same factors).
   - Independent check that the reconstructed G(t0) generates J_1(t0), with equal leading ideals both ways
     (`logs/gcheck_rtT.txt`, under 1 s each). Points:
     - over Q at t0 = 7, -5/3, 31962;
     - mod 65521 at t0 = 40824;
     - mod 65521 at t0 = a, a^2 = 17 (residue degree 2).
   - a3vwt (T2): the log was read, not rerun (`runs/trecon_a3vwt_k1.txt`; 67-bit coefficients, a cheap case).
9. **Units nr2wt, nr3wt, a2vwt, and cvt** (cvt since cluster job 30350456). **Accepted in outline** (argument
   right; one computation per half, which I read but did not rerun).
   - (T1):
     - nr2wt: D = 1 at order 4, one cluster run (30349426);
     - nr3wt: two methods with one engine, the family J_6 = J_5 (local and 30349428) and D = 1 (30349429);
     - a2vwt: D = 1 at order 1, localised at yn2 = 0 (local);
     - cvt: D of degree 9, localised at W = 0 (local).
   - Second-engine pointwise checks (`logs/t1pt.txt`, 0.1-0.3 s each). At t0 = 3, 2/3, 9/4, 6, 27/5, 1, 31962,
     40824 mod 65521, theta^k lies in J_(k+1)(t0) and theta^(k-1) does not. That holds for nr2wt (k = 4) and nr3wt
     (k = 5), and for Bs (k = 1).
   - (T2): Lemma G' logs read (`runs/trecon_nr2wt_k4.txt`, `trecon_nr3wt_k5.txt`, `trecon_a2vwt_k4.txt`, cluster
     30350456): "failures 0", 65521 not among dropped primes, G1/G2 lines as required, 65521 divides no denominator.
   - For ACCEPTED: a Singular rerun of these four (T2) checks, and a second engine for the three high-order
     certificates.
10. **Units Bs, Bn, cut, Z2.** **Open** (not closed).
    - Bs (T1) D = 1 reproduced locally (283 s, 4.1 GB, 269 basis elements, `logs/cert_Bs_local.txt`; cluster
      30349430; family check 30349450).
    - Bn (T1): D = 1 (lane).
    - cut (T1): D of degree 9, localised at U = 0 (lane).
    - Missing:
      - (T2) of Bs and Bn: both reconstructions exceeded 1116 bits (RECON400 running);
      - (T2) of cut: RECON72 30350455 still running;
      - both halves of Z2: Z2U. Fallback for Bn + Z2: cqt (its (T1) is done; its (T2) reconstruction failed at
        28 primes, RECON400 running).
11. **Stratum (a) on the line g0 = 6 as a whole.** **CLAIM, incomplete:** 6 of 10 units closed. When the four close,
    the statement is the one at the end of `theorem.md` Sec. 9.3: *t algebraic, integral at a place v above 65521,
    t mod v not a guard and not a root of the list of 9.4*. That is a statement off finitely many **residue classes
    at v**, not off finitely many t (Errors 1).
12. **The exceptional lists** (Sec. 9.4, `work/lists.py`, `runs/lists_65521.txt`). **Correct as a conservative
    union** of (a), (b), (c) per unit. Part (b) is redundant where (a) exists (verdict 2), and the overlap remark
    could shorten the union (the lane says so).
13. **Sec. 7-8** (the gate at h0 = 31962, the w-cover units nr2w, a2vw, vT, the corners of u and r). **Accepted in
    outline,** on the strength of CHECKPOINT_1 verdicts 2-3 for nr2w; not re-checked here. Sec. 9 does not use them.
14. **Lemma I** (Sec. 5). **Accepted in outline** (EGA IV 18.5.11 and the semicontinuity citation not re-derived;
    not used anywhere).
15. **Structural readings** (result.md Sec. 7: order 1 everywhere except Pb and the nr3 axis; the three rays; Pb
    independent of t). **CLAIM** (pointwise at 5-19 values of t mod 65521). Consistent with my pointwise checks.
16. **Referee's observation: joint homogeneity of the wt-top forms on the exact plane rows**
    (`review/jgrade.py`, `logs/jgrade.txt`). **Exact.** The top pieces (K = 1) for wt = (2, 4, 1, 1, 2) are
    homogeneous for (h0, g0, a2v, a3v, s1v, nr2, nr3) of degrees (1, 1, 1, 1, 0, 1, 0): (h0, g0) scale together.
    The top pieces for e = (0, 0, 1, -1, 1) and e'' = (0, 0, 1, -2, 2) are not, and no K = 2 truncation is.
    - Consequence: for every order-1 unit whose J_1 consists of wt-top forms, J_1 over a plane point with g0 a unit
      at v is the scaled image of J_1 over (6 h0/g0, 6). Such units are a3vwt, a2vwt at order 1, the corners cut,
      cvt, crt, Z2, the e''-charts X2, X3, XN, and nr2wt and nr3wt off Pb and the axis; in all of them the T- or
      tau-exponent is the wt-piece index. So their **(T2) on the plane follows from the line's Lemma G'**.
    - (T1) at order 1 involves the second piece and does not scale; it stays a plane computation, mod p only.
    - Bs and Bn (e-graded) do not reduce to the line.

## Errors and overstatements

1. **"Off a finite list of t" (the brief; `result.md` Sec. 3; `theorem.md` 8.4, 9.4 "exceptional values";
   `result.md` Next steps 3).**
   - Lemma G' and Lemma C exclude **residue classes** t mod v. Each residue disc holds infinitely many algebraic t,
     and the classes that come from F_65521 hold infinitely many rationals.
   - Next step 3 ("repeat the mod-p halves at 65519: a value excluded at both primes is a real special value") is a
     fair diagnostic for telling basis artefacts from genuine jumps. As a proof step it is not enough: the t that are
     bad at both primes (e.g. t ≡ 3 mod both) form an infinite set, and no finite set of primes empties it. What
     closes a class:
     - an artefact class (a root of D(t) or of a family leading coefficient where the fibre is fine) can be cleaned
       **at the same prime**: (T1) pointwise at that residue, F_(p^d) for factors of degree d; (T2) with a second
       variable order;
     - a class around a **genuine characteristic-0 special value** (where J_k really jumps over Q, e.g. t = 3, where
       the corners carry curves) needs the local mixed-characteristic analysis of `theorem.md` Sec. 6 item 3 at that
       prime, whatever other primes are used.
   - Correct statement: as in verdict 11.
2. **`result.md` Sec. 5, RECON72:** "A 'primes with another structure ... dropped' line is harmless as long as
   'failures 0' follows." This is wrong when 65521 (or another validation prime) is among the dropped primes:
   - then G is not validated at 65521;
   - (G'3) at 65521 (verdict 2) is not established;
   - and 65521 is probably a bad prime for that basis.
   Correct: harmless only if 65521 and 65519 are not in the dropped list; otherwise the unit is open at 65521
   (another basis or order).
3. **`result.md` Sec. 0, first bullet:** "The line is closed (CLAIM) when the pending jobs of Sec. 5 answer as
   expected." Only stratum (a) closes, and only off the residue classes (Errors 1). Still open on the line:
   - (c1), t not integral at v;
   - the discs of the genuine special values;
   - (u), which on this line rests on M52's plane chart B (refereed CLAIM) and M61's unrefereed local runs of chart
     AN on g0 = 6.
   `result.md` Sec. 5, "What remains open", lists most of this correctly; the summary line overstates it.
4. **`theorem.md` 9.4 / `result.md` Sec. 3:** part (b) is not needed for Lemma G' where part (a) exists and 65521 is
   a validation prime (verdict 2). Conservative, not wrong. One consequence: "t = 1 excluded for Bs only through
   (b)" will very likely disappear once Bs's (T2) is in.
5. **`theorem.md` Sec. 0, "UNIT mod p (the input)":** "M61's chart AN at 65521" is cited as the unit ideal over
   B'/p. It is unrefereed and not in the graph: b9112a7a's `missing` names M61/IIA10W; M84's runs are pending. The
   plane input of stratum (u) is weaker than the sentence says.
6. **`theorem.md` Sec. 6, the table row (a):** the status column still describes the state at checkpoint 1; Sec. 9
   supersedes it. Minor.
7. **Cluster logs:** the `cert` and `t1fam` jobs do not print the hash of the regenerated mod-p input. Identity is
   inferred, which is good enough here but should be printed in future:
   - the same generator file at 765ee61 and today (`git diff` empty for chart72.py);
   - the same core (the recon jobs reproduce the exact-row hash 248c1ead32914174);
   - the nr3wt J_5 family on the cluster has the local sha 7e1113e442f97280 and the same root list;
   - the Bs certificate reproduces locally with the same basis size.
8. **`result.md` Sec. 7, "every boundary zero has order 1 ... except at Pb":** the nr3 axis has order 5 in wt
   (order 1 only after the e''-blow-up), and the evidence is pointwise (5-19 values). The lane says both elsewhere;
   the sentence compresses them.

## Graph changes

`swarm/sw facts check` passes (0 errors; its one warning, on 0e3b3ff8, is outside this review). Changed:
- **New cec55bc5 "From a mod-p UNIT to characteristic 0: thick-boundary Nakayama step (M83)":**
  - kind lemma, group "(AX)(ii-a)", status proved;
  - statement: Corollary T, Lemma G' and Lemma C with their hypotheses; Lemmas V, V' and S in its body;
  - evidence: proved, ACCEPTED (verdicts 1-5).
- **80ed3538 "(AX)(ii-a) first target on h0 g0 (8h0 + g0) != 0":**
  - new evidence entry: CLAIM, grade CLAIM (verdicts 8-11). It covers the zeros over the line g0 = 6 that are
    non-integral at a place above 65521, over t integral there with t mod v outside the listed residue classes, and
    only in the cones of the six closed units;
  - depends on cec55bc5, 80e146af (M52's split core), a4731932 (pivot independence), msolve, Singular,
    python-flint; the referee's second engines are named in its note (own code, no tool fact);
  - `missing` extended by the one-prime route's open pieces; body pointer.
Not changed: f55883cb, b9112a7a, ae723db4 (no status changes; nothing here is proved for the statement).

## Knowledge changes

- **New K84** (`knowledge/methods.md`, section "Local analysis at infinity, escaping solutions"; index line in
  `knowledge/INDEX.md`), the method and its costs:
  - from a mod-p UNIT to characteristic 0 at one prime: the thick-boundary Corollary T;
  - (T1) mod p by a D(t)-certificate (Lemma C);
  - (T2) by Lemma G' with a reconstructed basis;
  - adapted charts (one weighted blow-up per high-order locus) give order 1;
  - empty corners are free;
  - the residue-class scope;
  - the reconstruction wall for the e-graded units (above 1116 bits on one line);
  - the joint grading of the wt-top forms.
  K53 keeps its scope (Lemma E over C) and gets no change; K84 refers to it.
- `knowledge/attempts.md`, "(AX)(ii-a) first target": an M83 line.
- `knowledge/review_log.md`: section "Review of M83 (24 Nov)".

## Ideas and unexplained observations

In `rounds/R10/IDEAS.md`:
- New I60: (T2) on the plane from the line by the joint grading of the wt-top forms (verdict 16; mine).
- New I61: flatness by constant length for finite boundary schemes (the lane's idea, `result.md` Sec. 8), made
  precise. If J_k(t0) is finite and has no points at infinity mod p, the family is finite near (p, t0). Then (T2)
  is equivalent to the generic characteristic-0 degree being at least the special length. That is a lower bound,
  as in K56, and needs no basis over Q(t).
- New I62: the raw-finite strata (Bs, Bn: nr2 -> 0 with S = s1v nr2 finite) by L-rigidity (Corollary R, b1f6d4ba,
  eae5508f) and T3 in raw coordinates, which need no characteristic-0 input (`theorem.md` Sec. 6 mentions it; never
  measured).
- New I63: clean the exceptional residue classes at one prime. Pointwise (T1) at the roots of D(t) and of the family
  leading coefficients; a second variable order for (T2); drop part (b); then classify what is left as genuine
  (a jump over Q) or not (Errors 1).
- New I64: Lemma X, extension of p-torsion-freeness across a divisor (the lane's, `NOTES.md` 10:01; not used).
- New U31: the small rational exceptional values shared by several units (3 in all nine; 6 and 27/5; 9/4; 2/3;
  -98/129). D(t) is the same polynomial of degree 9 for the corners of u~ and v~ and divides it for r~. Pb is
  independent of t. The triple-corner point of Z2 lies on a3v = -2/(3t) a2v^2. (`result.md` Sec. 7-8; unexplained.)
- G1 (governance) is not changed. For its evaluation at the close:
  - checkpoint 1 corrected the scope three times and caught no wrong lemma;
  - after the resume the lane built a complete cover;
  - the lane's later "no fan, but the fan pays" (orders 1 instead of 4-9) was its own finding, against the
    checkpoint's narrower reading.

## Open ends

1. **Pending cluster jobs** (`grep 'M83/' rounds/R10/JOBS.md`):
   - RECON400: Bn 30353966; Bs 30354932; qtT with family helpers;
   - RECON72 utT 30350455 (cut);
   - Z2U, 7 jobs (both halves of Z2);
   - T1HIGH 30349424 (nr2wt t1fam; a cross-check only).
   - `result.md` Sec. 5 is a sufficient brief for putting them in, with these additions:
     - Errors 2: check that 65521 is not among the dropped primes;
     - a "RECONSTRUCTION FAILED" at 400 primes, or a Singular (G'2) that does not finish, is unfinished, not failed;
       with coefficients of 1000-6000 bits the Singular verification over Q(t) may need hours;
     - part (b) may be dropped where (a) exists (Errors 4);
     - add the new cluster facts of the addendum below, including cvt closed;
     - each job still needs its cluster-result check before any graph change;
     - nothing changes a fact's status: the line is one piece of 80ed3538 and stays CLAIM.
2. **The smallest decisive next step (before any plane run).** On the line, at 65521:
   - (a) clean the exceptional classes (I63: hours, local, mod p plus a second order for (T2)) and count the genuine
     special values;
   - (b) try the residue class of one genuine value, t ≡ 3 mod v (g0 = 2h0, exceptional in all nine units). That
     means a weighted blow-up of the base at (p, t - 3), i.e. Lemma V' on the parameter, with Corollary T in the
     charts.
   If (b) cannot be closed in one session, the route will not reach the plane; if it can, its cost times the number
   of special lines prices the plane.
3. **Assessment of the route to the plane** (the orchestrator's question 4). Judgment, not evidence.
   - What the line result buys: proof that the escape at infinity is mechanically closable at one prime by local
     units, each a mod-p certificate plus an exact Q(t) flatness check, with orders 1 after adapted blow-ups.
     The lemmas are sound and reusable (cec55bc5), also for (i)'s Route C.
   - What the plane needs:
     - (u), the plane UNIT for chart AN refereed (M84 pending);
     - (n), N1PLANE: the plane run stopped at 4.2 GB, so the cluster;
     - (a), (T1) for every unit on the plane, mod p with h0, g0 as variables. The cluster: on the line the order-4/5
       certificates already took 569 s / 3.1 GB and 1547 s / 12.4 GB on 16 threads; expect 10-100x on the plane.
       It is mod p only, so it is affordable;
     - (a), (T2): from the line for the wt-type units (verdict 16). New characteristic-0 work only for Bs, Bn (e-type)
       and at Pb (order 4) and the nr3 axis. Lemma G' by reconstruction over Q(h0, g0) is not credible there: on one
       line Bs and Bn already exceed 1116 bits. I62 (rigidity, no characteristic-0 input) and I61 (constant length)
       are the alternatives to measure first;
     - (c1) parameter infinity and (c2)/(c3) guards non-units: not started;
     - **the special loci.** For the wt-type units they are cones, i.e. lines through the origin: about 10 genuine
       ones if the line's small rationals are genuine. Bs, Bn and (T1) bring curves of unknown degree (the Bn family
       on one line has leading-coefficient factors of degree 38-60), plus their crossings and the guard lines. Each
       is a mixed-characteristic local problem along a curve (Errors 1).
   - Main risks: the special loci (number and difficulty), (c2), (c1); that the orders stay small on the plane is
     plausible (Pb scales with the joint grading), and is the smaller risk.
   - Order of cost: the generic parts are weeks of cluster plus lane time. The special loci are open-ended: on the
     evidence of M46-M49 for one point over C, at least a lane per special line.
   - My estimate: **at most about 10 %** that this route proves f55883cb on the whole plane. It is below
     CHECKPOINT_1's 15 % because of the residue-class scope (Errors 1) and the reconstruction wall. The line g0 = 6
     with stratum (a) closed off residue classes is about a day of cluster time away and is worth finishing as a
     test bed for step 2.
   - I would not start plane computations before step 2(b) has an answer.

## Addendum 2026-11-24 11:20: cluster-result checks (eleven jobs that had ended by 11:10)

Reading of the logs in `rounds/R10/cluster_out/M83_T1HIGH/`, `M83_BSU/`, `M83_QTT/`, `M83_RECON72/` against
`cluster/README.md`, `job.sh` at 765ee61 and the JOBS rows. Inputs: the cert and t1fam jobs regenerate
g6_N10_65521.json without printing its hash (Errors 7); the recon jobs print the exact-row hash 248c1ead32914174
(equal to the local one).
- **30349428, nr3wt t1fam (57 s, 1.5 GB).** J_5 and J_6 have the SAME 24 minimal leading monomials (sha
  7e1113e442f97280) and the same 13 rational roots plus factors of degree 2, 2, 3, 7. The J_5 line is the local
  one. (T1) of nr3wt off those roots: confirmed.
- **30349429, nr3wt cert (26 min, 12.4 GB).** D = 1 with D tau^5 in J_6, certificate 1: (T1) of nr3wt at every t0.
  Second method, the same engine; consistent with the pointwise Singular checks (verdict 9). Grade: accepted in
  outline.
- **30349426, nr2wt cert (583 s, 3.2 GB).** D = 1 with D tau^4 in J_5, certificate 1. One run; pointwise Singular
  checks at 8 residues agree. Grade: accepted in outline.
- **30349430, Bs cert (229 s, 4.3 GB).** D = 1. **Reproduced locally** (269 elements, 283 s, 4.1 GB). (T1) of Bs at
  every t0: ACCEPTED (exact mod p; two runs, my pointwise Singular checks agree).
- **30349450, Bs t1fam (30 min).** J_1 and J_2 have the SAME 17 minimal leading monomials (sha e8f2a57933599fc7,
  the value result.md Sec. 5 expects), 85 elements each. A cross-check of 30349430 (different method). Its
  leading-coefficient roots (16 rational, among them 1, 3, 6, 27/5, -98/129) are not needed, since D = 1.
- **30349465, qtT t1fam (669 s, 9.3 GB).** J_6 and J_7 have the SAME 25 minimal leading monomials (sha
  bbfcbd0548dcaf8a). (T1) of the fallback cqt off the listed roots; the fams jobs 30349466-69 repeat the same sha at
  65521 and at 30 more primes.
- **30350456, RECON72 vtT (cvt).** 72 primes, 44 leading monomials, 424 bits (bound 1116), failures 0, no "dropped
  primes" line (65521 validated); 65521 and 65519 divide no denominator; G1 1/1; G2 0 of 24; DIM 2 mult 28.
  - Factors: 16t + 45, 3t - 2, 4t + 27, 4t + 3, 4t + 9, 4t - 3, 4t - 9, 8t + 57, 8t - 21, t, t - 3, t - 6, and
    six of degree 2-6.
  - **(T2) of cvt holds**; with the local (T1) (D of degree 9 localised at W = 0) the unit cvt is closed. Accepted
    in outline (verdict 9).
- **30350454 (Bn), 30350453 (Bs), 30349470 (qtT, k = 6): RECONSTRUCTION FAILED.** At the bound: 1116 bits (Bn 54449
  failures, Bs 6480) and 434 bits (qtT, 1474 failures). Unfinished, not a mathematical failure; RECON400 resubmitted
  by the orchestrator.
  - Bs (J_1) has 16 minimal leading monomials without zg; Bn has 21.
  - This is the cost signal of Open ends 3: every e-graded or high-order reconstruction has exceeded the lane's
    prime lists.
Graph: these results are in the 80ed3538 entry above (six units closed). Attempts ledger: the M83 line.
