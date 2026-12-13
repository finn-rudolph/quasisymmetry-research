Last updated 2026-12-12 22:40 by the orchestrator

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

The orchestrator's original shortlist for [Question 1](../../OPEN_QUESTIONS.md#L25) awaits the user's
choice. Require one fixed helicity on **every** regular torus. The pressure profile can have flat
intervals. A proof must recover one rotation axis for the field and the given tori throughout the solid.
The [R16](../R16/LANES.md#L37) and [R17](../R17/LANES.md#L29) pressure proposals were
[parked during the vacuum work](../R18/LANES.md#L32).

### First choices for Question 1

- **Closed field lines.** On an interval with nonzero pressure gradient, does angular QS force the full
  current profile used by X77 and X82? [X145](../../knowledge/graph/caa0259d.md) excludes resonance
  there. All lines can still close. Can the term $h\,d\Psi$ with $B(h)=0$ in
  [X76, verdict 8, accepted in outline](../../swarm/X76/REVIEW.md#L128) survive Euclidean force balance?
- **Area preservation.** Can Euclidean flatness and periodicity force $K(|K|^2)=0$ for the normalized
  symmetry generator on a regular tube with the full current profile? Try integrating the remaining
  curvature equations along the circle action. [X77](../../knowledge/graph/6628b8e7.md) then gives a
  Killing field where $B\cdot K\ne0$. Check any identity against the
  [curved counterexamples](../../swarm/X77/REVIEW.md#L315).
- **Smooth continuation.** If a rotation preserves the field and foliation on an open inner tube, must
  the same rotation persist across a regular torus? First test a smooth perturbation flat on that torus,
  including where $P'=0$. [X82](../../knowledge/graph/256043c4.md) assumes analyticity and a
  definite transverse flux Hessian at the axis. Degenerate axes also need coverage.
- **Analytic reduction.** Check [X82's proposed link to X28](../../knowledge/graph/00ab7b15.md),
  including the extension of $K,\Psi$ to the axis and the homogeneous Boozer modes. For analytic full-profile
  tubes with a closed elliptic axis on the particular branch ($\eta\nu\ne0$),
  [X85 and X82](../../swarm/X85/REVIEW.md#L98) reduce rigidity to constant curvature on an arc.
  Can the closed-axis condition force this constancy?
  A short [numerical test](strategy/strategy.tex#L441) could check position and frame closure
  separately on periodic inputs using [X31](../../swarm/X31/closure_mp.py) as a control.
  [X143](../../knowledge/graph/c34a9df4.md) is a useful check for one prescribed first jet.

### Conditional pressure work

- **Varying curvature at level six.** [Real germs survive level five](../R16/RESULTS.md#L103).
  For [algebraic orbits](../../knowledge/graph/e8042d77.md), take X87's fast-speed poles first.
  A short first step is to rederive the [resonant relation](strategy/strategy.tex#L395)
  independently of [X87's table](../../swarm/X87/REVIEW_2.md#L135).
  For [transcendental orbits](../../knowledge/graph/0b7ac780.md), test the joint level sets of the
  six and seven recovered functions. A generic bound leaves exceptional constants open. Revisit the
  complex stationary slope only if a complex proof needs it. [X87 proposals](../R16/LANES.md#L46).
- **Finite tests.** Try [X82's axial strain test](../../knowledge/graph/f169f79b.md) if a low order
  looks attainable. [Theorem $A_p$](../../knowledge/graph/190c9e49.md) assumes stellarator symmetry
  and the open $(AX_p)$. Spend cluster time on a test that distinguishes proposed families, with known
  controls. [M141's late review](../../swarm/M141/REVIEW.md#L349) shows why one prime can miss
  entire components. A mod-19 census alone cannot establish real rigidity.
  The [varying-$T_q$ slice at 29](../../swarm/M141/REVIEW.md#L467) would test the search on
  a non-real family.

## Lanes

Next free ID: X151 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
