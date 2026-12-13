# Round 21 close · Review of the record and graph

12 December 2026 · Codex, record referee

The answers to Questions 1, 2, 2.a, 2.b, 3 and 3.a in the draft agree with the referees. The general
nonzero-shear question remains open. No theorem in the record requires a grade change.

## Corrections for the drafter

Line numbers refer to `rounds/R21/RESULTS.md` as submitted, before these changes. Its SHA-256 is
`2534e391f566e34cfe6276127690abbfd6ee8fb6ef861ed66dbacfae311b971b`. Keep the existing links.

1. **Lines 45–46.** Replace the first sentence with “In X144's first transverse example, changing the spacing of
   neighboring levels lets a phase with negative meridional winding supply the positive first meridional mode
   forced by bending.” This specifies which sign belongs to the Fourier index. See X144 `transverse.md` line 9
   and REVIEW, Tools and techniques.
2. **Lines 87–89.** Use “In X140's nonazimuthal compact vacuum solid with finite-order return, one analytic
   filling can select any **finite** nested collection of [candidate tori](../../swarm/X140/selection.md)
   simultaneously, allowing a margin outside the last torus.” Each candidate must cut the potential disk in
   one invariant circle with a rotation angle giving the prescribed waveform. See X140 REVIEW 13 and Errors 5.
3. **Lines 92–94.** Use “Consider a jointly analytic equilibrium branch from $\nabla\phi$ on a common
   neighborhood of the closed outer solid. If two QS tori converge in $C^1$ along a sequence to strictly nested
   tori of revolution with circular meridional sections, [X142](../../swarm/X142/result.md) proves field and
   pressure symmetry about a fitted line, allowing current and changing helicities.” The field
   conclusion does not constrain the choice of flux labels. See X142 REVIEW 1 and 3. Keep smooth motion for
   the doubled test on lines 96–99, per verdict 5.
4. **Lines 106–108.** Use “For the prescribed first jet on the circular-axis analytic pressure branch, set
   the optional time and curl gauges to zero. One sufficiently small inner QS level forces axial symmetry for
   bounded analytic inputs in $|k|\le4$, or small inputs in any fixed finite band with the specified columns
   omitted.” X143 REVIEW 1–2 uses those gauges for both input results.
   The omitted columns in the small-input version impose an additional restriction. The fixed-field result on
   lines 109–111 is independent of that gauge.
5. **Lines 116–118.** Use “The two undeformed Jacobi vacuum families and the separated real analytic ellipsoidal
   Beltrami family admit no regular angular QS flux torus wholly in the respective charts, even changing the
   smooth filling.” The Jacobi vacuum result requires regularity for a smooth local first integral. See X146
   REVIEW 9 and X147 REVIEW 1, 4–8. Keep the E1 qualification and sign-correction pointer.
6. **Lines 134–136.** Use “The second phase passes the averaged compatibility test. For sufficiently small
   negative $\gamma=p'$ it admits sheared approximations whose force residual is flat on the torus and smaller
   than every power of $|\gamma|$ throughout the tube in each fixed smooth norm.” Use normalized toroidal flux
   for the prime. The signed restriction matters for the smooth realizations of X144 REVIEW 9–10.
7. **Lines 141–145.** Use “[X150](../../swarm/X150/result.md) finds the pointwise mixed condition automatic
   after solving tangential force balance on an interval and changing to Boozer angles. Smooth matching from
   the crossing to the axis gives a separate scalar condition. For the original profile with bend $(1,0)$
   and nonzero wave $(1,-2)$, the mismatch has isolated zeros on $-1/40\le e<0$.” Here $e$ is the coefficient
   in $b=1+e(r^2-a^2)$. See X150 REVIEW 1–3 and Errors 4. Keep the separate, unquantified smallness threshold
   for exact sequences. On lines 149–150 specify “through any prescribed finite order in cell variables” per
   verdicts 10–13. The physical helicity changes as cells close.
8. **Lines 156–159.** Replace “any finite block at fixed nonresonant frequency” with “any prescribed finite
   block at fixed longitudinal frequency $m\ne0$ with $mK\notin\mathbb Z$”. Use “for each sufficiently thin
   reference at a fixed interior fraction” and “outside a countable set depending on that reference and
   fraction”. In this separate linear test $m$ denotes a sector. See X148 REVIEW 14–16 and the linked line 74.

## Record checks

I compared the draft with `aim.md`, `LANES.md`, `JOBS.md`, the research reports and reviews X140–X150,
the relevant proof sections, and the history from df06e05 through d886fba. All 46 relative links resolve,
including the heading anchors and the three line pointers. Other points checked include the following.

| Draft lines | Evidence and scope |
|---|---|
| 3–14 | The field-only definition is in 2bf7c03 and 09cae4a. S5 explicitly retains an ambient rotational field at strategy.tex 95–98. The research lanes all ran on 12 December. |
| 18–52 | X141 1–6, X144 1–4, 7, 16–17 and X148 1–9 give the marked helicities, transforms, phase rates, symmetry tests, smooth fillings and zero shear. X145 1–3 separates resonance from a finite two-term coefficient. Only the pressure families are credited here with arbitrary rank through the same base. |
| 56–83 | X140 1–5, 6–9, 11–12 and Errors 1–2. The short proof uses the smooth statement of (N) and the separate integer theorem. The regular collar result allows a degenerate core. The flat-label exception concerns accumulation at the core. Formula (94) belongs to the separate single-torus test in 14. |
| 85–128 | X140 13, X142 1–5 and 7, X143 1–5, X145 4–9, X146 1–9, X147 1–9 and X149 1–7. A simultaneous linear direction gives only first-order QS. The QP exclusions concern the specified vacuum fields and the equal-period contours fail the stress condition. |
| 130–161 | X144 5–12, X148 10 and 14–16, X150 1–3 and 10–18. The five disjoint brackets exclude neither multiple roots nor other fits. The first new rational slope at fixed shear is X150's first open question. |
| 165–168 | No Lean file changed since df06e05. The R20 check log and graph a221f893 support the axiom and dependency statements. The three listed files still contain the only occurrences of `sorry` in `lean/QS`. R21 JOBS records no outcome for 32790516. |

## Graph corrections made

I compared all 88 new files (63 proved, 25 open), 13 changed fact files and the layout with the eleven
reviews changed since df06e0583ddec566db74ef17547ad2ff489b308c. The new ids occur once each in the layout.
The evidence and verdict paths in new or changed entries are tracked, including the ten files in the older
M158 transcript directory. The quotes match the cited verdicts. I kept the frozen statements, ids, statuses
and grades intact.

| Fact | Correction and authority |
|---|---|
| 975cd330 | Clarified that the moving QA leaf has fixed helicity. The waveform may vary. X141 open question 1 and review/parameters.md. |
| d272cf18 | Restored the regular polar pressure graph and the normalization $p=-2s^2$ for the coframe calculation. X143 6, Errors and calculation.md. |
| 56faea25 | Limited the proposed bounded-input extension to sector five with `covers`. The cancellation at minus six is a separate unchecked calculation. X143 open questions 1–2. |
| 531372d5 | Specified equilibrium throughout the solid, outward orientation in the signed stress identity and the geometric zero-bend angles of the Lagrangian trace. X144 13–14 and bending.md §§1–2. |
| fed719ab | Restricted the proposed varying-normal exclusion to rational data with `covers`. X145 open questions 1–2. |
| 4638890e | Assigned separate `covers` to the open-set rank test and the individual ellipsoidal alignment proposal. X146 open question 1 and supplement to 5. |
| 7b714b57 | Identified the unrestricted smooth inverse as the unverified assertion at shear.md line 53. The accepted recursion uses angular analyticity. X148 10 and Errors. |
| 4eb4dcfc | Made positive section speed explicit in both cases and required sine-only data along the sequence for that version. X149 9. |
| 09605a46 | Limited the referee proposal to the fixed-cutoff arbitrary-phase question with `covers`. X149 open questions 2 and 4. |
| 09997a2d | Separated the three `covers` for removing collar bounds, nonvanishing of the locking derivative and the extension of (60). Each remains a CLAIM. X150 referee additions and open questions 2–3. |

The two changes from open to proved are justified. X140 6–9 closes b43e3abd because the strict-extremum class
is empty. X140 1–5 and 9 closes f9b10ec8 in the angular sense, with weak QS tracked separately in 7dffb663.
The related notes in 06d4c149, 2f15dd88, 7e947c5b, eb26a91d and f27f23fa agree. The new evidence in 3a5d9eb7
is confined to angular QS. The nested subcase of edee85c6 uses X140 4. The individual-torus evidence in
2e5d241d, 796115d9 and bde114cd retains the scope of X145 1–9 and X146 1–9. The added $\delta\ne0$ guard
in 58f63063 matches M158 REVIEW 1, lines 109 and 154.

`swarm/sw facts check` passed with 664 facts and zero errors. The two warnings about b5a0c4ca and dc6ef8d6
depending on superseded eb941ee0 predate this round.

## Other summaries

The graph agent has already applied my four corrections to `statements/KNOWN_THEOREMS.md`. Line 22 requires
a nonzero weak witness. Lines 69–73 include the equation for the single harmonic near the projected solid.
Line 133 cites c6388bb6 for the axis identity without ellipticity. Lines 137–140 specify the analytic normalized
pair, rank and closed-orbit hypotheses for the flat tube. The approved status notes and line references in
`OPEN_QUESTIONS.md` agree with the reviews. I found no further change needed there.
