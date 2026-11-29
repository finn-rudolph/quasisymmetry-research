# (AX_p) at finite stages

*Motivation (one sentence, not part of the statement):* (AX_p) is a finite statement about the Taylor coefficients of
stellarator-symmetric, quasisymmetric magnetohydrostatic equilibria with pressure at a point where the magnetic axis
crosses the symmetry line, written through the magnetic field, a flux function and two profile functions.

Everything is real unless it is said to be complex.

## 1. Conventions and notation

- $\mathbb R^3$ carries Cartesian coordinates $(x,y,z)$ with unit vectors $e_x,e_y,e_z$, the Euclidean inner product
  $a\cdot b$ and the cross product of the standard orientation, $e_x\times e_y=e_z$.
- $\ell=\{y=z=0\}$ is the $x$-axis, and $\sigma(x,y,z)=(x,-y,-z)$ is the rotation by $\pi$ about $\ell$ (a linear
  map with $\sigma^2=\mathrm{id}$).
- $\nabla f$ is the gradient. For a vector field $v=(v_x,v_y,v_z)$: $\operatorname{div}v=\partial_xv_x+\partial_yv_y+\partial_zv_z$,
  $\operatorname{curl}v=(\partial_yv_z-\partial_zv_y,\ \partial_zv_x-\partial_xv_z,\ \partial_xv_y-\partial_yv_x)$;
  the strain of $v$ is the symmetric matrix $S_v$ with entries $S_{v,ij}=\frac12(\partial_jv_i+\partial_iv_j)$
  ($i,j\in\{x,y,z\}$), with bilinear form $S_v(a,b)=a\cdot S_v\,b$. The Lie bracket is $[u,B]=(u\cdot\nabla)B-(B\cdot\nabla)u$.
- A polynomial $f\in\mathbb R[x,y,z]$ is *even* if $f(x,-y,-z)=f(x,y,z)$ and *odd* if $f(x,-y,-z)=-f(x,y,z)$.
  "Degree" means total degree.
- For a real or complex function $f$ of one real variable, analytic near $0$, the Taylor coefficients at $0$ are the
  numbers $f_j$ with $f(x)=\sum_{j\ge0}f_j\,x^j$ (so $f_j=f^{(j)}(0)/j!$).

## 2. Setting

These definitions describe the objects to which (AX_p) refers. The statement itself (Sections 3 to 5) concerns
polynomials.

- **The equations.** On an open set $V\subset\mathbb R^3$: a vector field $B$ and a function $\psi$ on $V$, and
  functions $P,l$ on an open interval containing $\psi(V)$, all real-analytic, with $F=|B|^2>0$ on $V$. Put
  $$u=\frac{B+\nabla\psi\times B}{F}.$$
  The equations are
  $$\operatorname{curl}B=-P(\psi)\,u-l(\psi)\,B,\qquad \operatorname{div}B=0,\qquad B\cdot\nabla\psi=0. \tag{S}$$
  On every solution $u\cdot B=1$, $B\times u=\nabla\psi$, and $(\operatorname{curl}B)\times B=\nabla p$ with
  $p=\Pi\circ\psi$ for a primitive $\Pi$ of $P$ (force balance with pressure $p$). Where moreover $P(\psi)\ne0$:
  $\operatorname{div}u=0$ and $[u,B]=0$ ($u$ is a quasisymmetry of $B$), and $u\cdot\nabla F=0$.
- **Stellarator symmetry.** $\sigma(V)=V$, $\ \psi\circ\sigma=\psi$, and $\sigma_*B=-B$, that is
  $B(\sigma(q))=-\sigma\big(B(q)\big)$ for $q\in V$. The line $\ell$ is the symmetry line.
- **Axis-type point.** A point of $\ell\cap V$ at which $\nabla\psi=0$ (equivalently, at which $u$ is parallel to $B$).

## 3. Jets and their conditions

Throughout, $L\ge5$ is an integer.

**3.1 The space $V_L$.** $V_L$ is the set of tuples $(B,\psi,P,l)$ where

- $B=(B_x,B_y,B_z)$ with $B_x,B_y,B_z\in\mathbb R[x,y,z]$ of degree at most $L-1$, $B_x$ odd, $B_y$ and $B_z$ even;
- $\psi\in\mathbb R[x,y,z]$ of degree at most $L-1$, even;
- $P,l\in\mathbb R[t]$, polynomials in one variable of degree at most $L$.

It is a finite-dimensional real vector space; the parity conditions are stellarator symmetry, so it is built into every
jet below.

**3.2 Residuals.** For $(B,\psi,P,l)\in V_L$ define the polynomials and polynomial vector fields
$$
F=B\cdot B,\qquad G=B+\nabla\psi\times B,
$$
$$
R_1=F\,\operatorname{curl}B+P(\psi)\,G+l(\psi)\,F\,B,\qquad R_2=\operatorname{div}B,\qquad R_3=B\cdot\nabla\psi,\qquad
R_4=G\cdot\nabla F .
$$
Here $P(\psi)$ and $l(\psi)$ are the compositions, polynomials in $(x,y,z)$. Where $F\ne0$, $G=F\,u$ with $u$ as in
Section 2, $R_1=0$ is the first equation of (S) multiplied by $F$, and $R_4=F\,u\cdot\nabla F$.

**3.3 Conditions of stage $\le L$.** The coefficient of a monomial $x^ay^bz^c$ in any of the polynomials $R_{1,x}$,
$R_{1,y}$, $R_{1,z}$ (the components of $R_1$), $R_2$, $R_3$, $R_4$ is a *condition of stage $a+b+c+2$*. The
*conditions of stage $\le L$* are all these coefficients of total degree at most $L-2$. They all vanish if and only if
$$R_1,\ R_2,\ R_3,\ R_4\;=\;O(|q|^{L-1})\qquad(q\to0).$$
Each condition is a polynomial in the coefficients of $B$, $\psi$, $P$ and $l$.

## 4. Jets in normal form at an axis-type point

**4.1 Normal form.** $(B,\psi,P,l)\in V_L$ is *in normal form at an axis-type point* (the point is the origin
$0\in\ell$) if

- (N1) $B(0)=e_y$ (the condition $B_x(0)=0$ holds for every element of $V_L$);
- (N2) $\partial_xB_y(0)=1$; given (N1) this says $\partial_x|B|(0)=1$;
- (N3) $\psi(0)=0$ and $\partial_x\psi(0)=0$. Since $\psi$ is even, $\partial_y\psi(0)=\partial_z\psi(0)=0$ always,
  so (N3) says $\psi(0)=0$ and $\nabla\psi(0)=0$ (the axis-type condition; then $u(0)=e_y$ is parallel to $B(0)$).

Placing the point at the origin and imposing (N1), (N2) and $\psi(0)=0$ are normalisations: they fix the position on
$\ell$, the rotation about $\ell$, the scale of $B$, the unit of length (with $P$, $l$ changed accordingly) and the
additive constant of $\psi$. $\nabla\psi(0)=0$ is a condition.

**4.2 Line quantities.** Let $(B,\psi,P,l)\in V_L$ be in normal form. Then $F(0)=1$, so
$u=G/F$ is a vector field with rational components, analytic near $0$. Put
$$
c(t)=\exp\Big(\int_0^t l(\tau)\,d\tau\Big),\qquad v=c(\psi)\,u .
$$
For real $x$ near $0$ define, with all fields evaluated at the point $(x,0,0)$ of $\ell$,
$$
s(x)=S_u\big(e_x,\;B\times e_x\big)=B_z\,S_{u,xy}-B_y\,S_{u,xz},\qquad
m(x)=v_y+i\,v_z=c\big(\psi(x,0,0)\big)\,\big(u_y+i\,u_z\big)\in\mathbb C .
$$
($s$ is $|B|$ times the off-diagonal entry of the strain of $u$ between the direction $e_x$ of $\ell$ and the unit
vector $(B/|B|)\times e_x$.) Both are analytic near $0$. Their Taylor coefficients at $0$ are denoted
$$
s(x)=\sum_{j\ge0}s_j\,x^j,\qquad m(x)=\sum_{j\ge0}n_j\,x^j,\quad n_j=\mathrm{nr}_j+i\,\mathrm{ni}_j\ (\mathrm{nr}_j,\mathrm{ni}_j\in\mathbb R).
$$
Explicitly, $s_0=-\tfrac12\big(\partial_zu_x+\partial_xu_z\big)(0)$, $s_1=s'(0)$, $n_0=m(0)=1$, $n_2=\tfrac12m''(0)$ and
$n_3=\tfrac16m'''(0)$. "$n_2=0$" means $\mathrm{nr}_2=\mathrm{ni}_2=0$, and likewise for $n_3$.

**4.3 Parameters.** For $(B,\psi,P,l)\in V_L$ in normal form, its parameters are
$(h_0,g_0,s_0,p_0,l_0)\in\mathbb R^5$:
$$
h_0=-\,\partial_xB_z(0)\quad\big(\text{so that } \partial_xB(0)=e_y-h_0\,e_z \text{ by (N2)}\big),\qquad
g_0=-2\,\partial_z^2\psi(0),\qquad
s_0=s(0)\ \text{ as in 4.2},\qquad
p_0=P(0),\qquad l_0=l(0).
$$
Further put $\hat h=h_0+\tfrac12(p_0+l_0)$.

*Remark (why $L\ge5$).* $u$ involves the first derivatives of $\psi$ and no derivatives of $B$, so (N1) to (N3), the
parameters and the numbers $s_1$, $n_2$, $n_3$ are determined by the coefficients of $B$ of degree at most $3$, of
$\psi$ of degree at most $4$ and the constant terms of $P$, $l$. For $L\ge5$ they are therefore functions on $V_L$.

**4.4 Stage-$L$ jets.** For $(h_0,g_0,s_0,p_0,l_0)\in\mathbb R^5$ let
$$
J_L(h_0,g_0,s_0,p_0,l_0)=\Big\{(B,\psi,P,l)\in V_L:\ \text{(N1)--(N3) hold, the parameters are }(h_0,g_0,s_0,p_0,l_0),
\text{ and all conditions of stage}\le L\text{ vanish}\Big\}.
$$
Its elements are the (real) *stage-$L$ jets over $(h_0,g_0,s_0,p_0,l_0)$*. Everything in this definition depends only
on the coefficients of $B$ and $\psi$ of degree at most $L-1$ and of $P$ and $l$ of degree at most $L$, so
$J_L(h_0,g_0,s_0,p_0,l_0)$ may equally be regarded as a set of jets at $0$ (Taylor polynomials of these degrees) of
real-analytic $B,\psi$ near $0$ with the parities of 3.1 and real-analytic $P,l$ near $0$.

## 5. The statement

**(AX_p) at finite stages** is the conjunction of the three parts below. In each part the stage $L$ may depend on the
part and on the parameter point; no bound on $L$ is asserted. Only real parameters and real jets occur, and
$\hat h=h_0+\frac12(p_0+l_0)$.

- **(i)** For every $(h_0,g_0,s_0,p_0,l_0)\in\mathbb R^5$ with
  $$s_0\ne0,\qquad p_0\ne0,\qquad g_0\,\big(g_0-4\hat h+4s_0\big)>0$$
  there is an integer $L\ge5$ such that
  $$J_L(h_0,g_0,s_0,p_0,l_0)=\varnothing .$$
- **(ii-a)** For every $(h_0,g_0,p_0,l_0)\in\mathbb R^4$ with $p_0\ne0$ and $g_0\,\big(g_0-4\hat h\big)>0$ there is an
  integer $L\ge5$ such that every element of $J_L(h_0,g_0,0,p_0,l_0)$ has
  $$n_2=0 .$$
- **(ii-b)** For every $(h_0,g_0,p_0,l_0)\in\mathbb R^4$ with $p_0\ne0$ and $g_0\,\big(g_0-4\hat h\big)>0$ there is an
  integer $L\ge5$ such that every element of $J_L(h_0,g_0,0,p_0,l_0)$ with $n_2=0$ has
  $$s_1=0\quad\text{and}\quad n_3=0 .$$

Here $n_2$, $n_3$, $s_1$ are the numbers of 4.2 computed from the jet, and $J_L(h_0,g_0,0,p_0,l_0)$ is the set of 4.4
with $s_0=0$. (On every stage-$L$ jet, $\partial_x\partial_z\psi(0)=0$, $\partial_z^2\psi(0)=-\frac12g_0$ and
$\partial_x^2\psi(0)=-\big(\frac12g_0-2\hat h+2s_0\big)$, so the inequalities say that the Hessian of $\psi$ at $0$,
restricted to the plane $y=0$ transverse to $B(0)$, is definite.)
