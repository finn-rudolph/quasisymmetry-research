# Corrections for the round-3 merge

The report locations below refer to the **800-line pre-insertion** `reports/quasisymmetry.tex` read on 14 November 2026. No edits were made to that file. Source of truth: `swarm/ORCH/referee_round3.md` (573 lines at drafting). Proposed text is LaTeX ready. Items concerning only referee, mission, bulletin or lane notes have **no report line number**; none is invented.

## 1. Helical vacuum axis: finite-field samples are not a limit

Report lines **760–762**, especially 761–762:

> A non-zero leading minor would exclude every weakly quasisymmetric vacuum field with a regular closed axis. Near a helical vacuum axis the rank stays 163 (exact).

Replace the entire open-item text with:

```tex
\item \emph{Vacuum, class (b) near a closed axis.} The helical-family computation gives rank 163 at three
      finite-field samples; it shows that the minors are not identically zero on that family, not their
      asymptotics near the axis. M1 shows, conditional on its formal near-axis rescaling, that the rank expansion
      restates near-axis solvability conditions; the weak-QS vacuum tower remains open
      (Section~\ref{sec:round3}).
```

Referee: M1, lines 29–43. The formal rescaling is assumed, not constructed. Do not promote the original samples to a real small-radius bound.

## 2. L1 QA/QH radius labels

Report lines **726–731**:

> Within field changes of 0.2--1.4\% the breaking drops 20--100 fold: about $10^{-6}$ for $\rho\le0.3$ (confirmed on independent lines), $2$--$3.5\times10^{-6}$ for $\rho\le0.5$ and $1.7$--$6.8\times10^{-6}$ for $\rho\le0.8$, against $1.5$--$7\times10^{-5}$ at the start. The value is saturated in resolution (100 and 200 field modes agree), but it keeps falling slowly, along nearly singular directions, as the field is allowed to move further. That is neither the geometric decay of an exact solution nor a hard floor.

Replace this QA item with:

```tex
\item \emph{QA.} L1 reduced the breaking on its traced lines within field changes of 0.2--1.4\%, but its
      radius labels used launch points fixed in space while the magnetic axis moved. M5's correction gives
      about $3\times10^{-6}$ at true $\rho=0.3$ for L1's field, rather than the reported $10^{-6}$.
      The other old radius-labelled values also need axis-relative revalidation. M5's new axis-relative
      optimisation and M13's one-basin radius scaling are reported in Section~\ref{sec:round3}.
```

Report lines **732–734**:

> On the three optimised lines the breaking fell from $2.3$--$3.4\times10^{-4}$ to $2.8$--$7.7\times10^{-6}$, but this was not confirmed on independent lines ($1.8\times10^{-3}$ at $\rho=0.5$, probably an island).

Replace this QH item with:

```tex
\item \emph{QH.} L1 reported a drop from $2.3$--$3.4\times10^{-4}$ to $2.8$--$7.7\times10^{-6}$
      on three optimised lines, without independent validation. M5 found that the nominal $s=0.2$ line
      lay on the displaced magnetic axis. The old radius interpretation and the island explanation should
      therefore not be retained. Subsequent axis-relative QH searches remained inconclusive.
```

Referee: M5, lines 160–179; M13, lines 533–551. No corrected values for all old radii are supplied, so do not manufacture them. M5's later maximum-mode and rms metrics, and M13's total line objective, are different quantities.

## 3. L5 degree-8 stall was not an obstruction

Report lines **717–719**:

> No branch reached degree 8: they stall at $7\times10^{-4}$ to $2\times10^{-3}$ or drift towards symmetry. This fits P1's linear count (an obstruction near degree 7), now far from symmetric seeds, but it rests on few branches and an unreliable solver.

Replace these two sentences with:

```tex
L5's solver did not reach degree 8, stalling at $7\times10^{-4}$ to $2\times10^{-3}$ or drifting towards symmetry.
M2 subsequently reached degrees 8--10; the old stall was a solver limitation, not evidence of an obstruction at
degree 8. M9 numerically identified the degree-9/10 jets as class (b). X4/X5 then supplied a magnetically
symmetric analytic class-(b) germ at every order (Section~\ref{sec:round3}).
```

Referee: M2, lines 99–108; corrected by M9, lines 249–267; superseded interpretation in X5, lines 483–496.

Related report lines **325–326**:

> The spurious non-symmetric jets die only at about the 10-jet of $\B$, which is why the count in Sec.~\ref{sec:jets} needed deep prolongation.

This is a historical statement about the earlier symmetric-seed calculation. It must **not** be used as a universal chart cutoff (the error in the first M2 referee note). Optional clarifying replacement:

```tex
In that symmetric-seed calculation the spurious non-symmetric jets died only at about the 10-jet of $\B$,
which is why the count in Sec.~\ref{sec:jets} needed deep prolongation. This is not a universal cutoff for
class (b); see Section~\ref{sec:round3}.
```

## 4. Theorem B: updated scope, not an unconditional theorem

Report lines **676–684**, short affected quotations:

> The rank drops in two places:

> An unconditional Theorem B still needs two things: that this list is complete, and condition (i) of Proposition C.

The first is too exhaustive if read as a theorem rather than the round-2 sample report. Proposed lead-in:

```tex
The round-2 samples exhibited two types of rank drop:
```

Replace the last sentence with:

```tex
M6/M11 subsequently prove generic accident regularity and the accident identity; X6 proves generic critical
and shear-zero regularity. Unconditional Theorem B still needs control of deep kernel events and non-generic
degeneracies; X6's rational saddle defeats one proposed universal sufficient condition, not Theorem B
(Section~\ref{sec:round3}).
```

Report line **751**:

> The Cauchy--Kovalevskaya step in L3's Lemma 1 and L1's remark on irrational tori are sketches.

Proposed replacement:

```tex
\item L3's Cauchy--Kovalevskaya step was a sketch; M6 replaces it by a proof using formal symmetric jets.
      L1's remark on irrational tori remains a sketch.
```

Referee: M6, lines 130–158; M11, lines 275–294; X6, lines 512–531. Retain the conditional whole-region warning at report lines 748–750; it has not been removed. M6's B2' requires both its finite non-degenerate critical-orbit hypothesis and nearby locally regular symmetric jets; X6 does not establish the latter everywhere.

## 5. Corrections to referee and lane notes, not existing report sentences

These are incorporated in the new section. They require no fabricated replacement location in the old report.

| Affected source / statement | Referee authority and corrected reading |
|---|---|
| M2 referee interpretation, lines 109–120: membership in Z untested; survival to X-degree 10 as an R-jet | M9, lines 249–267: degree 8 is in R; degrees 9–10 are in Z, numerically with coordinate and independent witness checks. The observed chart mechanism is a CLAIM, not an all-order theorem. |
| M9 local stage-11 obstruction; M15's premature positive-local-minimum bulletin | M15, lines 439–447: curved valleys lower residuals, and the local obstruction does not extend along the family. No zero or positive minimum established. |
| M15 referee line 445: “class (b) ends at chart X-degree 11” is open | X5, lines 483–496: superseded by the exact analytic germ. Class-(b) jets never end; the question concerns the magnetically non-symmetric part. |
| Orchestrator bulletin initially tagged the X4/X5 germ FOUND | Same X5 verdict, and the immediate ORCH correction obtained via `swarm/sw`: this is a local lemma, **not FOUND**, because B is translation-invariant, p has no compact surfaces, and the field is multivalued around a full annulus. |
| M4: “kappa cannot vanish on a torus” | M4, lines 65–67: withdrawn; `b_psi` is quasi-periodic, and zero defect imposes one scalar shear condition, not an impossibility. |
| M3 Lemma 1(ii): arbitrary multimode first-order perturbation reduces to `a^2 o=0` | M3, lines 81–87: exact for support 0, ±n (or with the explicitly added ±3n term); other quadratic mode pairings need an argument, only numerical checks were given. |
| M3: unexplained codimension “9 not 10”, and a “linear step 640” | M10, lines 199–209: numerical restriction to stellarator-symmetric seeds gives codimension 5, with the earlier 9 read as 5+4; the large linear step was an artefact of near-zero singular values from asymmetry/gauges. These are not new rigorous codimension or existence results. |
| M5: “the stall is a genuine local minimum” | M5, lines 172–176: positive Hessian only in ten residual-carrying directions (94% of linearly reachable residual); not a universal floor or a full-space minimum proof. M13's later radius scaling supports a near-axis obstruction in one basin. |
| M12 general form left conditional; X2 mission line 23 says top-three value 37 | X2, lines 405–429: Lemma D3 accepted, so general-form Theorem C is proved under its **C^12 / adapted 11-jet** hypotheses. Top-three value is 36; 37 belongs to top four. M12's Boozer theorem uses **C^10 / adapted 9-jet**. |
| M16 result line 22: affine in levels `>L/2` | X3, lines 455–459: uniform cutoff is `2h>L+1` for levels ≥h. A level-5 × level-5 term occurs at stage 9. M2's chart convention and M16's count are unaffected. |
| M16 frozen-projector rank 27 and normalised LM decrease | M16, lines 390–392: rank 27 withdrawn because the projector moves; dividing by absorbable top residual can create a root at infinity, so that decrease is not evidence of a finite zero. |
| X5 reduced objective derivatives at M15's endpoint | X5, lines 497–499: reoptimise the high fibre after changing stage-10 data; omitting it changed the projected gradient by 81%. The corrected exact Hessian is accepted as a tool, not a proof of a search floor. |
| M11 universal critical sufficient criterion / suggestion B2'(b) follows | X6, lines 522–531: exact rational counterexample to `E ∩ im O = 0` at a non-degenerate saddle of P; the original rank criterion holds there. Local regularity at every critical orbit and unconditional Theorem B remain open. |
| M13 result lines 44–45: `(1,3) and (1,2) likewise` cubic | M13, lines 543–546: `(1,-2)` has confirmed cubic scaling; `(1,2)` is fourth order (ratios about 14–16 at most matched radii). No independent upgrade of `(1,3)` is made. |
| M14 or X4 second-order survival interpreted as an actual symmetry-breaking branch | M14, lines 357–365, and X4, lines 565–573: only finite-stage evidence. At X4's fixed base both quadratic-null branches fail exhaustive cubic audits at two primes; no characteristic-zero transfer is proved. |

## Merge policy

The draft records the accepted endpoint of each chain rather than retaining superseded optimistic interpretations. It does not upgrade M2's high-precision jets to certified roots, M8's proof sketch to a fully detailed rational proof, stage counts to nonexistence, or finite-field deformation failures to real rigidity. Results from running X1, X7 and X8 remain TODOs until the orchestrator referees them.
