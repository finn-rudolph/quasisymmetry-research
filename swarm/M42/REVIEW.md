Last updated 2026-11-18 23:18 by the referee of M42 (Claude Opus 5.5)

# M42 review (round 8): generic validity of (AX)(i)

Read in full: MISSION.md, PRIOR_ART.md, result.md, theorem.md, NOTES.md, the scripts named below, M27 `theorem.md`
Sec. 3 ((AX), Theorem A), X29 `result.md` item 1. Reruns on a scratch copy of `swarm/M42` and `swarm/M31`
(`.../scratchpad/ref_M42/`), cores 16-19, every run under 1 GB except where said, every process killed or finished.
My own scripts (not in git): `indep/bface_indep.py` (exporter + Singular), `indep/prop.py`, `indep/slice_sing.py`,
`indep/core_line.py` (core_sym restricted to a line), `piv10.py`.

## Verdicts

1. **Lemma 1** (theorem.md Sec. 1): if the closure Z of the stage-10 family X10 in U x P(1, w) has empty fibre over p0
   (tested by (a) affine fibre empty, (b) top forms at p0 of finitely many ideal elements with coefficients in
   Q[h0, g0, s0] have no common zero in C^5 \ 0), then E = pi(X10) lies in a proper Q-closed subset.
   **ACCEPTED** as an elementary conditional statement, after corrections 1-3 below. Read line by line: pi is proper,
   Z lies in the zero set of the w-homogenisations, the two cases x0 = 0 / x0 != 0 are right. Field and topology: complex
   points, Zariski closure (equal to the Euclidean closure, X10 is constructible); Z and pi(Z) are defined over Q; the
   real exceptional set then lies in a real-algebraic set of dimension <= 2. A real-only version (no real points of Z
   over p0) would give only a neighbourhood of p0 in R^3, not genericity. Two caveats:
   - pi(Z) is the closure of E in U, so the hypothesis says exactly "p0 is not in the closure of E". For p0 off that
     closure it is equivalent to the goal. The lemma recasts the problem as a check at p0; it does not make it weaker.
     All content is in (b).
   - Role in Theorem A (M27 Sec. 3): (i) off E excludes only fields whose crossing data have s != 0 and lie off E
     (over such data no stage-10 jet exists, so Lemma F is not used). Fields with s = 0 at the crossing (all symmetric
     ones among them) need (ii-a) and (ii-b) at (h, g). Lemma F enters only through (ii). The plane h0 = 0 (a guard) is
     part of E. The lane does not misstate this; MISSION.md's "Consequence: Theorem 1 for all fields ..." does
     (PRIOR_ART correction 5).
   Missing for an unconditional result: (a) exact in this model (verdict 9) and (b) with symbolic H (not found: Sec. 3).
2. **Symbolic stage-9 core** (5 polynomials in x = (s1, s2, nr2, nr3, ni2) over Q[h0, g0, s0]; equivalent to the
   stage-<=9 conditions off h0 g0 s0 = 0): **ACCEPTED (exact).** `core_sym.py 9` reran in 16 s (0.28 GB) and wrote
   the same polynomials as `coresym_L9.json.gz`. All 14 pivots are constants times monomials in h0, g0, s0 (log), so the
   equivalence off the guards holds. With my own comparison script, the specialisation is proportional, polynomial by
   polynomial and with the same supports, to M31's constant-pivot slice core (`slices.passes`) at p0 and at (3, 5, 7),
   (2/3, -7/5, 11/4), (-5/2, 9, 1/3). vdim 536 at p0: msolve (`check_p0.py`) and Singular from text written by my own
   code, at 32003 and 65521.
3. **MV = 628, and 618 with s1 = u - ni2** (`mvtest.py`): **ACCEPTED** as a computation. It reproduced in 54 s
   (0.75 GB). There is one engine only (MixedSubdivisions.jl, also M31's). Every f_j has a constant term, so the MV with
   0 added is the torus MV. Not decisive for STATUS.
4. **B-face structure** (theorem.md 2.2 (a)-(d)): **ACCEPTED (exact).** `comps_sym.py`, `face_nr3.py` and
   `check_bfaces_singular.py` reran with identical output. I re-derived it independently: my exporter writes the
   full symbolic core as text, Singular forms the B-faces by weighted jets, and gcd/factorize run over Q. Result:
   B-degrees 7, 9, 6, 8, 10; zero on C1; gcd on {nr3 = 0, s1 = -ni2} = h0 nr2 (4 g0 s0 s2 + 96 nr2^2 ni2 - 3 g0 ni2^2);
   nr3-free parts non-zero; Q(s2 = 0) = 3 ni2 (32 nr2^2 - g0 ni2), so O* is as stated.
   Bernstein consequence (2.2 (c)): **accepted**, with this scope. It concerns the square system F in the coordinates
   x, for p off h0 g0 s0 = 0 and off the zero sets of the B-face coefficient polynomials. "Count < 628" uses the
   converse half of Bernstein's Theorem B. "No toric certificate" means only that Lemma 1's toric form fails for H = F.
5. **Six components at infinity; the 18 stage-10 B-faces vanish on the same six** (bzero, bcurve10): **CLAIM**
   (32003 at four points, 65521 at p0). I reran bzero at p0 mod 65521: dims 2, 2, 1, 1, 2, 2, degrees 1, 6, 2, 2, 1, 1.
6. **Weighted scans** (wscan, wscan10, wscan10u): **CLAIM, one prime** (32003, at p0 only). The stage-10 input is the
   slice G (error 1); that is acceptable for a negative result.
7. **Syzygy rounds; only O* is left after two stage-10 rounds**: **CLAIM.** rounds10 reran at p0 mod 32003 (16 s):
   round 0 gives six components, round 1 leaves O* (nr2^2 = -ni2/16) and C1 n C5 (s2 = ni2^2/2), round 2 leaves O*
   only. Scope: the syzygies are computed AT p0. They bound from above what symbolically lifted rounds can achieve at
   p0, so O*'s survival is a real obstruction for those rounds. Removal at p0 does not lift. The stage-9 rounds and
   (3, 5, 7) use one prime.
8. **5-subsets of the stage-10 system** (MV >= 385, never Bernstein-generic): the MVs are a computation (not rerun);
   the conclusion rests on 5. **CLAIM.**
9. **RUR at p0** (536 simple points, gcd with the stage-10 polynomials = 1, at two primes near 1e9): **CLAIM**, as the
   lane says (not rerun; the 7 MB RUR is not in git). It is not what Lemma 1 needs. Lemma 1 (a) is "1 is in the
   stage-<=10 ideal at p0 over Q, in this model".
   - I confirmed the unit ideal off qslib: Singular from my own text, at 32003 and 65521, 11 s.
   - Exact over C, it is X29 Lemma 1: no stage-10 completion of the second jet (0, 1, 1, 2, 1) = p0, but in the
     (chi, u) model. Using it here needs the map from M31-model solutions to X29-model solutions, which is not written.
   - Singular `std` over Q of the 18 slice polynomials at p0 did not finish in 14 min (killed in degree 13, 0.16 GB).
   The RUR would serve only the brief's degree route.
10. **The stage-9 point escaping on h0 = s0 goes to O*** (`sink_num.py`): **numerical**, one parameter point
    (eps = 1e-3; isolating intervals, B-chart coordinates within 5e-3 of O*); eps = 1e-5 unreadable. Not rerun.
11. (B) and phase 2 ((ii-a)): not done; no grade.

## Errors and overstatements

1. theorem.md l. 19-20 and l. 29: X10 := V(F, G), with G "the 13 further polynomials of the slice elimination", and H
   "in the stage-10 ideal (F, G) over Q[h0, g0, s0]". G exists only at p0, so X10 is not a family, and the proof's step
   "X10 is closed in U x A^5" has no object. Correct statement: X10 := the zero set of the raw stage-<=10 conditions in
   U x A^N (all jet unknowns; compactify all of them). Alternatively, X10 := its image in U x A^5 after eliminating the
   18 non-core unknowns with pivots in Q[h0, g0, s0]; this image is closed only if all pivots are parameter-only.
   Evidence for that: on the random line p0 + t (2, 3, 5), `indep/core_line.py` (62 s, 0.5 GB) eliminates a7v, ni7,
   nr7, s5v with pivots that factor into (2t+1)^a (3t-2)^b (10t+3)^c, i.e. h0, g0, s0 restricted to the line. A
   symbolic G_sym with guards h0 g0 s0 is therefore very likely, but it has not been computed (3 GB OOM).
2. theorem.md l. 46 ("Local form"): "every point at infinity over p0 (of the closure of V(H)(p0))" takes the wrong
   set. The closure of the fibre is not the fibre of the closure: for H = F the former has no point at infinity, and
   the condition would be vacuous. Correct: every point of {p0} x (boundary), or of {x0 = 0, top_w(h)(p0, x) = 0 for h
   in H}, has a neighbourhood N with N n X10 = empty.
3. theorem.md l. 49 (Remark 1) and result.md row 1: "the brief's route is a special case". It is not. The degree route
   (generic fibre <= 536, plus 536 simple points at p0 outside X10) shows through IFT sections that X10 is not dominant.
   It needs no statement at infinity and does not give p0 off the closure of E. Lemma 1 gives the latter under a
   properness hypothesis. These are two independent sufficient conditions.
4. theorem.md l. 124-125: "no further points at p0" is "the same properness problem as Section 3". Wrong: the
   completeness of V(F)(p0) is a zero-dimensional problem at one rational point (a Q-Gröbner basis or a lift). Mod-p
   vdim does not bound the count over Q, because points that are not p-integral are lost mod p.
5. result.md row 4 ("no BKK / toric certificate exists in these coordinates") and l. 38 ("the Bernstein part is exact
   for all p"): add "for the square system F", "uses the converse of Bernstein's Theorem B", and "for p off the
   coefficient zero sets".
6. result.md rows 5-7 ("CLAIM (mod 32003)"): say which parts have one prime only (verdicts 6, 7).
7. result.md l. 15, l. 52 and theorem.md l. 103 ("O* is a genuine sink"): one point at eps = 1e-3. The correct
   reading is "consistent with escape to O*" (numerical).

## STATUS changes

In `rounds/R8/STATUS.md`, table "Finite statements", row (AX)(i), append to "Missing":
`; generic validity over Q: not proved; M42 Lemma 1 (ACCEPTED) reduces it to properness of the stage-10 family at
p0, blocked at one orbit O* at infinity (B-face structure exact for all p, rest CLAIM mod p; swarm/M42/REVIEW.md)`.
Open questions, Q2: after "structural reason for (AX)(i) unknown" add `; generic validity: obstruction O* (M42)`.
No change to the main implications.

## KNOWLEDGE entries

### K41. Generic validity of (AX)(i) by properness at a slice: blocked at one orbit at infinity
- Lesson: "(i) off a proper algebraic set" follows from the exact slice p0 plus properness of the stage-10 family
  over p0 (M42 Lemma 1). That hypothesis is equivalent to "p0 is not in the closure of E", and checking it needs
  ideal elements polynomial in (h0, g0, s0). In the coordinates (s1, s2, nr2, nr3, ni2), the B-faces
  (B = (2, 4, 1, 3, 2)) of the core vanish on two 2-dimensional cones for every p. So weighted and toric (BKK) closures
  fail, and syzygy rounds at p0 leave one orbit O* (stage 10: two rounds). Do not brief more weight scans or MV
  reformulations. The live route is a local analysis at O* with p-dependence.
- Scope: the B-face structure is exact for all p; the weights {1..5}^5 (and {1..6}^5 with u = s1 + ni2) and the rounds
  are mod p at p0 (some at three more points). Not shown: that the closure of X10 (not X9) meets O* over p0.
- Evidence: exact (B-faces) / CLAIM mod p (rest). Source: M42 `theorem.md` Sec. 2-3, `REVIEW.md`; added 2026-11-18 by
  the referee of M42
- Reopen if: a weighted blow-up at O* separates the curve C5, or symbolic degree-falling elements appear.

### K42. The (AX)(i) core eliminates with parameter-monomial pivots: lines through a slice are cheap and exact
- Lesson: through stage 9 every pivot of the elimination to (s1, s2, nr2, nr3, ni2) is a constant times a monomial in
  h0, g0, s0 (symbolic core in 8-16 s). The stage-10 unknowns a7v, ni7, nr7, s5v have pivots of the same kind on a
  random line. A full symbolic stage-10 core needs more than 3 GB; on a line through p0 the exact stage-10 core takes
  60 s. Use lines with exact elimination before planning symbolic jobs, and use the symbolic core (not slice
  polynomials) when a statement must hold for a family.
- Scope: (AX)(i), M31 exporter; stage 10 on one line only.
- Evidence: exact (stage 9), exact on one line (stage 10). Source: M42 `core_sym.py`, `REVIEW.md` (`core_line`);
  added 2026-11-18 by the referee of M42

## Open ends

No cluster requests pending. Smallest next steps:
1. (a) exactly in this model: a lift certificate at p0 (K23 (a): a minimal unit subset mod p, then lift over Q), or a
   written map from M31-model solutions to X29's model.
2. The symbolic stage-10 core G_sym with its guards (cluster: more than 3 GB). Any (b) needs it.
3. Local analysis at O* (theorem.md Sec. 5) for X10, not only X9. First test: on exact lines through p0 (60 s per
   line), does any branch of X10 tend to O* as t -> 0?
4. (B) and (ii-a) untouched; the RUR exact check is needed only if the degree route is revived.
