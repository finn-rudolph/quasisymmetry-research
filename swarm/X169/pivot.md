# Every congruent transverse planar trace with a common pivot

**CLAIM for review.** In the planar-line setting of [linked.md](linked.md),
assume on a transverse angular QS torus that the orbits in flow
time differ only by rotations about one fixed point in their
planes. More precisely, as in [tilt.md](tilt.md), take congruent
profiles in the common linear-generator phase, with the pivot
chosen to remove the in-plane translations, and assume that
pivot fixed in space. The body direction and magnitude of tilt
are both allowed to vary. Then the trace, and the analytic field,
have a true rotation symmetry preserving the selected torus.

This includes profiles in planes through a fixed pivot swept by
arbitrary rotations under the metric conditions. If the prescribed
spatial centre differs from the pivot obtained after removing
in-plane translations, the theorem needs the latter fixed.
Section 1 also applies without a fixed pivot.

## 1. A finite-dimensional system for any congruent trace

Normalize the phase parameter $s$ to have third body rate one.
Use $y$ as a section coordinate across the torus, zero there.
Continue the rigid frame to the other orbit planes in the
section, with zero in-plane spin in $y$ on the torus, and
the pivot $C$ to a point of each plane with $C_y$ perpendicular
to the plane on the torus. This can be done by parallel transport
and the plane equations. Use in-plane polar angle $\theta$
relative to this frame. Write primes for its derivatives,
$e=(X,Y)=(\cos\theta,\sin\theta),\ T=Je=(-Y,X)$ in the frame,
and $n$ for the oriented plane normal. We have
$$
     x=C+r e,\quad D=r^2\dot\theta,\qquad
     C_s=g n,\quad C_y=w n,\quad n_s=-\beta,\quad n_y=-\delta
$$
where the derivative formulas are on the torus. By congruence
$r=r(\theta)$ there with $r_s=0$, and $D=D_0>0$ constant as
in [tilt §2](tilt.md). Thus
$$
 x_s=rT+h n,\quad x_y=v e+G n,\quad
 h=g+r\beta\cdot e,\quad G=w+r\delta\cdot e,\quad v=r_y.
$$
In particular $e_s=T+(\beta\cdot e)n,\ e_y=(\delta\cdot e)n$.

The volume determinant with the field in place of $x_\theta$
is $D_0(hv+r'G)/r$. With $y$ proportional to the supplied
torus label minus its value on the torus this determinant is
constant there by the contravariant Boozer relation, since
the section derivative $x_s$ is the original linear phase
generator up to constant scale. Take a further constant scaling
of $y$ so
$$
                h v+r'G=r .                                     \tag{1}
$$
This uses the **given** spacing. In particular $\pi_y$ is
constant there for the pressure $\pi$.

Let $R=r^2+r'^2,\ \tau=r'/r,\ V=(e-\tau T)/r$,
$p^2=r^4/R$ and $\mu=(r^2+2r'^2-rr'')/r^3$, so $V'=\mu T$.
Use total pressure $H$ and radial and angular accelerations
$U,W$ from (1) of tilt.md. On the torus $W=0,\ U=-D_0^2\mu/r^2$
and $H_y=Uv$. Differentiating $H_s$ in $y$ gives
$$
       H_{sy}=U(v_s+(g\delta-w\beta)\cdot e)+W_y r .
$$
Indeed $e_y\cdot C_s=g\delta\cdot e$ and
$e\cdot C_{sy}=-w\beta\cdot e$, and the radial part of the
derivative of the in-plane spin contribution is zero when
writing $H_s$ using $e\cdot x_s=r_s+e\cdot C_s$.
Comparing with $\partial_s(H_y)=U v_s$ gives
$(D_y/D_0)'=\mu(g\delta-w\beta)\cdot e$. Hence
$$
   D_y/D_0=\lambda+b\cdot V,\qquad b=J(g\delta-w\beta)
$$
for some $\lambda=\lambda(s)$. By $H_y=U v$ and the kinetic
formula for $H$, exactly as in tilt §3,
$$
     r''v-r'v'=R(\lambda+b\cdot V+d p^2),\qquad
     d=\pi_y/D_0^2\text{ constant}.                              \tag{2}
$$
One immediate consequence is that all $v$ belong to one
space of dimension at most five. On any interval with $r'\ne0$
divide by $-r'^2$ to get a first derivative of $\Phi=v/r'$,
and $v=(r-r'G)/h$ continues analytically through any zeros
of the denominator by smoothness. In particular $\Phi$ is
meromorphic along the real angle circle.

At each stationary radius, $h\ne0$ by (1). Equations (1),(2)
and the derivative of (2) give
$$
  \lambda+b\cdot V+d r^2=\frac{r''}{r h},\qquad
                \mu\, b\cdot T=\frac{r'''}{r h}.                 \tag{3}
$$
These formulas include degenerate extrema.

## 2. A fixed pivot

Suppose $g=0$. If $\beta$ has fixed direction the result
follows from tilt.md. Thus assume the direction varies.
Choose the first axis at a maximum $r_0=r(0)$, where
$\mu_0>0$. Write $\beta=B(1,t)$, with $B\ne0$ everywhere
by (1). The range of $t$ contains an interval.
Since $b=-w J\beta$, (3) gives
$$
         w=C/B^2,\qquad b=(C/B)(t,-1),\qquad
         C=-r'''(0)/(r_0^2\mu_0).
$$
In particular, putting $F_i=r''(\theta_i)/r_i^2$ at a
stationary radius $r_i$, we have
$$
 B(\lambda+b\cdot V+d p^2)
     = F_0+C[t(V_1-1/r_0)-V_2]+d B(p^2-r_0^2).                  \tag{4}
$$
Use also (1) written
$$
           \frac1{r'}=(X+tY)B\Phi+\delta\cdot e+w/r .             \tag{5}
$$
At $X+tY=0$ neither $r'(\theta)$ nor $r'(\theta+\pi)$
can vanish by (1). Hence
$$
 \frac1{r'(\theta)}+\frac1{r'(\theta+\pi)}
      = w\left(\frac1{r(\theta)}+\frac1{r(\theta+\pi)}\right),
                   \qquad t=-X/Y .                              \tag{6}
$$

### If $C=0$

Here $b=w=0$. By (6) and the interval of directions,
$r'(\theta+\pi)=-r'(\theta)$ identically by real analyticity.
Thus $r(\theta+\pi)=A-r(\theta)$ for a positive constant $A$.
For any fixed line (5) implies $\Phi$ is $\pi$-periodic.
Then (2) makes $\lambda R+d r^4$ also $\pi$-periodic. Subtracting
values a half-turn apart gives
$$
    (r^2-(A-r)^2)\left[\lambda+d(r^2+(A-r)^2)\right]=0 .
$$
By nonconstant radius $\lambda=d=0$. Then $\Phi$ is constant
by (2), impossible since $v$ is nonzero at each stationary
radius by (1).

### If $C\ne0$

Every stationary radius with $Y_i\ne0$ must have $\mu_i=0$.
Otherwise the second equation of (3) requires
$$
              -C\mu_i (X_i+tY_i)^2=r'''(\theta_i)/r_i^2
$$
on an interval of $t$, impossible. In particular any such
stationary point is a simple minimum with $r''=r>0$.

At such a minimum (3),(4) give
$$
  \frac{F_i}{X_i+tY_i}
       =F_0+C[t(X_i/r_i-1/r_0)-Y_i/r_i]+d B(r_i^2-r_0^2).
$$
This forces $d\ne0$ and expresses $B$ rationally in $t$ with a
pole at $t_i=-X_i/Y_i$, since $F_i\ne0$. Thus (6), with
$w=C/B(t)^2$ continued rationally, is an identity of meromorphic
functions along the real angle circle. At $\theta_i$ the right
side tends to zero, but the left side has a simple pole with
positive residue. Indeed an antipodal stationary point would
also have $Y\ne0$ and be a simple minimum, adding a residue of
the same sign. This contradiction rules out all stationary
radii off the first axis.

Thus the minimum is at $\pi$. By (3),(4),
$$
       -F_\pi=F_0-Ct(1/r_\pi+1/r_0)+d B(r_\pi^2-r_0^2).
$$
In particular $d\ne0$ and $B$ is affine in $t$ with nonzero slope.
But by (2),(4), $B\Phi$ is affine in $t$ up to an additive
function of $s$ alone. For example work on any regular angular
interval and integrate the formula for $(B\Phi)'$ there.
Equation (5) now implies $w$ is a polynomial of degree at most
two in $t$. To see this, apply any linear combination of three
point evaluations killing $X,Y$ and sending $1/r$ to one.
They are independent on every interval by analyticity and
positivity on the circle. The additive function drops out too.
This contradicts $w=C/B^2$.

Thus the direction does not vary, as required. The symmetry of
the full field follows from [unique.md](unique.md) as in tilt.md.

