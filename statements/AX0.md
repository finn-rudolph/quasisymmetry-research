# (AX0) at finite stages

*Motivation (one sentence, not part of the statement):* (AX0) is a finite statement about the Taylor coefficients of
stellarator-symmetric, quasisymmetric vacuum magnetic fields at a point where the magnetic axis crosses the symmetry
line and the function $W$ below has a simple zero along that line.

Everything is real.

## 1. Conventions and notation

- $\mathbb R^3$ carries Cartesian coordinates $(x,y,z)$ with unit vectors $e_x,e_y,e_z$, the Euclidean inner product
  $a\cdot b$ and the cross product of the standard orientation, $e_x\times e_y=e_z$. For vectors $a,b,c$:
  $\det(a,b,c)=a\cdot(b\times c)$.
- $\ell=\{y=z=0\}$ is the $x$-axis, and $\sigma(x,y,z)=(x,-y,-z)$ is the rotation by $\pi$ about $\ell$ (a linear
  map with $\sigma^2=\mathrm{id}$).
- $\nabla f$ is the gradient, $\Delta=\partial_x^2+\partial_y^2+\partial_z^2$ the Laplacian. For a vector field
  $v=(v_x,v_y,v_z)$: $\operatorname{div}v=\partial_xv_x+\partial_yv_y+\partial_zv_z$; $Dv$ is the Jacobian matrix,
  $(Dv)_{ij}=\partial_j v_i$ for $i,j\in\{x,y,z\}$; the strain of $v$ is the symmetric matrix
  $S_v=\frac12\,(Dv+Dv^{\mathsf T})$, with entries $S_{v,ij}=\frac12(\partial_j v_i+\partial_i v_j)$ and bilinear form
  $S_v(a,b)=a\cdot S_v\,b$. The Lie bracket is $[u,B]=(u\cdot\nabla)B-(B\cdot\nabla)u$, that is
  $[u,B]_i=\sum_{j}\big(u_j\,\partial_jB_i-B_j\,\partial_ju_i\big)$.
- For a polynomial $f\in\mathbb R[x,y,z]$ and an integer $d\ge0$, $[f]_d$ is the homogeneous part of $f$ of degree $d$
  (for a polynomial vector field: componentwise). For a polynomial $f$, "$f=O(|p|^k)$" means $[f]_d=0$ for every
  $d<k$.
- Derivatives at $0$, such as $\partial_x\partial_y\chi(0)$, are derivatives of the polynomial in question. For a
  polynomial $\varphi$ in one real variable $x$, $\varphi',\varphi'',\varphi'''$ are its derivatives.

## 2. Setting

These definitions describe the objects to which (AX0) refers. The statement itself (Sections 3 to 5) concerns pairs of
polynomials.

- **Vacuum magnetic field.** On an open set $V\subset\mathbb R^3$, a vacuum magnetic field is $B=\nabla\chi$ with
  $\chi:V\to\mathbb R$ real-analytic and $\Delta\chi=0$; thus $\nabla\cdot B=0$ and $\nabla\times B=0$.
- **Quasisymmetry** (in the form used here). A vector field $u$ on $V$ with
  $$\operatorname{div}u=0,\qquad [u,B]=0,\qquad u\cdot B=1 .$$
- **Stellarator symmetry.** $\sigma(V)=V$, $\ \chi\circ\sigma=-\chi$, and $\sigma_*u=-u$, that is
  $u(\sigma(p))=-\sigma\big(u(p)\big)$ for $p\in V$. The line $\ell$ is the symmetry line.
- **Axis-type point.** A point of $\ell\cap V$ at which $u$ is parallel to $B$.
- **The function $W$.** $W=\det(\nabla F,\nabla G,B)$ with $F=|B|^2$ and $G=B\cdot\nabla F$. (AX0) concerns
  axis-type points at which $W$, restricted to $\ell$, has a simple zero. Because $W$ vanishes there, $u$ is treated
  as an unknown on the same footing as $\chi$: the jets of Section 4 are pairs $(\chi,u)$ of polynomials, modelled on
  the Taylor polynomials of $\chi$ and $u$ at such a point.

## 3. Fields formed from polynomials

For a real polynomial $\chi$ in $(x,y,z)$ define the polynomials and polynomial vector fields

- $B=\nabla\chi$, $\quad F=B\cdot B=|B|^2$, $\quad G=B\cdot\nabla F$;
- $W=\det(\nabla F,\nabla G,B)=B\cdot(\nabla F\times\nabla G)$.

For a polynomial vector field $u$, the polynomials $\operatorname{div}u$ and $u\cdot B$, the polynomial vector field
$[u,B]$ and the strain $S_u$ are formed as in Section 1, with $B=\nabla\chi$.

## 4. Jets in normal form

Throughout, $L\ge4$ is an integer.

**4.1 The spaces.** $P_L$ is the set of real polynomials $\chi\in\mathbb R[x,y,z]$ of total degree at most $L$ with
$$\Delta\chi=0\ \ \text{(as a polynomial)},\qquad \chi(x,-y,-z)=-\chi(x,y,z).$$
$V_{L-1}$ is the set of polynomial vector fields $u=(u_x,u_y,u_z)$ whose components are real polynomials in
$(x,y,z)$ of total degree at most $L-1$, with
$$u_x(x,-y,-z)=-u_x(x,y,z),\qquad u_y(x,-y,-z)=u_y(x,y,z),\qquad u_z(x,-y,-z)=u_z(x,y,z)$$
(this is $\sigma_*u=-u$). Both are finite-dimensional real vector spaces; the parity conditions are stellarator
symmetry, so it is built into every jet below. In particular $\chi(0)=0$, $\partial_x\chi(0)=0$, and $u_x(x,0,0)=0$
for all real $x$.

**4.2 Stage-$L$ jets.** A *stage-$L$ jet* is a pair $(\chi,u)\in P_L\times V_{L-1}$ such that, with $B=\nabla\chi$,
$$
[\operatorname{div}u]_d=0\ \text{ and }\ \big[[u,B]\big]_d=0\quad(0\le d\le L-2),\qquad
[u\cdot B-1]_d=0\quad(0\le d\le L-1);
$$
equivalently $\operatorname{div}u=O(|p|^{L-1})$, $[u,B]=O(|p|^{L-1})$ and $u\cdot B-1=O(|p|^{L})$. The homogeneous
parts listed are exactly those that involve no coefficient of $\chi$ of degree $>L$ and no coefficient of $u$ of
degree $>L-1$. Consequently: (a) if $\chi$ and $u$ are real-analytic near $0$ and satisfy the equations and the
symmetry of Section 2 there, then their Taylor polynomials at $0$ ($\chi$ to degree $L$, $u$ to degree $L-1$) form a
stage-$L$ jet, for every $L\ge4$; (b) if $(\chi,u)$ is a stage-$L'$ jet and $L\le L'$, then the truncation ($\chi$ to
degree $L$, $u$ to degree $L-1$) is a stage-$L$ jet.

**4.3 Normal form at an axis-type point where $W$ vanishes.** A stage-$L$ jet $(\chi,u)$ is *in normal form* if

- (N1) $\nabla\chi(0)=e_z$, i.e. $\partial_y\chi(0)=0$ and $\partial_z\chi(0)=1$ (the condition $\partial_x\chi(0)=0$
  holds for every $\chi\in P_L$);
- (N2) $\partial_x\partial_z\chi(0)=1$; given (N1) this says $\partial_x|B|(0)=1$;
- (N3) $u(0)=e_z$; given (N1) and $[u\cdot B-1]_0=0$, this says that $u(0)$ is parallel to $B(0)$ (the axis-type
  condition);
- (N4) $W(0)=0$, with $W$ formed from $\chi$ as in Section 3.

Placing the point at the origin and imposing (N1), (N2) are normalisations (possible where $B\ne0$ and
$\partial_x|B|\ne0$ at the point): they fix the position on $\ell$, the rotation about $\ell$, the scaling
$(\chi,u)\mapsto(\chi/c,\,c\,u)$, and the unit and orientation of length along $\ell$. (N3) and (N4) are conditions.

Explicitly, for a stage-$L$ jet in normal form the second derivatives of $\chi$ and the first derivatives of $u$ at
$0$ all vanish except
$$
\partial_x\partial_y\chi(0)=h,\quad \partial_x\partial_z\chi(0)=1,\qquad
\partial_yu_x(0)=h,\quad \partial_zu_x(0)=1,\quad \partial_xu_y(0)=t,\quad \partial_xu_z(0)=-1,
$$
where $h=\partial_x\partial_y\chi(0)$ and $t=\partial_xu_y(0)$. Indeed, given (N1) to (N3) and the equations of 4.2,
$W(0)=4\big(\partial_x\partial_y\chi(0)-\partial_yu_x(0)\big)$, so (N4) is equivalent to
$\partial_yu_x(0)=\partial_x\partial_y\chi(0)$.

**4.4 Parameters.** For a stage-$L$ jet in normal form, its parameters are $(h,s,g_1)\in\mathbb R^3$:
$$
h=\partial_x\partial_y\chi(0),\qquad
s=S_{u,xy}(0)=\tfrac12\big(\partial_yu_x+\partial_xu_y\big)(0)=\tfrac12(h+t),\qquad
g_1=\partial_x\partial_yG(0),
$$
with $G$ formed from $\chi$ as in Section 3 and $t$ as in 4.3. For every stage-$L$ jet in normal form,
$W(x,0,0)=2g_1\,x+O(x^2)$; so $g_1\ne0$ says that $W$, restricted to $\ell$, has a simple zero at $0$.

**4.5 Stage-$L$ jets over a parameter point.** For $(h,s,g_1)\in\mathbb R^3$ with $g_1\ne0$ let
$$
J_L(h,s,g_1)=\Big\{(\chi,u)\ \text{a stage-}L\text{ jet}:\ (\chi,u)\text{ satisfies (N1)--(N4) and has parameters }
(h,s,g_1)\Big\}.
$$
Its elements are the (real) *stage-$L$ jets over $(h,s,g_1)$*.

*Remark (why $L\ge4$).* (N1) to (N4), the parameters and the numbers $\varsigma(0)$, $\varsigma'(0)$,
$u_\ell''(0)$, $u_\ell'''(0)$ of 4.6 are determined by the coefficients of
$\chi$ of degree at most $4$ and of $u$ of degree at most $3$. For $L\ge4$ they are therefore functions of the
stage-$L$ jet, and by 4.2 (b) truncation maps $J_{L'}(h,s,g_1)$ into $J_L(h,s,g_1)$ whenever $L'\ge L\ge4$.

**4.6 Line quantities.** For a stage-$L$ jet in normal form and real $x$ define, with all fields evaluated at the
point $(x,0,0)$ of $\ell$,
$$
u_\ell(x)=u(x,0,0)\in\mathbb R^3,\qquad
\varsigma(x)=S_u\big(e_x,\;B\times e_x\big)=B_z\,S_{u,xy}-B_y\,S_{u,xz} .
$$
($u_\ell$ has $x$-component $0$ by 4.1; $\varsigma$ is $|B|$ times the off-diagonal entry of the strain of $u$
between the direction $e_x$ of $\ell$ and the unit vector $(B/|B|)\times e_x$.) Both are polynomials in $x$, and
$\varsigma(0)=s$. Explicitly,
$$
\varsigma'(0)=s+\tfrac12\big(\partial_x\partial_yu_x+\partial_x^2u_y\big)(0),\qquad
u_\ell''(0)=\big(0,\ \partial_x^2u_y(0),\ \partial_x^2u_z(0)\big),\qquad
u_\ell'''(0)=\big(0,\ \partial_x^3u_y(0),\ \partial_x^3u_z(0)\big).
$$

## 5. The statement

**(AX0) at finite stages** is the conjunction of the two parts below. In each part the stage $L$ may depend on the
part and on the parameter point; no bound on $L$ is asserted. Only real parameters and real jets occur.

- **(i)** For every $(h,s,g_1)\in\mathbb R^3$ with $s\ne0$ and $g_1\ne0$ there is an integer $L\ge4$ such that
  $$J_L(h,s,g_1)=\varnothing .$$
- **(ii)** For every $(h,g_1)\in\mathbb R^2$ with $g_1\ne0$ there is an integer $L\ge4$ such that every
  $(\chi,u)\in J_L(h,0,g_1)$ has
  $$\varsigma'(0)=0,\qquad u_\ell''(0)=0,\qquad u_\ell'''(0)=0 .$$
  By 4.6 (with $s=0$) these are the five equations
  $\partial_x\partial_yu_x(0)=\partial_x^2u_y(0)=\partial_x^2u_z(0)=\partial_x^3u_y(0)=\partial_x^3u_z(0)=0$.

Here $J_L(h,s,g_1)$ is the set of 4.5, and $\varsigma$, $u_\ell$ are the line quantities of 4.6 computed from
$(\chi,u)$.
