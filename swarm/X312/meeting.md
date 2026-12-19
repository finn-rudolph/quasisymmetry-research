# Infinitely many spatial meetings in both nonzero-slope P5 families

**X312 • CLAIM, internally checked.** A consequence of studying how much a proof based on closure could save in [30](math_cost_map.md#an-even-smaller-physical-test-using-spatial-closure). The high-frequency coordinates of [the conic frame](harmonic.md) turn the numerical sequences in [M185's first test](../M185/BRIEF_NOTES.md#first-test) into two asymptotic problems. This gives infinitely many genuine meetings, with control of the angle even in the nearly parallel sequence. It **leaves [b99627ae](../../knowledge/graph/b99627ae.md) open**. There is no claim of a rational angle. [A conditional embeddedness result](orbit.md#4-a-conditional-embeddedness-result) applies at one end. [Perturbing the late meetings](nearrows.md) gives embedded examples missing only one of the P5 identities. No numerical scan enters the proof.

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
In particular the normals become nearly parallel faster than any power of $1/h_j$. They are never exactly parallel. The [sharper equivalent](orbit.md) is $2\sqrt{3j}\exp(803/2592)(\exp(2)/(36\sqrt3\,j^{3/2}))^j$. The denominator of a rational return must have logarithm at least $\tfrac34 h_j\log h_j-O(h_j)$.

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

## 4. The angle from one positive Fourier coefficient

[The reconstruction note](orbit.md) gives the calculation and a conditional embedding test. Its key observation works at any nonparallel meeting. In the one-harmonic frame take the coordinates $w$ of the fixed unit direction $e$ and form their strictly positive Fourier part $w_+$. In space, $B w_+$ has derivative $i\eta T$ for a real constant $\eta\ne0$, since the only term cut by truncating the Fourier equations is the constant in the tangent component. Thus $\Gamma=\Im(B w_+)/\eta$ is the position relative to the intersection. Its mean square distance from that point is $1/(4\eta^2)$ by taking the bilinear square. Off the odd integers, $2\eta=-C_0 z_2$ with $C_0$ the off-diagonal in the Fourier test and $z_2$ the first positive coefficient of $e\cdot T$.

At the singular meetings the even index $N=2j$ carries the dominant tangent coefficient, of size $(6h)^{-1/2}(1+O(h^{-1/2}))$. All the diagonal entries except that one dominate the adjacent entries by a factor at least of order $\sqrt h$. The ratios up to $N-2$ recover $z_2$ with relative error $O(1/h)$ from a product of the off-diagonal to diagonal ratios times $z_N$. Replacing $h$ by $2j-4/3$ in the denominators allows an exact cancellation, with relative error $O(\log j/\sqrt j)$. Finally the displacement in a cell is $\pi+O(1/h)$ in magnitude, and equals $2\sin\Theta\,|\Gamma(0)|$. The resulting [equivalent with its constant](orbit.md#3-the-near-parallel-angle-including-its-constant) implies (1).

## Consequence for the cost map

Along each specified end there are infinitely many simple intersections with the scalar meeting condition. On the singular sequence an ordinary floating-point angle will cease to distinguish them from parallel lines. Neither a finite search nor a sign argument excluding all meetings is a plausible replacement for the next local equation. The arithmetic question is still separate. This does not exclude other ways to use the physical filling before the algebra of P5.

Reproduce the exact polynomial and frame checks with `SW_ULIMIT=1 SW_MEM_GB=2 SW_THREADS=1 swarm/sw run X312 -u swarm/X312/meeting.py`. The large-parameter arguments are written proofs pending review, with no numerical cutoff assumed.
