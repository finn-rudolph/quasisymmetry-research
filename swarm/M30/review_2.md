# M30 review of draft 2 (`swarm/M29/guide.pdf`, 32 pp., 16 Nov)

Fresh session (Opus), same reader: analysis, PDE and algebraic geometry, has read [IPW], not in the field. I read
the draft once, front to back, and opened **no project file**. I checked against `refs/`:
- the [IPW] equation numbers (140)-(141), (301), (315)-(317) and (334), by recounting the displays of
  `stellarators.tex`: all correct;
- the cited passages of [RHB] (l. 177-182), [BKM] (Sec. 12), [BKMPP] (Thm 1), [CDG] (Def. 1, l. 270-292,
  579-584), [LS] (l. 111, 272-283) and [GLT] (l. 546-566).

By hand I redid 2.1 (i)-(v), (3), (6), Example 4, n_L, the counts of Proposition 6 and of the 4.2 table, (13),
(14), (15), Hess psi(0) of Finite statement 15, the helicoid witnesses, Example 16 and the end of Lemma F. All
consistent.

## 0. Verdict

Draft 2 works for this reader. After one reading I can:
- state the problem;
- redraw Figure 1;
- say what a jet and a finite statement are;
- separate proved, computed and open.

What carries the guide: Figure 1, the 4.2 count table with its closing sentence, Example 16 and the status tags.
What is left: three internal inconsistencies (Section 3 below), two key explanations parked in appendices that a
first reading is told to skip, and about two pages of project history I cannot use.

## 1. Section by section (my summary; where I got lost)

**How to read (pp. 1-2).** *Summary:* the guide is AI-written and AI-refereed, with seven status tags, and a jet is
never a field. *Lost:* nowhere. The notation table was needed twice. `I` is also the profile in 2.2 and Example 4,
a meaning the table does not list.

**1. Answer (pp. 3-4).** *Summary:* there is no example and no proof. One conditional theorem says that a
stellarator-symmetric vacuum field with an elliptic axis admits no quasisymmetry field if (AX), a finite
statement about 10-jets at the crossing of the axis with the symmetry line, holds; (AX) is open. The
unconditional results are rigidity near "regular" symmetric jets and some structural restrictions. *Lost:*
- p. 3: three sets of finite statements appear before any is defined. Say "(AX) is the route to attack;
  (P_G), (U), (S) is an alternative with more parameters and less evidence".
- p. 3-4, Thm 2, "Why it works": I could not parse "jets whose part of order <= L-2 is symmetric". The step from
  "the jet at x is near s*" to "a Killing witness near x" is missing; I guess you apply it at every nearby point,
  so that S_u = 0 pointwise.
- p. 4: the bullets after Thm 2 are file paths I cannot evaluate. Three lines would do.

**2. Problem (pp. 5-8).** *Summary:* quasisymmetry is a field u with div u = 0, B x u = grad p and
u . grad|B| = 0. Then J = -u - DB, C and D are flux functions, and v = u/lambda(p) satisfies div v = 0,
[v,B] = 0, S_v B = 0. The question is whether the strain eigenvalue varsigma vanishes. In vacuum the problem is
the system E, and rigidity there means non-existence. *Lost:* nowhere. This is the best part: 2.1 can be
checked line by line, and (4) links it to [IPW] 12.1. Small: the [BKM] "quotation" merges three sentences of
l. 1182; mark it as a paraphrase.

**3. Landscape (pp. 8-12).** *Summary:* the cases are split by C = u.B. In the main case, on
U = {G != 0, W != 0}, the field u = grad F x grad G / W is determined by B. Far from symmetry, non-symmetric jets
exist to stage 9 and the count is overdetermined by 5 at stage 10, which nobody could decide. *Lost:*
- p. 9: "Why G != 0 is part of U" uses the Section 4 normal form and its "pivot" before Section 4.
- p. 10, Table 3: the lane IDs mean nothing to me, and most rows are too compressed to reconstruct
  ("a flat metric with three prescribed entries", "Schroedinger-type problem", "floor proportional to radius^4").
- p. 10: the X4 field contains phi itself. On which domain is it single-valued?
- p. 12, 3.3(4): "global identities bound the non-symmetry from below, not from above". I do not understand
  this; show one such identity.
- pp. 11-12: I could not tell how the 14-dimensional family of 3-jets is obtained (see 3.2 below).

**4. Jets (pp. 12-16).** *Summary:* a stage-L jet is a polynomial (chi,u) that solves E up to the degrees it
determines. Level n contributes n+5 parameters and C(n-2,2) genuine conditions [Delta(u . grad F)]_{n-4} = 0.
These conditions are linear in the strain (the linearised Ricci curvature of L_u g), so the infinite symmetric
family satisfies them all and defeats the count, which predicts nothing beyond stage 10. On U, away from umbilics
and zero strain, a formal solution is fixed by its 5-jet. Jets can only exclude. *Lost:*
- p. 13: I read "on an actual solution the conditions are automatic" as "the conditions are empty". Say "they are
  identities for solutions and constraints for jets".
- "Symbol and characteristics" (App. B, p. 29) is the PDE explanation of n+5 and of why the overdetermination
  is invisible at first order (promised on pp. 5-6). Move it into 4.1.
- p. 15: the (h,g,s) sentence is explained only on p. 22. Move that line here.
- The "flatness of a metric with prescribed entries" is cited twice (Table 3, p. 13) and never written down. For a
  geometer it is the most inviting form; five lines would do.

**5. Theorem as an argument (pp. 16-21).** *Summary:* the axis meets the symmetry line l at right angles at x0,
where F' != 0 and W != 0 (elliptic axis). There u is analytic and anti-invariant, and l is described by the line
functions (k,h,a,g,s). The argument then runs as follows.
- If s = 0 and u0'' = 0 on a segment, the strain vanishes to second order there.
- Since F' != 0, this propagates to all orders, so u is a Killing field, i.e. a rotation.
- Then Delta* psi = 0, so psi has no extremum on the axis: contradiction.
- Lemma F: x0 is a regular singular point of the line ODEs with universal exponents, so the four values s, s',
  u0'', u0''' at x0 decide everything along l. (AX) is to supply them.
- A degenerate axis is handled by a case split, with helicoid fields as the W = 0 obstacle.

*Lost:*
- p. 19, 5.6: why do "four real functions of x" determine the field? The reason (T slaves c_5, c_7, ... to c_1,
  c_3) is in App. C, together with the best picture of the problem on the line: a vector field on a
  12-dimensional phase space, with infinitely many constraints along its integral curves. Put both in 5.6.
- p. 20: "the last three equations hold once sigma0 = 0" is ambiguous.
- p. 21, 5.8, pressure: untagged, hence [proved]; Q4 calls the same result [proved in outline].

Figures 1 and 2, the sharpness examples after Lemma 9 and the helicoid field are exactly right.

**6. Finite statements (pp. 21-26).** *Summary:* each statement is a polynomial system over Q in the kernel
coordinates of a real invariant jet at a point of l, with second-jet parameters and guards. It says "no real
jet" or "every jet satisfies two more equations", so it is decidable in principle. All of them are false over C
(at isotropic vectors), so Groebner certificates with free parameters cannot exist. All the evidence is modular
or per slice. *Lost:* little. "(i) s = 0" for a *parameter* s becomes clear only at Finite statement 15. Name the
real tool that would be needed (Positivstellensatz / sums of squares). Is a complex exception known for (AX)
itself?

**7. Open (pp. 26-28).** *Summary:* there are nine questions, each with a smallest step. The realistic one is
(AX)(ii-b) over Q; the conceptual one is uniqueness for the strain system (12) using reality. *Lost:* Q7 states
its conjecture about orbits of u but proves it with a Newton equation along field lines of B. How do the two
meet?

**Appendices.** C and D are the best mathematics in the guide; E is not for this reader.

## 2. What I could and could not reconstruct

*Could:*
- the architecture of Thm 1;
- what a jet is (Def. 5);
- what (AX) says and why it is finite (6.1, Finite statement 15);
- the other five statements at the level of Table 4;
- the status of each result.

*Could not without appendices or files:*
- why four functions determine the field on the line;
- how the pointwise Thm 2 gives a local Killing field;
- where the 14 conditions on 3-jets come from;
- the flat-metric form;
- the "global identities";
- most rows of Table 3;
- what C8 means.

## 3. Statements that look wrong or inconsistent

1. **Table 2, row 6**, "A vacuum field with a Euclidean symmetry has no nested tori about a closed axis" (also
   p. 3). As worded this is false: B = e_phi/R is rotation-invariant and has invariant tori nested around the
   closed line R = 1. Lemma 11, which is correct, assumes that the *normalised witness* is Killing, and its tori
   are the level sets of psi with grad psi = B x u. Section 3.2 itself warns that a symmetric B and a Killing u
   are different things.
2. **3.3 versus Q5.** p. 11 speaks of "these 14 explicit polynomial functions"; p. 12, in the same section, says
   they are "known only implicitly, through an elimination that nobody could carry out". Q5 then says
   "Equivalently", although the reduction to 3-jets rests on a floating-point count on "the generic component of
   Z9".
3. **The analytic half with pressure** is [proved] in 5.8 but [proved in outline] in Q4.
4. **App. D (3).** The remainder is said to be "of order X^{2j-3}". At j = 2 that is X^1 = X^{j-1}, the order of
   the "next order of Re T11" that is used when h0 = 0. Say which remainder goes with which equation.
5. **[GLT].** The copy in `refs/` (l. 546-547) carries an author query: "the existence claim depends on the
   unresolved gluing and inverse estimates". It is one of 34 such queries in that file. The guide (p. 7) says such
   equilibria "are now known". Hedge.
6. Minor points:
   - p. 11 counts 12, 17, 23, 30 symmetric deformations at a theta-pinch, against 4N+8 in 2.3;
   - class (b) (p. 8) drops [v,B] = 0;
   - the rank is "certified exactly over Q" on p. 4 but "modular" on p. 24.

## 4. What to cut or move

- **Cut** Table 3 to one paragraph: keep its lesson and the two exact fields. Also cut the bullets after Thm 2
  (Table 2 has them) and merge 2.3(b)'s end with 3.4 in three lines. Cut the sizes and hours in 6.3 and drop
  App. E.
- **Move in:** App. B "Symbol and characteristics" to 4.1, App. C to 5.6, and the (h,g,s) line to 4.3.
- **Keep:** Example 16, Figure 1, the 4.2 table, Table 5 with "How to read it", and 6.5.

## 5. The main argument in five minutes

"An equilibrium is quasisymmetric iff it carries a hidden divergence-free field u with B x u = grad p and
u . grad|B| = 0. Normalised, u commutes with B, and its strain S is trace-free with B in its kernel. If S = 0, u is
a Euclidean motion and you get the Grad-Shafranov families. The question is whether S must vanish.

Counting says yes, generically. The compatibility conditions grow like n^3/6 against n^2/2 parameters and should
kill non-symmetric jets at order 10. But every condition is linear in S (it is the linearised flatness of the
metric moved by u), so the infinite symmetric family satisfies them all and the count proves nothing.
Non-symmetric jets exist through order 9, and order 10 is beyond reach.

With stellarator symmetry and no pressure the argument is nearly complete:
- The axis crosses the symmetry line l at right angles, at x0.
- On l everything has a parity, and the field is governed by four functions of one variable satisfying ODEs.
- x0 is a regular singular point of these ODEs with parameter-free exponents. So if the strain and u'' vanish to
  first order at x0, they vanish along l.
- Vanishing to second order along l spreads into space, because |B| varies along l. So u is a Killing field: a
  rotation.
- An axisymmetric vacuum field has a Delta*-harmonic flux function, which has no extremum, so there are no nested
  surfaces around an axis. Contradiction.

The gap is (AX): the 10-jet at x0 should force those four values to vanish. It is a real-algebraic statement in
three parameters, checked mod primes and at sample points. It is false over C, so a proof must use positivity."

## 6. The open question I would start with

**Q2, part (i): why does the strain vanish where the axis crosses the line?** Thm 1 hangs on it. It is local (one
10-jet, three parameters), and it mixes the singular point a = 0 with real algebra that must use positivity.

Does the guide give enough to start? Partly.
- *Given:* the object, the parameters, the size after elimination ("nine variables", no equation count) and the
  lesson of Example 16.
- *Not given:* any equation; not even the order-5 line equations in App. C's variables. So I would first have to
  run the generators.
- *Not said:* whether a complex exception to (i) is known, which would show *which* sum of squares to look for.

Second choice: uniqueness for (12) (Q5, entry 2). For this I would first need S reduced to its two unknown
functions (varsigma and the eigenframe angle in the plane orthogonal to B).

## 7. After reading `questions.md` and `review_1.md`: still open in draft 2

Draft 2 settles most of review 1:
- the status of Thm 1 and (AX) defined at first use;
- the vacuum set-up (2.4);
- Thm 2 displayed with its quantifiers;
- U = {G != 0, W != 0};
- 3n+14 against 4N+8, and why L >= 9;
- (15) and the (h,g,s) parametrisation;
- what slices say about free parameters;
- R1 with 42 terms against S1 with 48;
- the case h0 = 0 in Lemma F;
- "Garren-Boozer argued";
- Plunk-Helander;
- the four items review 1 asked for in order to start: (12), a complex example, Prop. 7, the Ricci derivation.

**Still open from `questions.md`:**
- Q3: what a jet is *with pressure* (which fields, which gauge group). The guide says only "the same structure
  (M19)".
- Q4: the size (in functions) of the rank-one, isodynamic and class (c) families.
- Q10: which axisymmetric vacuum seed Plunk-Helander use, and why the first-order rigidity of 2.3(a) does not
  apply to it.
- C: the 2026 exact equilibria are not in the reference list, and the hidden symmetry of every equilibrium
  ([BKM], `generalized_grad_shafranov.tex`) is not mentioned.
- Form: lane IDs and file paths still sit in the running text, and the guide grew from 28 to 32 pages.

**Still open or still confusing from review 1:**
- App. C is still an appendix, although 5.6 needs it (my 1.5).
- "Determined by its 5-jet" against "functions of the 3-jet" is not reconciled, and 3.3/Q5 now contradict each
  other (my 3.2).
- The p. 5 symmetry wording is fixed, but Table 2, row 6 has the same slip (my 3.1).
- The polynomials of Q2 and of the 14-dimensional family are still not printed. Review 1 and I both hit this
  wall from different questions: review 1 chose uniqueness for (12) and I chose (AX)(i).
- The 6.3 certificate example still lists sizes and hours, and App. E still uses `swarm/sw`.
- Lemma F's h0 = 0 case is fixed; my App. D question about the remainder order is new.
