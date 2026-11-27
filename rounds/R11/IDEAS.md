Last updated 2026-11-27 16:35 by X57

# Round 11: ideas and unexplained regularities

Closed into the [R12 register](../R12/IDEAS.md). Each number keeps its original heading for citations. The [disposition table](../../swarm/X57/table.md) identifies the sources of the new proposals. Mathematical grades are in the fact graph and the cited reviews.

## Ideas

### I27. Full-jet closure at singular crossing fibres (source: R10 I27 = R9 I27)

**Tried.** Stage-9 closure adds no condition at expected-dimensional crossings. A new application would require a surviving higher-stage jet or new generator bound. [M95 prior art](../../swarm/M95/PRIOR_ART.md) · [M95 review](../../swarm/M95/REVIEW.md)

### I39. (AX)(i) on h0 = 0 by Theorem 2 alone: E_T at h = 0 (ET0) (source: R10 I39)

**Tried.** ET0 excluded several stage-10 charts modulo primes. The main runs ended unfinished. The separate stage-11 plane supplies the finite-stage modular input. [M88 result](../../swarm/M88/result.md) · [M88 review](../../swarm/M88/REVIEW.md) · [M88 review/I95_CHECK](../../swarm/M88/review/I95_CHECK.md)

### I56. E_T(R) in D_ell: a uniform bound away from the edges, asymptotics at the edges (source: R10 I56)

**Set aside.** The real arcs exposed shear escape at the g wall. A uniform bound would still require all components and ends, and the raw row sizes depend on their normalization. [M94 result](../../swarm/M94/result.md) · [M94 review](../../swarm/M94/REVIEW.md) · [X42 review](../../swarm/X42/REVIEW.md)

### I65. The family form on the plane (source: R10 I65)

**Carried.** Carry X43's phase-one decision on the (ii-a) plane, including the high-order transfers, bad base reductions and separate native lines. [X43 pricing](../../swarm/X43/pricing.md) · [X43 NOTES](../../swarm/X43/NOTES.md) · [M86 review](../../swarm/M86/REVIEW.md)

### I66. Lemma R with lengths instead of reducedness (source: R10 I66)

**Tried.** The associated-prime length lemma was proved. Transfer at the bad residue closed the required charts without the proposed length run. [M86 theorem](../../swarm/M86/theorem.md) · [M86 review](../../swarm/M86/REVIEW.md)

### I67. Lift (i)'s mod-p UNITs by one principle behind Lemmas E and R (source: R10 I67)

**Tried.** The one-place lift now has an exact local criterion and sufficient tests. Its cost lies in covering the actual boundary of each model. [X50 principle](../../swarm/X50/principle.md) · [X50 review](../../swarm/X50/REVIEW.md)

### I68. The e-divisor as one scheme (source: R10 I68)

**Merged into I65.** Sheet tracking worked on the line. X43 now uses the common 20-sheet family and its projective fibres to compare plane charts. [M86 review](../../swarm/M86/REVIEW.md) · [X43 e](../../swarm/X43/e.md) · [X43 pricing](../../swarm/X43/pricing.md)

### I70. The (ii-a) container E_A, never computed (source: `rounds/R10/container_theorem.md` Remark C2)

**Tried.** E_A has an exact real elliptic jet, and its estimated size makes a complete enumeration expensive. The certified jet is a control for I116. [M92 prior art](../../swarm/M92/PRIOR_ART.md) · [M92 review](../../swarm/M92/REVIEW.md)

### I71. Two small open ends of the container theorem (source: `rounds/R10/container_theorem.md` verdicts 3-4)

**Tried.** The low-jet dictionary and restricted container are proved. The suggested E_T dimension bound would describe the container without excluding its points. [M89 review](../../swarm/M89/REVIEW.md)

### I72. Every OUT row names the msolve build (source: `swarm/M90/result.md` Sec. 7)

**Set aside.** Per-target build attribution is a job-log improvement for the orchestrator. No missing build attribution was identified for the mathematical tests retained here. [M90 result](../../swarm/M90/result.md) · [M90 review](../../swarm/M90/REVIEW.md)

### I73. Move the (G'1)-(G'3) and CRT copies to the library (source: `swarm/M90/result.md` Sec. 5, 7)

**Set aside.** Migrating old CRT and verifier copies to the library is maintenance. Existing certificates and potential narrow proof tests already have readers. [M90 result](../../swarm/M90/result.md) · [M90 review](../../swarm/M90/REVIEW.md)

### I74. `singular.run` fails on the warnings that change a script's meaning (source: `swarm/M90/REVIEW.md` Errors 3)

**Set aside.** Fatal handling of misleading Singular warnings belongs with runner maintenance. K31 records the failure mode and safe wrappers. [M90 review](../../swarm/M90/REVIEW.md)

### I75. Scale the weight vector against the parameters before an (AX)(i) plane (source: M61 `result.md` Sec. 5)

**Tried.** Scaling the unknowns alone lost on the tested (i) plane. Joint calibration of unknown and guard weights is recorded in K70. [M104 result](../../swarm/M104/result.md) · [M104 review](../../swarm/M104/REVIEW.md)

### I76. Route C's edges on the family over h0 = 3: infinity (Fable's field), then g0 -> 0 (source: M87 PRIOR_ART)

**Set aside.** The h/k = 3 section at parameter infinity would price one end of Route C. Coverage of the other directions is still missing. [M87 prior art](../../swarm/M87/PRIOR_ART.md) · [M87 review](../../swarm/M87/REVIEW.md)

### I77. The master suite at production thread counts and on every node model of a build (source: `swarm/M91/result.md` Sec. 6-7, `REVIEW.md`)

**Set aside.** Production-thread and CPU-model checks extend the solver admission suite. No live crossing hypothesis depends on the proposed profile. [M91 result](../../swarm/M91/result.md) · [M91 review](../../swarm/M91/REVIEW.md)

### I78. Admit 0.11.0 by a reference fingerprint, not by its version text (source: `swarm/M91/REVIEW.md` Errors 2)

**Set aside.** Release-build fingerprint admission is a tool-hardening question. Builds and solver identity already have a dedicated suite. [M91 result](../../swarm/M91/result.md) · [M91 review](../../swarm/M91/REVIEW.md)

### I79. A fingerprint registry for Singular (source: `swarm/M91/result.md`, ideas)

**Set aside.** A Singular fingerprint registry would extend infrastructure coverage. It gives no mathematical test of a remaining stratum. [M91 result](../../swarm/M91/result.md) · [M91 review](../../swarm/M91/REVIEW.md)

### I80. A certificate polynomial for (T2f), and Proposition V on the plane (source: `swarm/M86/result.md` Sec. 7)

**Merged into I65.** The distinction between dominating, curve-supported and point-supported associated primes is part of the high-order flatness tests on the plane. [M86 result](../../swarm/M86/result.md) · [M86 review](../../swarm/M86/REVIEW.md) · [X43 pricing](../../swarm/X43/pricing.md)

### I81. The other roots of the units' D on g0 = 6, by Proposition K (source: `swarm/M86/result.md` Next steps 2)

**Merged into I65.** X43 treated several exceptional line classes, including 27/5, by gluing and projective lengths. The remaining product charts are recorded with the plane decision. [M86 review](../../swarm/M86/REVIEW.md) · [X43 gluing](../../swarm/X43/gluing.md) · [X43 corners2](../../swarm/X43/corners2.md)

### I82. Z_0: F1..F4 on (AX0)'s stage-9 jets close the edge g -> 0 of (i) (source: `swarm/M94/result.md` Sec. 4, 8)

**Tried.** Z₀ worked modulo two primes on hsκ₆ ≠ 0. The wall implication also needs its residue guards. X51 covers the finite g-edge at 65521 conditional on its residue inputs. [M97 result](../../swarm/M97/result.md) · [M97 review](../../swarm/M97/REVIEW.md) · [X51 review](../../swarm/X51/REVIEW.md)

### I83. Chain coordinates as the chart at the g0-edge (source: `swarm/M94/result.md` Sec. 8 item 3)

**Tried.** The proposed shear coordinates miss single e₅,₁ poles. A unit-pivot argument and the later integral pole chart handle the finite edge pointwise. [X45 result](../../swarm/X45/result.md) · [X45 review](../../swarm/X45/REVIEW.md) · [X51 review](../../swarm/X51/REVIEW.md)

### I84. The chain method at the edge s -> 0 (and h -> 0) (source: `swarm/M94/result.md` Sec. 5 item 6, I-d)

**Tried.** Changing the free coordinate to e₇,₀ removes the apparent rank loss at a regular s = 0 end. The separate Γ limits remain unexplained. [M101 prior art](../../swarm/M101/PRIOR_ART.md) · [M101 review](../../swarm/M101/REVIEW.md)

### I85. M96's identity on g = 0: F1..F4 = 0 there needs q = -4hs or (1, -1) in Pi (source: `swarm/M96/result.md` Sec. 7 N1)

**Tried.** The Cramer identity extends to g = 0 for hs ≠ 0 and confines the common zeros to V ∪ P. [M103 prior art](../../swarm/M103/PRIOR_ART.md) · [M103 review](../../swarm/M103/REVIEW.md)

### I86. Certificate denominators and the norm of det S (source: `swarm/M96/result.md` Sec. 7 N3)

**Tried.** The line sections do not share the proposed norm as a denominator factor. Their large degrees mostly belong to the chosen supports. [M102 prior art](../../swarm/M102/PRIOR_ART.md) · [M102 review](../../swarm/M102/REVIEW.md)

### I87. The Cramer rule at s = 0 for the (ii-a) first target (source: `swarm/M96/result.md` Sec. 7 N4)

**Tried.** The s-face Cramer identity holds where stated, with Π constant on the regular free family. The proposed free-coordinate correction is absent. [M101 prior art](../../swarm/M101/PRIOR_ART.md) · [M101 review](../../swarm/M101/REVIEW.md)

### I88. The pitchfork's next order: a stage-12 condition on E_T (source: `swarm/M96/result.md` Sec. 4, 7 N2)

**Set aside.** The pitchfork correction first acts on jets extending through stage 11. It supplies no further stage-10 equation on E_T. [M96 result](../../swarm/M96/result.md) · [M96 review](../../swarm/M96/REVIEW.md)

### I89. The (ii-a) first target at stage 10 on a p0-line: a test of the count's least certain prediction (source: `swarm/M100/result.md` Sec. 9 item 2)

**Set aside.** A p₀-line would test a stage-10 dimension prediction for pressure. It addresses neither open vacuum input. [M100 result](../../swarm/M100/result.md) · [M100 review](../../swarm/M100/REVIEW.md)

### I90. A stage-11 (ii-a) generator without the level-10 rows (source: `swarm/M100/result.md` Sec. 3, Sec. 8)

**Set aside.** The smaller pressure generator is a candidate for a stage-11 (AX_p)(ii-a) campaign. Its estimated one-condition margin still needs a control. [M100 result](../../swarm/M100/result.md) · [M100 review](../../swarm/M100/REVIEW.md)

### I91. Why chart B at stage 10 is clean where the count predicts failures (source: `swarm/M100/result.md` Sec. 4, 8)

**Set aside.** The unexpectedly clean pressure chart B deserves a structural explanation if a claim for all pressure parameters is sought. [M100 result](../../swarm/M100/result.md) · [M100 review](../../swarm/M100/REVIEW.md)

### I92. Z_0 in characteristic 0 through V and P (source: `swarm/M103/PRIOR_ART.md` Sec. 6, `MISSION.md`)

**Set aside.** The characteristic-zero V ∪ P route still needs the size of V, an odd core for P, and a transfer to model J for A0. The finite g-edge already uses the modular Z₀ input. [M103 prior art](../../swarm/M103/PRIOR_ART.md) · [M103 review](../../swarm/M103/REVIEW.md) · [M106 review](../../swarm/M106/REVIEW.md)

### I93. The runs K18 and K63 call the wall, again with the guard variables weighted (source: `swarm/M104/result.md` Sec. 5, 6 item 3)

**Tried.** Guard weighting helped particular planes and the (AX0)(i) volume. Repeating the decided W11ALL volume would calibrate cost only. [M105 result](../../swarm/M105/result.md) · [M105 review](../../swarm/M105/REVIEW.md) · [M106 review](../../swarm/M106/REVIEW.md)

### I94. ET0's plane with the guard squared: the one exception tested on a plane (source: `swarm/M104/result.md` Sec. 5)

**Set aside.** A second guard weight on ET0 would benchmark an optional stage-10 formulation after I95 answered the finite-stage modular question. [M104 review](../../swarm/M104/REVIEW.md) · [M88 review/I95_CHECK](../../swarm/M88/review/I95_CHECK.md)

### I95. (i) on the guard plane h0 = 0 at stage 11 by M60's pipeline, not by ET0 (source: `swarm/M88/REVIEW.md` Open ends 2)

**Tried.** The native h = 0 plane is a stage-11 unit at 65521 and 65519 (CLAIM). Together with W11ALL this covers gs ≠ 0 at those primes. Its characteristic-zero plane stays open. [M88 review/I95_CHECK](../../swarm/M88/review/I95_CHECK.md) · [M88 review](../../swarm/M88/REVIEW.md)

### I96. Route D for (AX0)(i): its three parameters in one weighted run (source: `swarm/M88/result.md` Sec. 8)

**Tried.** In model J the weighted AN volume and chart B gave units at both primes. Together with native h = 0 this is modular coverage of (AX0)(i). [M106 prior art](../../swarm/M106/PRIOR_ART.md) · [M106 review](../../swarm/M106/REVIEW.md)

### I97. (AX)(i) in characteristic 0 through the container curve E_T (source: the orchestrator, 26 Nov; `swarm/X42/PRIOR_ART.md`)

**Tried.** A section of E_T already contains more than 10⁴ points. Enumerating the curve and its ends moves the elimination cost to a larger object. [X42 prior art](../../swarm/X42/PRIOR_ART.md) · [X42 review](../../swarm/X42/REVIEW.md)

### I98. The p-adic reading of 319e2825 at M93's g0-edge (source: `swarm/X42/PRIOR_ART.md` Sec. 7 idea 1)

**Tried.** The shear argument excludes bounded strata above 65521 under the stated residue tests. X48 and X51 extend it to the finite M93 g-edge, still conditional on CLAIM inputs. [X45 review](../../swarm/X45/REVIEW.md) · [X48 review](../../swarm/X48/REVIEW.md) · [X51 review](../../swarm/X51/REVIEW.md)

### I99. Prune M93's h0 -> 0 boundary with the plane fact d8c90967, in raw coordinates (source: `rounds/R11/STRATEGY.md` Sec. 5, X44)

**Tried.** At h reducing to zero, raw integral jets with g,s units reduce to I95, conditional on the native plane unit. Recovered coefficients with poles still need charts. [X45 result](../../swarm/X45/result.md) · [X45 review](../../swarm/X45/REVIEW.md)

### I100. M93's g0-edge unit with the guard at zg^4 above 128G (source: `swarm/M105/result.md` Sec. 10, I-M105b)

**Set aside.** X51's pointwise argument gives the conditional finite g-edge exclusion. A larger rerun of the original order-three unit would now be a second formulation. [X51 result](../../swarm/X51/result.md) · [X51 review](../../swarm/X51/REVIEW.md)

### I101. (AX0)(i) over Q: the smallest three-parameter unit as the first test of a lift (source: `swarm/M106/PRIOR_ART.md` Sec. 9)

**Tried.** X47 proved the native h = 0 plane over Q and confined piece A to D(h,s) = 0. X49's one-prime continuation stopped at simultaneous poles. [X47 result](../../swarm/X47/result.md) · [X47 review](../../swarm/X47/REVIEW.md) · [X49 REVIEW_2](../../swarm/X49/REVIEW_2.md)

### I102. A stratified Cramer rule for the pressure system (AX_p) (source: the orchestrator, 26 Nov; the user's choice)

**Tried.** The pressure count gives no useful smaller container at the tested stages. The proposed identity itself remains untested. [X46 prior art](../../swarm/X46/PRIOR_ART.md) · [X46 review](../../swarm/X46/REVIEW.md) · [X52 review](../../swarm/X52/REVIEW.md)

### I103. Do the profile directions (c0, p0) stay cheap at stage 11? (source: `swarm/X46/PRIOR_ART.md` Sec. 8)

**Set aside.** The cost of a stage-11 profile plane is an open measurement for (AX_p). Neither vacuum input has these profile directions. [X46 prior art](../../swarm/X46/PRIOR_ART.md) · [X46 review](../../swarm/X46/REVIEW.md)

### I104. The single-pole class of the g0-edge at 65521: the global residue test (source: `swarm/X45/result.md` Next steps 1)

**Tried.** The full residue equations, including the pole amplitude, close the single e₅,₁ pole with unit hsκ₆ at 65521 (CLAIM). The initial smaller projection had a curve. [X48 result](../../swarm/X48/result.md) · [X48 review](../../swarm/X48/REVIEW.md)

### I105. kappa_6 = W2 = 0 at the g0-edge: a transverse obstruction along the residue family (source: `swarm/X45/result.md` Next steps 2)

**Tried.** On the rank-drop family the linearized equations have solutions. Quadratic tests and a further divided chart at the 16 exceptional directions gave the one-prime exclusion (CLAIM). [X48 result](../../swarm/X48/result.md) · [X48 review](../../swarm/X48/REVIEW.md)

### I106. Shrink (AX0)(i)'s curve D(h, s) = 0 by more Cramer circuits (source: `swarm/X47/result.md` Next steps 4; `swarm/X47/REVIEW.md` verdict 2)

**Merged into I115.** More determinant curves share expensive components on tested sections. I115 uses one existing determinant locally at a specified pole direction. [M108 prior art](../../swarm/M108/PRIOR_ART.md) · [X47 review](../../swarm/X47/REVIEW.md)

### I107. The remaining strata of (AX0)(i)'s lift at 65521 (source: `swarm/X47/result.md` Open strata, Next steps 2-3)

**Merged into I115, I117.** X49 closed integral levels 3–6 and the single k4v0 pole at the (h,s) corner. Simultaneous poles and 40 finite centres survived the tests. I115 and I117 change the equations used there. [X49 result](../../swarm/X49/result.md) · [X49 review](../../swarm/X49/REVIEW.md) · [X49 REVIEW_2](../../swarm/X49/REVIEW_2.md)

### I108. The rest of W11ALL's g0-edge above 65521, and its transfer into M93's lift (source: `swarm/X48/result.md` Next steps 2; `swarm/X48/REVIEW.md` Open ends)

**Merged into I117.** The exact core dictionary and residue tests cover the finite g-edge conditionally. The core-pole component meets the known boundary graph at infinity. I117 tests that contact. C1 rank 13, C2a/b, the s corner and parameter infinity remain open. [X51 result](../../swarm/X51/result.md) · [X51 pricing](../../swarm/X51/pricing.md) · [X51 review](../../swarm/X51/REVIEW.md)

### I109. The nested-axis scope of (AX0)(i): h != s and a strict-extremum inequality (source: `swarm/X53/REVIEW.md` verdict 5)

**Carried.** Carry the quartic sign test at a rank-one flux extremum, with an explicit decision for equality and for a sign-compatible jet. [X53 backbone](../../swarm/X53/backbone.md) · [X53 review](../../swarm/X53/REVIEW.md)

### I110. M35 Proposition 1 to proof level: an all-symbolic Cartesian identity for E4, E6 (source: `swarm/X53/result.md` Next steps 2; R10 I35)

**Set aside.** Symbolic identities for E4 and E6 would strengthen the pressure exporter. The vacuum crossing equations use a different verified exporter. [X53 result](../../swarm/X53/result.md) · [X53 review](../../swarm/X53/REVIEW.md)

### I111. "C_8 onto" as an identity: rank L = 2 from rank C = 26 alone (source: `swarm/X52/REVIEW.md` verdict 1)

**Set aside.** Surjectivity of C₈ would fix the rank of the transfer where rank C = 26. Three residual functions would still have to be decided on the regular part of E_T. [X52 mechanism](../../swarm/X52/mechanism.md) · [X52 review](../../swarm/X52/REVIEW.md)

### I112. A corner-adapted Cramer certificate for (AX0)(i)'s piece A in raw coordinates (source: `swarm/X49/REVIEW_2.md`, "Stopping")

**Tried.** The exact s = 0 family forces s into every ordinary raw circuit determinant of this type. X56's guard-divided variant remains held. I115 uses a weaker directional condition. [X56 prior art](../../swarm/X56/PRIOR_ART.md) · [X56 review](../../swarm/X56/REVIEW.md)

### I113. A certified (c, x~, y~) patch of Y' for the closed-axis tests (source: `swarm/X55/result.md` Next steps 2; `swarm/X55/REVIEW.md` verdicts 1, 3-4)

**Set aside.** The certified patch would test G* outside the crossing problem. X55's separate fixed-first-integral argument supplies a source for I116. [X55 realgeom](../../swarm/X55/realgeom.md) · [X55 review](../../swarm/X55/REVIEW.md)

### I114. The generic degree of (i)'s stage-9 cover: an upper bound 536 (source: `swarm/X54/gaps.md` Sec. 1; `swarm/X54/REVIEW.md` verdict 2)

**Set aside.** A generic Q-degree upper bound of 536 would complete the monodromy claim, but the present exclusion tests require no generic sheet count. [X54 gaps](../../swarm/X54/gaps.md) · [X54 review](../../swarm/X54/REVIEW.md)

## Unexplained regularities (ledger)

### U2. Stage 9 fails on exceptional sets and stage 10 repairs it: why, and why is stage 10 empty? (source: R10 U2)

**Tried.** The Cramer identity explains why four stage-10 row zeros force E_T. The remaining common-zero question on E_T is open over Q. I116 asks whether a conserved derivative detects it. [M96 result](../../swarm/M96/result.md) · [M96 review](../../swarm/M96/REVIEW.md)

### U5. No exceptional F_p-point at any prime tested (source: R10 U5)

**Tried.** Off E_T the identity explains (i)'s missing hits. The expected incidence on E_T is already too rare for a small-prime census to decide emptiness. [M67 review](../../swarm/M67/REVIEW.md) · [M96 review](../../swarm/M96/REVIEW.md)

### U28. The stage-10 rows on E_T(R) scale like g^2/|h| (source: R10 U28)

**Tried.** Dividing out row factors accounted for the leading wall trend. The fitted bulk exponents depend on normalization and on the sampled jets. [M94 result](../../swarm/M94/result.md) · [M94 review](../../swarm/M94/REVIEW.md)

### U31. Zero torsion, g0 = 2h0, in several roles (source: R10 U31, narrowed)

**Set aside.** The zero-torsion slope has an exact boundary determinant in (ii-a). Whether all its appearances have the same origin is open. X43 treats the slope in its arithmetic charts. [M98 prior art](../../swarm/M98/PRIOR_ART.md) · [M98 review](../../swarm/M98/REVIEW.md) · [X43 pricing](../../swarm/X43/pricing.md)

### U32. Heavier unknown weights against the parameters are faster, up to about x2 (source: M61 `result.md` Sec. 5)

**Tried.** The weight scan explained the measured time tradeoff. The preferred line scale can lose on the plane. K70 records the calibration. [M104 result](../../swarm/M104/result.md) · [M104 review](../../swarm/M104/REVIEW.md)

### U33. msolve's `-P 1` at p = 2147483629 takes more than 1.2 GB on tiny systems (source: `swarm/M91/result.md`, observations)

**Set aside.** The large-prime parametrization memory jump is unexplained. The proposed proof tests can use established basis and certificate modes. [M91 result](../../swarm/M91/result.md) · [M91 review](../../swarm/M91/REVIEW.md)

### U34. At t = 3 on g0 = 6 everything special lies on 3 h0 a3v + 2 a2v^2 = 0 (source: `swarm/M86/result.md` Sec. 6)

**Tried.** The two top rows cut out the extra surface on g = 2h through their determinant 8hτ. Individual chart identifications still have their original scope. [M98 prior art](../../swarm/M98/PRIOR_ART.md) · [M98 review](../../swarm/M98/REVIEW.md)

### U35. M63's l2 (on class 2), l3, l4 do not see the shear chain at stage 10 (source: `swarm/M94/result.md` Sec. 10 U-a)

**Tried.** The exact shear-chain calculation on the F₁–F₄ rows explains their insensitivity to leading escape on the stated stratum. [M97 result](../../swarm/M97/result.md) · [M97 review](../../swarm/M97/REVIEW.md) · [X52 review](../../swarm/X52/REVIEW.md)

### U36. F5 has a simple pole exactly at the ends that are not (AX0) jets, also where the jet's pole has order 3 (source: `swarm/M94/result.md` Sec. 10 U-b)

**Tried.** The residue formula for F₅ fits the tested real ends numerically. The exact row footprint and guarded wall implications are recorded separately. [M99 prior art](../../swarm/M99/PRIOR_ART.md) · [M99 review](../../swarm/M99/REVIEW.md) · [M97 review](../../swarm/M97/REVIEW.md)

### U37. v(y) -> 0 linearly in g on some class-2 ends, and q + 4hs small at both certified (AX0) jets (source: `swarm/M94/result.md` Sec. 10 U-c)

**Tried.** At class-1 ends the shifted limiting jet explains the small apparent velocity. The claim q + 4hs = 0 at every (AX0) jet failed the numerical test. [M103 prior art](../../swarm/M103/PRIOR_ART.md) · [M103 review](../../swarm/M103/REVIEW.md)

### U38. Stage 9 is square in both sectors, 5 = 5 even and 28 = 28 odd (source: `swarm/M96/result.md` Sec. 5, 7)

**Tried.** The per-level kernel and condition counts explain why the two excess cubics vanish at stage 9. They do not decide the residual zeros. [M100 prior art](../../swarm/M100/PRIOR_ART.md) · [M100 review](../../swarm/M100/REVIEW.md)

### U39. E_T's ends on Gamma = {s = 0, q = 0} (source: `swarm/M101/PRIOR_ART.md` item 4, `swarm/M92/PRIOR_ART.md` Sec. 2)

**Set aside.** The 44 sampled Γ ends with bounded q/s remain unexplained. An arc survey there would still lack a completeness argument. I116 can be tested directly where the required velocity is nonzero. [M92 prior art](../../swarm/M92/PRIOR_ART.md) · [M101 review](../../swarm/M101/REVIEW.md)

### U40. rho takes nearly equal values at distinct certified (AX0) jets (source: `swarm/M97/result.md` Sec. 9 U-a)

**Set aside.** Near-equality of ρ on pairs of certified jets has supplied no exact component relation or test separating candidate zeros. [M97 result](../../swarm/M97/result.md) · [M97 review](../../swarm/M97/REVIEW.md)

### U41. Where the guard weight helps, and why lines prefer a heavier one than planes (source: `swarm/M104/result.md` Sec. 4-5)

**Set aside.** Guard weights help different dimensions by different amounts. Target-specific calibration is available when a new calculation requires it. [M104 review](../../swarm/M104/REVIEW.md) · [M105 review](../../swarm/M105/REVIEW.md) · [M106 review](../../swarm/M106/REVIEW.md)

### U42. The third parameter direction cost 5x more than the second (source: `swarm/M88/result.md` Sec. 3, 8)

**Set aside.** The third direction cost more for W11ALL and less for model J. Those measurements cannot price a new system by a common multiplier. [M88 review](../../swarm/M88/REVIEW.md) · [M106 review](../../swarm/M106/REVIEW.md)

### U43. ET0's e3_3-pivots are exactly 24 e3_3 - 1, 32 e3_3 - 1 and 280 e3_3 - 11 (source: `swarm/M88/result.md` Sec. 7, 8)

**Set aside.** The 1/24 and 1/32 pivot walls recur in both models. Their native charts are known. The coincidence gives no transfer of equations across the unresolved corners. [M88 review](../../swarm/M88/REVIEW.md) · [X47 review](../../swarm/X47/REVIEW.md)

### U44. With pressure, the stage-11 obstruction increment of (i) (11) equals the vacuum odd cokernel at stage 10 (11) (source: `swarm/X46/PRIOR_ART.md` Sec. 3.3, 8)

**Set aside.** The equality of the two sampled obstruction counts has no known mechanism. It concerns profile tails in the pressure system. [X46 prior art](../../swarm/X46/PRIOR_ART.md) · [X46 review](../../swarm/X46/REVIEW.md)

### U45. The g_1-edge's eight multiplier centres carry the special factors (source: `swarm/X49/theorem.md` B1-B3)

**Set aside.** The eight multiplier centres account for the h-only factors on Γ_V at 65521. Their positive-dimensional direction schemes matter if work resumes on the bounded g₁-edge. [X49 theorem](../../swarm/X49/theorem.md) · [X49 review](../../swarm/X49/REVIEW.md)

### U46. Rank 13 of 14 with an s-tangent at every "levels 3-5 integral" centre of the (h, s) corner (source: `swarm/X49/REVIEW_2.md` verdicts 3-4)

**Carried.** Carry the common s-tangent at the 10 + 30 centres, including the referee's correction of the z = 0 rank. [X49 REVIEW_2](../../swarm/X49/REVIEW_2.md)
