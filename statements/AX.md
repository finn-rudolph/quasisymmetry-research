# (AX) at finite stages

*Motivation (one sentence, not part of the statement):* (AX) is a finite statement about the Taylor coefficients of
stellarator-symmetric, quasisymmetric vacuum magnetic fields at a point where the magnetic axis crosses the symmetry
line, written through the scalar potential of the field alone.

Everything is real unless it is said to be complex.

## 1. Conventions and notation

- $\mathbb R^3$ carries Cartesian coordinates $(x,y,z)$ with unit vectors $e_x,e_y,e_z$, the Euclidean inner product
  $a\cdot b$ and the cross product of the standard orientation, $e_x\times e_y=e_z$. For vectors $a,b,c$:
  $\det(a,b,c)=a\cdot(b\times c)$.
- $\ell=\{y=z=0\}$ is the $x$-axis, and $\sigma(x,y,z)=(x,-y,-z)$ is the rotation by $\pi$ about $\ell$ (a linear
  map with $\sigma^2=\mathrm{id}$).
- $\nabla f$ is the gradient, $\Delta=\partial_x^2+\partial_y^2+\partial_z^2$ the Laplacian. For a vector field
  $v=(v_x,v_y,v_z)$: $Dv$ is the Jacobian matrix, $(Dv)_{ij}=\partial_j v_i$ for $i,j\in\{x,y,z\}$; the strain of $v$
  is the symmetric matrix $S_v=\frac12\,(Dv+Dv^{\mathsf T})$, with entries $S_{v,ij}=\frac12(\partial_j v_i+\partial_i v_j)$
  and bilinear form $S_v(a,b)=a\cdot S_v\,b$. The Lie bracket is $[u,B]=(u\cdot\nabla)B-(B\cdot\nabla)u$.
- For a real or complex function $f$ of one real variable, analytic near $0$, the Taylor coefficients at $0$ are the
  numbers $f_j$ with $f(x)=\sum_{j\ge0}f_j\,x^j$ (so $f_j=f^{(j)}(0)/j!$).

## 2. Setting

These definitions describe the objects to which (AX) refers. The statement itself (Sections 3 to 5) concerns
polynomials $\chi$ and fields formed from $\chi$ alone.

- **Vacuum magnetic field.** On an open set $V\subset\mathbb R^3$, a vacuum magnetic field is $B=\nabla\chi$ with
  $\chi:V\to\mathbb R$ real-analytic and $\Delta\chi=0$; thus $\nabla\cdot B=0$ and $\nabla\times B=0$ (no current;
  force balance $(\nabla\times B)\times B=\nabla p$ holds with constant pressure $p$).
- **Quasisymmetry** (in the form used here). A vector field $u$ on $V$ with
  $$\nabla\cdot u=0,\qquad [u,B]=0,\qquad u\cdot B=1 .$$
- **Stellarator symmetry.** $\sigma(V)=V$, $\ \chi\circ\sigma=-\chi$, and $\sigma_*u=-u$, that is
  $u(\sigma(p))=-\sigma\big(u(p)\big)$ for $p\in V$. The line $\ell$ is the symmetry line.
- **Axis-type point.** A point of $\ell\cap V$ at which $u$ is parallel to $B$.

## 3. Fields formed from a polynomial $\chi$

For a real polynomial $\chi$ in $(x,y,z)$ define the polynomials and polynomial vector fields

- $B=\nabla\chi$, $\quad F=B\cdot B=|B|^2$, $\quad G=B\cdot\nabla F$, $\quad H=B\cdot\nabla G$;
- $N=\nabla F\times\nabla G$;
- $W=B\cdot N=\det(\nabla F,\nabla G,B)$;
- $T=\nabla H\cdot N=\det(\nabla F,\nabla G,\nabla H)$;
- $D=\nabla W\cdot N=\det(\nabla F,\nabla G,\nabla W)$;

and, on the open set $\{W\ne0\}$, the vector field (with rational components)
$$u=\frac{N}{W},\qquad\text{so that } u\cdot B=1 .$$
In Sections 4 and 5, $u$ always denotes this vector field $N/W$ formed from $\chi$.

## 4. Jets in normal form at an axis-type point

Throughout, $L\ge6$ is an integer.

**4.1 The space $P_L$.** $P_L$ is the set of real polynomials $\chi\in\mathbb R[x,y,z]$ of total degree at most $L$
with
$$\Delta\chi=0\ \ \text{(as a polynomial)},\qquad \chi(x,-y,-z)=-\chi(x,y,z).$$
It is a finite-dimensional real vector space; the second condition is stellarator symmetry, so it is built into every
jet below.

**4.2 Normal form at an axis-type point.** $\chi\in P_L$ is *in normal form at an axis-type point* (the point is the
origin $0\in\ell$) if

- (N1) $B(0)=e_y$, i.e. $\partial_y\chi(0)=1$ and $\partial_z\chi(0)=0$ (the condition $\partial_x\chi(0)=0$ holds for
  every $\chi\in P_L$);
- (N2) $\partial_x\partial_y\chi(0)=1$; given (N1) this says $\partial_x|B|(0)=1$;
- (N3) $W(0)\ne0$, so that $u$ is defined near $0$;
- (N4) $u(0)$ is parallel to $B(0)$ (the axis-type condition); by $u\cdot B=1$ and (N1) this means $u(0)=e_y$.

Placing the point at the origin and imposing (N1), (N2) are normalisations: they fix the position on $\ell$, the
rotation about $\ell$, the scale of $\chi$ and the unit of length. (N3) and (N4) are conditions.

**4.3 Line quantities.** Let $\chi$ be in normal form. For real $x$ near $0$ (where $W(x,0,0)\ne0$) define, with all
fields evaluated at the point $(x,0,0)$ of $\ell$,
$$
m(x)=u_y+i\,u_z\in\mathbb C,\qquad
s(x)=S_u\big(e_x,\;B\times e_x\big)=B_z\,S_{u,xy}-B_y\,S_{u,xz} .
$$
($s$ is $|B|$ times the off-diagonal entry of the strain of $u$ between the direction $e_x$ of $\ell$ and the unit
vector $(B/|B|)\times e_x$.) Both are analytic near $0$. Their Taylor coefficients at $0$ are denoted
$$
m(x)=\sum_{j\ge0}n_j\,x^j,\quad n_j=\mathrm{nr}_j+i\,\mathrm{ni}_j\ (\mathrm{nr}_j,\mathrm{ni}_j\in\mathbb R),\qquad
s(x)=\sum_{j\ge0}s_j\,x^j .
$$
Explicitly, $s_0=-\tfrac12\big(\partial_z u_x+\partial_x u_z\big)(0)$, $s_1=s'(0)$,
$n_2=\tfrac12\big(\partial_x^2u_y+i\,\partial_x^2u_z\big)(0)$ and
$n_3=\tfrac16\big(\partial_x^3u_y+i\,\partial_x^3u_z\big)(0)$. "$n_2=0$" means $\mathrm{nr}_2=\mathrm{ni}_2=0$, and
likewise for $n_3$.

**4.4 Parameters.** For $\chi$ in normal form, its parameters are $(h_0,g_0,s_0)\in\mathbb R^3$:
$$
h_0=-\,\partial_x\partial_z\chi(0)\quad\big(\text{so that } \partial_xB(0)=e_y-h_0\,e_z \text{ by (N2)}\big),\qquad
g_0=\tfrac12\,W(0)\ \ (\ne0\text{ by (N3)}),\qquad
s_0=s(0)\ \text{ as in 4.3.}
$$

*Remark (why $L\ge6$).* $u$ involves derivatives of $\chi$ of order at most $3$, so (N1) to (N4), $h_0,g_0,s_0$ and
the numbers $s_1$, $n_2$, $n_3$ are determined by the coefficients of $\chi$ of degree at most $6$ (at most $6$ for
$n_3$, at most $5$ for $s_1$ and $n_2$, at most $4$ for $s_0$). For $L\ge6$ they are therefore functions of the
$L$-jet of $\chi$ at $0$.

**4.5 Conditions of nominal stage $\le L$.** Let $\chi\in P_L$. The coefficient of a monomial $x^ay^bz^c$ in the
polynomial $T$, and the coefficient of $x^ay^bz^c$ in $D$ (Section 3), are *conditions of nominal stage $a+b+c+4$*.
Since $T$ and $D$ are polynomials in the partial derivatives of $\chi$ of order at most $4$, a condition of nominal
stage $w$ is a polynomial in the coefficients of $\chi$ of degree at most $w$. The *conditions of nominal stage
$\le L$* are all coefficients of $T$ and of $D$ of total degree at most $L-4$. They all vanish if and only if
$$T(p)=O(|p|^{L-3})\quad\text{and}\quad D(p)=O(|p|^{L-3})\qquad(p\to0).$$

**4.6 Stage-$L$ jets.** For $(h_0,g_0,s_0)\in\mathbb R^3$ with $g_0\ne0$ let
$$
J_L(h_0,g_0,s_0)=\Big\{\chi\in P_L:\ \chi \text{ satisfies (N1)--(N4), has parameters }(h_0,g_0,s_0),
\text{ and all conditions of nominal stage}\le L\text{ vanish}\Big\}.
$$
Its elements are the (real) *stage-$L$ jets over $(h_0,g_0,s_0)$*. Everything in this definition depends only on the
coefficients of $\chi$ of degree at most $L$, so $J_L(h_0,g_0,s_0)$ may equally be regarded as a set of $L$-jets at
$0$ of real-analytic functions $\chi$ near $0$ with $\Delta\chi=0$ and $\chi\circ\sigma=-\chi$.

## 5. The statement

**(AX) at finite stages** is the conjunction of the three parts below. In each part the stage $L$ may depend on the part
and on the parameter point; no bound on $L$ is asserted. Only real parameters and real jets occur.

- **(i)** For every $(h_0,g_0,s_0)\in\mathbb R^3$ with $g_0\ne0$ and $s_0\ne0$ there is an integer $L\ge6$ such that
  $$J_L(h_0,g_0,s_0)=\varnothing .$$
- **(ii-a)** For every $(h_0,g_0)\in\mathbb R^2$ with $g_0\ne0$ there is an integer $L\ge6$ such that every
  $\chi\in J_L(h_0,g_0,0)$ has
  $$n_2=0 .$$
- **(ii-b)** For every $(h_0,g_0)\in\mathbb R^2$ with $g_0\ne0$ there is an integer $L\ge6$ such that every
  $\chi\in J_L(h_0,g_0,0)$ with $n_2=0$ has
  $$s_1=0\quad\text{and}\quad n_3=0 .$$

Here $n_2$, $n_3$, $s_1$ are the numbers of 4.3 computed from $\chi$, and $J_L(h_0,g_0,0)$ is the set of 4.6 with
$s_0=0$.
