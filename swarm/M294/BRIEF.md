# M294: zero transform forces a circle, for strict fourth-order QS jets

## The problem

"Fourth-order QS jet" means the **strict** notion of M278 (the user's choice, 20 Dec): the six P5 rows, plus
solvability of the degree-4 radial force equation (R4), plus (R5₀) where it applies
([M278 result §1](../M278/result.md#1-the-notion-of-a-fourth-order-jet), [review verdict 1](../M278/REVIEW.md#verdicts)).
Conventions are those of [X162 disk.md §1](../X162/disk.md) (`b29712d1`): $q=r^2=2\psi$, $l=g\varphi_B$,
$\omega=n+j_2q+\dots$, $n=w_0/g$.

**Task 1.** Prove: a strict fourth-order QS jet about a closed embedded axis with $w_0=0$ has a circular axis. Then
M278 §3.2 makes the jet axisymmetric. Or find the step where the jet data run out, and then decide whether a strict
jet at $w_0=0$ with a non-circular closed axis exists.

(R4) and (R5₀) were stated for $n\ne0$ (operator $D+nR$). At $n=0$ the radial operator is $D$, and solvability means
that $l$-means vanish. State what the strict notion means at $n=0$, and check that it is still a condition on P5 data
alone. If the proof needs less than this (literal P5, or P4), say exactly what it uses. The field statement needs
only $E=o(r^3)$.

**Task 2.** Cross-check M278's computation of the circle fibre at $w_0=0$ ([§3.2](../M278/result.md#32-the-jet-over-a-circle-w_00),
[circle0.py](../M278/circle0.py) → [circle0.txt](../M278/circle0.txt)) in a second engine. It now rests on one engine:
the lane's rewrite of X162's Cartesian recurrence without division by $n$ (X162's `cartesian.py` sets
$\sigma=-x/n$ and reduces by $n\,n^{-1}=1$). M278's referee accepted it only in outline (verdict 11). The claims to
check:
- the jet is constant in the Frenet frame of the circle;
- $I_2=0$, $p_\psi(0)=p_{\psi\psi}(0)=0$, $\beta_1=0$, $2I_4=j_2\big(k^{-2}+k^2(1+\sigma^2)\big)$;
- $\beta_2$ and $\beta_3$ are solved, and $f_2,f_3,f_4$ are free constants.

## What is known

- **The field version.** `365e972e` item 5 ([X166 core.md §5](../X166/core.md#5-resonance-at-the-axis), ACCEPTED). For a
  smooth field with $E=o(r^3)$ and $n=0$:
  - the degree-1 radial equation gives $p_\psi(0)=0$;
  - then $dp,\ T\log b,\ T\lambda=O_3$;
  - the transverse linear return is the identity;
  - the identity $A\,Tf=bKf-(T\times\nabla f)\cdot\nabla\Psi$ gives the cubic of $Tf$ from the quartic of
    $\Psi$ ($\Psi_\psi=\iota-N$).

  These are the inputs of X156's two moments (`fa7660ff`, [X156 moments.md](../X156/moments.md) (2)–(8)). Their
  periodic rigidity (`68049543`, periodic clause, any coefficients) gives constant $k$ and $\tau=\lambda/2$. Closure
  gives $\tau=0$, and X166 (1) then gives $I_2=0$ and $D\sigma=0$. The referee's check of this order transfer is in
  [X166 REVIEW, "Independent check of the order transfer"](../X166/REVIEW.md#independent-check-of-the-order-transfer),
  last paragraph. It says "$dp,T\lambda,Tf=O_3$ suffice through the trace modulo $O_2$". That is a statement about a
  field, not about a truncated jet.
- **What the field proof uses beyond P5 data.** Nothing is known to be used, and nothing is checked either. X156 works
  with field-line Frenet frames in a tube and with the exact equilibrium identities, modulo $O_j$. The equations
  include (3) through transverse degree 1, transverse derivatives $V,Z$ of it, and $V^2\lambda$, $ZV\lambda$. A
  P5 jet carries the embedding and $b$ through degree 4 and $\beta$ through degree 3. By X166 §2 (last paragraph) and
  the X166 review, P5 checks the determinant through degree 3, the longitudinal pairing through degree 4 and the
  covector curl through degree 3.
- **At $n=0$ the Boozer quartic is round.** In the disk, $\Psi$ is a function of $\psi$ with
  $\Psi_\psi=g\,j_2q+O(q^2)$. In X156's coordinates $u=ka_1$, $v=b_1/k+mu$, with X166 (1)
  ($2\tau+k^2D\sigma=2I_2$ at $n=0$), this gives the form of X156's rotational control. Check it before you use it.
- **The rows at $n=0$ over a circle.** [circle0.txt](../M278/circle0.txt) lists the radial equation through degree 3
  and the terminal polynomials $c_i^{(m)}$, $m=2,3,4$, with $\beta_j$ and $f_m$ as free functions of $l$. Only the
  axis is fixed (a circle). A direct route to Task 1 is to free the axis ($k$, $\tau$, $\sigma$ functions of $l$) in
  the same rewrite and to find X156's moments, or another periodic obstruction, among the rows. This route is open.
- **Second engines available.** X162's Cartesian disk (`b29712d1`; divides by $n$). X87's recurrence, as used in
  M278 (`conic_shear.py`; check whether it divides by $n$). A plain ambient check: build $\mathbf B$ in
  $\mathbb R^3$ from the jet and test $\operatorname{div}\mathbf B$, force balance and $\partial_l b$ order by order.
  For the constants, axisymmetric Grad–Shafranov expanded about an axis where the Hessian of the poloidal flux vanishes
  ($\iota(0)=0$).

## What is wanted

1. Task 1: a proof at the jet level, with a list of the jet orders each step reads, or the first step that needs
   data P5 does not carry. In that case, try to build a strict P5 jet at $w_0=0$ with a non-circular closed axis, or
   prove that none exists by another route.
2. Task 2: the circle-fibre statement of M278 §3.2 rederived in an engine that shares no code with `circle0.py`,
   exact. Say precisely which parts it covers: the induction "everything constant", the constants, or both.

**If it works.** The $w_0=0$ line of M278 Theorem 1's stratum table holds for jets, and Theorem 1 then rests only on
(K) (lane M293). A counterexample to strict-jet rigidity on a closed axis could then live only in case (b) of
Theorem 1: points of $\Gamma_0,\Gamma_1,\Gamma_3$ at rational meeting angles (lane M292), or cubic-first geometries
off the conic (K). The lane removes one hypothesis. It does not touch that residue.

**If it fails.** Suppose a strict P5 jet at $w_0=0$ has a non-circular closed axis. Then the field statement at
$d=3$ uses information that no fourth-order jet carries. The strict notion would then be too weak at zero transform,
and the classification needs a higher jet there. Such a jet is the truncation of no smooth equilibrium
(`365e972e`), which bears on M278 review open question 3.

## Setup

Repository (main checkout). Opus 5.5 xhigh, cores 14–15, 3 GB, time limit 4 h. The lane has the cluster
(`rules/CLUSTER.md`).

## Reading

- [M278 result.md](../M278/result.md): §1 (the strict notion), Theorem 1(a), §3.2, §6.
  [M278 REVIEW.md](../M278/REVIEW.md): verdicts 1, 11, 14 and open question 2.
- [X166 core.md](../X166/core.md) §§1, 2 (last paragraph), 5. `365e972e`.
- [X156 moments.md](../X156/moments.md) (all), `fa7660ff`, `68049543` ([X156 rigidity.md](../X156/rigidity.md), the
  periodic clause).
- [X162 disk.md](../X162/disk.md) §§1–3 and [cartesian.py](../X162/cartesian.py) (`b29712d1`).
