# All three pressure pairs can pass the quadratic test

**CLAIM for review**, with **exact** interval arithmetic in §3.
This is a finite-order result. It gives no exact two-torus field.
It shows why repeating the pure second harmonic obstruction of
[wide.md](wide.md) cannot by itself resolve the remaining pairs of
[polygon.md](polygon.md).

For **each** $(p,q)=(1,2),(1,3),(2,3)$ there is a real analytic
positive profile in the nondecreasing slope class of pair.md, and
two fixed distinct positive limiting radii, for which the scaled
pressure bulk equations and both angular traces are solvable through
degree two in amplitude. The inner line is $D_p=(-p,1)$, the
outer $D_q=(-q,1)$, with nonzero strength variations in degree one
on both. The two first-order mode amplitudes can be independently
chosen nonzero. The conclusion is formal in the geometry of
pressure §1, with bending and $\kappa$ of order greater than two.
For example one may set $\sigma=u^s,\ \kappa=u^4,\ m=u^{-s-2}$
along integers $m$, with $s$ the minimum in polygon (1) for
$k_p=k_q=1$. The pressure variation is in the profile $a_0(S)$
and uses the actual pressure spacing. Bending at higher order
and the higher harmonics are untested by the quadratic statement.

## 1. The positive mixed harmonic

Use $x=\log r$, prime $=\partial_x$, $T=\partial_t$, polar
section angle $\theta$. Write $U=R(t)(y+Y)$ in the mean gauge
of pressure (3) with constant shift zero. Work at $\sigma=\kappa=0$
through the two indicated orders, with positive time frequencies
only for the moment. Then $S=r^2/2$ and the two bulk equations are
$$
 \det(I+Y_y)=1,\qquad
 (I+Y_y)^t(T+J)^2(y+Y)+\nabla F+(\lambda/r^2)(F-S)y=0 .           \tag{1}
$$
Indeed differentiate the pressure covector equation as in
[rotating §1](rotating.md), and $F=TZ+|TU|^2/2$ determines each
nonzero time coefficient of $Z$. This poses no extra condition.

For the first-order harmonic with factor $\exp(i(t-p\theta))$
write the two polar components of $Y$ as $(H_p,-iH_p'/p)/r$.
Put
$$
   d_p=H_p'-pH_p,\qquad W_p=H_p'+p(p+2)H_p,\qquad
   D_p^*=\begin{pmatrix}-p&-\lambda\\ p(p+1)&p-\lambda\end{pmatrix}.
$$
Then the strength coefficient is $W_p/p^2$ and $(d_p,W_p)^t$
solves the first-order system with matrix $D_p^*$, by stress (1).
Use a second such mode with $q$ in place of $p$.

In the mixed harmonic $\exp(i(2t-k\theta))$, $k=p+q$, write
$Y=(X,-i L)/r$, multiply the strength coefficient by $k^2/4$
and call the result $Y_2$. Set
$$
 \gamma=k(k+4)/4,\quad
 M=\begin{pmatrix}-\gamma&1\\ k^2-\gamma^2&\gamma-\lambda\end{pmatrix}.
$$
Define, for each of $p,q$,
$$
 A_p=H_p'-H_p,\quad B_p=pH_p-H_p'/p,\quad
 C_p=B_p-\lambda W_p/p,\quad v_p=H_p+H_p'/p .
$$
The mixed system is
$$
 \begin{split}
    \binom{X}{Y_2}'&=M\binom{X}{Y_2}+e^{-2x}\binom{T_*}{U_*},\\
    D&=2 A_p A_q-B_p C_q-C_p B_q,\\
    R&=-2\big[v_q(A_p-C_p)+v_p(A_q-C_q)\big],\\
    S_*&=2\big[v_q(B_p-A_p)+v_p(B_q-A_q)\big],\\
    T_*&=D-k S_*/4,\qquad
    U_*=(k^2/4)\big[D-(1+k/4)S_*-R\big] .                          \tag{2}
 \end{split}
$$
To verify the factors, the first variation of $Y_y$ in an
orthonormal polar frame has matrix
$r^{-2}\left(\begin{smallmatrix}A_p&-iB_p\\-iC_p&-A_p\end{smallmatrix}\right)$
and the acceleration is $-2 v_p(1,-i)/r$ with the same angular
factor understood. The determinant equation at the mixed harmonic
gives $X'-kL=e^{-2x}D$. The product of the two first variations
in the force equation has components $e^{-2x}(R,i S_*)/r$.
Writing $f=4Y_2/k^2$, the tangential and radial equations are
$$
 k(f-X)=4(X+L)+e^{-2x} S_*,\qquad
 f'+\lambda f=X'+4(X+L)-e^{-2x}R .
$$
Elimination gives (2). These are label equations. For the positive
pure square of either mode take equal indices and half the
bilinear right side. In particular no displaced-contour derivative
needs to be added here.

## 2. One scalar condition

Choose the nonzero regular solutions in the first harmonics.
Let $x_i<x_o$ be a zero of $W_q$ and a zero of $W_p$, respectively,
with $W_p(x_i) W_q(x_o)\ne0$. The mixed strength $Y_2$ must vanish
at both positions since its index is on neither allowed line.
For a regular homogeneous solution $(X_+,E_+)$ of (2) normalized by
$X_+\sim r^k$, we have $E_+>0$. Indeed
$(\rho X_+')'=\rho(k^2-\gamma\lambda)X_+$ with
$\rho'/\rho=\lambda$ and $k^2>\gamma\lambda$. Thus, given any
regular particular solution $(X_*,Y_*)$, the exact compatibility
condition is
$$
           \frac{Y_*(x_o)}{E_+(x_o)}
                     -\frac{Y_*(x_i)}{E_+(x_i)}=0 .               \tag{3}
$$
Each of the two pure squares only needs its signal zero at the
*other* level. The same homogeneous positivity for $k=2p$ or $2q$
gives that adjustment independently.

## 3. Exact signs for a step comparison

Initially allow $r>1$ and $\lambda=g\,\mathbf 1_{x>0}$.
For each first harmonic normalize the state $(d_p,W_p)$ to
$(0,1)e^{p x}$ for $x\le0$. The mixed forcing there vanishes by
(2). Use the particular solution zero on $x\le0$.
For $x\ge0$ the two linear systems are constant, and
$$
 W_p=e^{-g x/2}\Big(\cos(\omega_p x)+
                  (p-g/2)\sin(\omega_p x)/\omega_p\Big),
 \qquad \omega_p=\sqrt{p(p+2)g-p^2-g^2/4}.
$$
Write $x_{p,j}=(j\pi-\arctan(\omega_p/(p-g/2)))/\omega_p$.
These roots are simple. The following table gives choices of
$x_i=x_{q,1}$ and $x_o=x_{p,j}$.

| $p,q$ | $j$ | slope interval for $g$ | signs of (3) at its ends |
|---|---:|---|---|
| 1,2 | 2 | $[.542,.544]$ | $+,-$ |
| 1,3 | 3 | $[.618,.619]$ | $-,+$ |
| 2,3 | 3 | $[.620,.621]$ | $-,+$ |

On each entire interval $0<x_{p,j-1}<x_i<x_o<x_{q,2}$.
The strict separation and two endpoint signs are verified by
[mixed_cert.py](mixed_cert.py) with [exact log](mixed_cert.txt).
Run `SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X169 swarm/X169/mixed_cert.py`.
This uses 384-bit Arb enclosures with rational inputs and no
sampled integration. For clarity the matrix in that check acts
on
$$
       e^{-2x}(d_p,W_p)^t\otimes(d_q,W_q)^t,\qquad (X,Y_2)^t .
$$
The first block is $D_p^*\otimes I+I\otimes D_q^*-2I$.
The lower left block evaluates $T_*,U_*$ on the four basis
pairs and the last block is $M$. The exponential at each root
applied to the fourth unit column therefore gives the particular
solution, and initial data $(1,k+\gamma)$ in just the last block
give the homogeneous solution. The small differences in (3)
require extra precision. [mixed.py](mixed.py) and its
[log](mixed.txt) also expand the two bilinear forms symbolically.

## 4. From the step to analytic profiles and full second-order traces

Replace the step by
$$
            \lambda_N(x)=\frac{g e^{2Nx}}{1+e^{2Nx}},
            \qquad \rho_N=(1+r^{2N})^{g/(2N)}
$$
for sufficiently large integers $N$. Use the same regular
normalizations at $-\infty$, and take the particular solution
with zero leading $r^k$ coefficient. The states at zero tend
uniformly in $g$ to the step initial data. To see this, on
$x\le0$ put $e^{-p x}$ into the first state and $e^{-k x}$
into the second state. At $\lambda=0$ the two rescaled evolution
operators have bounded forward propagators since the eigenvalues
are $0,-2p$ and $0,-2k$ respectively. The perturbation is
$O(e^{2Nx})$ and integration from $-\infty$ by the variation
of constants formula shows an $O(e^{2Nx}/N)$ change of the
rescaled homogeneous solutions. In the rescaled mixed source
the two bilinear forms thus gain $O(e^{2Nx})$ from their
vanishing at the step initial vectors and $\lambda=0$.
The remaining factor $e^{-2x}$ is integrable against this gain
for $N>1$, with integral $O(1/(N-1))$. This proves the uniform
convergence also for the particular solution. It applies to
the pure squares too.

On any fixed compact $x$ interval starting at zero the coefficient
convergence is in $L^1$, giving uniform state convergence, and
also derivative convergence away from zero. All the chosen
crossings persist continuously in $g$ by simplicity and compactness,
with the stated separation. By preservation of the strict endpoint
signs and continuity there is some $g$ in the interval for which
(3) holds exactly for the smoothed profile. The regular solutions
are analytic in Cartesian coordinates through the centre. For
instance their rescaled radial series are in $r^2$, obtained by
inverting $2j I-M_0$ at positive power $r^{2j}$ for the corresponding
rescaled constant matrix $M_0$ of nonpositive eigenvalues. The
inverses have norm $O(1/j)$, giving convergence by majorization
by a geometric series on a smaller disk. For the forced series
the first new power is at least $2N-2>0$. The leading radial and
tangential coefficients of the vector modes have ratio $1:-i$,
so the apparent $r^{k-1}$ term is an ordinary angular polynomial
of degree $k-1$ in Cartesian components. The higher powers have
both permitted angular indices. The strength and $Z$ have the
same regularity by the scalar Fourier equation.

Scale the outer radius down to one by using $x=\log(r/r_c)$
with $r_c=e^{-x_o}$. The right side in (2) picks up a constant
$r_c^{-2}$, which preserves (3). The resulting $a_0^2$ is
$(1+(2S/r_c^2)^N)^{g/(2N)}$, positive analytic on a neighborhood
of the required interval with positive derivative at $S>0$.
Take the two limiting radii $e^{x_i-x_o},1$.

Finally include the negative harmonics by conjugation. The only
additional quadratic products have time index zero. The bulk
equations in pressure §1 use $Q$, so these means impose no further
equations. In particular the time mean of $F$ defines $S$. Its
order-two nonconstant boundary discrepancy can be removed by
the mean label variation $y\mathcal H q$ of that same order
since the seed derivative of $S$ is one at the boundary.
Equivalently use the actual nearby $S$ level as section boundary
and regauge. The radial level corrections and the angle changes
begin in degree two, since the means of the first variations of
$F,\mu,b$ vanish. Hence they do not change any oscillatory
coefficient through degree two. This proves formal solvability
of the normalized bulk and two angular conditions through this
degree with the prescribed nonconstant first signals. There is
no assertion of convergence to an exact equilibrium or of
isolation, both of which would require further work.
