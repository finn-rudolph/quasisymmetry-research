# M299: the rigid-ellipse stratum at third order

**Rules:** `rules/LANE.md` (repository lane; write only in `swarm/M299/`).

## The problem

The setting is third order **P4** of [`b29712d1`](../../knowledge/graph/b29712d1.md), as in
[M277 classification.md §0](../M277/classification.md): the Riccati equation and $Q_2=C_{32}=Q_3=0$ identically along
the axis, with one set of real constants. We work on the **particular branch** (no transported pair), with
$B_0=\eta=1$, $I_0=0$, $n\ne0$, $k>0$, $K=k^2$, $x=-n\sigma$, $p=x+D\log k$, $Y=T=\tau-I_2+n/K$
([X162 disk.md §1](../X162/disk.md)).

**The stratum.** The first-order ellipse has constant shape, $K(1+\sigma^2)+1/K=2A$ with a constant $A>1$, so
$(K,K\sigma)$ stays on the circle $(K-A)^2+(K\sigma)^2=e^2$, $e=\sqrt{A^2-1}$:

```math
K=A+e\cos\phi(l),\qquad K\sigma=-e\sin\phi(l),\qquad u:=\phi' .
```

Riccati fixes $Y$, and then $\tau=Y+I_2-n/K$. The data are one unknown function $\phi$ and the constants
$A,n,I_2$, $b_{20},b_{11},b_{02},\mathrm{pp}$, $c_{30},c_{21},c_{12},c_{03},I_4,j_2$. Inside the stratum:
- $u\equiv0$: Killing data;
- $u\equiv2\omega\ne0$: the conics (C) of M277, which are `m23` at $\omega=n$ and `x31` with $H=0$ otherwise
  (Theorem A);
- $u\equiv 2n$: $G\equiv0$.

**Question.** Classify the real solutions of P4 in this stratum. Is there one with $u$ not constant, that is, an
ellipse of constant shape that turns non-uniformly? The main target is the local question (real-analytic arcs).
The periodic version is enough for the purpose below: data periodic in $l$, and the axis need not close.

## What is known that this needs

- **Formulas on the stratum** (M277 result.md, idea 4; checked in sympy, [brief/stratum.txt](brief/stratum.txt)):

  ```math
  (p,Y)=\big(\tfrac u2-n\big)\,(a,b),\quad a=-\frac{e\sin\phi}{K},\quad b=A-\frac1K,\quad a^2+b^2=e^2,
  ```

  so $G=p^2+Y^2=(u/2-n)^2e^2$. By Lemma 1 ([classification.md §1](../M277/classification.md), ACCEPTED), $(p,Y)$ is
  the on-axis strain. On this stratum the strain has the direction $\phi$-dependent and the size $|u/2-n|\,e$.
- **Orders of the rows** (`brief/orders.py` → [brief/orders.txt](brief/orders.txt), on X162's exporter
  `cartesian.raw(top=4, plateau=False)`, which `p4lib.py` uses):
  - $Q_2$ involves jets up to $D^2$, and its top jets enter as $\tfrac83(p\,P_2+Y\,T_2)$;
  - $C_{32}$ involves jets up to $D^4$, top $\tfrac13 k^2n^{-1}(pP_4+YT_4)$;
  - $Q_3$ involves jets up to $D^5$, top $-\tfrac23k^2n^{-2}x\,(pP_5+YT_5)$.

  On the stratum the top coefficient is $(u/2-n)\,e^2/2$ times $u^{(j)}$. So, away from $u=2n$:
  - $Q_2$ is an explicit second-order ODE $u''=F(\phi,u,u')$. It depends on $A,n,I_2,b_{20},b_{11},b_{02},\mathrm{pp}$
    and is affine in the last four.
  - After the reduction by $Q_2$, $C_{32}$ and $Q_3$ become two functions $g_1,g_2$ on the phase space
    $(\cos\phi,\sin\phi,u,u')$. They are polynomial in it up to powers of $K$, $k$ and $u/2-n$, and affine in
    $c_{30},c_{21},c_{12},c_{03},I_4,j_2$. The flow does not depend on these constants.

  A solution is therefore an orbit of a three-dimensional algebraic flow on which $g_1=g_2=0$. When $g_1,g_2$ have no
  common factor on the orbit's surface, the orbit lies on an algebraic curve. This is a finite problem; the route is
  the lane's.
- **Tools.**
  - [M277 `p4lib.py`](../M277/p4lib.py) tests P4 for arbitrary axis data. It solves two affine systems mod $p$ on
    series and is ACCEPTED as a tool.
  - [families.py](../M277/families.py) holds the controls: conics, Killing.
  - In vacuum ($\mathrm{pp}=I_2=I_4=0$), M126's hierarchy [`64f35a61`](../../knowledge/graph/64f35a61.md),
    `swarm/M126/lane/code/level4.py`, is an independent engine. The disk↔M126 dictionary is $a=\sigma$,
    $\omega_0=-n$, $h_F=-n^2$, $\tilde Q=-(p+iY)/2$. A worked script is
    [M277 review/m126_conic.py](../M277/review/m126_conic.py). In M126's picture the stratum is the one where the
    hyperbolic point stays on the circle $\cosh d=A$.
- **What is known about nearby solutions.**
  - `x31` and `arc` are full local components of the particular-branch P4 variety (exact mod $p$ at points;
    classification.md §3). So no non-conic solution of the stratum lies near a *generic* conic. Branching at special
    conics is not excluded.
  - Solutions of this kind have twice turned out to be sporadic, over fields of high degree: X151's arc (degree 21)
    and the vacuum conic (degree 20, [classification.md §4](../M277/classification.md)). An $\mathbb F_p$-census at
    small primes missed both. The census criterion there was $e\in\mathbb F_p$, not $n$.

## What is wanted, and what it teaches

**Wanted** (any one of these, in this order):
1. A theorem: every P4 solution in the stratum has $u$ constant (Killing, conic, or $G\equiv0$).
2. A non-conic solution, with its constants, preferably periodic. This would refute M277's (*), *every real
   periodic P4 solution with moving curvature on the particular branch is a conic*, which is the periodic form of
   [`e34df4c1`](../../knowledge/graph/e34df4c1.md). Check it in a second engine.
3. A theorem on a stated part, with the remaining case named.

The vacuum slice is worth stating separately, since it bears on Q8 ([`4b1dee36`](../../knowledge/graph/4b1dee36.md)).

**If it works as hoped (only conics):** (*) holds on the first stratum beyond the conics. A counterexample to (*)
would then need an ellipse that changes shape: $\operatorname{tr}MM^{\top}$ not constant, i.e. both data functions
free. The constant-curvature case stays open too, and this lane says nothing about it. If the method is an
invariant-curve elimination, say whether it extends to two unknown functions.

**If a non-conic solution appears:** (*) is false, and the classification with a closed axis gains a new family to
close (M277's closure criterion, Prop. E, needs the symmetry of the data; check which symmetry it has).

## Setup

- **Model:** Fable 5.2, xhigh.
- **Cores:** 4–5, 3 GB.
- **Time limit:** 4 h.
- **Cluster:** allowed.
- **Beside you:**
  - M293 (strict fourth order, cubic-first pair with shear);
  - M300 (periodic vacuum orbits by shooting in M126's chart; your vacuum slice overlaps its question, so compare);
  - M294, M292.

## Reading

- [M277 classification.md](../M277/classification.md) §§0, 1, 3, 5; [result.md](../M277/result.md), idea 4;
  `p4lib.py`, `families.py`.
- [X162 disk.md §1](../X162/disk.md) and `swarm/X162/cartesian.py` (the rows).
- For the vacuum check: `swarm/M126/lane/code/level4.py` and [M277 review/m126_conic.py](../M277/review/m126_conic.py).
