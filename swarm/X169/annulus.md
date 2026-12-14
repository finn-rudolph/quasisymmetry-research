# No resonant pair for uniformly analytic spin sequences

**CLAIM for review.** This removes analyticity in the parameter
and all assumptions on second-order expansions from the resonant
part of [rank.md](rank.md), with a uniform local spatial analyticity
assumption. The argument is by a Laurent coefficient test on a
fixed annulus around a putative collapse. It permits arbitrary
drift of the harmonic parts of the smooth sequence.

In [spin §1](spin.md) allow any nested pair of smooth Jordan
sections in a compact subdisk. Use the mean gauge (4). Suppose
the scaled first deviations $Y/u=(R(-t)U-y)/u,\ Z/u$ converge
locally uniformly on a fixed complex neighborhood of the real
labels of interest and a fixed time strip. Equivalently uniform
boundedness there suffices after a subsequence on smaller open
sets. Assume $\sigma/u\to b>0,\ \kappa=O(u)$, both positive,
and pass to $\kappa/u\to c\ge0$. Then no pair involving a
resonant level can occur along the sequence. This applies
to the angular torus of either helicity.

For a mixed pair the proof is just [limits §5](limits.md).
The collapse and implicit-graph part needs only smooth convergence
of first variations. The complex isolated-zero argument there
only needs convergence on a fixed complex neighborhood, also
available. Below treat two resonant levels.

## 1. Uniform common factors

Use $F=(h-1)/(2\kappa)$ as in collapse.md. Write
$\mathcal U_i=QF_i/u_i$ for the whole oscillatory signal, where
the index here denotes the member of the sequence. By the
arguments in [collapse §§1–2](collapse.md), both levels collapse
to a common nonzero point $a$ and
$$
       \mathcal U_i\to f,\qquad
       \Delta\mathcal U_i/u_i\to G
$$
holomorphically on a small neighborhood of $a$ and a smaller
time strip. Indeed those computations use first derivatives in
the scaled formulas, spatial and time differentiations, and
mean-zero time integration, all preserving this convergence
on slightly smaller neighborhoods. In particular each real
time gives a real harmonic $f$ and $G(a,t)=0$. Choose the time
$t_0$ of minimal order $d$ of $H_0=f(\cdot,t_0)$ at $a$, as
in rank §1.

There is a fixed complex horizontal disk and a monic
vertical polynomial $W_i$ for each sufficiently large $i$ with
the properties used in rank §1. Here are details of the change
to sequences. Form the degree-$d$ vertical polynomial $P_i$ of
$\mathcal U_i(\cdot,t_0)$ and take its monic gcd with the
remainders at all times, over the field of meromorphic functions
on this horizontal disk. Use the contour formulas of rank §1.
A finite subfamily suffices for each $i$. The coefficients
are holomorphic by boundedness of the symmetric functions of
a subset of the roots and removability of isolated poles.
Polynomial combination over the field shows that both Jordan
curves are contained in $W_i=0$, since the denominators vanish
only at isolated horizontal coordinates. All $\mathcal U_i(t)$
vanish at all its roots. These conclusions do not require any
bounds on the denominators.

Pass to fixed degree $D$ and a holomorphically convergent
subsequence of coefficients on a smaller disk by their uniform
bounds. Monic division implies that $W_0=\lim W_i$ divides
$P_0$ and the remainders for every $f(t)$. Thus $W_0$ gives
$D$ of the distinct simple analytic branches of $H_0$ off
$a$, with their distinct tangent lines at $a$. The two-diameter
sign argument in rank §1 works unchanged, using convergence of
$W_i$ on the fixed complex neighborhood. Hence $D\ge5$. We
also have the cancellation of rank §2,
$$
 f(t)-\lambda(t)H_0=O(|z-a|^{d+D}),\qquad \lambda(t_0)=1 ,
$$
since the angle argument there uses only the common limiting
branches. Here $z$ is the complex spatial coordinate on the
real plane. The degree-$d$ coefficient gives a real mean-zero
$\lambda(t)$.

## 2. Straightening the varying harmonic part

Choose uniformly holomorphic particular solutions $J_i$ of
$\Delta J_i=\Delta\mathcal U_i/u_i$ converging to $J$ with
$\Delta J=G$, by integrating once in each independent complex
variable $z-a,\bar z-\bar a$ and dividing by four. They are
real on the real domain. Write
$$
               \mathcal U_i(t)=H_i(t)+u_i J_i(t) .
$$
The harmonic functions $H_i(t)$ tend to $f(t)$, with no rate.
Take a fixed conformal coordinate $q$ centred at $a$ with
$H_0=\Re q^d$. Write the common lines in that coordinate as
$q=\rho e^{i\theta_j}$, $e^{id\theta_j}=i s_j$, $s_j=\pm1$.
Write $H_i(t_0)=\Re h_i(q)$ with $h_i\to q^d$, fixing the
imaginary constant. On a small **fixed** annulus about zero,
introduce
$$
       Q_i=q\left(\frac{h_i(q)}{q^d}\right)^{1/d} ,
$$
using the root near one. This tends to the identity, with a
conformal inverse on a slightly smaller fixed annulus.
For example the equation for that inverse is a uniformly
small perturbation of the identity on a fixed small disk
about each point of the smaller annulus, giving compatible
local inverses by uniqueness. Complexify the real plane by
using the conjugate power series in the independent second
variable. We do not need $Q_i$ to extend across the centre.

Use polar parameters $(\rho,\theta)$ for $Q_i$, with independent
variables $\rho e^{i\theta},\rho e^{-i\theta}$ in the
complexification. A tilde denotes composition with the inverse
coordinate. On a fixed slightly smaller annulus of **complex**
$\rho$ each limiting ray has a unique nearby zero branch
$\theta_j+\gamma_{i,j}(\rho)$ of $\widetilde{\mathcal U}_i(t_0)$.
Indeed its equation is
$$
             \rho^d\cos(d\theta)+u_i\widetilde J_i(t_0)=0 .
$$
At $\theta_j$ the limiting angular derivative is $-d s_j\rho^d$,
uniformly nonzero, so the local analytic solutions glue uniquely.
They are branches of $W_i$ since $W_0$ has simple zeros on the
corresponding rays away from zero. Thus every time gives a
vanishing identity there. Uniformly on a smaller annulus,
$$
      \gamma_{i,j}/u_i\ \longrightarrow\
           -J(t_0)/\partial_\theta H_0\quad\text{on the fixed ray}.
$$
Here and below limiting functions use the coordinate $q$.

Expand the vanishing identity for time $t$ in this angular
displacement. At the fixed angle $\theta_j$ it gives
$$
 \frac{\widetilde H_i(t)(\rho,\theta_j)}{u_i}
   \longrightarrow
     -J(t)+J(t_0)\frac{\partial_\theta f(t)}
                           {\partial_\theta H_0} .                 \tag{1}
$$
The convergence is on a whole complex circle in $\rho$ and
near it. It uses only convergence of angular derivatives, not
a bound for $(H_i-f)/u_i$.

## 3. Taking Laurent coefficients

For each integer $l$, the vector of Laurent coefficients of
$\rho^l$ of the left side of (1), across all $j$, is in
$$
           \operatorname{span}_{\mathbb C}
                  \{(e^{il\theta_j})_j,(e^{-il\theta_j})_j\} .
$$
In fact each harmonic function on the original disk was the
sum of holomorphic and antiholomorphic parts. After the conformal
change these are single-valued Laurent series on the fixed
annulus in the two separate variables. Negative powers cause
no problem. By contour integration the same assertion holds
for the right side. Its Laurent coefficients are Taylor
coefficients because the angular derivative quotient has
a removable singularity along each ray.

For $0\le l<D$, the quotient on the right is
$\lambda(t)+O(\rho^D)$. Thus the homogeneous term of degree $l$
of $J(t)-\lambda(t)J(t_0)$ agrees on the $D$ lines with a
homogeneous harmonic polynomial of degree $l$. The agreement is
identical since a nonzero binary form of degree $l$ cannot vanish
on that many lines. Consequently $\Delta J=G$ has all its
spatial derivatives through order $D-3\ge2$ at $a$ in the real
span of $\lambda(t)$, also in the original coordinate by the
conformal Laplacian formula. For $c>0$, rank §§3–5 now give
the contradiction.

For $c=0$ use rank §6 up to and including its formula (5) with
$j$ there replaced by $J$ here. In particular $J(t_0)$ is
harmonic through degree $d-1$. At $l=d$ the vector in the
displayed span is constant after division by $s_j$. The
degree-$d$ contribution from
$$
   J(t_0)\frac{\partial_\theta(f(t)-\lambda(t)H_0)}
                         {\partial_\theta H_0}
$$
is also constant after that division, by exactly the sign
calculation in rank §6. Thus the degree-$d$ term of
$J(t)-\lambda(t)J(t_0)$ has this property. This gives
$A(t)=\lambda(t)A(t_0)$ there and the same final contradiction.

The proof is insensitive to how fast the two loops shrink
or approach one another. The new hypothesis compared to a
smooth sequence is a uniform analytic neighborhood in the
labels and time, local near the possible collapse point.

