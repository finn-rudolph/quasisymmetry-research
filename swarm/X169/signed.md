# An additional signed cubic test for the adjacent pressure lines

**CLAIM, with exact certificates.** In [polygon.md](polygon.md),
[wave.md](wave.md) or [transfer.md](transfer.md), the only remaining
unordered pairs have indices $p,q=p+1$, $p=1,2$. Here is another
necessary scalar test for **either ordering**, coming from
$2D_p-D_q$. For each of these two pairs it excludes the quadratic
examples in [mixed.md](mixed.md) constructed using the **narrowed
brackets below**. Thus for all three unordered pairs we have
analytic profiles passing the angular equations in degrees one
and two which **cannot pass degree three** with those leading
modes and radii. For the pair 13 this follows from cubic §4 for
the inner 1 ordering in mixed.md. This gives additional obstructions
for the other two pairs, with no assertion of a global sign for
their cubic conditions.

## 1. Which cubic system to use

Use true coordinates, with rotating polar components as in
[cubic §1](cubic.md). The signed side of the frequency polygon
from $D_p$ to $-D_q$ contains the harmonics needed here.
The generators form a lattice basis since $q-p=1$. In the
rectangle of nonnegative coordinates relative to $D_p,-D_q$
up to $(2,1)$ the first modes are homogeneous, with no bending
input since $B_+=(q+1)D_p-(p+1)D_q$. The second modes needed
are just $2D_p$ and $D_p-D_q$ at $(2,0),(1,1)$. The first gives
the pure square with strength zero at the $W_p$ zero, the other
gives stationary geometry. For polygon.md this follows by its
edge induction, for wave.md by §3 there with division by
$s_p^i s_q^j$ at coordinates $(i,j)$, using the sizes of
wave §1. In particular $2D_p-D_q$ can include a new homogeneous
part in its own right, even a further Robin mode. It is retained
in the test.

The same argument works for formal degree-three extension of
the solutions of mixed.md. In that case an extra mode at degree
two summing with a first mode to $2D_p-D_q$ would have to be
one of the two listed, or at $3D_p-D_q$ or $2D_p-2D_q$.
The former has time two, is off both lines and cannot solve
the homogeneous two-trace equations nontrivially. The latter
is an ungenerated nonradial mean, fixed to zero by the radial
pressure and area gauges. First-order changes of $\kappa$ or
profile, if allowed, have frequency zero, and the target index
at second order is absent for the mixed.md solution. In the
formal examples keep the prescribed bending of order at least
five. At coincident limiting radii the zero tests in this
file would also need differentiated versions. The certificates
below use separated radii.

Write $x=\log r$, $t_*=e^{-2x}$, and $\lambda=\rho'/\rho$
as in mixed §1. Use real normalized first states $(d,W),(e,V)$
of $p,q$, omitting complex amplitude factors. After dividing
the final coefficient by the product of two first amplitudes
and the conjugate of the other, take real parts if necessary.
All equations below are real in these conventions.

Set $h=(W-d)/(p(p+3))$, $g=(V-e)/(q(q+3))$,
$v=2h+d/p$, $w=2g+e/q$. Denote a mode by $(n,k,H,L)$ with
vector $(H,-i L)/r$ times $\exp(i(n t_B-k\theta))$. Put
$$
 A=H'-H,\quad B=kH-L,\quad C=L'-L,\quad D=H-k L,
 \qquad u=-(1+n^2)H-2nL,\quad v_*=(1+n^2)L+2nH .
$$
The gradient matrix and acceleration are therefore
$r^{-2}\left(\begin{smallmatrix}A&-iB\\-iC&D\end{smallmatrix}\right)$
and $(u,i v_*)/r$, respectively. For two modes $a,b$ set
$$
 \begin{split}
 {\cal D}(a,b)&=-t_*(A_aD_b+B_aC_b+A_bD_a+B_bC_a),\\
 {\cal R}(a,b)&= t_*(A_a u_b+C_a v_{*b}+A_b u_a+C_b v_{*a}),\\
 {\cal T}(a,b)&= t_*(-B_a u_b+D_a v_{*b}-B_b u_a+D_b v_{*a}).
 \end{split}
$$
These are the determinant source and the two gradient-acceleration
products with the $i$ removed in the tangential component.

Take
$$
 a=(1,p,h,h'/p),\quad b=(-1,-q,g,-g'/q).
$$
At zero time put
$$
 H_0=-2t_* v w,\qquad L_0={\cal D}(a,b)-H_0',\qquad
 z=(0,-1,H_0,L_0).
$$
The first equality follows from radial mean strength as in
cubic §1 and the second from radial area density, since
$H_0'-(-1)L_0={\cal D}(a,b)$. Let $(X,Y)$ solve mixed (2)
with equal indices $p,p$ and half source, regular and with
$Y=0$ at the $W$ zero under consideration. Its homogeneous
ambiguity is uniquely fixed by this one condition by regular
positivity. Set
$$
       L_{11}=\{2p(Y/p^2-X)-{\cal T}(a,a)/2\}/4-X,\qquad
       m=(2,2p,X,L_{11}).
$$
This uses the tangential equation of mixed §1. Now use
$\mathcal D,\mathcal R,\mathcal T$ without arguments for
the sum of their values on $(a,z)$ and $(m,b)$.

At the signed harmonic $(n,k)=(1,2p-q)$, with $f$ its
strength, the equations are
$$
 H'=k L+\mathcal D,\qquad
 k(f-H)=L+2H+\mathcal T,\qquad
 f'+\lambda f=H'+H+2L-\mathcal R .                               \tag{1}
$$
Indeed the differentiated covector equation and determinant
are those of mixed (1) at nonzero time through this order.
The zero-time correction has already been included in true
coordinates. The profile and area normalization are radial
there, and perturbations of a radial scalar cannot enter this
edge. This gives (1) by the displayed matrices. Require $f=0$
at both levels.

For $p=2,k=1$ the state $b_3=(H,k^2 f)^t$ solves
$$
 b_3'=M_3 b_3+
 \binom{\mathcal D-k\mathcal T}
       {k^2(\mathcal D-(1+2/k)\mathcal T-\mathcal R)},\quad
 M_3=\begin{pmatrix}-C_*&1\\ k^2-C_*^2&C_*-\lambda\end{pmatrix},
 \qquad C_*=k(k+2).
$$
For $p=1,k=0$ use the time-one coefficient of the area of
the disk inside the circle in the unbent plane. This area
is time independent by $Q\mu=0$. In
$\frac12\int U\times U_\theta\,d\theta$ the seed pairing gives
$H$ after dividing by $2\pi$. Thus $H$ is the sum on $(a,z),(m,b)$
of
$$
            t_*(-H_iH_j+L_iL_j-k_i(H_i L_j-L_i H_j)).
$$
In particular $H'=\mathcal D$. Eliminating $L$ from (1)
gives the scalar state
$$
        b_3=f,\qquad f'=-\lambda f+H'-3H-2\mathcal T-\mathcal R .
$$
Use $M_3=-\lambda$ in this case. There is a free regular scalar
homogeneous solution. Equivalently the scalar condition is
vanishing of the integral of $\rho$ times the source between
the two levels.

## 2. A ten-dimensional lift and the two tests

Use the column of ten products, in the order written,
$$
 P=\big( t_*^2 (d^2,dW,W^2)\otimes(e,V),\
                     t_* (X,Y)\otimes(e,V) \big)^t .
$$
It has a linear equation $P'=A(\lambda)P$ by mixed (2).
The cubic source contains $\lambda'$ because of $L_0'$.
Set $\widetilde b_3=b_3-C(\lambda)P$ where, indexing the
column starting from 1, the only nonzero entries are
$$
 \begin{array}{c|l}
 p=1 & C_{1,6}=\lambda\\
 p=2 & C_{1,4}=-\lambda/5,\quad C_{1,6}=\lambda/30,\quad
                         C_{2,6}=\lambda/6 .
 \end{array}
$$
Then
$$
           \widetilde b_3'=M_3\widetilde b_3+B(\lambda)P .           \tag{2}
$$
All matrices are affine in $\lambda$. The correction in the
last row vanishes at both levels by $W V=0$. See
[signed.py](signed.py), [exact log](signed.txt) for the entries
of $B$ and the full derivation by rational polynomial identities,
using [axis_zero.py](axis_zero.py) for the pair products.
The script also checks the differentiated area and second
determinant equations.

Use a regular particular solution and a regular homogeneous
solution of (2). The determinant of their last-component
values at the two radii must vanish. A nonzero determinant
excludes these data, whether or not any third harmonic has
been prescribed on the two allowed lines.

For the step of mixed §3, all regular states have elementary
initial data at $x=0$. Let $u_0$ denote the initial $X$ in
the pure square, with $Y=p(p+4)u_0$ there. To fix it, take
the matrix exponential for the positive mixed problem at
equal indices $p,p$ up to the $W$ zero, using half its
forcing. The regular homogeneous last component is positive,
so solving the single equation gives $u_0$ by division.
Then
$$
    P(0)=(0,0,0,0,0,1,0,u_0,0,p(p+4)u_0)^t .
$$
For $p=1$ take initial cubic particular value zero and homogeneous
one. For $p=2$ let $B_0=B(0)$ and $M_0=M_3(0)$ denote the
matrices at slope zero. Take the homogeneous initial state $(1,4)^t$
and the particular initial state
$$
 (3I-M_0)^{-1}B_0[:,6]
       +u_0 (5I-M_0)^{-1}(B_0[:,8]+12 B_0[:,10]).
$$
In fact the two forcings on $x<0$ have rates 3 and 5 and the
regular homogeneous rate is 1. The initial data are for the
**corrected** cubic state, which continues continuously through
the step. These prescriptions are also the limits of the regular
tests for $\lambda_N$ in mixed §4. For $p=2$ the proof there
applies after factoring $e^x$ out of the cubic equation.
On $x\le0$ the remaining forcing has an integrable bound
$O(e^{2x})$ uniformly for large $N$ by the stated first
and pure second estimates. The homogeneous perturbation is
$O(e^{2N x})$. On the compact remaining interval the convergence
is by variation of constants in (2). For $p=1$ the scalar
test needs only the interval between the crossings and no
past data. The constant dilation in mixed §4 multiplies the
test by nonzero factors. In particular the cubic forcing
gets the fourth inverse power of the radius scale by the
two blocks of $P$.

## 3. Certified narrowed brackets

[The Arb verifier](signed_cert.py) with [log](signed_cert.txt)
uses the same crossings as mixed §3. Reproduce with
``SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X169 swarm/X169/signed_cert.py 120``.
It forms a bracket of radius $10^{-120}$ at each printed
decimal centre, using secant iterations **only** to find
centres. The left and right mixed tests are then evaluated
by interval matrix exponentials and have opposite signs.
The **entire** narrowed interval is used in the new determinant,
via the exponential of the block matrix of $P$ and (2), at
both crossings. The enclosures give

| pair | approximate bracket centre | signed determinant in |
|---|---:|---:|
| 12 | .54299332531189835 | $(-4.37,-4.35)\,10^{-13}$ |
| 23 | .62024784271943403 | $(-2.53,-2.52)\,10^{-4}$ |

The full precision centres are in the log. Strict signs
persist for all sufficiently large fixed smoothing exponents
by the uniform convergence above. Thus one may use either
narrowed interval for the existence step of mixed §4 and
obtain the nonextension assertion. Nothing is inferred about
general monotone profiles from these intervals.

