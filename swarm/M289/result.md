# M289 result: magnetic shear on a single quasisymmetric torus

Lane M289, 20 Dec 2026, 10:01–14:01 EST. Everything new here is **CLAIM** (internal proofs, not refereed) or
**internally checked**; "proved" refers to graph entries accepted by earlier referees.

## Answer in short

1. **No sheared example and no general theorem.** I found no exact QS torus with $\iota'(s_0)\ne0$ in a field
   that is non-symmetric near it, analytic or smooth, and no proof that $\iota'(s_0)=0$ for all such fields.
2. **For a torus of revolution the answer is "shear forces rotation", now also for smooth fields (CLAIM).** If
   $S$ is a torus of revolution that is transverse QA or resonant QS, and $\iota'(s_0)\ne0$, then the field
   commutes with the rotation on a neighbourhood of $S$, provided the pressure is constant near $S$, or the
   local shear $\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero on $S$ and $S$ is not in the indicial exception
   of [5b9fce30](../../knowledge/graph/5b9fce30.md). Contrapositive: in these classes a field that is not
   rotational near $S$ has $\iota'(s_0)=0$. The smooth class has no more room than the analytic one there:
   the construction behind [5a842a33](../../knowledge/graph/5a842a33.md) (rotation lost with infinite-order
   contact) cannot be placed at a sheared torus. Proof: [flat.md](flat.md), Theorem F and Corollary F2.
3. **For a torus that is not of revolution everything is open, in both regularities.** Such a torus cannot lie
   in a field symmetric near it, so the question is whether a sheared equilibrium collar with a QS trace exists
   at all. QS on $S$ is a condition on the pair $(S,\mathbf B|_S)$ only, and $\iota'(s_0)$ is then given by an
   identity ((S1) below) whose right side QS does not constrain. Any obstruction must come from the equations at
   positive distance from $S$ (the crossed rational tori), and there is no proof of one.
4. **Smooth versus analytic.** At a sheared torus I know no mechanism by which a smooth field can do what an
   analytic one cannot, apart from flat changes of profile functions of the label. Theorem F proves this for
   rotation defects in two cases. The one remaining smooth window for a torus of revolution is a side with
   nonconstant pressure on which the local shear has a zero on $S$
   ([ae364b1c](../../knowledge/graph/ae364b1c.md)), plus the indicial exception, which is open for analytic
   fields too.

## New statements

Notation as in [OPEN_QUESTIONS](../../OPEN_QUESTIONS.md#notation) and the brief. $R$ is the rotation field of a
torus of revolution, $N=\nabla s/|\nabla s|^2$, $\Omega$ the Euclidean volume form.

**Theorem F** (CLAIM; [flat.md](flat.md)). Smooth MHS collar of compact regular tori $S_s$, $|s|<\delta$, $R$ a
Killing field, $[R,\mathbf B]$ flat on $S_0$ (it and all derivatives vanish there). Then $[R,\mathbf B]=0$ and
$Rs=0$ on a one-sided neighbourhood $0\le s<\delta'$ if (1) $\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero on
$S_0$, with any pressure, or (2) $\iota'(0)\ne0$ and $p$ is constant for $0\le s<\delta$. Likewise for $s\le0$.
Nothing is assumed on the other side. [ff24018c](../../knowledge/graph/ff24018c.md) is the case where the defect
vanishes on one side. Case (1) is X167's Carleman proof with a second cutoff near $S_0$; case (2) has in
addition a self-contained proof with the weight $s^{-\tau}$.

**Corollary F2** (CLAIM; [flat.md](flat.md)). Smooth filling, $S$ a torus of revolution, $\iota'(s_0)\ne0$, $S$
either transverse QA with finite transform outside the exception [rational $\iota(s_0)$, $dp\ne0$ on $S$,
$\mathcal I=k(k+1)$, integer $k\ge2$], or resonant QS. On each side of $S$ where $p$ is constant near $S$ or
$\Omega(N,\mathbf B,[N,\mathbf B])$ has no zero on $S$, $\mathbf B$ commutes with $R$ near $S$. Uses
[5b9fce30](../../knowledge/graph/5b9fce30.md) and [8115bb9a](../../knowledge/graph/8115bb9a.md) (proved:
the rotation defect is flat on $S$).

**Theorem V** (CLAIM; [flat.md](flat.md)). If $\mathbf J=\lambda\mathbf B$ with constant $\lambda$ (vacuum
included) near $S$, the field near $S$ is determined by the pair $(S,\mathbf B|_S)$, and every Euclidean isometry
preserving the pair preserves the field near $S$. With 8115bb9a: a transverse QA or resonant QS torus of
revolution in such a region has a rotational neighbourhood, with or without shear, at rational or irrational
transform. In a vacuum region that reaches the axis the field is then $c\nabla\phi$.

**Trace principle and shear identity** (internally checked; [shear.md](shear.md)). On an irrational torus, QS,
its helicity and profile depend only on $(S,\mathbf B|_S)$; the QS trace equations are two equations (T) for an
embedding of $T^2$. In Boozer coordinates, with $\tau_g$ the geodesic torsion of the field lines on $S$,
$$\frac{\iota'(\psi_0)}{G+\iota I}=\Big\langle\frac{\mathbf J\cdot\mathbf B/|\mathbf B|^2-2\tau_g}{|\nabla\psi|^2}\Big\rangle .\tag{S1}$$
On a QS torus $\mathbf J\cdot\mathbf B/|\mathbf B|^2$ is explicit in $I',p'$ and $b$ ((S2) in shear.md).
Consequences: in vacuum $\iota'=-2G\langle\tau_g/|\nabla\psi|^2\rangle$ is a functional of the trace; with
$\mathbf J=\lambda\mathbf B$ it is affine in $\lambda(s_0)$ with nonzero slope, so every real value is compatible
with a given trace at first normal order; with pressure it is affine in $(I',p')$. No sign and no vanishing is
forced on $S$. (S1) is the classical relation between transform shear and local shear; what is used here is
its form on one torus. Check: symbolic on a screw pinch with arbitrary profiles,
`swarm/sw run M289 swarm/M289/shear_check.py`, output [shear_check.txt](shear_check.txt) (`PASS`, both residuals
identically zero). The check fixes the signs; the surface weights are trivial in that example.

## Table

"Rev": the set $S$ is invariant under the rotations about a line. "Gen": it is not. Shear $\iota'(s_0)\ne0$ is
assumed in every row. "Rotational near $S$" means $[R,\mathbf B]=0$ on a neighbourhood of $S$, so neither (A)
nor either version of (S) has an example in that cell. For Gen the field is non-symmetric on every neighbourhood
of $S$ automatically (a commuting Killing field would be tangent to the tori by shear and zero flux, and a
compact invariant torus is one of revolution), so (A) and strict (S) ask for existence only.

| $S$ | QS type | pressure near $S$ | (A) analytic through the axis | (S) smooth, strict | evidence |
|---|---|---|---|---|---|
| Rev | resonant, any helicity (then $\mathbf B=G\rho^{-2}\partial_\phi$ on $S$, $\iota(s_0)=0$, $p'(s_0)=0$) | any | no example: $\mathbf B$ rotational on $U$ | rotational near $S$ on each side where $p$ is constant near $S$ or $\Omega(N,\mathbf B,[N,\mathbf B])\ne0$ on $S$; **open** on a side with nonconstant $p$ and a zero of $\Omega$ | (A) proved, 8115bb9a. (S) CLAIM, F2 |
| Rev | resonant | constant $\lambda$ (vacuum included) | same | rotational near $S$; no shear hypothesis needed | CLAIM, Theorem V |
| Rev | transverse QA, irrational $\iota(s_0)$ | vacuum, or force-free with any smooth $\lambda(s)$ | no example: rotational on $U$ (no shear hypothesis) | rotational near $S$ | (A) proved, 5b9fce30. (S) CLAIM, F2a |
| Rev | transverse QA, irrational $\iota(s_0)$ | $p$ not constant near $S$ | no example | rotational near $S$ if $\Omega\ne0$ on $S$; **open** otherwise | (A) proved, 5b9fce30. (S) CLAIM, F2b |
| Rev | transverse QA, rational $\iota(s_0)$, outside the exception | as the two rows above | no example | as the two rows above | same |
| Rev | transverse QA, rational $\iota(s_0)$, $dp\ne0$, $\mathcal I=k(k+1)$, $k\ge2$ | $dp\ne0$ on $S$ | **open**; the defect has finite order $k$ on $S$ | **open** | 5b9fce30 (necessary condition only) |
| Rev | transverse, $N\ne0$ | any | **open**; the trace is not rotation-invariant, treat as Gen | **open** | not covered by 8115bb9a |
| Gen | resonant, any helicity | $p'(s_0)=0$ forced | **open**. Constraints: $\mathbf B\cdot\nabla\lvert\mathbf B\rvert^2$ has normal order one somewhere on $S$; spectral growth conditions of X170; excluded for separated total pressure | **open**; first constraint also holds | bde114cd, 8b534d33, 63f3e5d1, 9fb472d0 (proved) |
| Gen | transverse, irrational $\iota(s_0)$, any helicity | vacuum | **open**. $\iota'$ is a trace functional; the field near $S$ is the unique harmonic extension of the trace | same as (A) on the collar: the field is analytic there | (S1) internally checked; Theorem V CLAIM |
| Gen | transverse, irrational | constant $\lambda\ne0$ | **open**. Field determined by trace and $\lambda$; $\iota'$ affine in $\lambda$ | same as (A) on the collar | same |
| Gen | transverse, irrational | force-free, $\lambda(s)$ not constant | **open**. All-order approximate sheared QH trace exists (force residual flat on $S$) | **open** | 0abde6c6 |
| Gen | transverse, irrational | $dp\ne0$ | **open**. Excluded for separated total pressure (irrational QS forces locally constant $\iota$). Formal all-order sheared deformations of the X148 QA and QH examples, convergence unknown | **open** | 9fb472d0 proved; 7b714b57 |
| Gen | transverse, rational | any | **open**. Line-mean form of (S1) on each closed line; at integer $\iota$ the identity of 07660800; separated total pressure leaves only this row, with the restrictions of 9fb472d0 | **open** | 07660800, 9fb472d0 |

**One-sided version of (S)** ($\mathbf B$ commutes with a rotation on one side of $S$ only). Then $S$ is a torus
of revolution and QA automatically, and the question is continuation of the rotation. Excluded when
$\Omega(N,\mathbf B,[N,\mathbf B])\ne0$ on $S$ or the far side has constant pressure (proved, ff24018c). Open
exactly when the far side has nonconstant pressure and $\Omega$ has a zero on $S$ (ae364b1c). This lane adds
nothing to that case; two attempts failed (below).

**Reading of (S).** The brief's wording, "no Killing field commuting with $\mathbf B$ on any open set meeting
$S$", also forbids symmetry on small patches. None of the statements above uses that part; they concern
symmetry on one-sided or full neighbourhoods of $S$.

**Boundary cases outside the table.** Zero shear: non-symmetric single QS tori exist, also analytic (99f4cd15,
2c218e3f, d4dd018b, 7a6b145b). Symmetric fields: every torus of a rotational field is QA with any shear; 5a842a33
has a sheared QA interval inside a rotational region. Constant $|\mathbf B|$ on $S$ (not QS in the brief's
sense): for axisymmetric fields M280's referee reports that transverse order at least 3 forces nonzero shear
and order 2 allows zero shear (ORCH message of 10:12, not checked here).

## Where a sheared QS torus could still live

- **(A)**: on a torus of revolution only in the indicial exception; otherwise on a torus that is not of
  revolution, or with $N\ne0$. Analytic sheared non-symmetric fillings with nested tori exist (Landreman's
  family), but none of their tori is QS (a8cbc327) and their class of separated total pressure leaves only
  transverse rational QS (9fb472d0). 2baabc0b stays open.
- **(S), strict**: the same places, and in addition a torus of revolution with a side of nonconstant pressure
  where the local shear has a zero on $S$. On a collar of constant $\lambda$ the smooth and analytic questions
  coincide.
- The step that is missing in every open cell is the same: exactness of the normal continuation of a QS trace
  across the rational tori that accumulate at $S$. On $S$ itself, and to all formal orders, nothing obstructs
  shear.

## What failed

1. **No example.** Soft constructions do not give one: a flat non-symmetric change at a sheared torus of
   revolution is excluded by Theorem F in its two cases; X167's loss of rotation needs a band of constant
   rational transform, whose edge has $\iota'=0$; two rotations about different axes on the two sides of $S$
   would both preserve $S$.
2. **ae364b1c in flat form** (pressure and a zero of the local shear). Shifting $N$ by a multiple of the tangent
   $T$ to change the local shear by a coboundary, and replacing $\mathbf J$ by $\mathbf J+\kappa(s)\mathbf B$,
   both leave one extra tangential derivative in the div–curl bound. The weight $s^{-\tau}$ of proof (b) was not
   carried through X167's pressure estimates. Scope of the failure: these two devices only.
3. **Uniqueness for two fields** with the same trace and profiles on a sheared constant-pressure collar (the
   analogue of Theorem F without a Killing field): not proved. Formal uniqueness is easy; the Carleman step was
   not closed. This would make precise that the smooth class adds only profile functions.
4. **General tori**: no theorem and no reduction beyond the trace principle and (S1).

## Runs and requests

One script, run twice locally on cores 10–11: [shear_check.py](shear_check.py) (`PASS`). No run is unfinished.
No cluster request was made.

## Ideas not pursued

- Test single tori of the exact non-symmetric vacuum family of
  [refs/vacuum_nested_surfaces.tex](../../refs/vacuum_nested_surfaces.tex) for QS with (T); by Theorem V the
  vacuum row is a question about traces only. Needs a numerical Boozer transform per torus; an hour or two.
- A KAM version of the constant-$\lambda$ row: an analytic Diophantine QS trace extended by Cauchy–Kovalevskaya
  has a Cantor set of invariant tori near $S$ but need not be a collar. It would give a sheared "QS torus in a
  Beltrami field" without a filling. Needs an analytic QS trace on a torus not of revolution, which I did not
  construct.
- The indicial exception: whether $\mathcal I=k(k+1)$ can hold on $S$ in a field that is not rotational. The
  helical screw pinch realises the same indicial mechanism, but symmetric.
- Theorem F for pressure without the local shear condition, with the singular weight.

## Suggested edit (for the orchestrator, not made here)

OPEN_QUESTIONS 2.c could say that for a torus of revolution the smooth answer "no" cannot be improved to a
field non-symmetric near $S$ in the classes of Corollary F2 (CLAIM), and that for other tori the question
is open in both regularities.
