# Why the pressure obstruction is a scalar radial problem

**CLAIM for review**, part of [pressure.md](pressure.md). Here only
the coefficient of $D_-=(-1,1)$ at first order and of $2D_-$ at
second order are considered, after the projection argument there.
One can ignore all conjugates in computing these coefficients.
In particular no average of a nonzero perturbation survives and there
is no invariant-pressure-profile variation in the chosen products.

## 1. A rotating planar fluid

Take $\sigma=\kappa=0$. In X148 variables $U,Z$ the residuals give
$$
 \det U_y=1,\qquad F=TZ+|TU|^2/2,\quad S=|y|^2/2,\qquad
 T b + k(S)(F-S)\,dS=0,\quad b=(U_y)^t TU+dZ,
                                                                    \tag{1}
$$
where $k(S)=(\log a_0^2)'(S)$ is differentiated with respect to $S$.
Only terms through order two in a formal parameter $e$ are kept.
Indeed $R(-t)U$ in polar components consists of its seed plus terms
proportional to $e\exp(i(t-s))$ and $e^2\exp(2i(t-s))$, and similarly
for $Z$. The positive frequencies imply that $\Pi F$ and the
stationary determinant have no corrections through this order.
Since $T b=(U_y)^t T^2 U+dF$, the acceleration is
$$
          T^2U=-\nabla_U F-k(S)(F-S)\nabla_U S.
$$
This is also the equation of an incompressible planar fluid of density
$a_0(S)^2$ with scalar pressure
$a_0(S)^2(F-S)+\int^S a_0^2$.

Set $y'=R(-t)y$ and $x=R(-2t)U$. Then $x=V(y')$ for a stationary
area-preserving map $V$ equal to identity at $e=0$. This follows
since $s'=s-t$ and the components above depend just on $r,s'$.
All inverses and chain rules here are formal modulo $e^3$, equivalently
the finite Taylor formulas at the real identity. Define
$\psi(x)=|V^{-1}(x)|^2/2$ and denote the stationary expression of
$F$ in this plane by $\mathfrak F$. Along a material trajectory the
velocity in the rotating frame is
$$
      v=-DV\,J y'=-J\nabla\psi
$$
by $DV\,J(DV)^t=J$. Its inertial acceleration in that frame is
$(v\cdot\nabla)v+4Jv-4x$. Using
$(v\cdot\nabla)v=\nabla(|\nabla\psi|^2/2)-\Delta\psi\nabla\psi$
gives
$$
 \nabla( b_0+\mathfrak F )+
    [4-\Delta\psi+k(\psi)(\mathfrak F-\psi)]\nabla\psi=0,
 \qquad b_0=\tfrac12|\nabla\psi|^2-2|x|^2 .
$$
Pull back to $y'$. Thus $b_0+\mathfrak F$ is independent of $s'$;
its mean is exactly the seed value $-2\psi$, because positive
orders have only angular indices $-1,-2$ in these labels.
Consequently
$$
 \psi-\mathfrak F=b_0+3\psi,\qquad
 \Delta\psi=2-k(\psi)(b_0+3\psi).
$$
Cancellation of $\nabla\psi$ is valid away from the center and the
identity extends by continuity.

## 2. The double trace

In physical rotating polar coordinates $(r,\theta)$ write
$$
 u=\psi-r^2/2=e h(r)e^{-i\theta}+e^2 g(r)e^{-2i\theta},\qquad
 D=r\partial_r,\quad
 B_0=\psi-\mathfrak F=(D+3)u+\tfrac12|\nabla u|^2 .
$$
The angular dependence follows by equivariance of the expansion
of $V^{-1}$. The first $h$ is the negative of the first radial
displacement times $r$, so is nonzero, up to phase the regular real
solution in pressure (6). Smooth Cartesian behavior gives
$g,Dg=O(r^2)$. Put $\lambda=r^2 k(r^2/2)$ and
$W=(D+3)h$, $Y=(D+3)g$. The two coefficients of $B_0$ are
$$
             W,\qquad Y+\frac{(Dh)^2-h^2}{2r^2}.
$$
Since $\Delta u=-k(\psi)B_0$, the first and second equations of
[radial (1)](radial.md) follow by expansion, using
$r^2 k'(r^2/2)=(D\lambda-2\lambda)/r^2$.

A selected circle of labels has $\psi$ constant, with zero first and
second signals in the selected indices. Its first log-radius
displacement in this plane is $-h/r^2$ times the angular harmonic.
Thus $W=0$ there and
$$
        Y+\frac{(Dh)^2-h^2}{2r^2}-\frac h{r^2}D W=0 .
$$
A tangential displacement multiplies $W$ and drops out.
Since $Dh=-3h$ and $DW=-8h$ there, this is precisely
$Y+12 h^2/r^2=0$. These are the two scalar tests used in the radial
lemma. No derivative of a QS assumption in the normal direction is
taken.
