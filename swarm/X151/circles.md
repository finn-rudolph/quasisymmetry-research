# Sharpness on the circular locus

**Proposition S (CLAIM).** With higher profiles allowed to adjust,
the closed embedded data left by the [ten-row theorem](closed.md)
are exactly
$$
 k>0,\quad \mathcal L=2\pi/k,\quad \tau=0,\quad
 \sigma\in\mathbb R,\qquad n=\nu\ne0,\qquad
 I_2=\frac n2\{k^2(1+\sigma^2)+k^{-2}\},
 \tag{S1}
$$
all constant, with **arbitrary** $\mathrm{pp}=p_\psi(0)\in\mathbb R$.
In particular $I_2/n\ge1$, with equality precisely when
$k=1,\ \sigma=0$. This last bound is AM–GM. Once the circle
conclusion is known, (S1) is immediate from Riccati.

Here is a converse in the form of **actual analytic axisymmetric
controls** near each such circle, even with nonconstant pressure
when $\mathrm{pp}=0$. The construction is independent of the moving
orbit proof. It prescribes the displayed constants and the first
pressure derivative. Other coefficients come from the construction.
It does not assert existence for arbitrary choices of all higher
coefficients.

## A local axisymmetric equilibrium

Use cylindrical coordinates $(R,\varphi,Z)$, put $C=1/k$ and
$w_0=Cn$. The core is $R=C,Z=0$, oriented along $\mathbf e_\varphi$.
Its principal normal and binormal point along $y=C-R$ and $z=Z$.
Set
$$
 H=\begin{pmatrix}
 k^2(1+\sigma^2)&-\sigma\\
 -\sigma&k^{-2}
 \end{pmatrix},\qquad
 \lambda=\mathrm{pp}/w_0,\qquad
 D_0=-w_0\operatorname{tr}H-C^2\lambda .
$$
The matrix is positive definite with determinant one. Define
$$
 F(\chi)=\sqrt{C^2+2D_0\chi},\qquad
 P(\chi)=p_0+\lambda\chi+\chi^2/2,\qquad
 \mathbf B=\nabla\varphi\times\nabla\chi+F(\chi)\nabla\varphi,\qquad
 p=P(\chi).
$$
Denote $R\mathbf e_\varphi$ by $\mathbf K$. Direct differentiation
gives $\operatorname{div}\mathbf B=0$,
$\mathbf B\times\mathbf K=\nabla\chi$ and
$$
 \operatorname{curl}\mathbf B=-F'(\chi)\mathbf B+
   (\Delta^*\chi+F F')\nabla\varphi,\quad
 \Delta^*=\partial_R^2-R^{-1}\partial_R+\partial_Z^2 .
$$
Thus force balance is implied by
$\Delta^*\chi+D_0+R^2(\lambda+\chi)=0$.

The coordinate $t=(R^2-C^2)/2$ reduces the radial operator to
$R^2\partial_t^2$. Take
$$
\begin{aligned}
 c(t)&=w_0 k^{-2}\cos t,&
 b(t)&=\frac{w_0\sigma}{C}\sin t,\\
 a(t)&=-\int_0^t\!\sin(t-\xi)
     \left(\lambda+\frac{c(\xi)+D_0}{C^2+2\xi}\right)d\xi,&
 \chi&=a(t)+b(t)Z+c(t)Z^2/2 .
\end{aligned}
$$
These functions are analytic near the core. Indeed $b''+b=c''+c=0$
and $a''+a=-\lambda-(c+D_0)/(C^2+2t)$, so the equation holds
identically. At the core $\chi=d\chi=0$ and in $(y,z)$ the Hessian
of $\chi$ is $w_0H$. In particular
$\chi_{RR}=-c(0)-D_0-C^2\lambda=w_0k^2(1+\sigma^2)$ and
$\chi_{RZ}=w_0\sigma$.

Consequently $\chi/w_0$ has a strict nondegenerate minimum on
the normal disk. A sufficiently small sublevel component rotated
about the symmetry line is a filled solid torus with a single
magnetic axis, regular nested tori and nonvanishing field.
At the axis $\mathbf B=\mathbf e_\varphi$ and
$|\mathbf B|=1+ky+O(y^2+z^2)$, so the strength varies on
every sufficiently small regular torus. Pressure is nonconstant
even for $\lambda=0$. The additive constant $p_0$ is free.

## Flux and Boozer angles

We give the disk change explicitly up to ordinary circle averages
to verify the branch and scale. Orient the meridional disk by
$dy\wedge dz$, with positive normal $\mathbf e_\varphi$.
Choose analytic Morse coordinates $(U,V)$ for
$\chi/w_0=(U^2+V^2)/2=\rho$, with linear part
$$
 y=U/k,\qquad z=k\sigma U+kV .
$$
This is possible since this linear map has determinant one and
takes $H$ to the identity by congruence. For example write the
function after this linear map as half the quadratic expression
with analytic symmetric matrix obtained by twice integrating the
Hessian along rays with weight $1-t$. The matrix is the identity
at zero and its analytic square root gives the remaining change
tangent to the identity.

Write $\theta_0=\arg(U+iV)$, and let $D$ be the analytic density
of the disk flux
$$
  B_\varphi\,dy\wedge dz=D\,dU\wedge dV,\qquad
  B_\varphi=\mathbf B\cdot\mathbf e_\varphi=F(\chi)/R.
$$
Here $D(0)=1$. Set $\bar D=\langle D\rangle_{\theta_0}$ and
$$
 \psi=\int_0^\rho \bar D(v)\,dv,\qquad
 \alpha=\theta_0+\partial_{\theta_0}^{-1}(D/\bar D-1).
$$
The inverse angular derivative is the unique zero-mean primitive.
Circle averages and such primitives of analytic disk functions are
analytic in the Cartesian disk. For example the primitive on
mean-zero functions is the integral against
$(s-\pi)/(2\pi)$ of the function at the rotated point by angle
$s$ for $0\le s\le2\pi$, by integration by parts. Thus
$\sqrt{2\psi}\,(\cos\alpha,\sin\alpha)$ is an analytic disk
coordinate tangent to the identity. The disk flux is now
$d\psi\wedge d\alpha$, so $\psi$ is toroidal flux divided by
$2\pi$ and $\psi=\chi/w_0+O(\chi^2)$.

Put $w=d\chi/d\psi$. The Euclidean volume form $\Omega$ obeys
$$
 \iota_{\mathbf B}\Omega=d\psi\wedge(d\alpha-w\,d\varphi).
$$
Indeed the restriction to the disk is the displayed flux and
contraction with $\mathbf K$ gives $d\chi$. On each torus the
metric dual of $\mathbf B$ restricts to
$U_*\,d\alpha+F\,d\varphi$ with $U_*$ an axisymmetric analytic disk
function of order at least two, since the poloidal field and the
disk angular generator each vanish to first order. Let
$$
 I=\langle U_*\rangle_\alpha,\quad
 W=\partial_\alpha^{-1}\frac{U_*-I}{F+wI},\quad
 \varphi_B=\varphi+W,\qquad \theta=\alpha+wW .
$$
Then $W=O(\psi)$, the denominator equals $C$ on the core, and
the change is a local diffeomorphism on a smaller solid torus.
It preserves the flux identity in the new angles. On tangents
to a leaf the metric dual becomes $I\,d\theta+F\,d\varphi_B$.
The remaining smooth one-form has the form $\beta\,d\psi$
by division on the disk. Indeed its Cartesian coefficients
$A_1,A_2$ obey $u A_2=v A_1$, hence $A_1=u\beta,A_2=v\beta$.
All coefficients are independent of $\varphi_B$ and a shift
$\varphi_B\mapsto\varphi_B+f(\psi)$ at fixed $\theta$ removes
the flux mean of $\beta$ since $F\ne0$. This gives the particular
branch of [X28](../X28/theorem.md). The preferred longitude is
unchanged and the angular QS marking is $(1,0)$.

## Matching (S1)

At the core $g=F(0)=C$, $w(0)=w_0$, so the arclength transform
is $w_0/g=n$ and $p_\psi(0)=\lambda w_0=\mathrm{pp}$. The
normalized disk $(u,v)=\sqrt{2\psi}(\cos\theta,\sin\theta)$
has the same first derivative as $(U,V)$. The lowest transverse
map is the one above, and the strength linear term is $u$.
Thus $B_0=\eta=1$ with precisely the specified tilt.
Finally the on-axis current parallel to the curve is
$\Delta^*\chi/C=n\operatorname{tr}H$. Stokes' theorem on a
meridional disk gives $I=n\operatorname{tr}H\,\psi+O(\psi^2)$
because $I$ is circulation divided by $2\pi$ and the disk flux
density at the center is one. In the expansion $I=I_2 r^2+\dots$
this is exactly (S1). The true solution gives identities to
all orders by Taylor expansion. Its rotation symmetry is built
in, so it is a control for the allowed case of the finite test.

## Verification

[circle_check.py](circle_check.py) checks the force balance,
Hessian, current, linear strength, Riccati and angular pairing
identities with all displayed parameters symbolic.
[Transcript](circle_check.txt). Run from the repository root
~~~sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/circle_check.py
~~~
For the distinct question of fitting formal higher data with
prescribed current or shear, see [Theorem T](response.md).


## Getting test constants directly from the field

For reproducible finite controls one can use a triangular Morse
map. Complete the square and solve the scalar equation
$$
 a(t)-\frac{b(t)^2}{2c(t)}=\frac{w_0 U^2}{2},
 \qquad t=-C^2 U+O(U^2).
$$
The quadratic coefficient on the left is $w_0/(2C^4)$, so the
chosen branch is analytic. Then
$$
 y=C-\sqrt{C^2+2t(U)},\qquad
 z=\frac V{C\sqrt{\cos t(U)}}-\frac{\sigma}{C^3}\tan t(U).
$$
Use the notation above and $J_0=\det\partial(y,z)/\partial(U,V)$.
The poloidal part of the field is
$w_0\,\partial_{\theta_0}(y,z)/(R J_0)$ in the normal plane,
by the counterclockwise rotation of $\nabla_{y,z}\chi/R$.
Thus with $L_0=|\partial_{\theta_0}(y,z)|^2$ one obtains
$$
 U_\theta=\frac{w_0 L_0}{R J_0},\quad
 I=\langle U_\theta\rangle_{\theta_0},\qquad
 |\mathbf B|^2=F^2/R^2+\frac{w_0^2 L_0}{R^2 J_0^2},\qquad
 \frac{\partial\theta}{\partial\theta_0}
 =\frac{F D/\bar D+w U_\theta}{F+wI}.
$$
Taking the zero-mean angular primitive in $\theta_0$ of the last
expression minus one fixes the remaining angle translation up to
flux. This is equivalent to the choice above followed by a possible
flux-dependent shift. The shape through degree five gives $J_0$
through degree four and $L_0$ through degree six. These suffice
for $\psi,I$ through degree six and $w$ through degree four.
To extract $B_m$ use $(u,v)=(U,V)+O(2)$ and subtract the
already-known lower polynomials evaluated at $(u,v)$. The next
homogeneous degree in $(U,V)$ gives the coefficients directly.

[circle_jets.py](circle_jets.py) implements this extraction over
the rationals. It determines **all** the constants from the field
before evaluating any of the ten identities. The three examples
in the [transcript](circle_jets.txt) have the following inputs.

| $C$ | $\sigma$ | $n$ | $\mathrm{pp}$ | $I_2$ |
|---:|---:|---:|---:|---:|
| $1$ | $0$ | $1$ | $1$ | $1$ |
| $2$ | $1/2$ | $-3/4$ | $0$ | $-207/128$ |
| $2/3$ | $-2/5$ | $3/5$ | $-1/3$ | $2749/3000$ |

For all three the arclength $G$ series agrees through degree
six and all ten rows vanish exactly. The middle example has
$\mathrm{pp}_2=w_0^2/2=9/8$, so the pressure really varies
despite the vanishing initial derivative. These examples test
the conventions of the exporter. The analytic construction
above gives the general statement.

~~~sh
SW_MEM_GB=2 swarm/sw run X151 swarm/X151/circle_jets.py
~~~

