# A lower count to check in the definite case

**Referee proposal, CLAIM.** This goes beyond the [submission](../result.md). My review of its stated counts does not depend on the reductions below. I get the following sufficient inputs under the same angular filling hypotheses, with definite canonical primitive and $B,s\in C^r$ ($s$ only off the axis).

* $r=5$ gives P5, hence the X161 application and circularity at zero pressure slope.
* $r=6$ gives P6 and a circle. I also get actual rotation locally and continuation on the adjacent $A\ne0$ interval at this order.

There is no claim here about a join at $A=0$ or either singular Hessian rank. Two separate savings are useful. The first alone, without using any expansion estimates, gives the lane's disk and local results at $r=7,8$ in place of $8,9$.

## 1. Regain a derivative before choosing the disk

Use [fields §2](../fields.md#2-the-core-strength-is-constant-even-in-the-literal-c1-version) first. Thus $A\ne0$, $K$ extends in $C^{r-2}$, $d\Psi=(B\times K)^\flat$ and $\Psi$ is $C^{r-1}$. Take a curved core point. There $Z=B\times\nabla F$ is nonzero transverse. Since $A BF+Z\Psi=0$, we have
$$
 A\,d(BF)(Z)=-\operatorname{Hess}\Psi(Z,Z)\ne0 .
$$
For fixed small nonzero magnetic time $t$, the three forms $B^\flat,dF,d(F\circ\Phi^B_t)$ are independent there by differentiation at $t=0$. They are $C^{r-1}$ on a patch. They evaluate to $1,0,0$ on $K/A$. Cramer's rule and magnetic transport give $K/A\in C^{r-1}$ on a tube, exactly the mechanism in [fields §4](../fields.md#4-recovery-from-two-strength-measurements). Its positive one-turn time in a geometric longitude is $2\pi |A|$, so $K,A\in C^{r-1}$ and $\Psi\in C^r$. No extra measurement hypothesis is needed. With a merely $C^1$ regular label this same step works locally if the $C^1$ extended generator and definite $C^2$ primitive with their core values are given.

Now the direct count of [disk regularity §3](../disk_regularity.md#3-cost-of-building-the-definite-disk) yields $C^{r-3}$ for the actual disk. At $r=8$ we also have $K\in C^7$, $H=p+F/2\in C^8$, as needed for the seven derivatives counted in [rotation §1](../rotation.md#1-a-finite-start-for-the-circle-argument).

## 2. Count transverse expansions in the changes of coordinates

Set $m=r-1=4$ or $5$. For a map on a disk write $E_j$ for a polynomial of degree at most $j$ plus $o(|z|^j)$ with first derivatives given by the differentiated polynomial plus $o(|z|^{j-1})$. Require the estimates uniformly in any circle parameter. Ordinary $C^j$ suffices. The following rules concern first derivatives only.

1. Products and compositions with centered changes of coordinates preserve $E_j$ by the chain rule. A local diffeomorphism fixing zero with invertible derivative and $E_j$ has $E_j$ inverse. Substitute its formal inverse through degree $j$ and use bounded inverse derivative to estimate the value error. Substitution in the inverse matrix gives the asserted derivative error.
2. A factor in $E_{j-1}$ times a factor in $E_j$ vanishing at zero gives $E_j$ by the product rule. The rule also works entry by entry for matrix products. Rotation averages, primitives by fixed weighted rotation integrals, and integrals of the values at $\sqrt u\,z$ over $0\le u\le1$ preserve $E_j$.

Use the plane section and construction of [X162 §4](../../X162/geometry.md#4-a-direct-definite-boozer-disk). In initial plane coordinates $v$, write the signed primitive as $v^\top C(v)v/2$, $C>0$ in $C^{m-1}$ by integrating the Hessian. Then $z=C^{1/2}v$ has $E_m$. More precisely its derivative has $E_{m-1}$, since it is the sum of a $C^{m-1}$ matrix and a term with a $C^{m-2}$ factor multiplied by $v$. This stronger derivative assertion passes to the inverse by the inverse matrix formula.

On the plane the density $\iota_K(F\Omega)$ is $C^m$ before this change, so its new density $j$ has $E_{m-1}$. The longitude speed $q$ in the section product is the quotient $(B/F)\cdot n_0/(K\cdot n_0)$ there, where $n_0$ is the constant plane normal and the quotient means the ratio of the two normal components. Thus $q$ has $E_m$ in $z$. Both coefficients are independent of longitude by invariance.

Write $J=\langle j\rangle$. The flattening angle $f=\partial_\theta^{-1}(j/J-1)$ has $E_{m-1}$ and the disk change $\operatorname{Rot}_{f(z)}z$ and its inverse have $E_m$. Thus the re-expressed $q$ retains $E_m$. The speed $\nu=\pm1/J$ has $E_{m-1}$. The correction of longitude is
$$
 f_1=\nu^{-1}\partial_\theta^{-1}(\langle q\rangle-q).
$$
The primitive in this display has $E_m$ and vanishes at the center, so $f_1$ has $E_m$. The radial multiplier in passing to flux is
$$
 \left(\int_0^1(J\langle q\rangle)(\sqrt u\,z)\,du\right)^{1/2}.
$$
It has $E_{m-1}$, and the radius change as a disk map and its inverse have $E_m$. The speed lift $\omega=\nu/(g\langle q\rangle)$ in final coordinates has $E_{m-1}$.

The physical product map before changes is the $C^m$ flow of $K$ from the plane. Evaluate it at the changed section point and shifted time. Taylor's formula there, including the time variable and uniform around the compact circle, gives $E_m$ for the embedding $X$. Each coordinate change above is at least $C^{m-2}$, enough for the punctured identities. Thus $B\circ X$ has $E_m$, the Cartesian disk derivatives have the required degree $m-1$ expansions, and $(\operatorname{curl} B)\circ X$ has them too. These are precisely the inputs of [the conditional disk argument](../disk_regularity.md#6-a-conditional-version-with-c1-fields-and-transverse-expansions-only). The two polynomial gauge translations can also be included in the changes before applying Taylor's formula. This proves the row counts without requiring a $C^m$ final embedding. At $r=6$ the [P6 implications](../../X162/disk.md#4-which-result-applies) give a circle.

## 3. A shorter derivative count for the trace estimate

Here $B,p\in C^6$, $K\in C^5$. Follow [X154 (2)–(11)](../../X154/continuation.md#1-the-two-variations) in Cartesian components. Put $D=B\cdot\nabla$, $M=\nabla B$, $H=p+F/2$, $c=DB=\nabla H$, $U=(B\cdot R/A)K-R$, $V=[R,B]$, $u=c\cdot U$, $d=Du$. The point is to **reduce each differentiated equation before differentiating it further**. In particular the uncontrolled full fifth derivative of $\nabla D^2H$ never needs to be formed.

First $Dc\in C^5$ locally. Indeed $B\in C^{5,\alpha}$ on smaller balls for any $0<\alpha<1$. The induction of [the time lemma](../disk_regularity.md#1-magnetic-time-for-c1alpha-0alpha1) gives $a_2,a_3\in C^{5,\alpha}$. At each step divergence and curl use products of earlier gradients in $C^{4,\alpha}$, so interior div–curl on derivatives through four gives the assertion. Now $Dc=6a_3$. In particular
$$
 \nabla DH=Dc+M^\top c\in C^5,\qquad
 G=\nabla D^2H\in C^4,\quad P=2Dc\in C^5,\qquad
 d=U\cdot\nabla DH+V\cdot c\in C^5 .
$$

We need $\Delta G\in C^3$. Write $S f=M:\nabla^2 f$, $\mathcal L=[\Delta,D]=2S+(\Delta B)\cdot\nabla$ componentwise. Since $\operatorname{div}B=0$,
$$
 \Delta H=\operatorname{tr}(M^2),\qquad
 \Delta D^2H=D^2\operatorname{tr}(M^2)+D\mathcal L H+\mathcal L(DH).
$$
Every term on the right is $C^4$. Indeed $DM=\nabla c-M^2$ and $D^2M=\nabla Dc-(\nabla c)M-D(M^2)$ are $C^4$. Also $D\Delta B=\nabla\operatorname{tr}(M^2)-\mathcal L B$ is $C^4$, as is $D\nabla c=\nabla Dc-(\nabla c)M$. This proves the required bound by taking the gradient.

For clarity the derivative accounting for the variations is as follows.

* In X154 (2) the unknowns $U,V,u$ are $C^5$, and the divergence row has coefficients at least $C^4$. In (4) set $T_V=\operatorname{tr}(M\nabla V)$. One has $D T_V=-Su+E_1$ where
$$
 E_1=\operatorname{tr}\big((DM)\nabla V-M(\nabla(MV)+(\nabla V)M)\big).
$$
Thus (5) reads $\Delta d=4Su+E$ with $E=(\Delta B)\cdot\nabla u-2E_1$, a first-order row with $C^4$ coefficients. Equations (4) and (5) now both have three ordinary derivatives available.
* Apply $D$ once to this last identity and move it inside the Laplacian. Then
$$
 \Delta(Dd)=6Sd+4[D,S]u+DE+(\Delta B)\cdot\nabla d .
$$
Use $Dd=G\cdot U+P\cdot V-c\cdot\nabla u$ on the left. Replace $-c\cdot\nabla\Delta u$ by $2c\cdot\nabla T_V$. This gives exactly (6) with $C^3$ coefficients. The product terms involving $G$ need $G,\nabla G,\Delta G$ only. The analogous terms on $P$ are covered by $C^5$. In $DE$ use $DV=-MV-\nabla u$ and $D\nabla u=\nabla d-M^\top\nabla u$. Only $u$ acquires second derivatives there. In $[D,S]$ the coefficients involve at most $DM$ and two derivatives of $B$. Thus this reduced equation again admits three ordinary derivatives.
* Apply $D$ to the reduced equation. The third derivative from $D\Delta V$ reduces via (4), and that from $D\Delta U$ reduces using $DU=MU+V-(u/A)K$. The terms $2c\cdot\nabla T_V$ and $-6Sd$ give respectively $-2$ and $+6$ times $c\cdot\nabla(Su)$ modulo second-order rows, using the displayed expressions for $DT_V,Dd$. All remaining coefficients have at least two derivatives. This gives (7) with the two further differentiations required. The five-jet argument uses $u_5,d_5$ from the first display of this section, so all its lower products are bounded by $C|j^4(U,V)|$.

It follows that X154 (8) is available with these inputs. For the start of [rotation §2](../rotation.md#2-uniform-improvement-of-vanishing-order-on-a-circle) only agreement through degree **four** is needed. Run [X154 (80)–(83)](../../X154/circle.md) through $m=4$, which needs five derivatives of $K$ and at most five of the averaged current defect. Then $V=[B,K-R]$ vanishes through degree four by tangency of $B$, and $U$ does too. The $C^5$ bounds give the initial estimates through four derivatives with exponent $4+1/2$. The harmonic improvement and point estimate use no higher differentiability. Thus $K=R$ locally.

For $A\ne0$ on regular bands with $s\in C^6$, the original [S6 argument](../../../rounds/R22/strategy/strategy.tex#L553) needs three derivatives of the variation, four of the weight and at most two more derivatives of the coefficients formed from first derivatives of $B,K$. The open resonant argument there uses $k,N,L$ from first derivatives, $x,y$ from second derivatives, and at most three further derivatives on those functions. Magnetic-time analyticity applies. These requirements fit $C^6$ for $B,s$ and $C^5$ for $K$. This gives continuation up to the first zero of $A$.
