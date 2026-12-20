# M298 · A six-row high-mode estimate at zero pairing, for 34 and the isodynamic join of B4.4

## The problem

At a join torus $S_{t_0}$ with zero pairing $A(t_0)=0$, the proofs of
[34](../../lean-pressure/statements/ZeroPairingJoin.md) (fact `776ed0e6`, X155) and of M181 Theorem 1
(B4.4b, `QS.IsodynamicZeroPairingJoin`, [M280 B4.4 §2](../M280/proofs/B4.4.md#2-the-split-of-b44))
bound the high azimuthal modes of $v=K-R$ through **eight** states $(y,d,u,e;\,s,w,h,r)$, with
$w=Xh+AXs$, $r=AXh$, and either X155's degree-21 polynomial or the Lean route of
[`ZeroJoinHigh`](../../lean-pressure/QS/Proofs/ZeroJoinHigh.lean) (failure sequences and four
`Visible` coefficient tests). X186's flat frontier ([rotation.md](../X186/rotation.md), expanded in
[M280 E1b](../M280/proofs/B4.5_E1b.md)) instead uses six rows on a **known side** with an explicit
inverse of the leading matrix and polynomial loss in $N=|n|$, but it needs $A(t_0)\ne0$ and shear.

**Question.** On a known side ($K=R$ for $t<t_0$, say), with $K-R$ flat on $S_{t_0}$ and
$A(t_0)=0$: is there an estimate of the mode-$n$ part of $v$ on the last torus of a thin slab, from
the six physical rows (with $W$ as in E1b R.3), with loss polynomial in $N$, **uniform in the
pairing near $t_0$**, including $nA=O(1)$ and $A'(t)\to0$ (flat zeros, intervals and accumulations
of zeros of $A$, which [poloidal.md](../X312/poloidal.md) shows occur in full angular fillings)?
And does the same argument give the high-mode step of the isodynamic join at zero pairing (B4.4b)?

Target statement: the one-sided form of 34 (known side, as in
[33](../../lean-pressure/statements/NonzeroPairingJoin.md)); 41's assembly consumes 34 only with a
known side ([X312 cost map, route under 31–40](../X312/math_cost_map.md#7-actual-rotation-and-continuation)).
The R25 aim allows companions other than 44 to be replaced.

## What is known

* **Where the six rows stop at $A=0$.** In X186's rows the slow derivatives are
  $Xh=r_h/A$, $Xs=(w-r_h/A)/A$ ([review/rows.py](../X186/review/rows.py) l. 71): $A$ is a pivot.
  [M280 B4.4 §1](../M280/proofs/B4.4.md#1-verdict-on-part-3) lists every input of the six-row
  estimate with the order from which it holds: $A(t_0)\ne0$ (pivot of $s_0$, $\mathcal G$, $Xh$, $Xs$),
  $|J|\ge c$, two simple radial turns, and shear $\Theta'(0)\ne0$, which kills $h_a$ by density of
  irrational surfaces. The observation on the slow kernel is $L=JI'(h+\mathcal GW)$,
  $\mathcal G=(T(H/J)+Am_s(H/J)^2)/I'$ ([E1b](../M280/proofs/B4.5_E1b.md), R.6).
* **Shear at zero pairing** is carried by $A'$: in unit strength
  $\Theta'(0)=A'(0)I_1+A_0(a_0P_0-2K_0)I_2$ ([B4.5_shear.md](../M280/proofs/B4.5_shear.md), CLAIM,
  not refereed). X155's [pilot](../X155/REVIEW.md#8-pilot): a simple zero of $A$ and a curvature
  guard give an inverse-distance Grönwall estimate, insufficient at higher order; in the poloidal
  model with $A\equiv0$ fixed modes are unique at cost $1+n^2$, with $v=f(\Psi)R$ free unless the
  period is imposed.
* **Why the eight states.** [characteristic.md](../X312/characteristic.md) (ACCEPTED, exact): the
  principal matrices $F,N$ commute, $N^2$ is scalar, $F^2$ is affine in $N$; the fast observation on
  an eigenline is $-\mu(m+S\nu)$ with all lower rows free; $w,r$ let $A$ never be inverted. The slow
  block and degree 21 are unchanged.
* **A candidate idea, unchecked** ([M280 B4.4 §6](../M280/proofs/B4.4.md#6-an-idea-not-pursued)):
  $Ph=0$ and $(P-p_u)W=$ small transport $h,W$ with unit-modulus, bounded factors, for any $nA$;
  a point where $\mathcal G$ vanishes and one where it is large could give $h$, then $W$, small
  without shear. At $A=0$, $T(H/J)$ has zero mean on the closed meridian, so $\mathcal G$ has zeros there.
* **Degenerate points** of the first factor: zeros of $\beta$ (meridian inflections; in 34 the meridian
  need not be convex) and of $(\widehat S,m_s)$. X155 [geometry](../X155/geometry.md) and 31 give a
  finite mixed order at every point; the stencil step of
  [M280 expansions §6](../M280/proofs/B4.5_expansions.md#6-observations-at-chosen-points-with-moving-bases-o-e2a)
  turns that into an estimate.
* **Error calculus and the rest of 34**: [X155 continuation §§1–2, 4–5](../X155/continuation.md),
  the classes of [M280 B4.5 §3](../M280/proofs/B4.5.md#3-the-error-calculus-c). The fixed-mode and
  zero-mode parts are not in question.

## What is wanted

1. Either a proof of the uniform six-row estimate at zero pairing on a known side, written so that it
   replaces the high-mode step of 34 and of B4.4b, or the precise place where it fails, with a
   witness: a family of reference data (pairing profile with $nA=O(1)$, $A'\to0$) on which the
   six rows admit an approximate mode that the eight states exclude.
2. Whether the argument extends to the isodynamic join at **nonzero** pairing and finite order
   (B4.4c, M181 Proposition A), including order $j=1$ where $J$ may vanish at points. Say which of
   $A(t_0)\ne0$, $|J|\ge c$, shear it needs.
3. A cost statement: which statement modules a success would shorten or remove, and how much
   (the `ZeroJoinHigh*` route of 34, B4.4b's 1,500–3,000 new lines, B4.4c's 3,000–6,000 new lines
   of coefficient tests, all from [M280 B4.4 §5](../M280/proofs/B4.4.md#5-outline-of-b44b-and-b44c-with-the-reuse-of-34)),
   and whether it shares a lemma with B4.5's rotation estimate E1.

**If it works:** 34, B4.4b and (if item 2 succeeds) B4.4c get their high modes from one estimate
shared with B4.5, and the eight states and second factor leave R25's new code. This is a uniqueness
statement: no counterexample to the rigidity theorems lives here, and the poloidal controls show that
the zero sets it must handle are real. **If it fails:** we learn that the transported defect $h$ on
near-closed-line leaves is visible only through $w,r$, which justifies adapting 34's Lean route for
B4.4b rather than replacing it.

## Setup

Opus xhigh, cores 6–7, 3 GB, 4 h. The lane has the cluster.

## Reading

[34](../../lean-pressure/statements/ZeroPairingJoin.md), [M280 B4.4](../M280/proofs/B4.4.md) §§1, 5, 6,
[M280 E1b](../M280/proofs/B4.5_E1b.md), [X186 rotation.md](../X186/rotation.md) and
[review/rows.py](../X186/review/rows.py), [X312 characteristic.md](../X312/characteristic.md),
[X155 continuation.md](../X155/continuation.md) §§2–4.
