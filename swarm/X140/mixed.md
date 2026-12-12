# The mixed quadratic case

X140, R21. Written derivation, CLAIM pending review. Notation as in
[degenerate.md](degenerate.md) and [constant_energy.md](constant_energy.md).
We retain the nonzero shear $\alpha$ in (19) throughout.

## 1. The only possible quadratic and its sign constraint

At a strict primitive extremum with $\Psi_2=\alpha X^2/2$,
$\alpha\ne0$, a pure $Y^3$ term is impossible. By (18) the quadratic of
$G$ is $A_2X^2+4bXY$. Since $dG=0$ on the axis the matrices $A,C_0,D_0$
in the proof of (14) are unchanged. In particular $\Delta G=8E'$ there,
so $4 E'=w(A_2+4b m)$. If $b=0$, periodicity gives $A_2=0$ and
[the constant-energy exclusion](constant_energy.md) applies. Thus $b\ne0$.
Replace $Y$ by $Y+(A_2/4b)X$. This is still a canonical coordinate and
absorbs the constant into $m$. In the resulting coordinates write
$$
 \begin{aligned}
 \Psi&=\alpha X^2/2+P_0 X^3-bXY^2
       +P_1 X^4+P_2 X^3 Y+2c X^2 Y^2-(2d/3)XY^3-(g/6)Y^4+O(5),\\
 G&=4bXY+A_3 X^3+B_3 X^2 Y+C_3 XY^2+D_3Y^3+O(4)
 \end{aligned}
$$
where $A_3=-2P_2$, $B_3=16b-8c$, $C_3=4d$, $D_3=4g/3$ by (18).
Testing $X=(b/\alpha)Y^2$ shows
$$
                  \alpha g\le -3 b^2<0.                           \tag{29}
$$
In particular $g\ne0$. The equality case is allowed. The energy equation is
$$
                  E'=bwm,\qquad m'=\alpha+2\nu y .                 \tag{30}
$$
The constant $\alpha$ was fixed by the weighted torsion in (19).

## 2. A real system necessary for the mixed case

Here $u_0=\nu=1/w$ is written as $u$ in the equations of this file only.
As before $r=x^2+y^2$, $E=r+w/4$, $p=x'-2y^2$, $q=y'+2xy$,
$S=xq-yp+wy/4$, $H=2E^2+w^2/16-p^2-q^2$. Put
$$
 \begin{gathered}
 k_0=-3A_3/8,\qquad h_0=6P_0+13\alpha/2,\qquad
 P(t)=k_0+3ct-3dt^2/2-gt^3/2,\\
 a=S'-3b(wmy-x),\qquad
 n=u(T_{11}-m D_{11})+u^2 q+13m/2 ,
 \end{gathered}
$$
where $D,T$ are the physical normal Hessian matrices of $X,Y$ respectively.
The necessary additional equations are
$$
 \begin{aligned}
 u a'&=c-dm-g(m^2+u^2)/2-b(ur/2+\alpha y),\\
 n'&=h_0-6b m^2-u^2(4S+8Ey+2b),\\
 0&=\mathcal B+3b n/4,\\
 \mathcal B&=u[(uH)'-2uy a]-P(m)+(d+gm)u^2/2\\
 &\hspace{2em}+b[-13m/8+2mur+2um x'+2u^2 y'+3\alpha u x].
 \end{aligned}                                                     \tag{31}
$$
In particular one may eliminate $n$ and require
$\mathcal B'+3b[h_0-6bm^2-u^2(4S+8Ey+2b)]/4=0$.
On $r>0$ put $h=(S-wy/2)/r$. By (30), the first-order system closes via
$$
 u'=-2ux,\quad
 x'=(2y-h)y-w/4+\frac{bwm}{2r}x,\qquad
 y'=(h-2y)x+\frac{bwm}{2r}y .
$$
All the identities before this last substitution hold also at $r=0$.

### Derivation

In physical normal coordinates $a_1,a_2$ along $e_1,e_2$, the linear parts of $X,Y$
are $k a_1$, $a_2/k+mk a_1$. The first normal Hessian is the lower block of $D_0$
in the moment proof, with entries $3w+r-p,-q,r+p$. The Jacobian of $(X,Y)$ in
this plane is $F u_{\rm sym}\cdot e_0=1+k a_1+O(2)$ by (18), where $u_{\rm sym}$
denotes the normalized witness. Indeed $dX\wedge dY=\iota_{u_{\rm sym}}(F dV)$
and $F u_{\rm sym}=B+\nabla\Psi\times B$ with the last term tangential to
the normal plane through degree one. The linear Jacobian coefficients give
$$
             T_{12}=1-uD_{11}+mD_{12},\qquad
             T_{22}=-uD_{12}+mD_{22}.                              \tag{32}
$$

Retain $D^2(G/2)$ on the left in the formula for $k C_1$ of the moment proof.
Its 11,12,22 entries are now $4E',2b,0$. Thus the 12 entry of $k C_1$ is
$A_*=q'+2y(r+p-w)+2b$, its 22 entry as before. Tracing as in (13) yields
$$
 D_J U=3(wy)''+6wb,\qquad
 D_J V=-4S'-3(wy)'+8yE'-8bx .
$$
For $D_*=D_{e_1/k}$ the formula for $D_*U$ is unchanged and the one for
$D_*V+2V+9r+3p-6w$ in the companion computation becomes
$27E-4uH-u(8xE'+2E''+8yb)$. Since $D_L J_1=AJ_1-2e_0-\alpha J$ and
$T_0=uH-mS'$, the derivatives of $\Delta G/4$ are
$$
 \begin{aligned}
 D_J(\Delta G/4)&=-4S''+8(yE')'-8bx'+6wb,\\
 D_{J_1}(\Delta G/4)&=
  [21E-4T_0-u(8xE'+2E''+8yb)-8myE'+8bmx]'\\
 &\hspace{2em}+\alpha[-4S'+8yE'-8bx].
 \end{aligned}
$$
For the companion use $2xp+2yq=r'$ and $4bwm=4E'$ in the trace with $U$.

On the other hand the physical cubic is the cubic of $G$ evaluated at the
linear coordinates plus $4b(X_1Y_2+X_2Y_1)$, where subscripts 2 here mean
quadratic terms. The tangential contribution to $D_Z\Delta G$ for normal
$Z$ is $-k D^2G(e_1,Z)$, by differentiating $D^2G(e_0,\cdot)=0$ on the
axis. Adding this to the two differentiated planar traces and using (32) gives,
with $j=(m^2+u^2)/2$,
$$
 \begin{aligned}
 D_J\Delta G&=w(2B_3+4m C_3+12jD_3)-16qE'+4b(-2w+2r+4p),\\
 D_{J_1}\Delta G&=w(6A_3+4m B_3+4j C_3)\\
 &\quad+4b[3T_{11}+m(9w+3r-5p)-(u-4m^2w)q].
 \end{aligned}
$$
Matching the two evaluations with (30) and the definitions of $a,n$ gives
the first and third equations of (31).

For the second equation compare the $a_1^2$ coefficient of $B(Y-m(L)X)$
at $a_2=0$. On the physical side $B^L=1+2k a_1+O(a_1^2)$, $B^1=-x a_1+O(a_1^2)$,
and $B^2=-2y a_1+(A_* /(2k)-2ky)a_1^2+O(a_1^3)$ in the Frenet tube. The
last coefficient follows from $C_{211}=A_* /k$ and the binormal connection.
Using (32) the desired equality with
$F\Psi_X-mG/2-B^L m' X$ is
$$
 \frac{w}{2}[u(T_{11}-mD_{11})]' -4y+2uyD_{11}+uA_*/2
    =-uyD_{11}-4y+w(3P_0-3bm^2).
$$
Substitute $D_{11},A_*,n$ and $xq-yp=S-wy/4$ to obtain (31).
The traces and this reduction are checked in exact arithmetic by
[check_moments.py](check_moments.py) and [rankone_system.py](rankone_system.py),
with [trace output](check_moments.txt) and [system output](rankone_system.txt).

## 3. An internal check by a different derivation

For an explicit residual statement, write $L_3$ for the physical cubic of
$G$ from the harmonic potential **minus** the proposed physical cubic
from the $X,Y$ coordinates. Use physical normal coordinates $z,t$ along
$e_1,e_2$ for this paragraph. Put
$\Phi=w[c-dm-g(m^2+u^2)/2-b(ur/2+\alpha y)]$. Once (30) holds, the two
residuals before imposing any of (31) are
$$
 \begin{aligned}
 k\partial_t\Delta_{z,t} L_3&=-16(a'-\Phi),\\
 k^{-1}\partial_z\Delta_{z,t} L_3&=-16w(\mathcal B+3bn/4).
 \end{aligned}
$$
Thus the shifted direction $J_1$ used above gives the second equation
after using the first. The unshifted direction $e_1/k$ gives it directly.

[frenet_audit.py](frenet_audit.py) verifies these residuals by expanding
a scalar harmonic potential in the Euclidean Frenet tube, without the
matrix trace formulas of the proof. With
$T=\partial_L+y(t\partial_z-z\partial_t)$ and $h=1-kz$, the three
gradient components are $(T\chi/h,\chi_z,\chi_t)$, and the Laplacian is
$T(T\chi/h)/h+\Delta_{z,t}\chi-k\chi_z/h$. The script solves the Laplace
recurrence through potential degree four, leaving both free harmonic
quartic coefficients. The quadratic of $G$ fixes the free cubic of
$\chi$ and gives the energy equation. On the chart $y\ne0$ we eliminate
$y'$ via (30) and prolong by differentiation. This chart suffices because
$\alpha\ne0$ and (19) exclude identically zero torsion. It is a check in
rational functions of otherwise arbitrary arclength jets of $x$, with no
point sampling. Independently of the two cubic traces, the same script
checks the full quadratic of the $Y$ transport, where the residual is
$w z^2/2$ times the left side minus the right side of the $n'$ equation.
[Output](frenet_audit.txt). Replay with
`SW_THREADS=1 SW_TIMEOUT=120 swarm/sw run X140 swarm/X140/frenet_audit.py`.
