# 23′, 29′ and the closed-axis variant

Use the [common interval data and Π](ProjectedPressureRows.md). A pair is active if its squared norm is positive anywhere, equivalently everywhere. A moving interval has nonconstant $k$. Restrictions inherit the profile values, signed speed and selection rule.

## 23K · Constant curvature

For real smooth data on a nonempty connected open interval, with $k$ constant, degrees one through three particular and P5, $\tau$ and $\sigma$ are constant. The conclusion needs no statement on the quartic pairs. In fact one may keep arbitrary shear, with no rationality restriction, as in [X85](../../X85/constant_curvature.md#L1), by deleting the quartics before applying that theorem.

## 23F and 23H · Local exclusions

On **any** nonempty open subinterval with the stated conic representation and P5, take either phase of its allowed lower wave, including zero, with the additional rule that an active lower wave implies $j_2=0$. Allow both phases of both quartic oscillators and arbitrary $j_4$. There is no restriction on the pressure slope or the sign of $n$.

* On type 1, $H\ne0$ or $L\ne0$.
* On type 2, $B\ne0$.

Here the hypothesis on shear only concerns the lower wave. The full common selection rule implies it. The proofs are the two parts of [X312](../../X312/conics.md#L94). The stronger numerical hypotheses of particular old controls, such as a selected physical root, are unnecessary.

## E · Early pairs excluded

For any given common data on $J$ satisfying P5 and Π, both early pairs vanish throughout $J$. Apply [28](../../../lean-pressure/statements/IndependentClockExclusion.md#L20) and [25E](ClockAndCubicP5.md#25e--dependent-early-pair) at each center, followed by 23F. No assumptions on simultaneous later transport may be added.

For a **physical** use let E(d,J) mean just particularity in degrees one and two. The consumer below takes E(d,J) as an argument. An independent proof on the rational plateau of an actual normalized closed disk can supply E(d,$\mathbb R$) there, using 18 outside the plateau. It would replace this proof of E only for that application. If a separate proof supplies a circle directly in the active case, split before this call and pass E only from the other case.

## 29′ · Local rigidity

Given common interval data on $J$, assume P5 and Π. Then $k,\tau,\sigma$ are constant on all of $J$.

First prove the same implication with E(d,J) supplied. [26′](ClockAndCubicP5.md) and 23H exclude a first cubic on any moving subarc and 24′ excludes it on constant curvature. Thus the first three degrees are particular. On moving data use [22](../../../lean-pressure/statements/ParticularConics.md#L16) followed by 23F or 23H. Otherwise 23K applies. Now supply E. No quartic vanishing conclusion is required or implied on constant data with only these tests.

The [old first witness](../../../lean-pressure/statements/PressureP6Rigidity.md#L65) remains valid. One can add arbitrary allowed quartics to any constant particular P5 control respecting the selection rule without triggering Π. The [old second witness](../../../lean-pressure/statements/PressureP6Rigidity.md#L71) shows why the type 1 test cannot be deleted altogether on open intervals.

## 30 · Same geometric conclusion

Keep [30, lines 18–52](../../../lean-pressure/statements/DefiniteCircle.md#L18) and its witness, with the justification changed to 19′, 29′ on $\mathbb R$, then 08 and reversal of the disk scaling. This uses the normalized axis, which is spatially closed and embedded.

## Optional P · Pole and spatial return in place of Π

Take common interval data on $\mathbb R$ satisfying P5. Assume $k,\tau$ are curvature and signed torsion of a periodic unit-speed $C^3$ Euclidean space curve with $k>0$. On a moving type 1 arc with the allowed lower wave, require that the negative $K$ powers in both $1,b$ parts of $Q_5$ vanish. Equivalently on these P5 data require no pole in the order-four vertical coefficient of $u^4$ in the first metric frame, by [X312 scalar (4)](../../X312/scalar.md#L86). No type 2 test is added.

Then $k,\tau$ are constant and 08 gives zero torsion and a circle, allowing multiple traversals before using embeddedness. The proof uses 24′, 25E, 26′ and 22 to reach the same moving families, globalizing the cubic by positive $G_c$ and the regular lower equations. Apply [the spatial ending](../endings.md) on these global families. Use 23K for constant curvature. For a physical producer it suffices to derive the type 1 polar condition from the disk equations, in place of both projections in 19′. This version has no consequence for arbitrary nonclosed intervals.
