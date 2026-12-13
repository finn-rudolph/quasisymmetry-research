# Finite regularity through the X161 branch and the definite axis

**CLAIM, internally checked.** Use the [R22 angular hypotheses](../../rounds/R22/RESULTS.md) with $B,s$ of class $C^r$, $s$ required only off the core. Work in the **definite case of the angular primitive**. The following are sufficient counts, with room for improvement.

* $r=8$ supplies P5, in particular the four rows of the [first X165 result](result_1.md), with the same common clock, pressure freedom and gauges. The independent branch and the remaining P5 classifications of early transport apply.
* $r=9$ supplies P6 and a circular axis. For actual local rotation and a continuation result see [rotation](rotation.md).
* If a regular Boozer disk is supplied directly, $B,X\in C^4$ and a $C^3$ disk lift of the speed suffice at P5. Use $C^5,C^4$ respectively for P6. Here $X$ is the Cartesian disk embedding. These are **disk assumptions**, including the joint identities, normalizations up to choices of units and angles, $n\ne0$, $k>0$ and the nonzero linear strength of [X162 disk §1](../X162/disk.md#1-the-equations-in-one-gauge). A regular disk through the axis and transversality of the leading speed are substantive extra assumptions if imposed at the outset.

The order of a transverse row is different from the number of axial differentiations. The latter will be unbounded. There is no use of an arbitrary field of finite differentiability germs in place of the reviewed differential field.

## 1. Magnetic time for $C^{1,\alpha}$, $0<\alpha<1$

In fact the trajectory and its first spatial variation are analytic in magnetic time for this regularity, locally in the interior. Here is the step needed to apply [S6, 622–646](../../rounds/R22/strategy/strategy.tex#L622), [Q5 §5d](../../rounds/R22/strategy/REVIEW.md#L129) without smooth input. Let $\Phi_t$ be the flow, $a_1=B$, $A_j=D_x a_j$. The induction will give $a_j\in C^{1,\alpha}_{\rm loc}$. Divergence gives $\det D_x\Phi_t=1$, and $\mathcal L_B B^\flat=d(p+F)$ gives
$$
 (D_x\Phi_t)^\top\dot\Phi_t
 =B+\nabla_x\int_0^t(p+F)(\Phi_v)\,dv .
$$
This only differentiates a $C^1$ pullback in time, with the usual variational equation. In particular its exterior derivative is fixed in distributions.

Suppose $a_j$ are constructed through $n-1$, $n\ge2$, with trajectory derivatives $j!a_j(\Phi_t)$. Then $a_n=A_{n-1}B/n\in C^{0,\alpha}$ gives the next time derivative by the chain rule. On compact subsets the Taylor expansion of $\Phi_t$ through $n$ holds in $C^0$ and through $n-1$ in $C^1$ by the integral remainder through that order. In the determinant, products of two or three positive-degree entries of $D_x\Phi_t-I$ therefore have their coefficient through degree $n$ classically, since the other factor is $O(t)$. In the linear trace the same coefficient is $\operatorname{div}a_n$ distributionally by the $C^0$ expansion. In the displayed identity take the exterior derivative of the coefficient of degree $n-1$. It is the curl equation on
$$
 n a_n+\sum_{i+j=n,\ i,j>0} j A_i^\top a_j .
$$
The exterior derivative of $\sum_b a_j^b\,d a_i^b$ is $\sum_b d a_j^b\wedge d a_i^b$, also for $C^1$ by approximation. Thus both divergence and curl of $a_n$ have the same $C^{0,\alpha}$ polynomial right sides with bounded weights as in S6. The interior div–curl estimate there holds for distributional data of this regularity, e.g. mollify on slightly smaller balls, use the uniform estimates and pass by compactness. This proves $a_n\in C^{1,\alpha}_{\rm loc}$ and closes the induction. The displayed radius-loss estimate, majorant and time remainder in S6 now apply verbatim. No spatial analyticity follows. The Hölder exponent here is positive. The estimate does not cover $C^1$ without a modulus.

Consequently at constant core strength the arclength functions $k,\tau$ are analytic where $k>0$. The tilt is analytic by the first-order Riccati equation [X162 (3)](../X162/disk.md#3-checking-the-level-six-dictionary) with those coefficients. This already resolves the axial issue in the claimed field applications.

## 2. An even shorter axial argument when the rows are the input

One may ignore time analyticity if handed the low equations with enough classical derivatives. Write
$$
 x=-n\sigma,\qquad p=D\log k+x,\qquad Y=\tau-I_2+n/k^2,\qquad G=p^2+Y^2 .
$$
Here $p$ is an axial component, distinct from pressure. On $G>0$ introduce
$$
 A=DG/(2G),\qquad W=(p DY-Y Dp)/G,\qquad L=DW .
$$
Use Riccati, $Dk=k(p-x)$, $Dp=Ap-WY$, $DY=AY+Wp$. The two rows $Q_2,C_{32}$ suffice for the rest of the flow. $Q_2$ solves $DA$ with pivot $8G/3$ and no $L$. After this substitution $C_{32}$ solves $DL$ with pivot $-G$. For the simultaneous early oscillators see [X152 exact flow](../X152/rates.md#exact-flow), specifically [the free-jet solves and absence of higher derivatives](../X152/rates.py#L20). For the particular rows with variable speed jets see [X151](../X151/closed.md#L40) and [X153 review §1](../X153/REVIEW.md#L26). It suffices to have $C^1$ solutions of this first-order system on the open set, for example $p,Y\in C^3$ satisfying those two reduced equations with Riccati and the oscillator equations. This statement is about **reduced identities**. For raw rows one must justify the substitutions and differentiations or first use §1.

The right side is rational regular here after adjoining the oscillators, so solutions are analytic. In the interior of $G=0$ real data give $p=Y=0$ and $D^2 k=n^2(k^{-3}-k)$, again analytic. The two open sets have dense union. Thus if higher identities hold on arcs, the Taylor arguments apply there. For instance any nonzero transported pair has positive constant amplitude and cannot disappear upon shrinking. If P6 yields constants on these open pieces, vanishing derivatives extend by continuity for $C^1$ axial variables. Do not infer a Taylor germ at an arbitrary boundary of $G=0$ from this argument, or impose independence on a nonsmooth germ. The result for the four rows is local at analytic germs. In the ambient applications §1 gives them everywhere.

## 3. Cost of building the definite disk

By [fields §2](fields.md#2-the-core-strength-is-constant-even-in-the-literal-c1-version), $K,A\in C^{r-2}$, $\Psi\in C^{r-1}$. Use [X162 geometry §4](../X162/geometry.md#4-a-direct-definite-boozer-disk). Here is an explicit count, keeping **disk lifts** throughout instead of halving differentiability each time a radial function appears.

1. Parametrize the section by a smooth plane at one core point. Its product with the $K$ flow is $C^{r-2}$. On the section $\Psi$ itself is $C^{r-1}$. Taylor integration and the positive matrix square root give the first disk chart $z$ of class $C^{r-3}$ with $\Psi-\Psi_0=\pm|z|^2/2$. The product embedding is $C^{r-3}$.
2. In this chart the density $j$ of $\iota_K(F\Omega)$ and the coefficient $q=Y\phi$ for $Y=B/F$ are at least $C^{r-4}$, independent of $\phi$. Rotational averaging and rotation primitives preserve that class of disk functions. The angular change that flattens the density is $C^{r-4}$ with inverse of that class. In the changed disk $q$ is simply composed with the inverse because $\phi$ has not changed. The angular speed $\nu=\pm1/\langle j\rangle$ has the same class. The next translation in $\phi$ making $q$ radial and the new radial $q$ are still $C^{r-4}$.
3. In the notation $t=|z|^2/2$, the lift of $\psi(t)/t$ equals $\int_0^1 ( \langle j\rangle q)(\sqrt{u}\,z)\,du$ using the radial quantities. This preserves $C^{r-4}$, including differentiation under the integral at the center. The last rescaling of the radius and its inverse are therefore $C^{r-4}$. The embedding $X$, strength $b$, speed $\omega=\nu/(gq)$ and radial lifts of pressure, $G=A/g$ and $I=(1/q-A)/w$ are at least $C^{r-4}$.

This gives the supplied disk in the statement. A $C^h$ radial disk lift gives $C^{\lfloor h/2\rfloor}$ in flux at the endpoint by even restriction and repeated division of the odd derivative by radius. The additional meridian coefficient at P6 is accounted for below.

## 4. Extracting the terminal row without an extra derivative

Let $m=4$ for P5 or $5$ for P6. Use $B,X\in C^m$ and the speed lift in $C^{m-1}$. All expansions below are transverse Taylor polynomials with uniform little-oh remainders on the compact longitudinal circle. The notation is exactly [X162 disk §§1–3](../X162/disk.md), in particular $z=(u_d,v_d)$, $q_d=|z|^2=2\psi$, $R=\partial_\theta$, $D=\partial_l$. Write $X_u,X_v$ for transverse derivatives. $S$ is initially $C^{m-1}$. Pressure composed with $X$ and strength are $C^m$. The force equation (1) there holds classically off the core.

**Radial data.** Use Stokes, or equivalently take the disk curl of the covariant form,
$$
 C_d=J(X)\cdot(X_u\times X_v)=I_\psi-R\beta .
$$
The left side is $C^{m-1}$. Thus $I_\psi=\langle C_d\rangle_\theta$ has a $C^{m-1}$ disk lift, and $I(0)=0$ by shrinking the meridian. Integrating gives the **expansion through degree $m+1$** of $I$, including $I_6$ for P6, with $I/q_d$ of class $C^{m-1}$ by the radial integral used in §3. Also
$$
 \beta-\langle\beta\rangle_\theta=-R^{-1}(C_d-\langle C_d\rangle_\theta)
$$
has class $C^{m-1}$. This avoids charging the centered coefficient the loss from dividing a covector by radius. The full $\beta$ is at least $C^{m-2}$ by that division, because each component after subtracting $I\,d\theta$ vanishes on its corresponding coordinate axis. The mean depends only on flux by averaging (1) first in $\theta$, then in $l$ using periodicity and the independence of $S$ of $l$.

Apply the polynomial phase translation for $c_{03}=0$. In the new angles use a polynomial flux translation of $l$ with derivative matching the Taylor coefficients of $\langle\beta\rangle_\theta/G$ through disk degree $m-2$. These preserve $C^m$ in the disk variables and give mean $o(|z|^{m-2})$. This suffices, as shown below. The lift of $(p_{\rm phys})_\psi$ is $C^{m-2}$ by radial division of the derivative. Equation (1) gives $G_\psi=-\omega I_\psi-(p_{\rm phys})_\psi\langle S\rangle_\theta$ with that class, hence $G$ has a disk expansion through $m$. So does $S=(G+\omega I)/b^2$, using $I=O(|z|^2)$. At $m=5$ this does **not** need the degree-four coefficient of $(p_{\rm phys})_\psi$ or $G_6$. The former multiplies a centered source of order one in the particular $\beta$ and the latter first enters the longitudinal equation above degree five. Compare [X162, independent reconstruction](../X162/disk.md#independent-level-six-reconstruction), where the extra pressure coefficient cancels. One may complete these auxiliary coefficients formally by the mean equation.

**Forcing.** Subtract $\beta_{\rm part}=(p_{\rm phys})_\psi R^{-1}(S-\langle S\rangle_\theta)/\omega$ from the centered $\beta$. The particular term has an expansion through $m-1$ since $S-\langle S\rangle_\theta=O(|z|)$. The difference is centered, transported and has that expansion. To any nonzero first tested degree apply [X162 disk §2](../X162/disk.md#2-transport-including-accumulating-plateaus). Some fixed angular and longitudinal Fourier coefficient has a nonzero leading power, so the speed is exactly constant rational for all sufficiently small radii. Then integrate transport on the circles and compare coefficients. This gives precisely the allowed oscillators, with constant positive amplitude for every active pair. Otherwise the tested coefficients are zero and one keeps the variable transform jets. The argument uses no higher differentiability of the profile.

**Shape.** $W=SB(X)$ has an expansion through $m$. So does $DX=W-\omega RX$ since $R$ multiplies a transverse derivative by a coordinate. The coefficients are continuous in $l$, hence really are the $l$ derivatives of the coefficients of $X$, by integrating in $l$ and comparing powers with uniform remainders. The determinant through $m-1$, radial contraction through $m$ and longitudinal pairing through $m$ are therefore classical coefficient identities. Riccati follows from the first pairings as in X162. Section 1 supplies analytic $k,\tau,\sigma$.

The final Cartesian covariant equation apparently wants $d_z X$ through $m$. Instead remove the closed disk forms $W_0\cdot d_z X$ and $\langle\beta\rangle_\theta\,d\psi$, where $W_0=W(0,l)$ is constant in $z$. Specifically
$$
 (W-W_0)\cdot d_zX
  -S\big((\beta-\langle\beta\rangle_\theta)d\psi+I\,d\theta\big)
  -(S-1)\langle\beta\rangle_\theta\,d\psi
$$
is closed on the punctured disk. It has an expansion through degree $m$ in the covector **components**. The first term uses only degree $m-1$ of $d_z X$, and the last is $o(|z|^m)$. Every homogeneous coefficient is closed. Indeed integrate on scaled copies of any small loop avoiding zero, compare powers, then use polynomiality. This is exactly the disk curl test (4) of X162 through its last degree, since the subtracted terms contribute zero curl. In particular one does not differentiate the unknown Taylor remainder or put a missing normal derivative equal to zero.

At every degree $j=2,\ldots,m$, the first three pivots $j,-2k,1/k$ determine all but the free binormal monomial. The $c_1$ pivot $-j(j-1)nk/(j+1)$ solves for it without its derivative. Induction now shows that the actual shape coefficients are analytic in $l$. Indeed the sources are the common constants and oscillators, and previously solved shapes may be differentiated. The remaining rows hold identically, hence so do all their differential consequences. Even the last $Q_m$ uses the true derivative of the solved free coefficient. This justifies the algebraic input independently of a convergence assertion for any higher series.

## 5. Exactly what the lower order buys

At $m=4$ the rows include $Q_2,C_{32},Q_3,C_{43}$, and also $C_{42},Q_4$. On an active early pair the actual plateau supplies zero higher speed derivatives and the common clock. By [X165 review, verdicts 1–2](REVIEW_1.md#verdicts), the four indicated rows force the curvature onto a clock curve. The accepted common scale, opposite polarization and projection in dimensions two and three apply unchanged. The P4 norm argument can be replaced in a P5 exposition by X152 F and the needed part of G. This saves algebraic cases. **It does not save the fourth shape degree.** [Verdicts 3–4](REVIEW_1.md#verdicts) give real analytic data passing P4 with spatial return, and a local dependent first-pair example passing even the four rows. They concern necessary equations only. For the curve classification retain [X164's remaining P5 tests](../X164/REVIEW.md#why-p5-suffices-for-the-early-transport-tests). These exclude a first pair and restrict a second to the matched conic. At zero pressure slope the closed-axis P5 result there also gives a circle. General closure at that order is not assumed.

At $m=5$ apply the full [X162 dictionary §4](../X162/disk.md#4-which-result-applies) with the shortened independent part if desired. Its local constancy of $k,\tau,\sigma$ holds on the whole axis. For closed constant-curvature, constant-torsion data the constant vector $\tau T+k L_f$ pairs with total displacement to give $\tau$ times the length. Thus $\tau=0$, and the center $\gamma+N_f/k$ is fixed. This step gives the circle. It does not by itself supply a Euclidean action on a neighborhood.

## 6. A conditional version with $C^1$ fields and transverse expansions only

Here is a more targeted sufficient hypothesis if derivatives on entire bands are costly. Keep a $C^1$ field and an actual joint disk as in this note, normalized at first order, with $X\in C^1$ through zero, $C^2$ on positive radii, and profiles differentiable there as needed for (1) of X162. In addition to $n\ne0$ and the linear strength variation, require **uniform transverse polynomial expansions at the axis**, with continuous longitudinal coefficients and little-oh error at the indicated degree, of
$$
 \begin{array}{c|c}
 B\circ X &m\\
 X_u,\ X_v,\ J\circ X,\ \omega &m-1 .
 \end{array}
$$
Here $m=4$ or $5$ as before and $\omega$ denotes the radial disk lift. No mixed longitudinal expansions are assumed. These are extra conditions. They are not known consequences of a $C^1$ field, and [the nonsmoothing example](rough.md) warns against automatic recovery. For simplicity the expansions can be required in the chosen gauges. In fact the gauges can be handled at the end.

First, integrating the transverse derivatives radially gives $X$ through $m$ with the given derivative polynomials. To check compatibility one may differentiate each rescaled expansion in distributions in the disk, or integrate around scaled loops. The same reasoning using $dp=(J\times B)^\flat$ gives the radial pressure derivative through $m-2$ by dividing its disk gradient by radius. In detail the positive-radius derivative $(p_{\rm phys})_\psi$ is radial and is found on a diameter by dividing $\partial_u p$ by $u$. Its constant numerator term vanishes by radiality, and parity leaves precisely an even polynomial. $I_\psi$ and the centered $\beta$ through $m-1$ follow from $C_d$ in §4. The full radial $\beta$ through $m-2$ follows by polynomial division of the remaining disk covector. Its expansion through $m-1$ is radial in the sense of annihilating $R$. Each homogeneous pair annihilating $R$ is $z$ times a polynomial (the constant pair is zero), and contraction with $z/q_d$ bounds the divided remainder. Consequently the mean through $m-2$ is a radial polynomial. All these coefficients are uniform in $l$.

The unknown radial $G$ in §4 first has a continuous limit. Use the mean equation
$$
 G_\psi=-\omega I_\psi-(p_{\rm phys})_\psi(G+\omega I)\langle b^{-2}\rangle_\theta .
$$
Its coefficients have radial expansions through $m-2$. Successive integration starting with the constant term gives the expansion through $m$, since integration in $\psi=|z|^2/2$ gains two degrees. Now $S,W,DX$ have the expansions used in §4. The same scaled-loop and time-integration arguments justify the curl row and its true longitudinal derivatives. If the mean has not yet been normalized, include its polynomial in the sources, subtracting just its $o(|z|^{m-2})$ remainder times $d\psi$ as a closed form at the terminal step. The pivots do not involve that polynomial since they are coefficients of the unknown displacement at this degree.

By [smooth magnetic trajectories for $C^1$ fields](magnetic_time.md), $k,\tau$ are smooth. Riccati and the successive solves now give **smooth** longitudinal coefficients through the required shape orders. This suffices for Taylor germs and the polar argument of §2. One can apply the two polynomial flux translations to the resulting finite identities formally, because the coefficient functions can now be Taylor shifted in $l$ to any required finite order. More explicitly the covariant error through degree $m$ in the disk components, calculated with the degree-$m$ shape, has only the undetermined exact differential at degree $m$ after (4). It can be canceled formally by a tangent displacement of degree $m+1$ by the unit axial pairing. This affects neither the degree-$m$ longitudinal pairing nor the degree-$(m-1)$ determinant. The transformed longitudinal and determinant equations through those same orders are preserved by the unit-Jacobian angular shifts. The new disk components mix in $dl$ with a coefficient of order one in $z$, so they too retain the required accuracy. The transformed centered difference is just the composition of the original difference with the flux translations as in X162 §1. This yields the standard gauges and exactly the P5 or P6 conclusions of §5. No conclusion about the continuation steps is inferred from this smaller package.
