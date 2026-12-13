Last updated 2026-12-12 21:11 by the orchestrator

# Round 22: lanes

Last merge commit: `8e95003173e555ac499205dc2ec18cb3103c8931` (2026-12-12 20:27, "[ORCH] Close R21 with exact one-surface QS examples, vacuum shell rigidity and the shear results").

Opened 12 Dec 2026 at 20:42 after round 21's close. The user's [aim](aim.md) is to
"Answer Question 1 from OPEN_QUESTIONS.md in the case with pressure".

## Agents that are not lanes

**[S6](strategy/PROMPT.md) is running.** The user requested an independent assessment of the pressure
case and a ranked list of proposed research lanes. S6 started on 12 Dec at 20:52:38 EST on Astra
(`gpt-6.3-astra`, max effort) with web search, cores 0–3 and 4 GB. The four-hour budget runs to
13 Dec at 00:52:38 EST, with a further 15 minutes to finish. See `strategy/notes.md` for progress.
The report will be in `strategy/strategy.tex` with a local PDF. S6 acknowledged the user's
[request to assess the R16 and R17 proposals](strategy/INBOX.md) at 21:08.

## Open items carried over

- [Job 32790516](JOBS.md) is running the separate paranoid comparator check of QS.N. If it succeeds,
  record the result at the close in the round record and the note on [a221f893].

## Next lanes

The orchestrator's shortlist for [Question 1](../../OPEN_QUESTIONS.md#L25), pending S6 and the user's
choice. Require one fixed helicity on **every** regular torus. The pressure profile can have flat
intervals. A proof must recover one rotation axis for the field and the given tori throughout the solid.
The [R16](../R16/LANES.md#L37) and [R17](../R17/LANES.md#L29) pressure proposals were
[parked during the vacuum work](../R18/LANES.md#L32). Of the 36 inherited proposals, 35 are on
hold below. [X116 settled M176-a and X122 formalized it](../R20/RESULTS.md#L76).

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
  [X143](../../knowledge/graph/c34a9df4.md) is a useful check for one prescribed first jet.

### Conditional pressure work

- **Varying curvature at level six.** [Real germs survive level five](../R16/RESULTS.md#L103).
  For [algebraic orbits](../../knowledge/graph/e8042d77.md), take X87's fast-speed poles first.
  For [transcendental orbits](../../knowledge/graph/0b7ac780.md), test the joint level sets of the
  six and seven recovered functions. A generic bound leaves exceptional constants open. Revisit the
  complex stationary slope only if a complex proof needs it. [X87 proposals](../R16/LANES.md#L46).
- **Finite tests.** Try [X82's axial strain test](../../knowledge/graph/f169f79b.md) if a low order
  looks attainable. [Theorem $A_p$](../../knowledge/graph/190c9e49.md) assumes stellarator symmetry
  and the open $(AX_p)$. Spend cluster time on a test that distinguishes proposed families, with known
  controls. [M141's late review](../../swarm/M141/REVIEW.md#L349) shows why one prime can miss
  entire components. A mod-19 census alone cannot establish real rigidity.

### Other questions and tools on hold

- **Shear on one torus.** [X150-a](../R21/LANES.md#L86) comes first if this goal returns. Test the
  first different rational slope at fixed shear, including the match to the axis and the QS trace.
  Keep X150-c, X150-d, [X144-c](../R21/LANES.md#L56) and [X148-a](../R21/LANES.md#L72) with it.
- **Two tori.** [X148-c](../R21/LANES.md#L76) is the best constructive test with pressure. Require
  both Robin conditions and both bending integrals. [X142-a, X142-b, X142-c](../R21/LANES.md#L47)
  and [X147-b](../R21/LANES.md#L70) are alternatives. Two radii would still leave the interval open.
- **Other surface and vacuum questions.** Keep [X140-b, X140-c, X140-d, X141-a](../R21/LANES.md#L39),
  [X143-a, X143-b](../R21/LANES.md#L53), [X144-d, X144-e](../R21/LANES.md#L58),
  [X145-a, X146-a, X146-b, X147-a](../R21/LANES.md#L62),
  [X148-b](../R21/LANES.md#L74) and [X149-a, X149-b, X149-c, X149-d](../R21/LANES.md#L78) in the
  R21 list with their original sources and review grades. X148 already answers the moving-boundary
  rank question. For its prescribed first jet, X143's fixed-field result already allows arbitrary
  higher analytic coefficients satisfying equilibrium with negative definite quadratic pressure.
- **Publication and tools.** [S4-1 and S4-4](../R21/LANES.md#L101) could help the write-up of (N).
  [M151-a](../R21/LANES.md#L99) and [M166-a](../R21/LANES.md#L111) stay parked by the user.
  Revisit [M167-c](../R21/LANES.md#L104) only for a build benchmark, [S4-5 and S4-6](../R21/LANES.md#L107)
  for a shorter vacuum proof and [T-a](../R21/LANES.md#L116) for an independent lane using Singular.

## Lanes

Next free ID: X151 (Astra). One row per lane (`rules/ORCH.md`, A lane's life): the problem; the setup
(independent or in the repository, model, cores, memory, cluster or not); the start and the time limit; a State of
about 20 words and a pointer, and when the lane ends, the usage of the lane and of its referee. `swarm/sw status` reads
this table: the ID in the first column, the State in the last, starting with ENDED or DROPPED once the lane is over.

| ID | Problem | Setup | Started, time limit | State |
|---|---|---|---|---|
