# M188 — One transverse QS torus in a nonsymmetric vacuum filling

Round R24 ([aim](../../rounds/R24/aim.md)): restrictions imposed by exact QS on finitely many flux surfaces of a
real-analytic equilibrium. Rules: `rules/COMMON.md`, `rules/LANE.md`. Problem statement: `PROBLEM_STATEMENT.md`;
conventions: `OPEN_QUESTIONS.md` (Notation, Question 2).

## Problem

Let $\mathbf B=\nabla\Phi$ be a nonvanishing vacuum field ($\nabla\times\mathbf B=0$, $\nabla\cdot\mathbf B=0$) on a
neighbourhood of a compact solid torus $V\subset\mathbb R^3$. Let $V$ minus a closed magnetic axis be filled by smooth
nested regular invariant tori. A vacuum field is real analytic in Cartesian space, including at the axis, so the
round's analyticity hypothesis holds automatically. The filling is only smooth. The field must have no continuous
Euclidean symmetry. In particular exclude $\mathbf B=c\nabla\phi$ about a line, the axisymmetric vacuum that X140
excludes. State how your conclusion handles any other continuous symmetry.

**Question** ([3c2a0e8c], open). Can one interior leaf $S$ carry nonconstant angular QS
$|\mathbf B|=b(M\vartheta_B-N\varphi_B)$ in its Boozer angles with $M(M\iota-N)\ne0$? The answer may be a construction,
a proof of impossibility, or a complete answer on one clearly stated part of the problem (see "What is wanted").

The following are separate questions and are not the target here:
- $M=0$: [7903ea55].
- The resonant case $M\iota=N$: it has an example, X141 [99f4cd15].
- X169 covers two tori, including M183's referee extension. Use any relevant class for a single-torus result.


The quantity $M\iota-N$ does not depend on the choice of longitude.

## What is known that the problem needs

**Candidates and their structure (X140, all ACCEPTED).**
- A *candidate* is an invariant circle on the potential disk with angle and profile $F=|B|^2=f(M\theta+(M\iota-N)t)$.
  Candidates are analytic. They are finitely many unless $\mathcal T\equiv0$ [e51972a2]. Here
  $\mathcal T=\det(\nabla F,\nabla G,\nabla H)$, $G=\mathbf B(F)$, $H=\mathbf B(G)$, and $\mathcal T$ vanishes on a
  transverse candidate torus.
- If $\mathcal T=0$ on an open set, then the return $P$ has order at most 3 and every line closes [85f1eafb].
- Weak symmetry, waveform (54) and shrinking selections: [18a60bf8].
- An interval of QS leaves, or accumulation of QS leaves at a regular level, forces $c\nabla\phi$. Accumulation at
  the axis does too, under a jet condition on the label [ff4c5d30].
- Selection [3bb84886]:
  - If $P$ has finite order, any finite nested set of candidates with the stated margin is selected by one analytic filling. The question is then a
    question about the field alone.
  - If the return is infinite, the filling is the one the field supplies.

**One torus.** The rank test and common time profiles are in [caa0259d]. On a closed-line torus, the profiles in
potential time are translates of one profile.

**Examples outside vacuum, and how they get their tori.** X144 gives transverse QH in a force-free field [a808ac75,
987793c5]. X148 gives transverse QA and QH with pressure [d4dd018b]. In both, all lines close and the shear is zero.
X144 obtains closure through the free current. Vacuum has no such freedom.

**Resonant vacuum example X141** [99f4cd15, 78db043f]. A plane reflection that reverses $\mathbf B$ forces identity
return, so every line closes and any labels give a filling (`swarm/X141/result.md`).

**Shear compatibility.** X144's condition at a sheared rational transverse leaf is
$L+(p'/\iota')D=\text{const}$ [07660800]. In vacuum it is empty, since $L=0$ and $p'=0$. No local obstruction for the
sheared rational vacuum case is known.

**Literature.**
- QS on a single surface in vacuum can be solved locally near the surface: `refs/Exact_QS_surface.tex` (abstract,
  surface expansion). Realizing such a surface in a filling that contains the axis is left open there.
- Exact integrable nonsymmetric vacuum fields:
  - for examples with shear, see `refs/vacuum_nested_surfaces.tex`, l. 89–130;
  - with closed lines, the López field, a harmonic morphism with $\iota=-1$: `refs/vacuum_closed_line_field.tex`;
  - the reflection class.
- Vacuum fields with $\mathbf B\cdot\nabla|\mathbf B|=0$ are symmetric [edee85c6].

**Brief writer's observations** (internally checked, not refereed). Proofs are in `BRIEF_NOTES.md`; re-derive them
before you use them.
- (A) *Finite return is all or nothing.* Suppose $\iota\equiv j/q$ on an open set of leaves around $S$. Then
  $P^q=\mathrm{id}$ on the whole potential disk, because $P$ is analytic there. In that case every time average
  $A_g(a)=\oint g(F(a,t))\,dt$ is constant on the section circle $\Gamma$ of a transverse $S$. In particular the period
  $\oint dl/|\mathbf B|$ is constant on $\Gamma$, so each nonconstant $A_g$ has an extremum inside $\Gamma$.
- (B) *Reflection parity.* Suppose a plane reflection reverses $\mathbf B$ on some open set; check the connected domain on which the reflection identity extends.
  - Every leaf that meets the mirror plane is invariant under the reflection. This includes every leaf when the plane
    meets the axis.
  - On such a leaf, $F(a,t)=F(a,-t)$ in potential time measured from the mirror section, so the leaf carries no
    angular QS with $M(M\iota-N)\ne0$, at any amplitude and for any $\iota$.
  - $M=0$ and resonant QS remain possible, consistent with X141.
- (C) *First test.* Take a nonaxisymmetric reflection-reversed field
  $\Phi=\varphi+\epsilon Y_9(1.5R)\cosh(1.5z)\sin 9\varphi$ with modulation 0.3. Its period has a strict interior
  minimum (float64). X141's remark that the period is a submersion therefore holds near $c\nabla\phi$ only. In the
  reflection class it is (B) that excludes transverse QS. Files: `brief/mirror_test.py`, `brief/mirror_test.txt`.

## What is wanted

Decide [3c2a0e8c], or settle one of the two cases below completely, with written proofs.

- **Finite return** ($P^q=\mathrm{id}$, all lines closed). By (A), this covers every rational $S$ with locally
  constant $\iota$. By [85f1eafb] it contains X140's exceptional case $\mathcal T\equiv0$. Check (B) wherever it applies.
  A full exclusion must cover reflection and harmonic-morphism cases as well.
  Seek either a transverse candidate in a finite-return vacuum field or an obstruction. If finite return in vacuum forces a
  reversing reflection or harmonic-morphism structure, say so precisely.
- **Infinite return.** Here $S$ is irrational, or rational with irrational leaves accumulating at it. You need an
  integrable vacuum field with a transverse leaf, or an obstruction. A local obstruction at a sheared rational leaf
  that goes beyond the first, empty, compatibility condition would already be a result.

**If it works.**
- An example answers Question 2 in vacuum for transverse helicity. It is the vacuum counterpart of X144.
- An exclusion for all finite returns would force any transverse example into the infinite-return case.
  That conclusion would still allow a selected rational torus with irrational tori nearby.

**If it fails.** Name the step that blocks: producing finite return without a reflection, global integrability, or the
profile conditions. State whether the block is specific to vacuum, by comparing with X144's use of the current.

## Angle

Ask where the nested tori come from. Without current, nothing in the equations supplies integrability. Consider the following mechanisms for a vacuum
filling, without assuming this list exhaustive.
- a reversing reflection (test (B));
- holomorphic structure (X169 covers pairs);
- finite return produced some other way;
- a sheared integrable field or a constant irrational transform.

Earlier work (X140) studied jets and waveforms at closed orbits. This lane should treat the field globally on the
potential disk (finite return) or as an integrable system (infinite return).

Some openings. They are not a procedure.
- At a reflection-reversed base with $n$-fold rotational symmetry, every line is $2\pi/n$-periodic in $(R,z)$.
  Perturbations without Fourier modes $\equiv0 \bmod n$ then keep $P=\mathrm{id}$ to first order. A second-order
  analysis there could produce, or rule out, finite return without a reflection.
- The common level circle of all $A_g$, together with harmonicity, may give a contradiction.

## Setup

- Repository lane in `swarm/M188/`, model Fable 5.2 xhigh, 4 h from the research launch (the orchestrator adds the
  start time).
- Cores 12–15. Run everything through `swarm/sw run M188 …` with `SW_MEM_GB=1`; the local cap is 1 GB.
- The cluster is available (`rules/CLUSTER.md`, `swarm/sw ask`).

## Reading

- Graph entries (`swarm/sw facts show <id>`): 3c2a0e8c, e51972a2, 85f1eafb, 3bb84886, ff4c5d30, 18a60bf8, caa0259d,
  99f4cd15, a808ac75, 07660800.
- `swarm/X140/individual.md` and `swarm/X140/single.md`: candidates, $f(a,t)$ and the return $P$.
- `swarm/X141/result.md`: the reflection mechanism.
- `refs/Exact_QS_surface.tex`, l. 488–633 (vacuum QS on a surface) and l. 1244 (discussion);
  `refs/vacuum_nested_surfaces.tex`, l. 89–155.
- `BRIEF_NOTES.md` for (A) and (B).

Started 2026-12-13 20:55 workstation time. Finish by 2026-12-14 00:55.
