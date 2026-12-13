# A moving area basis on the disk

**CLAIM, with exact internal identities.** I use the [brief](BRIEF.md) and
the hypotheses and normalization of [Q5 §§2,4d](../../rounds/R22/strategy/REVIEW.md#L30).
In particular the action is smooth and free, the axis has unit strength
and positive curvature, the primitive and profiles on the disk are smooth,
and the magnetic covector has invariant jets along the axis. These facts
suffice here even if the remaining one-variable minimum is flat. The
Boozer strength assumption includes the closed-line leaves. There is no
hypothesis that the current is a profile throughout a tube.

Use S6's $x=|B|-1$, $F=(1+x)^2$, $H=(\Psi-\Psi_0)/A_0$,
$a=A/A_0$, and $l$ the unit-speed axial variable extended to the tube
as in [the disk reduction](../../rounds/R22/strategy/strategy.tex#L926).
In particular $a(0)=1$. Work in Taylor series with smooth coefficients
in $l$. Let $C=2I$ be the central disk curl of the magnetic covector,
$P=p_H(0)$, so $a_H(0)=-2I-P$. For the angular and area gauges in S6,
$$
 \beta=\Lambda(-y\,dx+x\,dy),\quad
 aq=1-\Lambda(x H_x+y H_y),\quad
 (2+x\partial_x+y\partial_y)\Lambda=-p_H/F-qa_H .
$$
Here $\beta$ is the disk part of $B^\flat$ and $Y=B/F$ is
$q\partial_l-H_y\partial_x+H_x\partial_y$.
Write $K=k^2$ for the **square of the curvature** from here on, with
$k>0$. The vector field generating the action will no longer be denoted by $K$.
Write $D=d/dl$, $L_0=D\log k$, $s=\sigma_d$ for S6's tilt and
$\tau$ for torsion.

Diagonalize $H_2=(h x^2+b y^2)/2$ as in S6 and put
$$
 H_3=(a_3x^3+3d_3x^2y+3e xy^2+j y^3)/6,\qquad
 H_m=\sum_{i=0}^m H_{m-i,i}x^{m-i}y^i \quad(m\ge4).
$$
In the binormal kernel case $b=j=0$, $h\ne0$. In the transverse
kernel case $h=a_3=0$, $b\ne0$. The vanished cubic is forced by
the extremum on the kernel. A reflection of Euclidean space, with
the magnetic field and generator pushed forward, negates the primitive
and reverses the binormal coordinate. The force equation is unchanged
because the two orientation signs cancel. A spatial dilation of factor
$\lambda>0$ keeps strength fixed at corresponding points, scales $l,A_0$
by $\lambda$, $\Psi,y$ by $\lambda^2$, and $H$ by $\lambda$.
Thus we can normalize $b=1$ in the transverse case and $h=1$ in
the binormal case whenever needed.

## The recurrence

Use the sheared variable $z=y+s(l)x$ and
$$
 X=-bs,\qquad p=L_0+X,\qquad T=\tau-I+b/K .
$$
Here $p$ denotes a scalar jet. Pressure appears only via its profile
derivatives. The Riccati and curvature equations become
$$
 DK=2K(p-X),\qquad Ds=-h-bs^2-2T/K+b/K^2,
 \qquad DX=X^2+bh+2bT/K-b^2/K^2.                 \tag{1}
$$
An embedding is $\gamma(l)+(N/k)n+k\mathbf L v+\mathbf T w$
in the unit Frenet frame $(N,\mathbf L,\mathbf T)$, where
$(n,v,w)=(x,z,0)+O_2$. In the area basis $(N/k,k\mathbf L,\mathbf T)$
the metric matrix is $\mathrm{diag}(1/K,K,1)$ and the oriented
volume determinant is one. Define $U=(n,v,w)$ and write $W$ for the
physical $Y$ in this basis. In the new coordinates
$$
 \mathcal D=qD-H_z\partial_x+(H_x+q(Ds)x)\partial_z,
 \qquad H=H(x,z-sx).
$$
Each $D$ in this expression holds $x,z$ fixed. In particular the $H_x$
on the right holds $z$ fixed. Differentiation of the frame gives
$$
 W=\mathcal D U+q(-L_0n-K\tau v+Kw,\ L_0v+\tau n/K,\ 1-n).
$$
At degree one $W_1=(-p x-K(I+T)z,\ p z+(I-T)x/K,\ -x)$.
This cancellation of the explicit tilt from $W_1$ is the reason to
use this basis.

The norm is $W\cdot W=1/F$. The area equation can be written
$\det(U_x,U_z,W)=q/F$ since disk terms in the third column drop
out. The disk pair has residual
$$
 (E_1,E_2)=(W\cdot U_x,W\cdot U_z)-(\Lambda/F)(-z,x).
$$
For degree $m\ge2$ set $U_m$ initially zero. Take $w_m$ equal to
$-[x E_1+z E_2]_m/m$, reinsert it, then $n_m$ equal to the
degree-$m$ norm residual divided by two. Reinsert both and fix $v_m$
by the $z$ primitive of minus the degree-$(m-1)$ area residual plus
$f_m x^m$. These steps have the stated coefficients by the constant
terms $W_0=(0,0,1)$ and $U_1=(x,z,0)$. The degree-$(m-1)$ curl
$$
 R_m=[\partial_x E_2-\partial_z E_1]_{m-1}
$$
does not involve $U_{m+1}$ since its contribution is a gradient.
The $f_m$ contribution is
$$
 m K\left[(D f_m-(m+1)X f_m)x^{m-1}
              -(m-1)b f_m x^{m-2}z\right].
$$
Indeed the change in $W_m$ has binormal coefficient
$(D f_m+(L_0-mX) f_m)x^m-m b f_m x^{m-1}z$,
and one also subtracts $p m f_m x^{m-1}$ inside the binormal metric
factor $K$. In the transverse case solve the second coefficient
algebraically. In the binormal case solve the first for $Df_m$ and
retain $f_m$ at later orders. Periodicity of the true coefficients
is necessary. All remaining coefficients must vanish. This is a
necessity calculation, so it does not claim that finite solutions
extend.

[disk.py](disk.py) implements these formulas by exact Laurent arithmetic
with $r=1/K$, *ordinary* homogeneous coefficients and jets
$p_i=D^ip,t_i=D^iT$. The disk polynomials through degree $m+1$ are
included when taking one derivative to degree $m$. At every step it
checks the radial pairing, norm, area and solved curl coefficient.
In the code `L` denotes the binormal kernel and `V` the transverse kernel.

### Check in a fixed disk coordinate

[geometry.py](geometry.py) checks both sets of output polynomials
in a different representation, including the extra $j$ term in
the recentered calculation of [constant.md](constant.md). It
pulls the candidate displacements back to $z=y+s x$ and converts
them to the orthonormal frame $(\mathbf T,N,\mathbf L)$ with
actual $k,1/k$. Write $\mathcal X$ for the embedding there. It
uses the Frenet derivative at fixed $x,y$, the original S6 tilt
equation and
$$
 W=q\mathcal X_l-H_y\mathcal X_x+H_x\mathcal X_y .
$$
It verifies the two source equations by multiplication, then
$F|W|^2=F\det(\mathcal X_l,\mathcal X_x,\mathcal X_y)=1$ and
$W\cdot(x\mathcal X_x+y\mathcal X_y)=0$. Finally for
$R=\sum R_m(x,y+sx)$ the direct check is
$$
 F^2(W_x\cdot\mathcal X_y-W_y\cdot\mathcal X_x-R)
 -F(2+x\partial_x+y\partial_y)\Lambda+2x(1+x)\Lambda=0 .
$$
At truncation degree $n=4$ (two with the extra cubic) the source,
norm and radial tests use all degrees through $n$, the determinant
and curl through $n-1$. The potential is kept through $n+1$.
Only the terminal solves are imposed, so the equality checks the
entire residuals on free jets, with no lower-row identities used.
This is an internal check using the same candidates for the solves.
See [geometry.txt](geometry.txt).

### Physical controls

[controls.py](controls.py) starts instead with the two cylindrical
solutions of [S6](../../rounds/R22/strategy/strategy.tex#L972).
For each unit circle it checks the Grad–Shafranov equation through
degree four and then solves successively for $R=R(x,Z)$ by
$$
 (1+x)^2R^2=1+\Psi_R^2+\Psi_Z^2 ,
 \qquad y(x,Z)=-\int_0^Z(1+x)^2R R_x\,dZ .
$$
Here $Z$ denotes physical height. The sign in the area integral
comes from the order $R,\phi,Z$ of the cylindrical volume form.
On inverting for $Z=Z(x,y)$ the radial gauge is $l=\phi+f$ where
$$
 R\,\mathcal E f=\Psi_Z\mathcal E R-\Psi_R\mathcal E Z,\qquad
 \mathcal E=x\partial_x+y\partial_y,\qquad f(0)=0 .
$$
This follows from the covector
$d\phi+(\Psi_Z\,dR-\Psi_R\,dZ)/R$.
Thus in the frame at $l$ the actual displacements are
$(1-R\cos f,Z,-R\sin f)$, with $s=0$. The test retains degree six
in the potential for the second derivatives, five for the disk
potential and four for displacements. It repeats the comparison
after reflection in $Z$ and dilation by two, using the transformations
above and the new frame scale. For both orientations the displacements
match through degree four, all $R_m$ vanish to that order and the
binormal derivative conditions hold with zero constants by
$Z(x,0)=0$. See [controls.txt](controls.txt). These are exact
examples checking conventions. The general argument uses the free
identities.

## Transverse kernel and the comparison with X151

Normalize $b=1$. Then $DX=X^2+2T/K-K^{-2}$, and $G=p^2+T^2$.
The following definition of the four necessary equations uses the
[free polynomials of X151](../X151/pole_edges.md) for economy. We
prove the match to the present disk separately. There is no assumption
that a nilpotent equilibrium is deformable to a definite one.

Use $D^i p=P_i$, $D^i T=T_i$ in the code for X151 and its variable
$x=X$. Give $k,X,I_2$ weight one, $\nu$ weight three, $P_i,T_i$
weight $1+i$, inverse variables the opposite weights, and
$$
 [b_{20},b_{11},c_{30},c_{21},c_{12},I_4,\mathrm{pp},e_{31},e_{22},e_{13}]
   =[0,2,0,2,4,5,4,2,4,6].
$$
Set $b_{02}=c_{03}=j_2=0$. After extracting a weight set
$\nu=1$. All the constants here have a new meaning. In particular
$I_2=I$, $\mathrm{pp}=P$, $b_{20}=e/4$, $b_{11}=j/3$.
Use
$$
 d=2-4b_{20},\qquad B_*=b_{11},\qquad
 D_4=H_{40}-d_3^2/8,\qquad E_P=P(3-2b_{20})/4.
$$
The sign $D_4\ge0$ follows by completing the square in $y$ to
fourth order on the minimizing branch. This constant is called
`j4` in the code. $D_4=0$ is allowed throughout. For
$Q,C,M,N$ from [X151](../X151/row_lifts.py), use these four equations
$$
 [Q]_4=0,\quad [C]_5=0,\quad
 [M]_4+6K D_4+2E_P=0,\quad
 [N]_7-12K^2 X D_4/5-2K(X+2p) E_P/5=0.             \tag{2}
$$
From now on $Q,C,M,N$ stand for these **corrected** expressions in
this lane. [vrows.py](vrows.py) generates them. Other active constants
are specified by the substitution table in
[vcheck.txt](vcheck.txt), with $P_1,A_1$ there the second derivatives
of the pressure and pairing profiles, and $d$ in that table $d_3$.

Here is a fully polynomial certificate for (2). [vcheck.py](vcheck.py)
uses the old unreduced rows $Q_2,C_{32},Q_3,C_{43}$ in weights
$4,5,4,7$ with corrections respectively $0,0,6K D_4+E_P$ and
$4K^2(X-2p)D_4/5-4KX E_P/15$. It checks that the old explicit
differential multipliers, extracted in weight equal to the target
weight minus the weight of the differentiated equation, give exactly
(2) by multiplication under (1). This check accounts for the
inhomogeneous terms. Write $W_*= [z^2]R_3/4$, $Z_*=[x^2]R_3/2$.
Directly on unrestricted jets it checks
$$
 Q=[x]R_2/3,\qquad
 W_*=C_{32}-KX DQ/4+(KX^2+K^{-1})Q/2 .
$$
The difference of $Z_*+(2/K^2-4T/K)W_*$ and
$Q_3+2X(D C_{32}-2p C_{32})$ is a combination of $Q,DQ,D^2Q$
with the three coefficients printed in the transcript. Finally the
difference of $[z^3]R_4/5$ and $C_{43}$ reduces to zero by subtraction
of polynomial multiples of $D^iQ$ for $0\le i\le4$, $D^i C$ for
$0\le i\le2$ and $D^i M$ for $0\le i\le1$. The multipliers are
extracted by descending jet index, using exact divisions of polynomials
in independent variables and checking the zero remainder of the entire
identity. No state nonvanishing guard is imposed by such divisions.

Reproduce from the repository root with

~~~sh
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/disk.py
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/geometry.py
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/controls.py
SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X157 swarm/X157/vcheck.py
~~~

See also [disk.txt](disk.txt) and [vcheck.txt](vcheck.txt). All checks
use rational arithmetic. The symbolic comparison is internal.
