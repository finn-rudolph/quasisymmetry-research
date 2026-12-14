# Round 23 close · Review of the record and graph

13 December 2026 · Claude Opus 5.5, record referee

The record's mathematical results and grades agree with the twelve reviews (X165 REVIEW_1 and REVIEW, X166, X167,
X168, M180–M186). Twelve passages need changes. Lines 13 and 152 read pooled design failures as zero individual
successes. The drift bound omits its weighting and hypotheses. The M183 exclusion lacks its scope. Observation 1
states a conjecture and an overgeneral necessity. I restated two new graph facts, corrected six fact bodies and
fixed KNOWN_THEOREMS wording.

## Corrections for the drafter

Line numbers refer to `rounds/R23/RESULTS.md` as submitted, SHA-256
`c57e0a4623f3391b605d74a498a6bd54949bef0dd9164d263f582573276019e0`.

1. **Line 13.** Use “Design gains are numerical CLAIM. An independent held-out test found no aggregate advantage,
   with some individual wins ([M182](../../swarm/M182/REVIEW.md#important)).” M182 T2 gives 1 win, 5 ties and
   2 losses, and T3 wins 2 of 4 ([held-out verdicts](../../swarm/M182/REVIEW.md#held-out-selection-and-optimization)).
   Its referee calls the failure aggregate, with LS54 a positive case.
2. **Line 12.** After “bounds radial drift” add “in a mirror model”.
3. **Lines 74–76.** Use “**Isolated tori** ([M183](../../swarm/M183/REVIEW.md#important)). Let
   $B=\nabla\,\mathrm{Im}\,F(\zeta)$ be vacuum in one single-valued simple root chart, with two nested invariant tori
   bounding solids inside the chart. As angular QS levels of one filling in a nonazimuthal field, they are transverse
   with $M_1M_2\ne0$ and share an infinite frequency support of $|B|^{-2}$. Hence $B=b\nabla\phi$ if both $|B|^2$
   profiles are rational in their phase exponentials, or if the field data are rational in $e^{2\pi F/T_0}$ with
   arbitrary profiles. The referee's [extension to all holomorphic data](../../swarm/M183/review/fibres.md) is a
   CLAIM. No isolated pair is known.” Source: [M183 items 1–6](../../swarm/M183/REVIEW.md#relation-to-the-graph).
   “Rational strength profiles” alone does not say which variable, and the general obstruction is omitted.
4. **Line 96.** Use “On a regular scalar-pressure torus with joint Boozer data and $w=\iota-N\ne0$, take the
   lowest-order local mirror model. The RMS of the bounce-averaged radial magnetic drift, in units of $mu^2/e$, over
   an isotropic, uniformly sampled thin flux shell is at most $\sqrt{7/15}\,E/|w|$. Only simple trapped states count,
   and the mean is not divided by the trapped fraction.” The record defines $w_0$ but not $w$. Sources:
   [drift §1](../../swarm/X166/drift.md#1-an-inexpensive-pitch-weight),
   [X166 item 12](../../swarm/X166/REVIEW.md#verdicts-on-orbit-mathematics). Line 88's $E$ is the $M=1$ case of
   $\|Kb^{-1}\|_2/\|b^{-1}\|_2$, $K=M\partial_\phi+N\partial_\theta$, which equals drift.md's $v^2$-weighted
   $\langle(K\log b)^2\rangle^{1/2}$.
5. **Lines 97–98.** Use “Stored HSX tables at $s=25/126,9/14$ have at least four simple crossings of the projected
   height at both truncations $(40,24)$ and $(56,32)$, certified for these four cosine tables.”
   [X166 item 25](../../swarm/X166/REVIEW.md#verdicts-on-well-topology).
6. **Lines 106–107.** Use “**M182.** The full simple-well test admits 16 of 38 fresh surfaces (QHb5 7, LS54 7,
   HSX 2 by guard bypass); 14 pass the unmodified guard. There the frozen response agrees with direct drift (ratio
   .99653–1.00265). Both preregistered held-out tests on QHb5 and LS54 fail in aggregate.” Drift remains defined
   branch by branch on split surfaces ([M182 Errors 2](../../swarm/M182/REVIEW.md#errors-and-overstatements)).
7. **Line 109.** Use “Constrained steps win 2 of 4, both on LS54, and lose on the excluded pitch edges in all four.”
8. **Lines 129–140.** Replace Observation 1 by: “**Shear and continuation.** Continuation without QS on the far side
   uses a nondegeneracy, $\Omega(N,B,[N,B])\ne0$ in X167. Within an angular interval (M184) and across isolated
   isodynamic tori (M181, M186) rotation continues without a shear hypothesis. M186 proves the nonzero flux
   derivative of the return angle for the rotational model. Departures from rotation sit where shear-type conditions
   fail: X167's filling in a band of constant rational transform, flat first variations at resonances of order at
   least two (M180, X167 item 12), and X166's nonsymmetric circular vacuum fields at zero transform.
   [X167](../../swarm/X167/REVIEW.md#L35) and [M186](../../swarm/M186/REVIEW.md#open-questions) leave different
   continuation problems open, at a sign change of local shear and at the boundary of an isodynamic interval. Neither
   shows that average or integrated shear suffices.” The submitted “each continuation needs a nondegeneracy”
   contradicts the accepted shear-free continuations. M180 and X167 item 12 give first variations and germs, not
   breaking fields. “Stop at the same estimate” and “One estimate may settle both” are conjectural.
   [M181's referee](../../swarm/M181/REVIEW.md#open-questions-and-next-steps) asks to keep the integrated return angle
   separate from pointwise local shear.
9. **Lines 147–148.** Use “the empirical floor of optimized vacuum QA (numerical CLAIM), with $m=0,2,4$ content
   scaling as $\rho^{3.8\ldots4.2}$ and the $(1,-2)$ harmonic as $\rho^3$
   ([358b7994](../../knowledge/graph/358b7994.md)).” Line 15 makes unlabeled statements ACCEPTED.
10. **Lines 152–156.** Use “**Operating points.** X166's uncapped step reverses from 32 bounces to one, while its
    capped step stays below joint at all 16 held settings in the two families. M182's steps fail both preregistered
    held-out tests in aggregate. They win 2 of 4 constrained cases, both LS54, and lose on the excluded pitch edges
    in all four. Both referees ask for predeclared tests over several settings.” Sources: [X166 item
    33](../../swarm/X166/REVIEW.md#verdicts-on-design-comparisons), [M182](../../swarm/M182/REVIEW.md#what-it-answers).
11. **Lines 169–170.** Use “Pairs of angular QS tori are excluded only in a single-chart vacuum class, and no isolated
    pair is known.” M183 excludes pairs in that class; it does not settle isolated pairs.
12. **Lines 172–173.** Also list the other pending referee CLAIMs, which [LANES](LANES.md#next-lanes) omits: M185's
    nonparallel meetings and local finiteness ([b99627ae](../../knowledge/graph/b99627ae.md)), M184's propagation at
    $C^4$ on $A\ne0$, M180's removal of the $Z$ restriction and M186's three-point check at alignment.

## Checks on the record

All 43 local links resolve, including every heading anchor. The line anchors land on the intended verdicts: X167
`#L23` item 4, `#L31` item 8, `#L35` item 9.

| Lines | Checks |
|---|---|
| 6–11 | M181/M186 isodynamic theorem ([347df7d1](../../knowledge/graph/347df7d1.md)), X165 four rows, X168 rank zero, M180 analytic shell, X167 filling. |
| 20–35 | X165 REVIEW_1: four rows without dimension or slope hypotheses; $2nT_*A_-$ replaces $31/30$; examples for large $m$; X164 curve tests retained. M185 verdict: the regular helix limit gives skew lines. |
| 37–54 | Order 10,003 (X165 REVIEW); X168 trace correction, period integral and critical curve; M181 order one at zero pairing; M186 §5.1 removes the degree-21 determinant, the three-point variant covers $a(0)\ne0$; witness form (X165 fields §6). |
| 58–73 | M180 item 1 and the rejected cylinder examples; X167 items 4, 8, 9; C8 determinacy (27fece59 supersedes 88a3983a). |
| 87–95, 102–105 | X166 items 3–9 and 26–34; .663/.768, 1.565/1.464, .702/.808 (item 32 table), .893/.945 and caps. |
| 118–125 | 6 at rank zero or two with the adjoining $A\ne0$ component, 64 in every rank, 520 globally (X168 Important, M184 Important). |

## Graph checks and corrections made

Relative to `39eeb1fce46a4a28573df6be0e6993086069c5bf` the graph has 49 new facts, 19 edited facts and a revised
layout, all visible with `git diff 39eeb1f -- knowledge/graph`. I compared statements, scopes, evidence and quoted
grades with the twelve reviews. Referee proposals keep their grades: M183 fibres.md CLAIM
([ce40b8f3](../../knowledge/graph/ce40b8f3.md)), M185 supplements CLAIM in
[b99627ae](../../knowledge/graph/b99627ae.md), M186 smooth examples ACCEPTED
([0eb11dc3](../../knowledge/graph/0eb11dc3.md), [314b5ac2](../../knowledge/graph/314b5ac2.md)), the M186 alignment
check and X165's P4 calculation not entered, M180's cylinder examples not entered and X167's replacements ACCEPTED.

| Fact | Correction and source |
|---|---|
| [c65b5cc2](../../knowledge/graph/c65b5cc2.md), replaces draft f1731f84 | Restated. “Shows no advantage” read as zero successes. Now: both preregistered tests fail; selection 1 win, 5 ties, 2 losses of 8 pools; constrained steps win 2 of 4, both LS54; ratio within .4% on the 16 admissible surfaces. M182 held-out verdicts and What it answers. References in dcc9af55 and layout updated. |
| [6a379c13](../../knowledge/graph/6a379c13.md), replaces draft a3e11fe0 | Restated. The draft used $w=M\iota-N$ with $E$ from 365e972e, defined only for $M=1$. Now defines $E=\|K(1/|B|)\|_2/\|1/|B|\|_2$ for every primitive target and states the lowest-order mirror model, $mu^2/e$ normalization, isotropic uniform shell and no division by the trapped fraction. X166 items 2, 12; drift.md §1. |
| [f0b0d07a](../../knowledge/graph/f0b0d07a.md) | Body reversed 90812a34: finiteness holds when a line is nonclosed or pressure varies. M180 item 2. |
| [e24a0109](../../knowledge/graph/e24a0109.md) | Note: commutation follows from the curl only in the weak symmetry-field system with both divergences zero. M184 Errors, line 235. |
| [52f24d5f](../../knowledge/graph/52f24d5f.md) | Moved M184's referee CLAIM (propagation at $C^4$ on $A\ne0$) from evidence to body; its `covers` was outside the three questions. Status open. |
| [606ceaad](../../knowledge/graph/606ceaad.md) | Body defines “unit rotation about the axis”: about the normal line through the circle's center, oriented by $K$. X168 Important. Statement unchanged. |
| [5a842a33](../../knowledge/graph/5a842a33.md) | Note: the field is nonanalytic across the joining torus. X167 result.md line 18. |
| [dcc9af55](../../knowledge/graph/dcc9af55.md) | Reference to c65b5cc2. |

The two replaced drafts were uncommitted and had no other references. The new files are intent-to-add. Only the
changed facts carry new times, 19:10–19:13 by the record's referee; other timestamps are unchanged.
`swarm/sw facts check` passes with 767 facts and zero errors. The two warnings on `b5a0c4ca` and `dc6ef8d6`
predate R23.

## Other summaries

`statements/KNOWN_THEOREMS.md`, 199 lines. Corrected: analyticity inside a torus of the shell suffices up to its
outer end (da88e81d); $K$ is the unit rotation about the circle's normal, also on the adjoining $B\cdot K\ne0$
component; rational $|B|^2$ profiles are in each torus's phase exponential; the field, not the torus, is
nonanalytic across the join; the c85d154f bound needs $p^2+Y^2\ne0$ except on real Taylor germs. Every bracketed
identifier exists. X166's proved order bounds (365e972e, cb049dac) are absent for lack of space.

`OPEN_QUESTIONS.md`: all 26 links resolve. Question 1 links the isolated-isodynamic statement to
[M186 line 74](../../swarm/M186/REVIEW.md#L74), the single-join theorem; the filling corollary is at line 78.
2.b separates the shell answer from isolated pairs and different helicities, as the reviews do.
