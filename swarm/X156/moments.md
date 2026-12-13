# Two moments at a smooth zero-Hessian core

**CLAIM, written proof, internally checked.** This derives the system used in
[rigidity.md](rigidity.md). The second direction comes from
[X140 §2](../X140/degenerate.md#2-the-companion-moment-when-the-hessian-vanishes).
I check [the pilot](brief/pilot.md) from the frame and retain **both**
subtraction constants. None of the pilot's current-profile restrictions
or exclusions of quartics are needed.

## Geometric inputs and conventions

Assume the [smooth angular filling](BRIEF.md) with zero normal Hessian
of the primitive. Use the accepted reduction in
[Q5 §§2–3](../../rounds/R22/strategy/REVIEW.md#2-appendix-c-extension-and-slow-phase)
and [S6, lines 895–911](../../rounds/R22/strategy/strategy.tex#L895).
Normalize the constant core strength to one. We use the following inputs.

* The core has positive curvature. The primitive generator $K$ is smooth,
  $A=B\cdot K$ has constant core value $A_0\ne0$, $K|B|=0$ in the tube,
  and $\nabla\Psi=B\times K$. The primitive difference from the core
  starts in degree at least four.
* Put $T=B/|B|$, $f=\log|B|$, $\lambda=(\operatorname{curl} B)\cdot B/|B|^2$,
  $\xi=Tf$. Then $\xi,\nabla p,T\lambda=O_3$. Here $O_j$ denotes a
  smooth quantity vanishing in transverse degrees below $j$. A $T$
  derivative preserves this order and a general derivative costs at most one.
* The transverse linear magnetic return is the identity. This uses the
  smooth free action and $\nabla\Psi=O_3$.

Use the Frenet frame $(T,N,L)$ of the field lines, with $L=T\times N$,
curvature $k$ and torsion $\tau$, in a tube of positive curvature. A prime
is $T$ differentiation, hence arclength differentiation on the core. Put

$$
 w=k^2,\quad \nu=1/w,\quad x=(\log k)',\quad y=\tau-\lambda/2,\quad
 r=x^2+y^2,\quad E=r+w/4,\quad W=N/k,\quad V=kL .
$$

In the notation of the brief $m=-s_c$ and $S=-S_{\rm S6}/2$. In particular

$$
 m'=2\nu y,\qquad
 S=xy'-yx'+(E+r)y,\qquad
 H=2E^2+w^2/16-(x'-2y^2)^2-(y'+2xy)^2 .                 \tag{1}
$$

The periodic $m$ is initially defined on the core only. Extend it smoothly
to form $Z=W-mV$. Only its values and tangential derivatives on the core
will enter.

## Frame and trace

For completeness, here is the frame calculation through the order needed
to differentiate the trace. It also fixes the orientations in
[Q5's Cartesian computation](../../rounds/R22/strategy/review/moments.md).
Equilibrium gives
$\nabla_T T=kN=\nabla f-\xi T+\nabla p/|B|^2$,
$\operatorname{div}T=-\xi$, $T\cdot\operatorname{curl}T=\lambda$.
For $D=N,L$ we have
$\nabla^2 f(D,T)=D\xi-\langle\nabla f,\nabla_D T\rangle
=-k\langle N,\nabla_D T\rangle+O_2$.
The reversed $TN,TL$ entries are $kx,k\tau$ modulo $O_2$ by the
acceleration formula. This gives the first row of the transverse
derivative of $T$. Trace and curl give the second.
With rows and columns in $N,L$ order the matrix is

$$
 \begin{pmatrix}-x&-\tau\\\lambda-\tau&x\end{pmatrix}+O_2 .
$$

Subtracting the rotation of the Frenet basis gives
$a_1'=-x a_1$, $b_1'=-2y a_1+x b_1$ for normal variations.
Thus $u=k a_1$, $v=b_1/k+m u$ are conserved, and identity of the
linear return is precisely the zero integral needed for periodic $m$.

The frame gives $[T,V]=O_2$, $[W,T]=T-2\nu y V+O_2$ and hence
$[Z,T]=T$ on the core. Write $q=\langle\nabla_L N,L\rangle$.
For $D=N,L$ use
$\nabla_D\nabla_T T=\nabla_T\nabla_D T+\nabla_{[D,T]}T$.
The $N$ components and the $L$ component for $D=L$ give, modulo $O_2$,

$$
 Nk=w-x'+x^2+3\tau^2-2\lambda\tau,\qquad
 Lk=-y'-2x\tau,\qquad kq=x'+x^2-\tau^2 .                  \tag{2}
$$

Taking divergence of the acceleration gives
$\Delta f=2r-\lambda^2/2+O_2$, since
$\operatorname{div}(\nabla_T T)=\operatorname{tr}((DT)^2)+T\operatorname{div}T$.
Here $DT$ denotes the Euclidean derivative matrix. In the Cartesian
product rule for $\Delta(Tf)$ the other terms are

$$
 \begin{aligned}
 2DT:\nabla^2 f
 &=2\{wx-xNk+xkq-2yLk\}+O_2=4xx'+4yy'+O_2,\\
 (\Delta T)\cdot\nabla f&=-V\lambda+2wx+O_2.
 \end{aligned}
$$

Indeed $\operatorname{curl}T=\lambda T+T\times\nabla f+O_3$.
In $\Delta T=\nabla\operatorname{div}T-\operatorname{curl}\operatorname{curl}T$
the gradient of $\lambda$ gives $-V\lambda$ upon contraction. The
contraction of $\operatorname{curl}(T\times\nabla f)$ is
$\langle\nabla_{\nabla f}T,\nabla f\rangle-T(|\nabla f|^2)/2=-2wx$
modulo $O_2$. Combining the three terms gives

$$
                   4TE=V\lambda+\Delta\xi+O_2 .           \tag{3}
$$

On the core $\lambda$ is constant. Since
$T(V\lambda)=[T,V]\lambda+V(T\lambda)=O_2$ and
$\Delta\xi=O_1$, periodicity in (3) gives $V\lambda=0$ and $E'=0$
there. The brackets above now make
$\gamma=W\lambda$, $V^2\lambda$ and $ZV\lambda$ constant there.
In fact $T(W\lambda)=-T\lambda+2\nu y V\lambda+W(T\lambda)=0$
on the core. Commuting $T$ past $V$ or $Z$ acting on $V\lambda$
gives zero there, since $[T,Z](V\lambda)=-T(V\lambda)$ on the core
and $V(T(V\lambda)),Z(T(V\lambda))=O_1$.
Applying $V,Z$ to (3) **before** restricting
to the core yields

$$
 4(VE)'=V^2\lambda+V\Delta\xi,\qquad
 4(ZE)'=ZV\lambda+Z\Delta\xi .                            \tag{4}
$$

The $[Z,T]E$ contribution is zero because $TE=0$ there.

## Evaluating the two derivatives of energy

All identities that follow in this section are on the core. Put
$U=\nu Nk$, $D=Lk$, $J=kq$, using (2). Then

$$
 \begin{array}{lll}
 V\log k=D, & Vx=D', & Vy=J'+wx,\\
 W\log k=U, & Wx=U'+x-2\nu yD, &
 Wy=(\nu D)'+\lambda-2\nu yJ-\gamma/2 .
 \end{array}                                               \tag{5}
$$

The middle column follows by the brackets. For the last column
differentiate $\tau=\langle\nabla_T N,L\rangle$. In the $V$ direction
$\nabla_V N=k\tau T+J L$ and $\nabla_V L=-kxT-JN$ give $V\tau=J'+wx$.
For $W$ the $NL$ Hessian symmetry gives
$\langle\nabla_W N,L\rangle=\nu D$. The contributions to $W\tau$
from $\nabla_T\nabla_W N$, $\nabla_{[W,T]}N$ and $\nabla_W L$ are
$(\nu D)'$, $\tau-2\nu y J$ and $\lambda-\tau$, respectively.

Set $C=\lambda-\gamma/2$ and $G=H-\lambda S-\lambda^2 E/2$.
Substitution of (2) and (5) into
$\mathcal D E=2x\mathcal D x+2y\mathcal D y+(w/2)\mathcal D\log k$
for $\mathcal D=V,W$ gives

$$
 VE=-2S',\qquad
 WE=7E/2-3\lambda^2/8-2\nu G+2Cy.                         \tag{6}
$$

One can expand this with $w'=2wx$ and $\lambda'=0$ alone. The terms
to add on the right before using $E'=E''=0$ are $(4y-\lambda)E'$
and $\nu(4xE'-E'')$, respectively. In particular if

$$
             \mathcal T=\nu G-C y-mS',
$$

then $4(ZE)'=-8\mathcal T'$ and $4(VE)'=-8S''$. These formulas are
regular at $r=0$.

## The quartic and the two constants

Write the actual homogeneous degree-four term of $\Psi-\Psi_0$ as
$Q=a_4u^4+4b_4u^3v+6c_4u^2v^2+4d_4uv^3+e_4v^4$.
The coefficients are constant since $B\Psi=0$ and the lower terms
vanish. In particular this includes $Q=0$ at a higher-order or flat
core. Since $|B|^2 K=A B+\nabla\Psi\times B$, the identity $Kf=0$
gives $A\xi=-(T\times\nabla f)\Psi$, so
$\xi_3=-\partial_v Q/A_0$. In transverse degree one of $\Delta\xi$
only the normal second derivatives of $\xi_3$ contribute. At the
core $V,Z$ act on linear forms by $\partial_v,\partial_u$. Hence

$$
 \begin{aligned}
 \Delta_\perp &= w\big(\partial_{uu}+2m\partial_{uv}
                             +(m^2+\nu^2)\partial_{vv}\big),\\
 V\Delta\xi &=-24w\{c_4+2d_4m+e_4(m^2+\nu^2)\}/A_0,\\
 Z\Delta\xi &=-24w\{b_4+2c_4m+d_4(m^2+\nu^2)\}/A_0 .
 \end{aligned}                                               \tag{7}
$$

In particular $\partial_{uuvv}(6c_4u^2v^2)=24c_4$. Use

$$
 (p_0,p_1,p_2,p_3)=\frac3{A_0}(b_4,c_4,d_4,e_4),\qquad
 \alpha=V^2\lambda/8,\qquad \beta=ZV\lambda/8 .
$$

Equations (4), (6) and (7) yield

$$
 \boxed{\begin{aligned}
 S''&=w\{p_1+2p_2m+p_3(m^2+\nu^2)\}-\alpha,\\
 \mathcal T'&=w\{p_0+2p_1m+p_2(m^2+\nu^2)\}-\beta .
 \end{aligned}}                                              \tag{8}
$$

Periodicity makes the two constants the respective arclength means
of the terms preceding them. The proof in [rigidity.md](rigidity.md)
allows arbitrary real $\alpha,\beta,\lambda,C$.

## Rotational controls for both signs

In [X154 (87)](../X154/finite_control.md) take exponent two, the
unit core, $K=\partial_\phi$, $A=1$, $v_*=a_1^2+b_1^2+O_3$,
$p=p_0-(32/3)v_*^3$ and $\Psi=\epsilon v_*^2$ for $\epsilon=\pm1$.
Here $p_0$ denotes the axial pressure only. Choosing the minus sign
reverses the poloidal field and the purely azimuthal current, keeping
the force, strength and rotational symmetry unchanged. The same
rotational Boozer condition holds. Now $w=A_0=1$, $m$ is an
arbitrary constant and

$$
 Q=\epsilon\{u^2+(v-mu)^2\}^2,\quad
 \operatorname{curl}B=16\epsilon v_* K,\quad
 \lambda=16\epsilon (a_1^2+b_1^2)+O_3 .
$$

Thus $V^2\lambda=32\epsilon$, $ZV\lambda=-32m\epsilon$ and
$(\alpha,\beta)=(4\epsilon,-4m\epsilon)$. These cancel exactly the
two trace terms in (8). Even both subtractions at once can be nonzero.
[The check](check_geometry.py) uses the cylindrical curl for these jets.
