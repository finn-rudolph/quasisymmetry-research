# Reconstructing the axis from the positive Fourier modes of one direction

**X312 • CLAIM, internally checked.** A way to read geometry from the [tridiagonal equations](jacobi.md#1-the-geometric-test). It works for all the nonparallel meetings there, even at odd resonances. The application below to [the singular quadratic family](meeting.md#3-the-singular-helix-end) implies embeddedness **conditional** on a return of sufficiently small numerator. Existence of even one rational return is still [open](../../knowledge/graph/b99627ae.md).

## 1. Position by one integration of the positive modes

Use the notation of [the Fourier test](jacobi.md#1-the-geometric-test), taking lengths in the variable $\theta$, so the curve here has derivative $T$. Scaling by $1/\omega$ restores the original position, up to a constant. Write $B$ for the [one-harmonic frame](harmonic.md#one-harmonic), initially the identity. Assume the lines of the principal normals at $\theta=0,\pi/2$ meet. Write $Q$ for the rotation in one cell and $\Theta$ for the angle between the normals. Choose either unit fixed direction $e$ of $Q$. Then $e$ is perpendicular to both normals. In $w=B^\top e=(x,y,z)$, the functions $x,y$ are antiperiodic under shift by $\pi$ and $z$ is periodic of mean zero. In fact the two half-cell displacements have zero component along $e$, by the meeting and the half-turn symmetry. The initial value $x(0)=0$ and the differential equations imply $x$ odd, $y,z$ even. Thus the odd coefficients $P_l,W_l$ of $x+iy,x-iy$ are purely imaginary, and $z_m$ is real.

Retain only **strictly positive Fourier modes** of each component of $w$ to form $w_+$. Put
$$
           \eta=-\frac{q P_1+p W_1}{2i}.
$$
Here $p,q$ are the semiaxis combinations in the Fourier test. At a nonodd $r$, $\eta=-C_0 z_2/2$ by its equation (1), with $C_0=(\Delta/\omega^2)/(1-r^2)$. In all cases $\eta$ is real. Then
$$
               (B w_+)'=i\eta T .
$$
Indeed in $x',y'$ the only possible lost neighbor is $z_0=0$. In $z'=a_0\cos\theta\,x-b_0\sin\theta\,y$ the right side acquires a constant $(qP_1+pW_1)/2$ on the positive part. This gives exactly the displayed difference. All series are absolutely convergent with all derivatives.

Also $\Re(Bw_+)=e/2$ and $\Im(Bw_+)$ at the two endpoints is parallel to the corresponding normal. At zero its only possible nonzero coordinate in the moving frame is the first. At $\pi/2$ the odd sines and cosines interchange these roles, and the second vector of $B$ equals minus the normal. If $\eta=0$ the imaginary part is constant, hence zero since the two normals are nonparallel. But a real function with only strictly positive Fourier modes vanishes, contradicting $|w|=1$. Thus
$$
             \Gamma=\eta^{-1}\Im(B w_+)
$$
is the position with origin at the intersection of the normal lines.

Take the complex **bilinear** square. The identity
$$
 w_+\cdot w_+=\tfrac14-\eta^2|\Gamma|^2+i\eta\,e\cdot\Gamma
$$
has only positive even modes with real coefficients. In particular with $R_*=1/(2|\eta|)$,
$$
 \begin{aligned}
 \langle|\Gamma|^2\rangle &=R_*^2,\\
 H=e\cdot\Gamma&=2\sum_{m>0}z_m\sin(m\theta)/m,\\
 |\Gamma|^2&=R_*^2-\frac2\eta\sum_{m>0}z_m\cos(m\theta)/m.       \tag{1}
 \end{aligned}
$$
The second equality follows also from $H'=z,H(0)=0$. Thus the height and squared distance from the meeting point are harmonic conjugates after centering and rescaling. Moreover $\Gamma(\pi)=Q\Gamma(0)$ and $\Gamma(0)\perp e$, so
$$
        \left|\int_0^\pi T\,d\theta\right|=2\sin\Theta\,|\Gamma(0)| .       \tag{2}
$$

## 2. A single dominant tangent coefficient

Take the late meetings with $h=-r=2j-4/3+O(j^{-1/2})$ in [§3 of the asymptotic calculation](meeting.md#3-the-singular-helix-end). Write $N=2j$, $h_0=N-4/3$, $X=n^2$. The new constant
$$
         b_*=\frac{4\sqrt 6}{27}
$$
is the limit of $\Delta/(X\sqrt h)$ on this end. Use the off-diagonal $C_m$ and diagonal $D_m$ of the Fourier test in the form
$$
 C_m=\frac{\Delta}{X}\frac{m+1}{(m+1)^2-h^2},\qquad
 \frac{D_m}{2m}=1-\frac{p^2}{m^2-(h+1)^2}-\frac{q^2}{m^2-(h-1)^2},         \tag{3}
$$
where $p^2=(A+1)/(2X)=2h/3+O(1)$ and $q^2=(A-1)/(2X)=O(1)$. For every even $m\ge2$ other than $N$,
$$
  D_m \asymp m,\qquad
  \frac{|C_{m-2}|+|C_m|}{D_m}\le\frac{C}{\sqrt h(1+|m-N|)} .              \tag{4}
$$
Here and below the comparisons have fixed positive constants for large $h$. Indeed both $|m-(h\pm1)|$ are bounded below by a positive constant times $1+|m-N|$. In $D_m/(2m)$ replace $h$ in the denominators by $h_0$, $p^2$ by $N^2-(h_0+1)^2$ and $q^2$ by zero. The result is
$$
             \frac{N^2-m^2}{(h_0+1)^2-m^2} .
$$
It is positive and uniformly bounded above and below. The error is $O(h^{-1/2}/(1+|m-N|))$, by the two denominator bounds and the $O(1)$ error in the first numerator. The second comparison of (4) follows directly from (3).

Sum the recurrence in absolute value after dividing by $D_m$ over the positive indices other than $N$. The sum converges by smoothness, each right entry is used at most twice and $z_0=0$. It follows that
$$
 \sum_{m>0,\ m\ne N}|z_m|=O(|z_N|/\sqrt h).
$$
In particular $z_N\ne0$. At positive distance at least four from $N$ the same sum is $O(|z_N|/h)$ by one more application. In this last estimate one can insert the weight $N/m$ on both sides, since the ratios of weights of neighboring positive indices are bounded by two. This avoids losing a power of $h$ in (1).

In the normal component $P_{N-1}$ the large term is $ip z_N/(N-1-h)$, with $N-1-h=1/3+O(h^{-1/2})$. All the other $P_l$ have total absolute sum $O(|z_N|)$, including negative indices. Indeed the normal denominators are separated from zero. The other contributions from $\pm N$ have either the bounded numerator factor $q$ or a denominator of order $h$, and all the remaining $z_m$ can be estimated with the preceding sum times $O(\sqrt h)$. Thus Parseval for $x+iy,z$, using $|w|=1$, gives
$$
            |z_N|=\frac1{\sqrt{6h}}\big(1+O(h^{-1/2})\big).              \tag{5}
$$
Choose the sign of $e$ for which $z_N>0$. At the neighboring rows the recurrence now yields
$$
 \frac{z_{N-2}}{z_N}=\frac{5b_*}{8\sqrt h}+O(h^{-1}),\qquad
 \frac{z_{N+2}}{z_N}=\frac{b_*}{8\sqrt h}+O(h^{-1}).                     \tag{6}
$$
In fact $C_{N-2}/\sqrt h,C_N/\sqrt h$ tend to $3b_*/2,3b_*/14$, while $D_{N-2}/h,D_{N+2}/h$ tend to $12/5,12/7$. Each limit has error $O(h^{-1/2})$. These comparisons and the next finite product are checked algebraically in [meeting.py](meeting.py).


## 3. The near-parallel angle including its constant

On $2\le m\le N-2$ even, solve forward for $t_m=z_m/z_{m+2}$ from $t_0=0$,
$$
               t_m=\frac{C_m}{D_m-C_{m-2}t_{m-2}} .
$$
Inductively $|t_m|$ is at most twice the bound in (4). In particular all pivots are nonzero and the product of the relative corrections to $C_m/D_m$ is $1+O(1/h)$ by summing $C/[h(1+|m-N|)^2]$. Thus
$$
  |C_0 z_2|=|z_N|\,
      \frac{\prod_{i=0}^{j-1}|C_{2i}|}{\prod_{i=1}^{j-1}D_{2i}}
       (1+O(1/h)).
$$
The two products admit an elementary cancellation. Keep $\Delta/X$ exact in $C_m$ but replace $h$ in its denominators by $h_0$, and use the approximation to $D_m$ in §2. The relative error of the quotient is $O(\log h/\sqrt h)$ by summing the errors from the individual factors. Now
$$
 \frac{\prod_{i=1}^{j-1}[(h_0+1)^2-4i^2]}
      {\prod_{i=0}^{j-1}|h_0^2-(2i+1)^2|}
 =\frac1{(h_0+1)|h_0-(2j-1)|}=\frac3{2j-1/3}.
$$
The remaining factors give
$$
 \frac{\prod_{i=0}^{j-1}(2i+1)}
      {\prod_{i=1}^{j-1}4i\,(N^2-4i^2)}
   =\frac{j}{32^{j-1}((j-1)!)^2}.
$$
For example $\prod_{i=1}^{j-1}(N^2-4i^2)=4^{j-1}(2j-1)!/j$. Therefore
$$
 |C_0 z_2|
 =\frac{1+O(\log h/\sqrt h)}{\sqrt{6h}}\,
   \frac{3j}{(2j-1/3)32^{j-1}((j-1)!)^2}
   \left(\frac{\Delta}{X}\right)^j .                               \tag{7}
$$
This tends to zero faster than any power of $1/h$ since $\Delta/X=O(\sqrt h)$. By (1), $R_*=1/|C_0 z_2|$ and $|\Gamma(0)|=R_*+O(1)$. By [the frame estimate](meeting.md#3-the-singular-helix-end), $T=e_3+O(h^{-1/2})$ uniformly, so $|\int_0^\pi T|=\pi+O(1/h)$ using unit length. Equation (2) gives
$$
               \sin\Theta=\frac{\pi}{2}|C_0 z_2|(1+O(1/h)).
$$

To make (7) explicit in $j$, the first correction of the implicit branch in [§1](meeting.md#1-the-algebraic-ends) is
$$
 h(A-1)=\tfrac4{27}+\frac{499}{4374h}+O(h^{-2}),\qquad
 hX=\tfrac32-\frac{35}{27h}+O(h^{-2}).
$$
It follows by differentiating the two polynomial equations at $1/h=0$ with their invertible Jacobian. Thus
$$
 \frac{\Delta}{X}= b_*\sqrt h \left(1+\frac{1667}{1296h}+O(h^{-2})\right)
 =\frac{8\sqrt3}{27}\sqrt j \left(1+\frac{803}{2592j}+O(j^{-3/2})\right).
$$
Stirling's formula for $(j-1)!$ gives the particularly simple equivalent
$$
 \boxed{\displaystyle
 \sin\Theta_j=
 2\sqrt{3j}\,\exp(803/2592)
 \left(\frac{\exp(2)}{36\sqrt3\,j^{3/2}}\right)^j
 \left(1+O\left(\frac{\log j}{\sqrt j}\right)\right).}             \tag{8}
$$

## 4. A conditional embeddedness result

Write $\delta=\min(\Theta,\pi-\Theta)$, so $2\delta$ is the smaller rotation angle about $e$ per cell. Suppose $\delta/\pi=P/Q_0$ in lowest terms with $P,Q_0>0$. There is an absolute $c>0$ such that at **every sufficiently late meeting** on this singular branch with $P\le c\sqrt j$, the closed curve through $Q_0$ cells would be embedded. In particular a return with numerator one would be embedded. This is a sufficient condition and supplies no instance of a rational return. No coprimality between $j$ and $P$ is required.

To see this use cylindrical coordinates about $e$ through the meeting point. Write $R^2=|\Gamma|^2-H^2$ and $s=\operatorname{sgn}\eta$. For the meridian put $U=-s(R-R_*)+iH$. By (1), (5) and the tail estimates, with $a_*=2z_N/N$,
$$
 U=2\sum_{m>0}z_m e^{im\theta}/m+O(a_*^2/R_*).
$$
The error differentiated once is $O(Na_*^2/R_*)$ by the same square root expansion and the unweighted sum. In particular $R$ stays positive. Equations (5) and (6) give, uniformly in $\theta$,
$$
 \begin{aligned}
 U/a_* &= e^{iN\theta}\left(1+\frac{b_*}{4\sqrt h}(3\cos2\theta-2i\sin2\theta)
                                      +O(h^{-1})\right),\\
 U'/(2iz_N)&=e^{iN\theta}\left(1+\frac{b_*}{4\sqrt h}(3\cos2\theta-2i\sin2\theta)
                                      +O(h^{-1})\right).
 \end{aligned}
$$
In the second line the frequency denominators have disappeared. For $m=N\pm2$, the difference between $N/m$ and one affects neither displayed order.

Take the cylindrical angle $\varphi$ in the increasing sense, starting at zero. This is possible since $R|\varphi'|=\sqrt{1-|U'|^2}>0$. The total increment per cell is small and so equals $2\delta$. Normalize $t=\pi\varphi/(2\delta)$. The angular derivative is periodic, and dividing it by its mean gives
$$
 \frac{dt}{d\theta}=1-\frac{b_*}{2h^{3/2}}\cos 2\theta+O(h^{-2}),\qquad
 t=\theta-\frac{b_*}{4h^{3/2}}\sin2\theta+O(h^{-2}).
$$
Indeed $|U'|^2=4z_N^2(1+3b_*\cos(2\theta)/(2\sqrt h)+O(h^{-1}))$, and the relative variation of $R$ is smaller than any power of $1/h$. The integrated error is uniform across all cells since $t(\theta+\pi)=t(\theta)+\pi$. Consequently
$$
           U/a_* = e^{iNt}
           \left(1+\frac{b_*}{4\sqrt h}(3\cos2t-i\sin2t)+O(h^{-1})\right).
                                                                    \tag{9}
$$
The change of angle corrects half the sine term. Dropping this correction would change the separation estimate.

Two distinct points in one closing period can coincide only at equal azimuth, at parameters differing by $k\pi Q_0/P$, $0<k<P$. If $P=1$ there is nothing to check. Otherwise their phases $e^{iNt}$ either differ by at least $2\sin(\pi/P)\ge4/P$ in modulus of the difference, or agree. In the first case this dominates the correction in (9) for sufficiently small absolute $c$. In the second the two values of $3\cos2t-i\sin2t$ differ by at least $2\sin(\pi/P)$, since $P,Q_0$ are coprime. Their separation after scaling by $b_* /(4\sqrt h)$ dominates $O(1/h)$ on reducing $c$ once more. Both cases exclude equality of $U$. This proves injectivity, and the curve has unit speed in $\theta$.

The asymptotic statements and the geometric argument are written proofs pending review. [Exact inputs and product checks](meeting.txt) can be reproduced from the repository root with `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/meeting.py`.


## 5. Three finite enclosures without resolving an angle by subtraction

**Exact interval checks, mathematical conclusion CLAIM.** At each of the following three frequencies there is at least one meeting of the P5 quadratic family in the specified tiny box. The endpoints of the enclosures below are rounded outwards. A cell has length $\pi/n$. The repeat bound is conditional on a return.

| $j$ | $h$ to the nearest $0.001$ | Pressure slope | $\log_{10}\sin\Theta$ | Any closing repeat count exceeds |
|---:|---:|---:|---:|---:|
| 100 | 198.667 | $(-2.988,-2.987)$ | $(-390.97,-390.95)$ | $10^{390}$ |
| 1000 | 1998.667 | $(-2.999,-2.998)$ | $(-5424.102,-5424.100)$ | $10^{5424}$ |
| 10000 | 19998.667 | $(-3,-2.999)$ | $(-69260.068,-69260.067)$ | $10^{69260}$ |

These use [late.py](late.py) and [its output](late.txt) at 256 bits, independently of any threshold in §§2–4. The example at $j=10000$ agrees with the leading prediction (8) to relative error below $0.00033$. The representation as a product of nonzero factors permits working precision much lower than the number of zeros after the decimal point. No assertion of simple roots, uniqueness in these boxes or irrationality is needed.

**P5 and a scalar equation for a meeting.** Take $N=2j$ and $(h,d,t)=(-r,h(A-1),hX)$. Use the three integer centers printed for each $j$ divided by $10^{25}$, with radii $10^{-10},10^{-12},10^{-12}$. The optional finite truncation in `center` located the centers. The verification starts at those rationals. Form the pair $U=(F/h,D_1/h^2)$ as polynomials in $1/h,d,t$ and take $B$ to be the inverse of the limiting Jacobian in $(d,t)$, given by
$$
 B(u,v)=((u-4v/27)/54,v/72).
$$
For all $h$ in the interval the map $(d,t)\mapsto(d,t)-BU$ has derivative of row sum norm below $1/2$ throughout the box and moves its center by less than half the radius in maximum norm. Thus it gives one continuous solution of P5 there. The pressure slope is negative and the squared amplitude $\Delta^2 X(V/n)^2$ is positive throughout.

Use (3) and put $\rho=1/50$. With $z_N=1$ the left recursion in §3 gives $a_m=z_m/z_{m+2}$, $2\le m\le N-2$. Every denominator is positive and $0<|a_m|<\rho$. On the right solve for $b_m=z_m/z_{m-2}$ by
$$
 b_m=C_{m-2}/(D_m-C_m b_{m+2}),\qquad m\ge N+2.
$$
Here $D_m$ is positive increasing and $C_{m-2}$ is positive decreasing by (3). The check $C_N<\rho(D_{N+2}-\rho C_N)$ makes this a strict contraction of the closed radius-$\rho$ ball of bounded sequences into itself, with factor at most $\rho^2$. The unique solution depends continuously on the parameters by uniform convergence of the iterates. Enclose $b_{N+34}$ by that whole interval and recurse back. The Schur complement
$$
        D_N-C_{N-2}a_{N-2}-C_N b_{N+2}
$$
is strictly positive at the left endpoint in $h$ and strictly negative at the right, even allowing the entire $(d,t)$ box. Thus it vanishes somewhere on the P5 solution.

Extend the resulting $z_m$ evenly to negative frequencies with $z_0=0$ and use [the normal equations (1)](jacobi.md#1-the-geometric-test). All coefficients decay exponentially. The zero row holds by symmetry, so this gives a genuine solution of the frame system of positive constant norm $\nu$. The vector is fixed in space and by $Q$, with zero mean tangent projection. Its projection of the half-cell displacement vanishes by evenness and periodicity. The nonparallel normal lines are perpendicular to that fixed vector by the half-turn formula, so they meet.

**Normalization and size.** In this normalization $K_0=|C_0|\prod |a_m|$, $R_*=\nu/K_0$. To enclose $\nu^2$ sum the squares of all $z_m$ and the squared magnitudes of all $P_l$. Include $z_{\pm N}$ and their neighbors at distance two. The remaining squared norm is at most $4\rho^4/(1-\rho^2)$. For $P_l$ take the four odd frequencies around each peak at distances one and three. Use $|z_{\pm N\pm4}|\le\rho^2$ there. For the other $P_l$ multiply the bound on the remaining squared norm by $(p+q)^2/(N-1-h)^2$, by the triangle inequality and the least odd denominator.

In the length units of (1) the speed is one, so $||\Gamma(0)|-R_*|\le\pi$. For the Frenet binormal $L$ one has $T'=c L'$ with $c=\sqrt{K/X}/(h+1/K)$. The function $c$ increases with $K$, so its total variation on the cell is at most $2\max c$. Integrate by parts to get $|T-T(0)|\le4\max c$. Projecting onto $T(0)$ bounds the numerator of (2) between $\pi(1-8(A+\Delta)/(ht))$ and $\pi$. These inequalities give the table. Finally $\sin\Theta=\sin\delta\ge2\delta/\pi\ge2/Q_0$ for a return. For reproduction use `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/late.py`.
