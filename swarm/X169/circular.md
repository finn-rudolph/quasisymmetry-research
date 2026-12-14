# Circular lines on a single transverse torus

**CLAIM for review.** In the analytic planar-line setting of
[planar.md](planar.md), a transverse angular QS torus is impossible
if all orbits **on that torus** are circles. There is no restriction
on current, pressure, or the shapes of the other planar orbits.
In particular for a filling by circles one angular QS level forces
global azimuthal vacuum, by the resonant theorem of planar.md.
The first part of this proof supplies a scalar compatibility equation
on any transverse planar torus, without a circle hypothesis.

## 1. Current and plane variations

Use [linked §§1–2](linked.md). The selected torus is QA with
transform $\pm1$, and the family of planes has rank two on the
enclosed section disk. Also the plane normal map $n$ embeds the disk
in the sphere with no pair of opposite points. In fact **any**
two distinct orbits link with the same nonzero linking number,
by continuity on the connected space of ordered pairs of distinct
labels. Two orbits in parallel or identical planes would have
linking zero (in the identical case first translate one slightly
normally).

Take periodic flow time $t$ and the phase circle parameter $s$
as in linked §2, with $K>0$. Each phase circle travels once around
the label boundary, by the homology calculation there and primitivity.
Write $u=|B|$, $T=B/u$, $N=n\times T$ and
$$
            x_s=a T+b N+h n,\qquad a=K/u .
$$
The two components $b,h$ never vanish together by immersion.
The current is tangent to the torus whether or not $\nabla p$
vanishes, since in the latter case it is parallel to $B$ at that
point and otherwise perpendicular to $\nabla p$. As $[B,J]=0$
by the curl of force balance, we have
$$
                       J=\lambda(s)B+\eta(s)x_s .
$$
The formula only needs $\lambda,\eta$ constant on each line.

Denote the two rows of normal displacements in linked §1 by
$\mathbf v,\mathbf h$ to distinguish them from their contractions
$b,h$ with the section derivative. Put
$\mathcal A=n\cdot D_N B$, $\mathcal C=N\cdot D_n B$.
The normal equations of linked §4 and $J\cdot T=\mathcal A-\mathcal C$
give
$$
 \begin{split}
 \partial_t(u b h)&=u\big[\mathcal A(b^2+h^2)
                           -(\lambda u+\eta a)h^2\big],\\
 \mathcal A&=-\frac{u\det(\mathbf h,\partial_t\mathbf h)}{D_0},
                  \qquad D_0=u\det(\mathbf v,\mathbf h)>0 .
 \end{split}                                                       \tag{1}
$$
$D_0$ is constant along the line by the trace of the same normal
equations. Each component of $\mathbf h$ is affine in plane position.
In particular this uses planarity also off the torus. Equation (1)
and $b\,\theta_t=a_t$ with $\theta$ the plane tangent angle are
constraints even on noncircular orbits.

## 2. Reduction for circles

Assume the selected orbits are circles. All their radii equal $R$
since length is the integral of the common $u(t)$ over one turn.
Use a transported orthonormal frame in the plane as in turning §2.
Write $x=C(s)+R e$, with $C$ the circle centre and $e$ the unit
radial vector. Then $T=n\times e$, $N=-e$. In that frame the
angle of $e$ has the form $\Theta(t)+\delta(s)$ with $\Theta'=u/R$.
Thus
$$
        a=C'\cdot T+R\delta',\qquad b=-C'\cdot e=\partial_\Theta a.
$$
So $a$ is a constant plus a first harmonic of $\Theta$, strictly
positive and nonconstant. Here primes on functions of $s$ are
$s$ derivatives.

Fix one $s$ and choose plane axes with $X=\cos\theta$, $Y=\sin\theta$
the components of $e$, $\theta=\Theta+\mathrm{const}$, such that
the scalar $h=n\cdot C'-R n'\cdot e$ depends only on $X$.
Since $n'\ne0$ it is a nonzero multiple of $c+X$.
Write the displacement row
$$
        \mathbf h=\mathbf h_1(X+c)+\mathbf h_2(Y+d).
$$
The two constant rows are independent by linked §1. The constant
coefficient of $\mathbf h_1$ in the offset is $c$ by contraction
with the section derivative. We have $c^2+d^2<1$ since the affine
image of the circle surrounds zero. Consequently
$$
         \mathcal A=\alpha u^2 M,\qquad
         M=1+cX+dY>0,\qquad \alpha\ne0
$$
by (1) and $\theta_t=u/R$.

At the two zeros of $h$ equation (1) gives $h_t=\mathcal A b$,
since $b\ne0$ there. Thus $b$ has opposite signs at those two
points. In particular the coefficient of $X$ in $a$ is nonzero,
since otherwise $b$ is proportional to $X$. Reverse both axes if
needed to make this coefficient $\rho>0$. In the following algebra
divide $a,b,h$ by $\rho$, using the same letters for their normalized
values. Then
$$
    a=A+X+F Y,\qquad b=-Y+F X,\qquad h=H(c+X),
    \qquad A>\sqrt{j},\quad j=1+F^2,\quad H\ne0 .
$$
Opposite signs at $X=-c$ say $1-j c^2>0$.

Now $u=(K/\rho)/a$. Substitution in (1), dividing out the common
constants and multiplying by $a^2$, gives
$$
  -(A(X+FY)+j)h-a b H Y
        = L H M(b^2+h^2)-(P a+Q a^3)h^2 .                         \tag{2}
$$
Here $L H=R\alpha K/\rho\ne0$, $P=R\lambda$,
$Q=R\eta\rho^2/K$. Indeed the left side is
$a\,\partial_\theta(bh)-b^2 h$. The fifth harmonic of (2)
gives $Q=0$ since both $a,h$ have nonzero first harmonics.
In particular pressure gradient on the torus is already excluded.

## 3. Alignment forced by the first three harmonics

Evaluate (2) at $X=-c,\ Y=\pm\sqrt{1-c^2}$ and divide by $HbY$.
Here $M=Y(Y+d)$. Comparing the mean and the coefficient of $Y$
at those two points gives
$$
 A-c=L(1-c^2+dFc),\qquad F=L(d+Fc),
$$
or
$$
            A=L+cj(1-Lc),\qquad d=F(1-Lc)/L .
$$
In particular $L=(A-cj)/(1-jc^2)>0$. With these substitutions the
difference of the two sides of (2) has the factor $H(X+c)^2$,
and the remaining identity is
$$
                P a H=j\big[L+(1-Lc)(X+FY)\big]+L M H^2 .
$$
The constant and $X$ equations together give
$$
             H^2 L(1-Ac)=jc\big[j(1-Lc)^2-L^2\big].                \tag{3}
$$
If $F\ne0$ the $X,Y$ equations give $Lc=1/2$.
Then (3) would give $(1-j c^2)(H^2+j)/(4c)=0$, impossible.
Hence $F=0$, $d=0$, and (3) becomes
$$
                   H^2(A-c)(1-Ac)=c(1-A^2) .
$$
In particular $c\ne1/A$. The factorizations in this paragraph
can be checked by expansion with $Y^2=1-X^2$. See the
[exact script](circle.py) and [log](circle.txt), obtained by
`SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X169 swarm/X169/circle.py`.

## 4. The centres cannot close

Now $\rho,A$ are the amplitude and normalized mean of the fixed
function $a(t)$ before rescaling, hence are independent of $s$.
Let $E(s)$ be the radius direction at the common maximum of
$a(t)$ and $U=n\times E$. These are smooth periodic axes, exactly
the ones chosen in §2 since $F=0$. Put $\omega=\rho A/R>0$.
The geometry of §2 gives
$$
 \begin{split}
    n'&=-(\rho H/R)E,\qquad E'=\omega U+(\rho H/R)n,\\
    C'&=\rho U+\rho H c n
        =(R/A)E'+\rho H(c-1/A)n .
 \end{split}
$$
Here $H,c$ may vary with $s$. The coefficient $\rho H(c-1/A)$
has one strict sign by §3 and smoothness.

The curve $n(s)$ lies in an open hemisphere. Here are details to
justify this last global step. Its embedded spherical disk from §1
has area strictly less than $2\pi$, being compact and disjoint from
its antipode. The tangent to the curve is $\pm E$ with fixed sign,
so its signed geodesic turning per unit $s$ is $\omega>0$.
The disk is on the left with this orientation. Indeed the integral
of geodesic turning for the positively oriented boundary is $2\pi$
minus the area. This formula follows also by taking an oriented
orthonormal frame on the disk. The boundary tangent turns once
relative to that frame, and the connection form
$\langle d e_1,e_2\rangle$ has exterior derivative minus spherical
area by differentiating the frame. The formula follows by Stokes.

Thus the boundary has strictly positive geodesic curvature into
the disk. The closed disk is locally geodesically convex, as seen
in a central projection to a tangent plane near any boundary point.
Great circles project to lines there and the boundary bends strictly
to the interior. Any two points are joined by an intrinsic shortest
path in the disk, by compactness and uniform convergence of a
subsequence of constant-speed minimizing paths. Local convexity
makes the path locally a great circle arc, hence one arc throughout.
Its length is less than $\pi$ since the disk contains no antipodal
pair. Thus the shorter arc between any two of its points is in the
disk. This makes the cone of nonnegative multiples of the disk convex
and containing no line. In particular zero is outside the ordinary
convex hull of the disk in three-space (otherwise some positive
combination would give the opposite of another disk point). The
closest point of this compact convex hull to zero supplies a strictly
positive linear functional on the disk, as claimed.

Applying that functional to the integral of $C'$ over the $s$ circle
now gives a strict sign, because the integral of $E'$ vanishes.
This contradicts periodicity of $C$. The proof is complete.
