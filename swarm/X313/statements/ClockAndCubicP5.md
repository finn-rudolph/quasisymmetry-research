# 24′–26′ · Curve reduction at P5

Use the [interval and conic definitions](ProjectedPressureRows.md). In a Taylor assertion use [24's conventions](../../../lean-pressure/statements/ActiveClockField.md#L12) at **any one** real center $s$ of a smooth open neighborhood. Vanishing means vanishing of the entire formal Taylor series of the residual in $\mathbb C((l-s))$. Use the common selection rule and real profiles. The clock $u=\exp(i l/g)$ is a series there. Activity means strictly positive squared amplitude at that center. All conclusions about Taylor data are series assertions.

## 24′ · Active field

Keep 24 for $r=2,3$ only. At level P4 for $r=2$, P5 for $r=3$, suppose some pair of degree $\le r$ is active. The curvature series is nonconstant. With $F_k=\mathbb C(D^j k:j\ge0)$, the clock is algebraic over $\mathbb C(k,\dots,D^4k)$, already over $\mathbb C(k,\dots,D^3k)$ if both early pairs vanish. Tilt and torsion are algebraic over $F_k(u)$. If $k$ is algebraic over $\mathbb C(u)$ then $\mathbb C(u,k,\sigma,\tau)$ is finite over $\mathbb C(u)$, contains the derivatives of its generators, and contains both phases of all tested pairs. The P4 part serves 25E and the P5 part serves 25C, including constant-curvature exclusions.

## 25E · Dependent early pair

Assume Taylor P5, $k$ algebraic over $\mathbb C(u)$, and activity of at least one of $(1,1),(2,2)$. Then $(1,1)$ is zero, $(2,2)$ is active, both cubics vanish and $p_d=Y=0$. No restrictions on quartic pairs beyond selection. The value of the quadratic need not be returned. Keep the paired activity hypotheses even if testing at a turn.

Use 24′ at $r=2$ and adjoin the phase $\zeta$ with $\zeta^h=u^{p_*}$ if needed for later pairs. Equivalently apply 24′ at $r=3$ to the same P5 germ. With [28](../../../lean-pressure/statements/IndependentClockExclusion.md), the conclusion holds at **every** center if an early pair is active on an interval satisfying P5. Thus $p_d=Y=0$ on that interval and Riccati gives $D^2k=n^2(k^{-3}-k)$. The conserved $2A=(Dk)^2/n^2+K+1/K$ gives $(DK)^2=4n^2(2AK-K^2-1)$ and $D^2K=4n^2(A-K)$. Since 24′ rules out constant $k$, $A>1$. The solution is of type 1, with nonzero lower wave. The oscillator equation gives its two real constants.

## 25C · Dependent cubic with particular lower degrees

Assume Taylor P5, no early pair, some cubic active and $k$ algebraic over $\mathbb C(u)$. Return one of the following formal identities, with $A>1$ a real constant, $\omega=n/a$, $P=D\log k$,
$$
 (DK)^2=4\omega^2(2AK-K^2-1),\qquad D^2K=4\omega^2(A-K),
 \qquad \omega\sigma=P,\qquad
 \tau=I+(1-a)A\omega-\omega/K .
$$
Either $a=4/3$ with just $(3,3)$ active through three, or $a=2$ with just $(3,1)$ active through three. Require no classification of quartics or scalar completions. A sufficient weaker interface restricts this theorem to real analytic moving data with algebraic lower state on the subarc produced by 20. That is the interface of [X158 L](../../X158/places.md#L3). It already suffices for 26′.

For the stronger Taylor formulation, use 24′ at $r=3$. The profile and pole argument in [route.md](../route.md#the-cubic-choice) gives the displayed identities. For the frequency check a formal solution of the constant coefficient system for $K$ equals the series of its explicit sinusoid, with the phase fixed by $K(s),DK(s)$. The positive square root, tilt, torsion and oscillator series are then analytic models with the same jets. The identity of their row series implies an identity of those models. No inference of equality of the original smooth functions to their Taylor expansions is required.

## 26C · Eliminate index three at P5

There is no type $4/3$ solution of P5 on a nonempty open interval with both earlier degrees particular, index three active, index one absent in degree three and $j_2=0$. This is [X158 C, only its first case](../../X158/conics.md#L50). Both phases enter the solve. No upper test is used.

## 26′ · Cubic first on a smooth interval

On the common connected interval assume P5 and particular degrees one and two. If a cubic is active somewhere, $k$ moves and there is a nonempty open subinterval with $Dk\ne0$ of type 2 with nonzero $(3,1)$ wave. The $(3,3)$ pair is zero throughout the original interval.

For constant $k$ apply 24′ at $r=3$ or [X158 T](../../X158/theorem.md#L106). Otherwise [20](../../../lean-pressure/statements/ParticularAlgebraicity.md#L59) applies with $C_{43}^{\rm part}=(a_{31}-3a_{33})/5$. This nonconstant finite Fourier residual belongs to an algebraic extension of $\mathbb C(k)$ on the chosen analytic subarc. Indeed the lower state includes $Dk/k$ by subtraction and its algebraic field is closed under $D$ by separability. The residual is Laurent in $\zeta=e^{inl}$ with constant coefficients, nonconstant by activity and distinct frequencies. Clearing negative powers therefore makes $\zeta$ algebraic over that field. Use $\zeta^h=u^{p_*}$ and transcendence degree one to get $k$ algebraic over $\mathbb C(u)$ there. Apply 25C at one such center and use analyticity on a smaller interval, or use L directly. Apply 26C. The norm of each pair is constant, giving the last conclusion.

For the closed-axis variant one needs global type 2. Use [X158 S, lines 90–96](../../X158/sharpness.md#L90) with $G_c=(A^2-1)\omega^2>0$, or analytic continuation on the physical axis as explained in [the comparison](../endings.md).

## Controls

Use [24's P4 turn](../../../lean-pressure/statements/ActiveClockField.md#L87), [25's P5 quadratic](../../../lean-pressure/statements/ClockCurveExclusion.md#L36) and [26's P5 index one](../../../lean-pressure/statements/CubicFirstExclusion.md#L49). These test the necessity of retaining the respective lower waves. The last two examples have positive amplitude even when a phase vanishes at the chosen point.
