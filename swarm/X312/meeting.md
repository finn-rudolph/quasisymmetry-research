# Infinitely many spatial meetings in both nonzero-slope P5 families

**X312 • CLAIM, internally checked.** A consequence of studying how much a proof based on closure could save in [30](math_cost_map.md#an-even-smaller-physical-test-using-spatial-closure). The high-frequency coordinates of [the conic frame](harmonic.md) turn the numerical sequences in [M185's first test](../M185/BRIEF_NOTES.md#first-test) into two asymptotic problems. This gives infinitely many genuine meetings, with control of the angle even in the nearly parallel sequence. It **leaves [b99627ae](../../knowledge/graph/b99627ae.md) open**. There is no claim of a rational angle or of embeddedness here. No numerical scan enters the proof.

## Statement

Use $A>1,\ X=n^2>0,\ r=I_2/n$ with $n>0$. Take the two P5 loci $F=D_i=0$, $i=0,1$ of [X164](../X164/controls.md) with $V\ne0$ required for $i=1$. The particular family uses its solved shear. The quadratic family has no shear. Put
$$
 \theta=nl,\quad K=k^2=A+\Delta\cos 2\theta,\quad
 \Delta=\sqrt{A^2-1},\qquad \tau/n=r-1/K.
$$
The endpoints $0,\pi/2$ in $\theta$ have unit principal normals $N_0,N_1$ with angle $\Theta\in[0,\pi]$. Write
$$
 Y=\int_0^{\pi/2} T(\theta)\,d\theta,\qquad
 Z=Y\cdot(N_0\times N_1).
$$
By [the half-turn argument](../X151/periodic.md#the-spatial-test) the monodromy of one cell of length $\pi/n$ is the product of half-turns about these two normal lines. [The Fourier test](jacobi.md#no-one-cell-frame-return-including-exceptional-ratios) excludes all parallelism for $A>1$. Thus $Z=0$ means that the two lines meet. At a meeting the monodromy fixes their intersection and rotates through $2\Theta$ up to sign. A closing multiple exists exactly when $\Theta/\pi$ is rational.

* **Large $A$.** For each family and each sign of $r$ there is an analytic branch as $A\to\infty$ with $AX\to t_*>0$ and negative pressure slope. Put $a=\sqrt{A+\Delta}/n$. For every sufficiently large integer $j$ there is a simple meeting at
$$
 a_j=\pi j+3\pi/4+O(j^{-1/2}\log j),\qquad
 \cos\Theta_j=\frac{(-1)^{j+1}}{2\sqrt{t_* j}}+O(j^{-1}\log j).
$$
These are the only meetings sufficiently far out on that branch. At a rational return the denominator in lowest terms must be at least $(\pi\sqrt{t_*}+o(1))\sqrt j$.
* **Singular approach to $A=1$.** The quadratic family has an analytic branch for $h=-r\to\infty$ with $hX\to3/2$, $h(A-1)\to4/27$ and pressure slope tending to $-3$. For every sufficiently large integer $j$ a simple meeting occurs at
$$
 h_j=2j-4/3+O(j^{-1/2}).
$$
These too exhaust the meetings on this end. Their angle obeys
$$
              \log\sin\Theta_j=-\tfrac34 h_j\log h_j+O(h_j).       \tag{1}
$$
In particular the normals become nearly parallel faster than any power of $1/h_j$. They are never exactly parallel. The denominator of a rational return must have logarithm at least $\tfrac34 h_j\log h_j-O(h_j)$.

Here “branch” refers to the specified asymptotic arc. No assertion about all the other arcs is needed. The statements do not estimate how early the asymptotics apply. The slope is $p_\psi(0)$ in the pressure convention of X164.

## 1. The algebraic ends

Use [the displayed P5 polynomials](../M185/brief/branches.py#L32) with their signs and the same $V/n$. They are necessary and sufficient on the indicated conics by [M23](../M23/theorem.md#L201) and [X164](../X164/controls.md#L38). All the triangular pivots there are units for $A>1,n>0$. The algebra below and both changes of frame are checked in [meeting.py](meeting.py), [output](meeting.txt).

For large $A$ set $t=AX$, $u=r^2t$. The equations $F/A$ and $D_i/A^2$ extend analytically in $(A^{-1},u,t)$ for positive $u,t$ and each choice $r=\pm\sqrt{u/t}$. Their limits are
$$
 12u^2+4ut+8u-2t-3,\qquad
 (2u-1)\{36u^2+24t-5+12i(3u-1)\}.
$$
Set $t=(5-36u^2-12i(3u-1))/24$. Twelve times the first equation becomes
$$
 P_0=-72u^3+180u^2+106u-41,\qquad
 P_1=-72u^3+108u^2+166u-53
$$
respectively. Both change sign from negative to positive with strictly positive derivative on $27/100<u<28/100$. There $t>0$. At the respective root write $t=t_*$. The second equation has nonzero $t$ derivative, so the two by two Jacobian is invertible there. The analytic implicit function theorem supplies the claimed branches, with limiting pressure slope $t_*(u-1/2)<0$ and limiting $V/n=(1-2u)/4>0$ in the quadratic case.

For $h=-r\to\infty$ put $t=hX$, $d=h(A-1)$. Now $F/h,D_i/h^2$ extend analytically in $(1/h,d,t)$ with limits
$$
  24dt^2-8,\qquad 24t((3i-1)t-3).
$$
For $i=1$ the solution $(d,t)=(4/27,3/2)$ has invertible Jacobian. Here $V/(nh)\to-3/4$ and the slope tends to $-3$. The $i=0$ equations have no positive finite solution in this scaling.

## 2. Large $A$ and the angle near $\pi/2$

Use the [one-harmonic frame](harmonic.md#one-harmonic) with initial frame the identity and $e_i$ the coordinate vectors. A hat denotes cross product with its argument, primes are $\theta$ derivatives, $L=\pi/2$. Let $B$ be the frame matrix. Then
$$
 B'=B\,\widehat{(b\sin\theta,a\cos\theta,r)},\qquad
 b=\sqrt{A-\Delta}/n,\qquad
 N_0=e_1,\quad N_1=-B(L)e_2,\quad T=B e_3 .
$$
Here $a\sim A\sqrt{2/t_*}$ and is a valid increasing parameter by analyticity in $1/A$ after removing its leading power. Both $r$ and $b$ are analytic in $1/a$, with $b\to b_*=(2t_*)^{-1/2}$. Write
$$
 \phi=a\sin\theta,\qquad B=S\exp(\phi\,\widehat e_2),\qquad
 S'=S\widehat d,\quad
 d=(b\sin\theta\cos\phi+r\sin\phi,\ 0,\ -b\sin\theta\sin\phi+r\cos\phi).
$$
The second system has bounded coefficients.

We give error estimates also for $|\Im a|\le 1$ with $A_0=\Re a$ large. This will give bounds on the derivatives of the remainders by Cauchy's estimate with a fixed radius. Use bilinear dot products on this strip. For either sign, if $f$ and $f'$ are uniformly bounded on $[0,L]$, the primitive starting at zero of $f\exp(\pm i\phi)$ is bounded by
$$
 C\min\left(A_0^{-1/2},\frac1{A_0(L-\theta)}\right).
$$
Indeed integrate by parts with $1/(\pm ia\cos\theta)$ up to $L-A_0^{-1/2}$ and use the length of the remaining interval. Its $L^1$ norm is $O(\log A_0/A_0)$. Both $S$ and $S'$ are bounded by the equation and the fixed interval length. Thus $S-I=O(A_0^{-1/2})$ by integration against these primitives. Integrating by parts once more, with a factor $S-I$, gives
$$
 \int_0^L (S-I)\widehat d\,d\theta=O(\log A_0/A_0),\qquad
 \int_0^L (S-I)(\sin\phi,0,\cos\phi)^\top\,d\theta=O(\log A_0/A_0).
$$
The boundary products are $O(1/A_0)$ and the integrals with $S'$ are bounded by the primitive's $L^1$ norm. In particular $Y=O(A_0^{-1/2})$ and
$$
 Z=-\int_0^L\cos\phi\,d\theta+O(\log A_0/A_0),\qquad
 N_0\cdot N_1=\int_0^L(r\cos\phi-b\sin\theta\sin\phi)\,d\theta+O(\log A_0/A_0).
$$

For $f=1,\sin\theta$ one has
$$
 \int_0^L f(\theta)e^{\pm ia\sin\theta}\,d\theta
 =\sqrt{\frac{\pi}{2a}}\,e^{\pm i(a-\pi/4)}+O(1/A_0).
$$
Indeed set $y=\sqrt{2(1-\sin\theta)}$. After reversing limits the amplitude becomes $f(\theta(y))/\sqrt{1-y^2/4}$, smooth and equal to one at zero. First take real frequency $A_0$, including the imaginary exponential factor in the amplitude. Subtract its value at zero. Dividing the difference by $y$ leaves a function with bounded first derivative, giving the stated error by parts. The constant term uses the half Gaussian integral continued to the imaginary axis, with the tail past $\sqrt 2$ bounded by parts. Equivalently insert a positive real damping, apply the Gaussian formula and let the damping decrease to zero, using the same uniform tail bound. Replacing $A_0^{-1/2}$ by $a^{-1/2}$ in the leading term changes the error by only $O(A_0^{-3/2})$.

Consequently $-\sqrt{2a/\pi}\,Z$ is $\cos(a-\pi/4)+O(\log a/\sqrt a)$ on the real axis with the same error after differentiating, by the strip estimate. In fixed disjoint neighborhoods of radius $\pi/6$ about the positive zeros of this cosine the derivative has fixed sign and is bounded away from zero for all sufficiently large $a$. The signs at opposite ends differ and the complement has no zeros. This proves simplicity, uniqueness and the asserted locations. At a meeting the term $r\cos(a-\pi/4)$ is $O(\log a/\sqrt a)$ while $\sin(a-\pi/4)=(-1)^j+O((\log a)^2/a)$. The formula for $N_0\cdot N_1$ gives the announced cosine. If $\Theta_j/\pi=p/q$ in lowest terms, it differs from $1/2$ by at least $1/(2q)$. This gives the denominator estimate.

## 3. The singular helix end

For $h=-r$ use the Frenet frame $B=(N,\mathcal B,T)$ initially equal to the identity, with $\mathcal B$ the binormal. Its generator is now $(0,k/n,-h-1/K)$. Write
$$
 \lambda=\sqrt{(h+1/K)^2+K/X},\qquad
 \tan\beta=\frac{k/n}{h+1/K}.
$$
On $0\le\theta\le \pi$ we have $K=1+O(h^{-1/2})$, $K'=O(h^{-1/2})$ and $t=3/2+O(1/h)$. Thus
$$
 \lambda=h+4/3+O(h^{-1/2}),\qquad
 \beta=O(h^{-1/2}),\qquad \beta'=O(h^{-1}).
$$
These estimates hold as well in $|\Im h|\le1$ by the explicit expressions and the analytic implicit branch, choosing the roots positive on the real axis. The rates have bounded imaginary part. For $W=B\exp(\beta\,\widehat e_1)$ the equation is
$$
                 W'=W\,\widehat{(\beta',0,-\lambda)}.
$$
The diagonal rotation $\exp(-\widehat e_3\int_0^\theta\lambda)$ and its inverse are uniformly bounded on the strip over this finite interval. Factoring it out leaves an equation with coefficient $O(1/h)$ and initial value $I+O(h^{-1/2})$. Therefore
$$
 B(\theta)=\exp(-\theta(h+4/3)\widehat e_3)+O(h^{-1/2}).
$$
In particular $Y=L e_3+O(h^{-1/2})$, $N_1=B(L)e_1$ and
$$
               Z=-L\sin(L(h+4/3))+O(h^{-1/2}).
$$
Again Cauchy's estimate controls the derivative of the error. As in §2 there is precisely one simple meeting per sufficiently late zero of the sine with the asserted locations. In particular at those meetings $h$ stays a fixed positive distance from every odd integer. This last assertion is important for the lower bound in (1). The leading sine alone gives no accurate estimate of how nearly parallel the lines are.

## 4. A Fourier estimate of the nearly parallel angle

Here and below take $h=h_j$ at one of the late meetings. Constants are uniform as $h\to\infty$ on this sequence. Return to the one-harmonic frame, which equals the Frenet frame at $\theta=0$. Let $Q$ be the one-cell rotation. The fixed direction $e$ of $Q$ is perpendicular to $Y$ since it is parallel to $N_0\times N_1$. Thus
$$
                |e\cdot e_3|=O(h^{-1/2}).
$$
Write $\epsilon=\sin\Theta>0$. We will bound it from above and below by the same dominant power of $h$.

Use exactly [(1) and (2) of the Fourier test](jacobi.md#1-the-geometric-test), with $r=-h$, $\omega^2=X=t/h$. For clarity, $z_m$ denotes the tangent Fourier coefficient at even index $m$, with $P_l,W_l$ the two complex normal coordinates at odd $l$. In the following estimates $C_m,D_m$ are the off-diagonal and diagonal in that test,
$$
 C_m=\frac{\Delta}{X}\frac{m+1}{(m+1)^2-h^2},\qquad
 D_m=2m-\frac{p^2}{m-1-h}-\frac{q^2}{m+1-h}
           -\frac{q^2}{m-1+h}-\frac{p^2}{m+1+h},
$$
where $p^2=(A+1)/(2X)$, $q^2=(A-1)/(2X)$. In particular $p^2=O(h)$, $q^2=O(1)$ and $\Delta/X$ is between two positive constants times $\sqrt h$.

### Upper bound by a nearly fixed direction

Let $M$ be the largest even integer at most $h-3$. Construct finite real symmetric coefficients with $z_0=1$, $z_{M+2}=0$, all higher coefficients zero and
$$
 D_m z_m=C_{m-2}z_{m-2}+C_m z_{m+2},\qquad 2\le m\le M,\quad m\text{ even}.
$$
For these indices $D_m\ge 2m$. In the combined fraction of [equation (2)](jacobi.md#1-the-geometric-test), the denominator is positive and $A(m^2-1-h^2)+2h<0$. Also
$$
 \frac{|C_{m-2}|+|C_m|}{D_m}
           \le\frac{c}{\sqrt h\, (h-m-1)} .
$$
Thus the backwards ratios $R_{M+2}=0$, $R_m=C_{m-2}/(D_m-C_m R_{m+2})$ exist and are bounded in modulus by twice the right side. Set $z_m=R_m z_{m-2}$. With $k=M/2=h/2+O(1)$,
$$
 |z_M|\le \frac{(2c/\sqrt h)^k}{2^k k!}
 \le \exp\big(-\tfrac34 h\log h+O(h)\big).
$$
Indeed the $k$ factors $h-m-1$ in descending order are at least $2k,2k-2,\ldots,2$. Also $\sum_{m>0}|z_m|=O(h^{-3/2})$ from the first ratio and the geometric bound for the rest.

Recover all odd coefficients from the first two equations of (1) in the Fourier test. They have the real-vector symmetry $W_l=\overline{P_{-l}}$ and total absolute sum $O(h^{-1/2})$. For the contributions from $z_0$ the denominators are of order $h$, and for all the others the fixed distance to odd integers suffices. The third equation holds at zero by symmetry, for $0<|m|\le M$ by construction, and has errors only at $m=\pm(M+2)$, bounded by $|C_M z_M|$. The negative-index equations follow by conjugation.

The resulting trigonometric vector in moving coordinates, transported to physical space, has derivative bounded by a constant times $|C_M z_M|$, since the three Fourier equations were obtained by just this differentiation. At zero its value $v$ is $e_3+O(h^{-1/2})$. At $\pi$ it is $Qv$ by the even and odd indices of its components. Thus
$$
 2\epsilon|e\times v|=|(Q-I)v|\le C |C_M z_M| .
$$
Here $|e\times v|$ stays bounded below by the estimate on $e\cdot e_3$, and $|C_M|=O(\sqrt h)$. This proves the upper bound in (1).

### Lower bound by the exact fixed direction

Now use the **exact** coefficients of the constant unit vector $e$ in the moving frame. They satisfy (1) and (2) of the Fourier test, with $z_0=0$ since $e\cdot Y=0$ and the other half of the cell is its reflected copy. More explicitly the second half displacement is minus the half-turn about $N_1$ applied to the first, so its component along $e$ is also zero.

By the distance to the odd integers, the first two equations give
$$
 \sum_l (|P_l|^2+|W_l|^2)\le C h\sum_m |z_m|^2 .
$$
Consequently Parseval gives $\sum_m |z_m|^2\ge c/h$ for some $c>0$. For $m\ge h+c_*$ with $c_*$ a sufficiently large fixed constant, $D_m\ge m$ and $|C_m|+|C_{m-2}|\le m/4$. The first inequality follows by bounding each subtracted fraction by $O(h)/(m-1-h)$, the second by the explicit off-diagonal. Summing the squares of the recurrence after division by $D_m$ over this tail bounds its squared norm by at most $1/4$ of the whole positive-index squared norm. Hence some positive $m\le h+c_*$ has $|z_m|\ge c'/h$.

For $2\le m\le h+c_*$,
$$
       |D_m|\le C m,\qquad
       |C_m|\ge c(m+1)h^{-3/2},\qquad |C_{m-2}|\le C\sqrt h .
$$
For the first bound split at $h/2$ and use the distance to odd integers on the upper part. The last bound can be sharpened to $|C_{m-2}/C_m|\le C$ in this range. Indeed neighboring arguments of the factors $m\pm1-h$ differ by two and both are bounded away from zero. Recursing forward therefore multiplies the maximum of the previous two moduli by at most $C h^{3/2}$ at each step. The preceding lower bound at some $m$ implies
$$
              |z_2|\ge \exp\big(-\tfrac34 h\log h-O(h)\big).        \tag{2}
$$

To relate this small coefficient to the angle, take the moving coordinates of the constant vector $e_3$ and form coefficients $\widetilde z_m,\widetilde P_l,\widetilde W_l$ by integrating over $[0,\pi]$ with the same parity conventions. Their endpoint mismatches from periodic or antiperiodic values are at most $2\epsilon$ since $\|Q-I\|=2\epsilon$. Thus integration by parts gives the three unreduced equations with additive errors of size at most $C\epsilon$ in **each** mode. After eliminating the two normal coordinates the positive-index equations are
$$
 D_m\widetilde z_m-C_{m-2}\widetilde z_{m-2}-C_m\widetilde z_{m+2}=E_m,\qquad
 |E_m|\le C\sqrt h\,\epsilon .
$$
Again the normal denominators are separated from zero. Multiply by $\bar z_m$ of the exact fixed direction and sum over the positive even indices. Symmetry of the tridiagonal matrix and $z_0=0$ give
$$
 |C_0 z_2\widetilde z_0|\le C\sqrt h\,\epsilon\sum_{m>0}|z_m|.
$$
Here $C_0$ on the left denotes the off-diagonal at zero, of magnitude comparable to $h^{-3/2}$. The exact coordinates have derivative $O(h)$, so Cauchy–Schwarz and Parseval give $\sum_{m>0}|z_m|=O(h)$, justifying the summation as well. The estimate on $B$ in §3 gives $\widetilde z_0=1+O(h^{-1/2})$. It follows that $\epsilon\ge c h^{-3}|z_2|$. With (2) this gives the lower bound in (1). Finally $\sin(p\pi/q)\ge 2/q$ for $0<p<q$ relatively prime, giving the denominator claim.

## Consequence for the cost map

Along each specified end there are infinitely many simple intersections with the scalar meeting condition. On the singular sequence an ordinary floating-point angle will cease to distinguish them from parallel lines. Neither a finite search nor a sign argument excluding all meetings is a plausible replacement for the next local equation. The arithmetic question is still separate. This does not exclude other ways to use the physical filling before the algebra of P5.

Reproduce the exact polynomial and frame checks with `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/meeting.py`. The large-parameter arguments are written proofs pending review, with no numerical cutoff assumed.
