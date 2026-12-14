# Congruent planar lines swept by a rotation and a normal translation

**CLAIM for review.** This concerns the translated alternative of
[X170 rational (2)](../X170/rational.md), with the **additional**
hypothesis of planar orbits in the filling. It uses no shear and
needs no bandwidth or convexity restriction on the common planar
profile.

In the setting of [linked.md](linked.md), suppose on the transverse
angular torus the magnetic lines in physical time are
$$
       x(s,t)=C(s)+R(s)q(t),\qquad
       C'=v_0(s)R(s)e_3,\qquad
       R^{-1}R'=[\Omega]_\times\quad\text{constant},                 \tag{1}
$$
where $s$ is the linear parameter on the primitive phase circle
as there, $q$ is planar in $e_3^\perp$, the primes in (1)
differentiate in $s$, and $R$ is an oriented orthogonal frame.
Assume the frame and origin return after one turn. Then $v_0=0$
and there is a true rotation symmetry of the analytic field
preserving the selected torus. Thus in particular the nonconstant
translated alternative from X170 is excluded in this planar-line
class. Without the planar hypothesis on nearby lines the argument
does not give an exclusion.

## 1. Compatibility on the moving plane

Orient the plane by the signed area of $q$ and use arclength
$\ell$ increasing with $t$. Let $T$ be the unit tangent and
$\nu$ its outward normal, $T=J\nu$ in the oriented plane,
$\nu_\ell=\kappa T$. Put
$$
       p=q\cdot\nu,\qquad v=q\cdot T,\qquad r=|q|,\qquad
       \omega=\Omega\cdot e_3 .
$$
In this file $p$ denotes a support, not pressure. By linked §2
the scalar $K=B\cdot x_s=u\omega p$ is a nonzero constant,
$u=|B|$. In particular $\omega\ne0$ and $p$ is nowhere zero,
of positive sign by the area formula. Thus $q$ is strictly
star-shaped about zero, since its polar angle has strictly positive
derivative $p/r^2$ and a simple closed curve winds at most once.
Also $p$ is nonconstant. The component of $\Omega$ in the plane
is nonzero by rank two of the orbit normals in linked §1.
The two normal displacement components in circular §1 are
$$
        b=\omega v,\qquad h_{\rm phys}=\omega h,\qquad
        h=g+H,\quad g=v_0/\omega,\quad H=\beta\cdot q,
$$
with a fixed nonzero planar vector $\beta$, by (1).
Write $u=D/p$, $D=K/\omega>0$.

Use the two rows of normal variations from [circular (1)](circular.md).
On any one orbit the affine row $\mathbf h$ has the form
$L(q+\xi)$ for an invertible linear map $L$ to the row space.
Thus $\beta\cdot\xi=g$ by its component in the $s$ variation.
In particular $\det(\mathbf h,\partial_t\mathbf h)$ is a nonzero
constant along the line times $u(p+\xi\cdot\nu)$, since
$\det(q+\xi,T)=(q+\xi)\cdot\nu$. Therefore the coefficient
$\mathcal A$ there is a constant on the line times
$u^2(p+\xi\cdot\nu)$. Write $J_{\rm cur}=\lambda B+\eta x_s$
as in that file. In the present coordinates $\eta$ is constant
over the torus. Indeed $B\times x_s$ is a nonzero constant
multiple of the gradient of the supplied regular label by the
contravariant Boozer relation, and $J_{\rm cur}\times B$ is the
pressure gradient. The section parameter is the linear Boozer
generator also after traveling with $B$ for time $t$ because
the advancing phase and hence rate are common to all the lines.

Using $\partial_\ell=u^{-1}\partial_t$ in circular (1),
$p_\ell=\kappa v,\ v_\ell=1-\kappa p$, we obtain
$$
 \begin{split}
   P h+v H_\ell
      &=(a+b_*\cdot V)(v^2+h^2)-(\lambda+d p^2)h^2,\\
   a g&=\beta\cdot b_*,\qquad
   P=1-\kappa r^2/p,\qquad V=\nu/p .                              \tag{2}
 \end{split}
$$
Here $a$ absorbs the constant in $\mathcal A$ and a factor $D$,
$b_*=a\xi$, and $d=\eta\omega/D$ is constant over the whole
family. The scalars $a,\lambda$ and vector $b_*$ may otherwise
vary with the line.

## 2. Using a varying translation as a parameter

Suppose $g$ nonconstant. Its range contains an interval.
For $g\ne0$, divide (2) by $h^2$ where legitimate, put
$A=a-\lambda$ and eliminate $a=\beta\cdot b_*/g$. This is a
linear system for three real components $A,b_*$ with rational
coefficients in $g$ at every fixed $\ell$. There are three times
where the rows $(1,V)$ are independent. Otherwise all tangent
lines would be parallel or would pass through one fixed point,
impossible for a simple regular closed curve. Indeed a tangent
through a fixed point at every position is impossible at a
farthest point from it. The three selected equations are therefore
invertible for large $g$, and on the given interval with finitely
many exceptions. They determine bounded-at-infinity rational
functions $A(g),b_*(g)$, since the matrix tends to the rows
just specified. All other equations now hold as rational
identities by agreement on the interval away from their finitely
many exceptional values.

Take coefficients at orders $1,g^{-1},g^{-2}$, respectively.
With fixed real scalars $A_i$ and planar vectors $b_i$ we have
$$
 d p^2=A_0+b_0\cdot V,\qquad
 P=c+\alpha\cdot V,\qquad
 vH_\ell-PH=A_2+b_2\cdot V+(b_0\cdot V)v^2 .                    \tag{3}
$$
Here $c=A_1,\ \alpha=b_1$. In particular with $\gamma=1-c$
$$
                       \kappa r^2=\gamma p-\alpha\cdot\nu .
$$
The right side has arclength derivative $\kappa(\gamma v-\alpha\cdot T)$,
so it is nowhere zero by uniqueness for a scalar linear ODE and
the turning of the orbit. Hence $\kappa>0$. Parametrize by outward
normal angle $\theta$ and write primes for $\theta$ derivatives
henceforth. The support identities are
$$
  \nu=(\cos\theta,\sin\theta),\quad q=p\nu+p'T,\quad
  v=p',\quad \rho=1/\kappa=p+p'',\quad
     (\gamma p-\alpha\cdot\nu)(p+p'')=p^2+p'^2 .                   \tag{4}
$$
Multiplying $P=c+\alpha\cdot V$ by $p\rho$ and integrating gives
$c\int p\rho=-2\int p'^2<0$ since $\int\nu\rho=0$ by closure.
Thus $\gamma>1$ and $\alpha\ne0$. Indeed if $\alpha=0$, then
$\kappa=\gamma p/r^2$ and integration in arclength would give
$\gamma=1$ by the polar winding.

## 3. The case $d\ne0$

The first relation in (3) gives
$$
                       p^3-a_0 p=b\cos\theta
$$
in suitable axes with $b\ne0$, since $p$ is nonconstant.
Consequently, putting $s_*=p^2$, we have
$$
   p'^2=Q(s_*)=\frac{b^2-s_*(s_*-a_0)^2}{(3s_*-a_0)^2},\qquad
   P=1-\frac{s_*+Q(s_*)}{s_*(1+Q'(s_*))}.
$$
These identities hold on an open interval of regular values,
by differentiating to find $p''/p=Q'(s_*)$. The expression for
$P$ is rational in $s_*$, as is $\cos\theta/p$. But
$\sin\theta/p$ is not rational in $s_*$ on any such interval,
since its square $1/s_*-(s_*-a_0)^2/b^2$ has a simple pole.
Thus $P=c+\alpha\cdot V$ forces the second component of $\alpha$
to vanish. Then $P$ is nonconstant affine in $s_*$, while the
rational expression above is bounded at infinity since
$Q(s_*)\sim-s_*/9$. This contradiction excludes $d\ne0$.

## 4. The case $d=0$

Here $A_0=b_0=0$. Rotate the plane and divide the last identity
of (3) by $|\beta|$ so that $H=q\cdot e_1$, rescaling $A_2,b_2$
as well. Write $X=\cos\theta,\ Y=\sin\theta$. Using
$vH_\ell=H-p X$, that identity becomes
$$
  (\gamma p-\alpha\cdot\nu)(Xp-Yp')=p^2 X+A_2p+b_2\cdot\nu .        \tag{5}
$$
Equations (4)–(5) first imply that $p$ is algebraic in
$z=e^{i\theta}$. Indeed $(5)$ solves rationally for $p'$ where
$Y\ne0$. Substitute that expression and its total derivative
in (4). The rational relation obtained is nontrivial. To check
this, expand with $p$ a formal large variable at generic $z$.
Put $a=(1-\gamma)/\gamma\in(-1,0)$ and $w=-X/Y$.
Then $p'/p=a w+O(1/p)$, $w'=1+w^2$, so the constant term of
$(p+p'')/p$ from (5) is $1+a+(a+a^2)w^2$.
The one from (4) is $(1+a)(1+a^2w^2)$. The discrepancy
$a(1+a)(1-a)w^2$ is nonzero.

In fact $p$ can have no poles on any continued branch. Away from
$z=0,\infty$ take a fractional Laurent expansion in
$\theta-\theta_0$ near a hypothetical pole of order $-k$, $k<0$.
Equation (4) gives $\gamma k(k-1)=k^2$, impossible. At infinity
write $p\sim C z^k$, $k>0$. If $k>1$, (4) gives
$\gamma(1-k^2)=1-k^2$, impossible. If $k=1$, the leading term of
$Xp-Yp'$ cancels, making the left side of (5) have order below
three, impossible by the right side. If $0<k<1$,
$\alpha\cdot\nu$ has order one with nonzero coefficient as
$\alpha$ is real and nonzero, and $Xp-Yp'$ has leading term
$(1-k)C z^{k+1}/2$. Thus the left side has order $2+k$,
strictly greater than the right side's $1+2k$.
The case of $z=0$ is identical with $z$ inverted and the sign
of $Y$ reversed.

For completeness, the use of fractional expansions only requires
continuing the chosen algebraic germ by simple roots outside a
finite exceptional set. Its finitely many continuations still
satisfy (4)–(5). Near any exceptional point a finite power
substitution gives single-valued functions meromorphic there by
the polynomial growth bound for roots, as in rank §5. Since no
poles are possible, the symmetric functions of all reachable
branches are bounded across every exceptional point, including
infinity. They are single-valued and hence constant. This forces
$p$ constant, the desired contradiction.

We have proved $g$ constant. By periodicity of $C$ in (1) this
constant is zero. Indeed take the component of $C'$ along the
fixed spatial vector $R\Omega$, whose pairing with $R e_3$ is
$\omega\ne0$. Now (1) is a family carried by a Euclidean rotation
and the entire magnetic trace is equivariant. [unique.md](unique.md)
propagates the symmetry to the analytic field, as asserted.
