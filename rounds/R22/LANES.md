Last updated 2026-12-12 22:51 by the orchestrator

# Round 22: lanes

Last merge commit: `8e95003173e555ac499205dc2ec18cb3103c8931` (2026-12-12 20:27, "[ORCH] Close R21 with exact one-surface QS examples, vacuum shell rigidity and the shear results").

Opened 12 Dec 2026 at 20:42 after round 21's close. The user's [aim](aim.md) is to
"Answer Question 1 from OPEN_QUESTIONS.md in the case with pressure".

## Agents that are not lanes

**[S6](strategy/PROMPT.md) finished on 12 Dec, 20:52:38–22:10:15 EST.** Astra max with web search,
cores 0–3, 4 GB, four hours available. Usage was 45,727,325 tokens including cached input.
The [strategy](strategy/strategy.tex) and [notes](strategy/notes.md) include seven internal checks.
The local PDF has 45 pages. Question 1 remains open.

S6 [reassessed the R16/R17 proposals](strategy/strategy.tex#L143) as [requested](strategy/INBOX.md).
It recommends [four independent checks](strategy/strategy.tex#L345) before or alongside two longer
investigations. Test [real periodic solutions with spatial closure](strategy/strategy.tex#L354) and
[angular QS on closed lines at small denominators](strategy/strategy.tex#L380), starting with 1 and 2.

**[Q5](strategy/REVIEW_PROMPT.md) is running.** The user requested one fresh referee for all six
appendices of S6 at `358b8de`. Astra max with web search, cores 0–3, 4 GB. Started 12 Dec at
22:38:33 EST, due 13 Dec at 03:38:33 EST with 15 minutes of grace. The referee is writing
`strategy/REVIEW.md`. Treat its verdicts as provisional until the review is complete.

## Open items carried over

- [Job 32790516](JOBS.md) is running the separate paranoid comparator check of QS.N. If it succeeds,
  record the result at the close in the round record and the note on [a221f893].

## Next lanes

The user authorized Astra on open items of [S6's research list](strategy/strategy.tex#L354)
and on especially important, interesting follow-ups from lanes or referees. Choose effort by
difficulty and expected length. The next priority is §7.3. The broader shortlist is still here.
For [Question 1](../../OPEN_QUESTIONS.md#L25) require one fixed helicity on **every** regular torus. The pressure profile can have flat
intervals. A proof must recover one rotation axis for the field and the given tori throughout the solid.
The [R16](../R16/LANES.md#L37) and [R17](../R17/LANES.md#L29) pressure proposals were
[parked during the vacuum work](../R18/LANES.md#L32).

### First choices for Question 1

- **Closed field lines.** [S6 §7.3](strategy/strategy.tex#L380) proposes trying a construction at
  constant rational transform with denominator 1 or 2, retaining the allowed homogeneous modes.
  On an interval with nonzero pressure gradient, does angular QS force the full
  current profile used by X77 and X82? [X145](../../knowledge/graph/caa0259d.md) excludes resonance
  there. All lines can still close. Can the term $h\,d\Psi$ with $B(h)=0$ in
  [X76, verdict 8, accepted in outline](../../swarm/X76/REVIEW.md#L128) survive Euclidean force balance?
- **Area preservation.** Can Euclidean flatness and periodicity force $K(|K|^2)=0$ for the normalized
  symmetry generator on a regular tube with the full current profile? Try integrating the remaining
  curvature equations along the circle action. [X77](../../knowledge/graph/6628b8e7.md) then gives a
  Killing field where $B\cdot K\ne0$. Check any identity against the
  [curved counterexamples](../../swarm/X77/REVIEW.md#L315).
- **Smooth continuation.** After Q5, pursue [S6 §7.6](strategy/strategy.tex#L416) where the
  transport estimate degenerates at $A=0$ and at the core. Can a field depart smoothly from a
  rotation, even if it agrees to every order?
- **Slow phase and degenerate axes.** [S6 §7.6](strategy/strategy.tex#L421) proposes testing the
  rank-zero quartic equations with spatial closure and treating rank one in the disk recurrence.
  [X82](../../knowledge/graph/256043c4.md) assumes a definite transverse flux Hessian at the axis.
- **Analytic reduction.** Check [X82's proposed link to X28](../../knowledge/graph/00ab7b15.md),
  including the extension of $K,\Psi$ to the axis and the homogeneous Boozer modes. For analytic full-profile
  tubes with a closed elliptic axis on the particular branch ($\eta\nu\ne0$),
  [X85 and X82](../../swarm/X85/REVIEW.md#L98) reduce rigidity to constant curvature on an arc.
  Compare with Q5's assessment of the axis extension before starting additional work.
  [X143](../../knowledge/graph/c34a9df4.md) is a useful check for one prescribed first jet.

### Conditional pressure work

- **Varying curvature at level six.** [Real germs survive level five](../R16/RESULTS.md#L103).
  For [algebraic orbits](../../knowledge/graph/e8042d77.md), take X87's fast-speed poles first.
  After M179 and review, try [eliminating the remaining jets](strategy/strategy.tex#L391)
  using level five first, then level six.
- **Dimension at compatible profiles.** For [transcendental orbits](../../knowledge/graph/0b7ac780.md),
  [S6 §7.5](strategy/strategy.tex#L404) proposes a rank bound on each moving component with fixed
  constants. A generic bound leaves exceptional constants open. Revisit the
  complex stationary slope only if a complex proof needs it. [X87 proposals](../R16/LANES.md#L46).
- **Finite tests.** [S6 §7.7](strategy/strategy.tex#L429) keeps the crossing test only if a new
  reduction saves a parameter or a degree, e.g. via [X82's axial strain test](../../knowledge/graph/f169f79b.md).
  [Theorem $A_p$](../../knowledge/graph/190c9e49.md) assumes stellarator symmetry
  and the open $(AX_p)$. Spend cluster time on a test that distinguishes proposed families, with known
  controls. [M141's late review](../../swarm/M141/REVIEW.md#L349) shows why one prime can miss
  entire components. A mod-19 census alone cannot establish real rigidity.
  The [varying-$T_q$ slice at 29](../../swarm/M141/REVIEW.md#L467) would test the search on
  a non-real family.

## Lanes

Next free IDs: M180 (Claude) and X152 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
| M178 | Spatial closure for periodic curvature and torsion | repository, Opus xhigh, 4-7, 1 GB, cluster | 2026-12-12 22:51, 2 h | RUNNING. [Brief](../../swarm/M178/BRIEF.md) Test position and frame separately on X31 and controls. |
| M179 | Resonances and degree-seven table at fast curvature poles | repository, Opus xhigh, 8-11, 2 GB, cluster | 2026-12-12 22:51, 3 h | RUNNING. [Brief](../../swarm/M179/BRIEF.md) Derive the equations independently for both signs before elimination. |
| X151 | S6 §7.2. Must a real closed axis satisfying the ten pressure rows be circular? | repository, Astra persistent, 12-15, 2 GB, cluster | 2026-12-12 22:51, 5 h | RUNNING. [Brief](../../swarm/X151/BRIEF.md) Seek an integral obstruction or a closed moving solution on the particular branch. |
