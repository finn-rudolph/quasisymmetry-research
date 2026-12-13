# A real cubic solution through level five and its spatial obstruction

**Proposition S (CLAIM, exact internal checks).** At denominator one,
with first transport in degree three as in [Theorem T](theorem.md),
level five allows one real moving set of geometric parameters up to
reflection. The pressure derivative on axis is nonzero. The only
active cubic harmonic is index one. The resulting analytic axial data
are intrinsically periodic, but **no number of repeats closes the
spatial axis**. Thus the local level-six obstruction is sharp for
this extension. Level five suffices for a *closed* axis to exclude
either transported cubic. No all-order solution is inferred here.

## Existence and uniqueness at P5

[T](theorem.md), [Lemma L](places.md) and the $4/3$ case of
[Lemma C](conics.md) use only P5 up to the restriction to
$\lambda=2$. In that case use exactly the two P5 pivot tables of C.
They specify the profiles by rational operations from $A,v,W$,
keeping the free $c_{03}$, which can for example be taken zero.
Here $W^2=1/H$, $H=A(v^2+5)+6v$, $A>1$. Replacing $W$ by $-W$
reflects the geometry.

In the [P5 check](survivor.py) recompute every one of the 70
original Laurent coefficients after those substitutions. After
$Q_2[-2,0]$ fixes $W^2$, eight conditions remain up to repetition.
Seven are multiples of the primitive $F$ in C, and one is $G$,
checked by direct polynomial division. Thus $F=G=0$ suffices.
No $C_{52}$ or other sixth-level condition has been imposed.

The fixed-size resultant in $v$ is, up to a nonzero constant,
$$
         A^7(A^2-1)^4(4A^2+9) P(A)
$$
with $P$ the primitive degree-28 polynomial printed in
[the transcript](survivor.txt). The degree-45 determinant is
checked at 47 rational points with degree bound 46. The polynomial
$P$ is squarefree, with Sturm variations 13 and 12 at 1 and
$+\infty$. It has opposite signs at $2051/1000,2052/1000$.
Thus there is exactly one possible $A>1$.

Let $a(A)v+b(A)$ be the last nonconstant subresultant in $v$ of
$F,G$ as returned by the code. Its coefficients vanish in combination
at a common root by the polynomial remainder identities, or by the
Sylvester minors. The checker verifies $a$ invertible modulo $P$ and
directly verifies
$$
 F(A,-b/a)=G(A,-b/a)=0\pmod P .
$$
This gives the common root, real since $A$ is real. Uniqueness also
follows directly from simplicity of the resultant at $A$. Two
distinct roots would make the Sylvester matrix have nullity at least
two by the two evaluation vectors, so its first determinant derivative
would vanish.

The [exact isolating computation](survivor.txt) bisects the rational
bracket 230 times by signs, then uses 280-bit Arb balls for
$-b/a$, $W$ and the solved coefficients. For $W>0$ it gives
$$
 \begin{aligned}
 2.0514&<A<2.0515,& 1.1700&<v<1.1701,& 0.2231&<W<0.2232,\\
 0.1794&<p_\psi(0)<0.1795,&0.9005&< b_C <0.9006,&a_C&=0.
 \end{aligned}
$$
In particular $H>0$. At negative $W$ the pressure derivative is
unchanged and $b_C$ changes sign. The actual axial data and
transport are
$$
 \begin{aligned}
 K&=A+\sqrt{A^2-1}\cos(2Ws),\quad k=\sqrt K,\quad
 n=2W,\quad I_2=W(A+v),\\
 \tau&=W(v-1/K),\qquad \sigma=D\log k/W,\qquad
 a_1+i b_1=i b_C(K-A-i k Dk/W).
 \end{aligned}
$$
The last expression is nonzero because $A>1$ and $b_C\ne0$.
As a separate direct check, [point_check.py](point_check.py)
sets $c_{03}=0$ and substitutes the solution into the raw
[Q5 disk](curl_check.py) in the algebra
$$
  (\mathbb Q[A]/(P))[W]/(W^2-H^{-1}),\qquad v=-b/a\bmod P.
$$
It [checks by multiplication and remainders](point_check.txt) that
all 70 coefficients vanish and $\mathrm{pp}, b_C$ are units, with
no assumption of irreducibility of $P$ or choice of square root.
All lower data and all tested coefficients repeat after $\pi/|W|$,
which would give $w=\operatorname{sgn}(W)$ for one repeat, or its
integer multiple for more repeats. This gives real germs in the
finite disk test. It does not give a closed tube.

For spatial necessity there is no issue of smooth gluing. On a
moving subarc the value of $G=(A^2-1)(n-W)^2$ is strictly positive.
The unchanged regular polar equations propagate the explicit analytic
data through all turns on the connected smooth solution. At any finite
boundary of agreement both $k,G$ stay positive so ordinary uniqueness
applies. A constant-curvature arc cannot have an active cubic by T.
Thus a putative closed axis with active transport has these data
everywhere and its length must be a multiple of $\pi/|W|$.

## Spatial nonclosure by two normal lines

It suffices to take $W>0$. The curvature and torsion are even about
successive extrema at $s=0,\pi/(2W)$. By the
[half-turn argument of X151](../X151/periodic.md#the-spatial-test)
the motion over one full period is the product of rotations through
$\pi$ about the two principal normal lines. For completeness, reversing
the curve about either extremum keeps curvature and torsion and has
the same position and Frenet frame there as such a half turn. Frenet
uniqueness gives equality, and composition gives the assertion.
The cross product of the two unit normals is reversed by each
half turn. Projection on that vector therefore changes over the full
period by twice the projected separation of the lines, and the same
increment occurs on every repeat. A nonzero scalar triple product
of these normals with the separation precludes closure, independently
of frame angle or the number of periods.

Use the time variable $t=Ws$ and position
$Y=W(\gamma(s)-\gamma(0))$. Set
$$
 a=\sqrt{(A+1)/2},\quad b=\sqrt{(A-1)/2},\quad
 c=(a+b)/W,\quad d=(a-b)/W .
$$
Take initial orthonormal standard columns $T,U,V$ and solve
$$
 T'=c\cos t\ U-d\sin t\ V,\quad
 U'=-c\cos t\ T+v V,\quad V'=d\sin t\ T-v U,\quad Y'=T.
 \tag{1}
$$
Here primes mean $d/dt$. The frame stays orthonormal since the
coefficient matrix is skew. The curvature in arclength is $W|T'|=k$.
The argument of $(a+b)\cos t-i(a-b)\sin t$ has derivative
$-(a^2-b^2)/K=-1/K$, so the normal turns about $T$ at speed
$W(v-1/K)=\tau$. In particular the normals are $U(0)$ and
$-V(\pi/2)$.

[closure.py](closure.py) integrates (1) by Taylor series with a
uniform **real** remainder bound. At every real time the absolute
column sums of the skew coefficient matrix and each of its derivatives are
less than 16, by $c+d,c+|v|,d+|v|<16$. Every frame entry satisfies
$|F^{(j)}|/j!\le16^j$. Indeed this holds at $j=0$. The normalized
product rule in (1) at $j$ gives the bound
$$
 \frac{1}{j+1}\sum_{l=0}^j 16^{j-l}\frac{16}{l!}\le16^{j+1}
$$
for the next normalized derivative. The same bound holds for $Y$
in positive orders by $Y'=T$. Use 64 equal steps of size
$h=\pi/128$ and polynomial degree 64. For every component the
Lagrange remainder is bounded by $(16h)^{65}<(2/5)^{65}$.
Each step takes the full balls from the preceding step, computes
the normalized derivatives by convolution, evaluates by Horner and
adds this error ball. The input root is recomputed in the same run.

The [result](closure.txt) gives
$$
 0.0855 <
 Y(\pi/2)\cdot\big(U(0)\times(-V(\pi/2))\big)
 <0.0856 .
$$
The product of half turns fixes the vector in the cross product
and translates the projection by twice this number divided by
$W$. Since the vector has norm at most one, after $m\ge1$
intrinsic periods the actual displacement in the normalized
length units satisfies
$$
 \|\gamma(m\pi/|W|)-\gamma(0)\|
 > m\,\frac{2(0.0855)}{0.2232}>0.766\,m .
$$
Reflection gives the same bound for $W<0$. Thus no repeat can
close, and embeddedness does not arise for this candidate.

## Reproduction

~~~sh
export PYTHONDONTWRITEBYTECODE=1 SW_MEM_GB=2 SW_THREADS=1
swarm/sw run X158 swarm/X158/survivor.py
swarm/sw run X158 swarm/X158/point_check.py
swarm/sw run X158 swarm/X158/closure.py
~~~
