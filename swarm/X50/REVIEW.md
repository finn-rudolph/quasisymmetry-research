Last updated 2026-11-27 12:54 by the referee of X50 (Claude Opus 5.5)

# Review of X50: one principle behind the lift from a mod-p unit to characteristic 0

X50 (Astra/Codex, structural and explanatory lane, one turn, 27 Nov 12:19 to 12:34, no runs) was asked for one
valuative principle behind the lifting tools (M83, M85, M86, X45, X47, X48), simpler proofs, a decision procedure for
X48's and X49's open strata, and clean-up proposals for the graph and K84. Files read: `MISSION.md`, `principle.md`
(all 138 lines), `procedure.md`, `proposals.md`, `result.md`, `NOTES.md`; facts cec55bc5, 2e47fe33, 0ccb5a02,
0a191581, 00066630, 7ec0b7a5; `swarm/M83/theorem.md` Sec. 2; `swarm/M85/theorem.md` and `REVIEW.md` on Lemmas E, E';
`swarm/X48/theorem.md`, `strata.md` and its bulletin lines (10:42 to 12:37); `swarm/X49/result.md`; K84. Every proof
of `principle.md` Sec. 1-3 and the general lemmas of Sec. 4 were read line by line and re-derived. Computations (Singular
over Z, `review/ref_examples.txt`, `review/ref_torsion.txt`; each 0.1 s, 0.03 GB, through `swarm/sw run X50 -m
qslib.singular run <script> --timeout 120`): the three counterexamples, the sharp torsion test on ten ideals, the
order-two coefficient formula on three. The Stacks tags were looked up on the Stacks site.

Summary. The criterion is correct, with complete proofs, and it is standard commutative algebra: V(I : (p theta)^oo)
is the scheme-theoretic closure of the open V(I) ∩ D(p theta) (for theta = 1, the closure of the generic fibre),
specialisations are realised by dominating valuation rings (Stacks 00IA), and closed points of the special fibre of
that closure are reductions of points over number rings (height theorem and dimension formula). It is a restatement
of known facts, and it is new to the project only as a statement: the graph held sufficient conditions (Lemma N and its
relatives), not the necessary-and-sufficient one. Its main use is local. On an exact projective cover the global test
is equivalent to the problem over Q, at every prime (verdict 3), so it is no shortcut. Most "simpler proofs" are the
original proofs restated. The new pieces are: the sharp torsion test and the p-saturation remark with the example
(p theta, theta^2); the explicit order-two coefficient formula; the divided-minor common-row lemma in general form; a
shorter proof of M85's Lemma E; and two small sharpenings (E' without zero-dimensionality, Proposition K with one
horizontal prime). `procedure.md` agrees with X48's and X49's records. Its X48 rows mostly restate X48's own findings.
Of the proposals, the parent fact and four notes are made; the merges are declined, and K84 gets a rewritten head and
one bullet instead of the full replacement.

## Verdicts

1. **Local criterion** (`principle.md` l. 11-22). For A = Z_(p), S of finite type over A, I ⊂ S, theta in S,
   L = I : (p theta)^oo and q ⊃ (p) prime: a characteristic-0 valuation ring O with p in m_O and a map S -> O killing
   I, with theta != 0 and centre q, exists if and only if L ⊂ q; the exclusion certificate is u (p theta)^N in I with
   u outside q; on a whole chart, (1 - p a)(p theta)^N in I. **ACCEPTED (proved).** Read line by line. Direction (1)
   to (2): the target is a domain and p theta maps to a nonzero element. Direction (2) to (1): p theta is regular on
   S/L, so a minimal prime P ⊂ q of L avoids p theta, S/P has characteristic 0, and a valuation ring of Frac(S/P)
   dominates (S/P)_q. The whole-chart form follows from L + (p) = S. Known: this is the description of the closure
   of V(I) ∩ D(p theta) together with Stacks Lemma 10.50.2 (tag 00IA; `principle.md` cites the section tag 00I8).
   Nothing is missing.
2. **Closed-point converse over a number field** (l. 24-28). If S/q is a field and L ⊂ q, O can be taken to be a DVR
   of a number field above p. **ACCEPTED (proved).** Checked: d = dim R >= 1. The d - 1 elements (padding by zeros is
   harmless) have minimal primes of height <= d - 1 by the height theorem (0BBZ; S is noetherian), so these primes
   avoid f = p theta. R/P_1 then has dimension 1 by the principal ideal theorem. A -> B is injective since p is not in
   P_1. The dimension formula (02IJ; A universally catenary, B a domain of finite type) gives trdeg 0, so Frac(B) is
   a number field. A valuation ring dominating B_q contains the integral closure of A and equals its localisation.
   Known: it is the standard fact that closed points of the special fibre of the flat closure lift to integral points
   over number rings.
3. **Finite projective cover and global equivalence** (l. 30-34). With the guard inverses as coordinates and each
   standard chart of the homogenised system tested with theta = X_0/X_i: X(Q-bar) is empty if and only if every chart
   passes L_i + (p) = S_i. **ACCEPTED (proved).** One unstated point holds: the chart ideal comes from homogenised
   generators, not from the homogenised ideal, but on D(theta_i) it equals the original ideal, so L_i does not depend
   on that choice. **Referee's consequence:** passing every chart test at p is equivalent to emptiness over Q, at
   every prime p. A one-prime lift therefore never fails for a true statement in principle; the tools are sufficient
   tests of the local condition. Conversely, a closed point of V(L_i mod p) on an exact chart is the reduction of a
   number-field point (verdict 2), that is, a counterexample. It is not an artefact of p. On charts with only
   necessary rows (adapted charts) only the exclusion direction survives, as X50 says. The exact saturation
   "fallback" (`procedure.md` step 6) is therefore the problem over Q itself.
4. **What counts as an integral chart** (l. 36-42): weighted charts (M83 Lemma V), blow-up and graph charts,
   valuation fans, Kummer substitutions. **Accepted in outline.** The valuations of the weighted chart are right
   (v(lambda) = mu > 0, lambda^(w_j) x_j integral). Z[z] is free over Z[z^w], and the fan remarks are correct
   caveats. These are recipes: each application still needs its own coverage proof, as X50 states.
5. **Boundary comparison and relative (T1)** (l. 46-54): I ⊂ C ⊂ I + pS with S/C p-torsion-free gives I_q = C_q, and
   D theta^k in Ibar + (theta^(k+1), h_j theta^k) with D(q) != 0 gives (T1). **ACCEPTED (proved).** These are the
   proofs of M83's Lemma N and Corollary T and of M85's Proposition F and Lemma C', in substance verbatim. The claim
   "Lemma N and Proposition F are one local ideal comparison over different coefficient rings" is correct and was
   already recorded (2e47fe33, note: "Proposition F and Lemma G'' are M83's Lemma N and Lemma G' ... in the rings
   ..."). It is not new.
6. **Sharp thick-torsion test** (l. 56-66). With M = S_q/I_q, B = theta^k M, Q = M/B and (T1): theta^k lies in I_q if
   and only if M[p] -> Q[p] is onto. With I^h = I : p^oo, (T1) for I^h and (T2) for I^h at some order are
   equivalent to theta^k in I^h_q, and some order works if and only if L ⊄ q. **ACCEPTED (proved).** The snake-lemma
   segment and the surjectivity of delta under (T1) (B ⊂ pM) are right, and so is Nakayama on B. The I^h statement
   holds in both directions. "Given (T1) at some order for I" in l. 66 is only a convenience: the clean form is
   "theta^N in I^h_q for some N if and only if L ⊄ q" (stated so in the new fact). Computation
   (`review/ref_torsion.txt`, ten ideals of Z[t, x], p = 7): (T2) fails in all ten; membership of theta^k and the
   lifting test agree in all ten (three memberships, seven non-memberships). **Referee's addition:** any row f in L
   (not only in I : p^oo), for example f with (p theta)^a f in I exactly, may be adjoined before (T2) is tested,
   because every incoming point kills L. New to the project. In practice I^h is a basis over Q, so the gain is to
   add known exact consequences.
7. **Counterexamples** (l. 68, 118). (theta^2 - p): (T1) holds at k = 2, p kills S/(I + theta^2), and theta = sqrt(p)
   escapes. (p theta, theta^2): (T1) fails at k = 1 and holds for k >= 2; theta is p-torsion in S/(I + theta^k) for
   k = 2..5; theta^2 lies in I; I : p^oo = (theta); L = (1). p theta + theta^2 has the root -p. **ACCEPTED** (by hand
   and Singular over Z at p = 65521, `review/ref_examples.txt`). The first example is M83's Sec. 2 Remark 2 (not
   credited by X50). The second is new to the project: (T2) on the original ideal is not necessary even where
   theta^k already lies in I.
8. **Monic comparison G, G', G''** (l. 72). **ACCEPTED (proved).** This is a restatement: it is the proof of M83's
   Lemma G', with Nakayama at every prime over m (not only at maximal ideals), which is what verdict 11 uses. It is
   not simpler. "A global equality over Q is unnecessary" is already how G' and G'' are stated.
9. **Coefficient ideals and the order-two presentation** (l. 74-80). R/J is p-torsion-free if and only if residue
   syzygies lift; regular residue sequences give Koszul syzygies, which lift. At order two the θ-pieces are R/(a_i)
   and R/((a_i) + {s·b : s·a = 0}). **ACCEPTED (proved).** The syzygy criterion is the standard local flatness
   criterion via lifting of relations. The order-two formula was re-derived by hand and checked on three examples
   over Z (direct (J : theta) at theta = 0 against the formula, `review/ref_torsion.txt`). The explicit formula is
   new in this form. X47's applications keep their grades.
10. **Associated primes and lengths** (l. 82-87). **ACCEPTED (proved).** This is a restatement of M86's L1 and L2
    (the Euler characteristic on a prime filtration). Lemma R as a corollary is already 0ccb5a02's Corollary R.
11. **M85's Lemma E and E'** (l. 89). **ACCEPTED (proved).** E: the differentials of the rows span all dx_i at q.
    Selecting n rows with a unit minor gives a standard étale algebra (Jacobian criterion, Stacks 02GU;
    `principle.md` cites the section 02GH). Étale over the regular A[t, 1/g] gives a regular local ring, hence a
    domain. A prime over the generic point has height 0 (flat dimension formula, zero-dimensional generic fibre), so
    it is 0. This is shorter than M85's proof (EGA IV 18.4.7 and a strict henselisation). E': with G' at every prime
    over m, the zero-dimensionality of J Q(t)[x] in 2e47fe33's statement is not needed for the closure implication.
    M85's own `theorem.md` statement of E' did not carry it; the graph statement does.
12. **Corner gluing and Proposition K** (l. 91-93). **ACCEPTED (proved).** Gluing: S/∩C_i embeds in ⊕S/C_i, and the
    boundary comparison applies. The re-derivation of Ibar + TU = (Ibar + T) ∩ c from (B1) and (B2) is right (the
    "DVR" sentence needs T non-nilpotent, which follows from (B2) two sentences later; only the order of the argument
    is off). (K3) can be replaced by the existence of one prime of I + (U) that avoids p and lies in the preimage of
    c, and (K3) gives such a prime. This is M86's mechanism with a slightly weaker hypothesis.
13. **M86's Proposition V** (l. 95). **ACCEPTED (proved).** It extends verbatim to the transfer from any smaller order
    j <= k at a vertical prime.
14. **Normalisation followed by a residue test** (Sec. 4, l. 97-120): integral left inverses; the formal solution
    along an exact graph (unit normal block, uniqueness, projective residual test after division by tau^(d_i)); the
    quadratic coefficient C E + [tau^2] S(F + tau v) and its degree-d form d S_d(v) E + S_(d+1)(v); the transfer rule
    for the quadratic class under coordinate and row changes. **Accepted in outline.** The general arguments are
    correct (formal implicit function theorem over the completed O; the transfer computation re-derived). The
    application data (X45's 14-row minor, X47's sheets, X48's graph) are quoted from those lanes and were not
    rechecked. They keep their facts' grades. 00066630 already records the κ6-independence of the 14-row minor and
    the absence of (N). Overstatement: see Errors 2.
15. **Divided minors and the common-row lemma** (l. 122-134). (a) B_H v_j is the augmented (r+1)-minor (Laplace
    expansion along Q), so at residue rank r with a unit v_j, Qbar ∈ im Cbar if and only if every B_H vanishes.
    **ACCEPTED (proved).** (b) If C has r + 1 columns, rank r, signed r-minors d_I v with v(q) = 0, residue rank r - 1
    and the d_I generating 1: after a unit (r-1)-pivot, the remaining linear rows are d_(P∪i)/det_P times the common
    form (v_c', -v_c) over the ring, and one coefficient is a unit. **ACCEPTED (proved).** Re-derived: every r-subset
    that omits a pivot row contains >= 2 proportional Schur rows, so its d is 0, and the d_I transform by the r-th
    exterior power of an invertible row operation. (c) The derivative pencil (½ d_a^2 q, d_a d_b q, ½ d_b^2 q at
    vbar = 0, odd p): **accepted in outline.** These are general forms of X48's K0/K1 mechanism (`swarm/X48/k0.md`,
    `rank.md`). X48's applications keep CLAIM.
16. **Direct certificates** (Sec. 5). These are remarks with no claim to grade, and they are correct.
17. **`procedure.md`.** **Accepted in outline** as a guide. Consistency with the lanes:
    - X48: the old pivots 2h+s and 3h^4+9h^2+4 play no role, and A_1, A_2 cancel from the exact tangent. This is
      X48's own finding (`swarm/X48/theorem.md` l. 17, 41; `strata.md` l. 19).
    - The R != 0 walls, R = 0 off K_0, K_1, the vertical graphs and I104 are reported closed at CLAIM. This matches
      X48's bulletin (11:49, 12:18, 12:25, 10:42) and `theorem.md` l. 57-92.
    - "The full rank-25 test on D != 0 is the remaining question" matches X48 at 12:36-12:37: K0Q's infinity chart
      is a UNIT, and the finite chart K0QF was submitted at 12:39. The two affine P^1 charts X50 prescribes are what
      X48 runs. K0QF is not a unit (X48, 12:49: provisional dimension 0, length 98), and X48 now tests the full
      compatibility matrix in that finite algebra. This is X50's step-3 caveat: a surviving direction can be an
      artefact of using only some of the compatibility rows.
    - X49: the k4v0 pole chart, Gamma_V, the eight multiplier centres and the z-unit algebra of length 1134 agree with
      `swarm/X49/result.md`.
    - The advice on the open strata is heuristic, and nothing in it contradicts either lane.
    - The X48 rows restate findings X48 had made before or while X50 wrote. They are not independent predictions.
18. **`proposals.md`.** The parent fact is made (029cccaf). Notes are added to cec55bc5, 2e47fe33 and 0a191581, and
    K84's head is rewritten. The rest is declined or left as recommendations: Graph changes and Knowledge changes
    below.

## Errors and overstatements

1. `result.md` ("Simpler checks") and the bullets of `principle.md` Sec. 3: apart from Lemma E (verdict 11) and the
   small sharpenings of E' and K, the proofs of G'', V, L and R are the original ones restated. They are not simpler.
2. `result.md` ("X45's unit affine blocks and X47's integral ratios produce integral points on which the first
   residue test is valid"; the lane's summary "derivations ... from the criterion"): Sec. 4 does not use the
   criterion. Its mechanisms are independent certificates of the criterion's local condition. The correct statement:
   each tool certifies L ⊄ q (or theta = 0 on the points centred at q) locally, and none follows from the criterion.
3. `principle.md` l. 68: the example (theta^2 - p) is M83's Sec. 2 Remark 2.
4. `principle.md` cites Stacks section tags: 00I8 (l. 22), 0BX4 (l. 32) and 02GH (l. 89). The lemmas are 00IA,
   0BX5 and 02GU. In l. 18 and l. 58, `,qquad` lacks its backslash.
5. `principle.md` l. 66 states the finite-order equivalence under "(T1) at some order for I". It holds without that
   hypothesis in the form "theta^N in I^h_q for some N if and only if L ⊄ q" (for I = (p theta), (T1) for I fails at
   every order while L = S).
6. `proposals.md` rows 2e47fe33 ("merge F with Corollary T"), 0ccb5a02 ("place R under L") and 00066630 ("drop (N),
   spell out the 14-row minor") propose what the graph already says.
7. `procedure.md` Sec. 2 presents X48's own findings as the principle's predictions (verdict 17).

## Graph changes

- **New fact 029cccaf**, "Valuative lift criterion: characteristic-0 centres above p are the points of
  V(I : (p theta)^oo) (X50)". It is a lemma in group (AX)(ii-a) next to the M83-M86 lemmas, status proved,
  evidence proved/ACCEPTED (verdicts 1-3, 6-7). The statement has the criterion, the number-field converse, the
  projective-cover equivalence, the sharp torsion test with the p-saturated form, and the example (p theta, theta^2).
  It is added to `layout.toml` after 0a191581.
- **cec55bc5** (M83): a body note. Lemma N and Corollary T certify the local condition of 029cccaf, (T2) is
  sufficient but not necessary, and exact consequences in L may be adjoined.
- **2e47fe33** (M85): a body note. There is a shorter proof of Lemma E, and zero-dimensionality is not needed in E'
  for the closure implication (verdict 11).
- **0a191581** (M86): a body note. In Proposition K, (K3) may be replaced by one horizontal prime of I + (U) in the
  preimage of c; Proposition V transfers from any order j <= k (verdicts 12-13).
- Declined:
  - The merges of 2e47fe33 into cec55bc5 (C with C'; G, G', G''). The relation is in 2e47fe33's note, and merging
    would supersede accepted bundles that other facts use (3bf648c8, d4dedf66, 0a191581, 0ccb5a02), for no gain.
  - 0ccb5a02 and 00066630: their content is already there.
- Recommendations, outside this review's scope:
  - d4dedf66: link its ingredients. X49's referee edited it today, and K84's bullets already name each mechanism.
  - X48's I104 and I105, when refereed: state the rank-25 and K_1 arguments through verdict 15 (b).
  - 6957894c: name D = det M. M108's modular denominators are not identities.
  - 7ec0b7a5: add the free-basis justification of Kummer descent.
- `swarm/sw facts check` passes.

## Knowledge changes

- **K84** (`knowledge/methods.md`):
  - The "Lesson" head is rewritten around the criterion: the exact local condition, the number-field converse (a
    surviving centre on an exact chart is a counterexample, not an artefact of p), and the global equivalence.
  - One new bullet: (T2) is sufficient, not necessary. It gives the example (p theta, theta^2), the sharp lifting
    test, and adjoining rows of L.
  - The index line is extended.
  - The full replacement in `proposals.md` is declined. It drops the measured costs, the pitfalls (the shadowing
    loop, the reconstruction order, every residue class counts) and the scope that briefs use. The proposal itself
    says those must be kept somewhere, and no other place holds them.
- **attempts.md**: a line for X50 under (AX0)(i).
- **review_log.md**: a section for this review.

## Ideas and unexplained observations

- `result.md`'s two proposals bear on I107 (the lift of (AX0)(i)) and are added to I107's Notes:
  - Transfer X48's closure of C_V (I105) to X49's Gamma_V: check an integral normal-coordinate change with
    invertible row transfer on C_V, which preserves the quadratic class up to a unit square (verdict 14), or verify
    the normal rows directly in X49's model. X50's estimate is 1-2 h.
  - The order-two coefficient formula (verdict 9) for the z-unit (T2). It is already I107's first test; X50 gives
    the presentation.
- "Occupied parameter-pole cones against the Cramer determinant" is not carried: X50 states no observation with
  evidence there.
- No IDEAS entry was tried by X50. It is a structural lane, and I107 and I105 are pointed to, not tried.

## Open ends

- None pending: X50 has no runs or cluster requests.
- The smallest useful next steps:
  - The C_V transfer test above.
  - X48's referee using verdict 15 for I105.
