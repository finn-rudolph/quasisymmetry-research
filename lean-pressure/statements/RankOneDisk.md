# 12. The strength and area disk at rank one

**Exact source.** [Companion 12](../../rounds/R24/formalization/companions.md#the-two-singular-ranks),
[f5853066](../../knowledge/graph/f5853066.md),
[X157, disk lines 1–114](../../swarm/X157/disk.md#L1) and
[175–236](../../swarm/X157/disk.md#L175),
[review §1](../../swarm/X157/REVIEW.md#1-inputs-and-independent-derivation),
[X162, geometry §§2–3](../../swarm/X162/geometry.md#L78),
[S6 lines 926–970](../../rounds/R22/strategy/strategy.tex#L926),
[Q5 §4d](../../rounds/R22/strategy/REVIEW.md#L97),
[X164, audit §2](../../swarm/X164/audit.md#L45).
For the further choices of section see
[X157, bounded lines 150–160](../../swarm/X157/bounded.md#L150) and
[lproject lines 1–10](../../swarm/X157/lproject.md#L1).

> The free degree-$m$ binormal term $k f_m x^m$ contributes curl coefficients
> $m k^2(Df_m-(m+1)X f_m)$ and $-m(m-1)b k^2 f_m$.

## Physical conclusion

Take any [angular filling](AngularRigidity.md) and any
[oriented core data](CoreActionExtension.md) with the common
[primitive signature](PrimitiveRanks.md) of rank one and sign $\epsilon$.
Write $K_{\rm act}$ for the generator, $\Phi$ for its flow, $F_0$ for
the axial squared strength, $A_0>0$ for the axial pairing and $\Psi_0$
for the axial value of the primitive. Pressure can be constant.

There are positive numbers $b_0,d$ with $b_0^2=F_0$ and a disk as follows.
Use the spatial similarity $S(u)=\epsilon d u$. Transform field, pressure,
primitive and generator at corresponding points by
$$
 B_*=\epsilon B/b_0,\qquad p_*=p/b_0^2,\qquad
 \Psi_*=\epsilon d^2\Psi/b_0,\qquad K_*=\epsilon d K_{\rm act}.
$$
The transformed fields are in equilibrium on $S(U)$.
Put $g=d A_0/b_0$, $L=2\pi g$. The disk is an open round disk about
zero with coordinates $(x,y)$. Its product with the longitude line
has a smooth position map $\mathcal X(l,x,y)$ into $S(U)$, identifying
points exactly for equal disk coordinates and longitude differences
in $L\mathbb Z$. Its central curve $\gamma$ has image $S(\Gamma)$,
is smooth, has unit speed and positive curvature and traverses the axis
once per period. The action of time $v$ conjugated by $S$ adds $gv$
to $l$, and $K_*=g\mathcal X_l$.

On the disk there are smooth real functions $H,q,\Lambda$. Write
$\mathcal E=x\partial_x+y\partial_y$ and $F=(1+x)^2$. With spatial
quantities evaluated at $\mathcal X$,
$$
  |B_*|=1+x>0,\qquad F\det(\mathcal X_x,\mathcal X_y,\mathcal X_l)=1,
  \qquad gH=\Psi_*-\epsilon d^2\Psi_0/b_0 .
$$
The function $H$ has a strict minimum zero at the origin, with nonzero
differential everywhere else. There are profiles $a,p_d$ smooth up to
zero from the right on $[0,\delta)$ containing the values of $H$,
with $a(0)=1$, $a(H)>0$, $B_*\cdot K_*=g a(H)$ and $p_*=p_d(H)$.
Here $a$ is the normalized pairing profile. The speed of the primitive
relative to the supplied label is a different function.

In these coordinates $Y=B_*/F$ has the expression
$q\partial_l-H_y\partial_x+H_x\partial_y$, with $q>0$.
The pullback of $B_*^\flat$ is
$$
 a(H)\,dl+\Lambda(-y\,dx+x\,dy)+\rho\,dH,\qquad
 a(H)q=1-\Lambda\mathcal EH,\qquad
 (2+\mathcal E)\Lambda=-p_d'(H)/F-q a'(H).
$$
Here $\rho$ is smooth, $L$-periodic in $l$, of zero mean in $l$ for
each disk point, and $Y\rho=0$. It is $\epsilon A_0/b_0$ times
[the potential $r_h$ of 03](AngularDefect.md) at $S^{-1}\mathcal X$.
Thus the first two terms give the pullback mean in the radial gauge.
For each derivative order $i$ and each power $n$ there is a smaller
disk and a uniform bound on it for all longitudes,
$$
 \|D^i_{l,x,y}\rho\|\le C_{i,n}(|H_x|+|H_y|)^n.
$$
This allows an actual fluctuating covector away from the core.

## Coefficients and the two orientations

Use the [Frenet frame](ClosedFrenetCircle.md), with curvature $k$,
torsion $\tau$ and $D=d/dl$. Write $K=k^2$, $L_0=Dk/k$ and
$s=\mathcal X_x(l,0,0)\cdot\mathbf L/k$ for the tilt. Set
$I=\Lambda(0)$, half the central disk curl, $P=p_d'(0)$,
$P_1=p_d''(0)$ and $A_1=a''(0)$. Then $a'(0)=-2I-P$. Use
$$
 H_2=(h x^2+b y^2)/2,\qquad
 H_3=(a_3 x^3+3d_3x^2y+3e xy^2+j y^3)/6,\qquad
 H_m=\sum_{i=0}^m H_{m-i,i}x^{m-i}y^i\quad(m=4,5)
$$
for the homogeneous Taylor terms. All these coefficients are real
constants. The disk can be chosen in one of the following gauges.

* **V, transverse kernel.** $h=0,b=1,a_3=0$. Centering on the graph
  $H_y=0$ gives $d_3=H_{31}=0$. We require $H_{40}\ge0$ and
  $H_{50}=0$ if $H_{40}=0$.
* **L, binormal kernel.** $h=1,b=0,j=0$. We have $H_{04}\ge e^2/8$.
  When $e\ne0$ choose the constant shear so $d_3=0$.

The two cases distinguish the nonzero and zero binormal entry of
the Hessian since $\mathcal X_y=k\mathbf L$ on the axis.
In unit strength and before the change of length, diagonalize by
adding a constant multiple of $x$ to $y$. In V one can then subtract
the minimizing graph, which is tangent to $y=0$, and restore the radial
gauge. In L the additional shear changes $d_3$ by a multiple of $2e$
and leaves $e$ fixed. Under the signed similarity the disk variables
$x,y,H$ scale by $1,\epsilon d^2,\epsilon d$ respectively. Thus
$(h,b)$ scale by $(\epsilon d,\epsilon d^{-3})$, giving the indicated
normalizations for either sign.

With $X=-bs$ the tilt satisfies
$$
 Ds=-h-b(s^2+K^{-2})-2(\tau-I)/K .
$$

## Finite reconstruction and necessary equations

The following recurrence also defines the rows intrinsically on smooth
real $k>0,\tau,s$ on any open arclength set with common real profile
constants. In L supply smooth functions $f_2,f_3,f_4$ there.
Use $z=y+sx$ and write all polynomials in $x,z$, including $H$ by
substituting $y=z-sx$ in $H_2+\cdots+H_5$. In this paragraph partial
derivatives hold the other new variables fixed. Brackets $[\,]_i$
mean homogeneous part of total degree $i$.

Use $F^{-1}$ through degree four. In the two source equations above
use $a=1-(2I+P)H+A_1 H^2/2$, $a'=-2I-P+A_1 H$ and
$p_d'=P+P_1H$ to the orders needed. Start with $q_0=1,\Lambda_0=I$.
In degrees $i=1,2,3$ take first
$q_i=[-(a-1)q-\Lambda\mathcal EH]_i$, then
$\Lambda_i=[-p_d'/F-q a']_i/(i+2)$. Compute $q_4$ by the first rule.
These give the actual $q,\Lambda$ through degrees four and three.

Write the displacement from $\gamma$ in the ordered basis
$(\mathbf N/k,k\mathbf L,\mathbf T)$ as $U=(n,v,w)$.
Use metric $\operatorname{diag}(1/K,K,1)$ and the ordinary determinant.
Start with $U=(x,z,0)$. For a current polynomial $U$ set
$$
\begin{aligned}
 \mathcal D&=qD-H_z\partial_x+(H_x+q(Ds)x)\partial_z,\\
 W&=\mathcal DU+q(-L_0 n-K\tau v+Kw,\ L_0 v+\tau n/K,\ 1-n),\\
 (E_1,E_2)&=(W\cdot U_x,W\cdot U_z)-(\Lambda/F)(-z,x),\\
 R_m&=[\partial_x E_2-\partial_z E_1]_{m-1},\qquad
 R_{mi}=[x^{m-1-i}z^i]R_m .
\end{aligned}
$$
At $m=2,3,4$ add the following terms in sequence, recomputing the
expressions after each addition,
$$
 \Delta w=-[xE_1+zE_2]_m/m,\qquad
 \Delta n=[W\cdot W-1/F]_m/2,\qquad
 \Delta v=-\int_0^z[\det(U_x,U_z,W)-q/F]_{m-1}(x,t)\,dt .
$$
Use a superscript $0$ for the curl at this stage. Finally add
$f_m x^m$ to $v$. In V take $f_m=R^0_{m1}/(m(m-1)bK)$.
In L retain $f_m$ and require $Df_m=-R^0_{m0}/(mK)$.
Use the **whole** resulting displacement for the next step.

For the physical disk, the functions $k,\tau,s,f_2,f_3,f_4$ are smooth
and $L$-periodic. Each $f_m$ is the actual coefficient of $x^m$ in
$v(l,x,0)$. The cumulative reconstruction gives the actual displacement
through degree four, and every $R_{mi}$ after the addition vanishes
for $2\le m\le4,\ 0\le i<m$.

## Free identities

On smooth data satisfying the tilt equation, for any smooth trial
coefficient $f$ at step $m$, the change from $R_m^0$ is
$$
 mK\big[(Df-(m+1)Xf)x^{m-1}-(m-1)bf x^{m-2}z\big].
$$
For $b=0$ allow arbitrary $h$ and the **entire cubic**, even $j\ne0$.
The second column at degree two is
$$
 R_{21}=4D\big[L_0^2+(\tau-I)^2+K/4\big]
       +K(d_3-2se+s^2j)+j/K .
$$
These identities require no vanishing of the curl rows. The extra
$j$ term will be used after recentering in [15](BinormalSliceRigidity.md).

## Witnesses

Use both [rank-one fillings of 06](PrimitiveRanks.md#witnesses) for
each $p_0$. They admit the stated disks in the original units with
positive sign, $I=1/2$, $P=-1$, $k=1$, $\tau=s=0$. In V the vertical
primitive has $H_{40}=16$. In L the radial primitive has $e=0,H_{04}=1$.
See the [physical checks](../../swarm/X157/controls.txt).
For the separate free identities take $b=0,h=1,k=1,\tau=0,I=1/2$,
$s=1$, $d_3=e=0,j=1$ and $f_m=0$. This tests $R_{21}=2$ before
imposing the extremum and permits a varying trial $f$.
