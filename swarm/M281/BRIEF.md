# M281 · A quasisymmetric shell that is not a tokamak shell

Read `rules/COMMON.md` and `rules/LANE.md`. This lane is outside the aim of round R25; the user asked for it
("Are there smooth equilibria that are QS on a shell and practically useful?", 20 Dec).

## The problem

Use the [notation of the open questions](../../OPEN_QUESTIONS.md#notation): a smooth equilibrium $(\mathbf B,p)$ on a
solid torus $U$, $\mathbf B\ne0$, nested regular tori $S_s$ of a smooth first integral filling $U\setminus\Gamma$ about
a closed magnetic axis $\Gamma$, $p$ constant on each torus. A **useful QS shell** is an interval $s_1<s<s_2$,
$0<s_1$, with

- **(U1) quasisymmetry:** on every $S_s$ of the shell, $|\mathbf B|=b_s(M\vartheta_B-N\varphi_B)$ with $b_s$ nonconstant,
  in joint Boozer angles, one primitive pair $(M,N)$ for the whole shell;
- **(U2) not symmetric on the shell:** no nonzero Euclidean Killing field $K$ has $[K,\mathbf B]=0$ on an open subset of
  the shell;
- **(U3) pressure:** $dp\ne0$ on the shell.

Nothing is required for $s<s_1$ or $s>s_2$: no QS, no symmetry, no analyticity.

**Question.** Does a smooth equilibrium with a useful QS shell exist? Construct one, or prove that (U1) and (U3) on a
shell force a Killing field commuting with $\mathbf B$ there.

Why this reading of "practically useful". The point of a quasisymmetric stellarator is that the confinement region is
quasisymmetric *and* three-dimensional. Condition (U2) is what separates that from a tokamak, and it is the condition
every known smooth shell fails (below). (U3) asks the shell to carry a pressure gradient; it also makes the tori the
pressure levels, so (U2) is a statement about the field alone. A force-free shell ($dp=0$, nonconstant
$\mathbf J\cdot\mathbf B/B^2$) is a secondary target; a vacuum enclosed solid is excluded below.

## What is known that the problem needs

1. **The known smooth shell is a tokamak shell.** [5a842a33](../../knowledge/graph/5a842a33.md)
   ([X167 REVIEW](../X167/REVIEW.md#L23), [filling](../X167/filling.md)) has a sheared QA interval with $dp\ne0$, but
   the field is rotational on the whole subsolid up to a farther torus. It loses rotation outward with infinite-order
   contact across a band of constant rational transform; in its one-pair branch the exterior tori near the join
   are not QS ([waveform](../X167/waveform.md)). It satisfies (U1), (U3), not (U2).
2. **A rotation on part of a shell fills the shell, and crosses most joins.** Agreement of the QS generator with a
   rotation on one open subshell gives it on the whole connected angular interval
   ([22ddbfcd](../../knowledge/graph/22ddbfcd.md)). So does one torus of revolution with rotational strength
   ([adc439ff](../../knowledge/graph/adc439ff.md)) or an open resonant band
   ([b018fce0](../../knowledge/graph/b018fce0.md)). A rotation on a neighbouring region continues across a joining torus on which
   $\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero, with no QS on the far side
   ([ff24018c](../../knowledge/graph/ff24018c.md)), and across isodynamic tori in a collar of angular and isodynamic
   tori ([f78b2eda](../../knowledge/graph/f78b2eda.md), [cb833b77](../../knowledge/graph/cb833b77.md)). Hence X167's
   mechanism cannot give (U2) inside its interval: a useful shell beyond a flat departure would be a new non-rotational
   QS shell, which is the problem itself.
3. **Where a useful shell cannot be.**
   * Real-analytic $\mathbf B$ on the filling, or on a neighbourhood of a compact invariant solid containing the shell
     ([da88e81d](../../knowledge/graph/da88e81d.md), [c3193767](../../knowledge/graph/c3193767.md),
     [M180 proof](../M180/proof.md)); also smooth fillings analytic from the core into the shell
     ([M180 REVIEW, 2c](../M180/REVIEW.md#L24)).
   * QS on every torus from the axis out ([9bf982ee](../../knowledge/graph/9bf982ee.md),
     [X186](../X186/result.md), constant strength allowed on some tori).
   * Vacuum on the enclosed solid ([ff4c5d30](../../knowledge/graph/ff4c5d30.md)).
   * Full-profile shells with $K(|K|^2)=0$ ([6628b8e7](../../knowledge/graph/6628b8e7.md)); its sharpness models are
     non-Euclidean.
   * Smooth small-amplitude branches near one EPT sheet with QS leaves accumulating at a good irrational slope: only
     equivariant Taylor jets ([62767bfd](../../knowledge/graph/62767bfd.md)).
4. **What is open, in the repository's words.** M180's [Problem S](../M180/smooth.md#3-the-open-seed-problem) (a
   standalone smooth shell; does its generator agree with a rotation on a subshell?) and the second question of
   [d38432cd](../../knowledge/graph/d38432cd.md). The analytic standalone shell is partial
   ([5c4e1065](../../knowledge/graph/5c4e1065.md), [2f603818](../../knowledge/graph/2f603818.md)). On any shell, (U1)
   is equivalent to the pointwise identities $r\le2$, $dp(X)=0$ and (E) of
   [9f1389bc](../../knowledge/graph/9f1389bc.md) plus periodicity; without analyticity nothing carries them off the
   shell ([M180 smooth §2](../M180/smooth.md#2-where-the-analytic-proof-uses-analyticity-in-space)). On a transverse
   constant-pressure rational band the defect of the generator is $h=\langle\lambda\rangle_\Psi-\lambda$ and nothing in
   the bundle structure forces $h=0$ ([M180 smooth §3](../M180/smooth.md#transverse-rational-bands), verdict 8); this
   is a force-free site.
5. **Single tori are not shells.** X148's QA and QH pressure tori ([d4dd018b](../../knowledge/graph/d4dd018b.md)) have
   zero shear, integer transform, and are isolated in the retained examples; the shear deformation
   ([7b714b57](../../knowledge/graph/7b714b57.md)) is formal and keeps one torus. In the literature no exact
   non-symmetric QS field on an open set is known in any regularity
   ([surface expansion](../../refs/Exact_QS_surface.tex), introduction; [generalized
   Grad–Shafranov](../../refs/generalized_grad_shafranov.tex)). Heuristic count, from the vacuum surface expansion
   ([l. 480](../../refs/Exact_QS_surface.tex)): near one torus the local equations leave one free function of two
   angles, which QS on that torus uses up; QS on each further torus asks for another.

## What is wanted

One of the following, with precise hypotheses and complete proofs:

* **A construction** of a smooth equilibrium with a useful QS shell, or first of a smooth MHS collar of nested tori
  with (U1)–(U3) and no axis, stating what would remain to fill it to an axis. An explicit candidate needs a
  `qslib.acceptance` check on several shell tori and a `killing_defect` on the shell.
* **A rigidity theorem**: (U1), (U3) on a shell force (U2) to fail, under a hypothesis that practical designs satisfy.
  Two natural ones: $\mathbf B$ real-analytic on a neighbourhood of the closed shell only, with no assumption on the
  core; or small amplitude, that is, nonaxisymmetric first variations (or smooth branches) of an axisymmetric shell with
  pressure that keep QA on an open subshell are rigid motions, for generic profiles. The lane may choose another.
* **Failing both**, the local obstruction made exact: expand about one QS torus with $dp\ne0$ (for example one of X148's)
  and find the first normal order at which QS on the neighbouring tori imposes a condition that the profile freedom
  cannot meet, computed on a concrete torus; or show that no such order exists.

**If it works.** A construction gives the first exact quasisymmetric field on an open set without a symmetry there,
and answers the user's question yes. A theorem for analytic shells says that a useful shell must be non-analytic on the
shell itself, so every design given by convergent Fourier series is excluded; counterexamples remain only among smooth
non-analytic shells. A small-amplitude theorem says that a useful shell must be far from axisymmetry; counterexamples
remain at finite amplitude, where nothing is known. An exact local obstruction tells how many conditions a
counterexample must meet beyond one torus.

**If it fails.** Name the step where the attempt stops and the class in which a useful shell could still live.

## Setup

Opus xhigh, in the repository (main checkout). Cores 14–15, at most 3 GB locally (`SW_MEM_GB=3 swarm/sw run M281
...`). The cluster is available under `rules/LANE.md`. Four hours from launch; the orchestrator adds the start time.
Write `result.md` with precise hypotheses, proofs or reproducible evidence, remaining obstacles and a recommendation.

## Reading

[Questions 2.a–2.b](../../OPEN_QUESTIONS.md#2a-can-quasisymmetry-hold-on-an-interval-of-flux-values); the graph entries
above (`swarm/sw facts show <id>`); [M180 smooth.md](../M180/smooth.md) §§1–3; [X167 REVIEW](../X167/REVIEW.md),
Verdicts 1–4 and 9–10.
