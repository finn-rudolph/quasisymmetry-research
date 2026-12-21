# The harmonic two-circle test

**Alternate proofs only.** The winding, modulus, rational, degree-one, small-modulus and counterexample conclusions here are already due to [X169 disk](../X169/disk.md), [94fc7088](../../knowledge/graph/94fc7088.md). See there for the remaining frequency tests. This note records a different convexity argument, a sign-change version of their crossing and a short one-mode-shift implicit function argument. These are auxiliary first-order facts and do not change the pair problem.

Let $F=P+\overline N$ be complex harmonic on a neighborhood of the closed unit disk, $P,N$ holomorphic there, $N(0)=0$. Suppose it is nonconstant and has modulus one on the unit circle, $k$ on $|z|=r$, $0<r<1$. Then $0<k<1$ by harmonic uniqueness and the strict maximum principle. Write
$$
      q=r^2,\quad A(z)=P(z)+N^*(1/z),\quad C(z)=P(z)+N^*(q/z),
      \qquad h^*(z)=\overline{h(\bar z)} .
$$

**Proposition 5.**

1. The windings on the two circles agree, say $w$.
2. $k\le r^{|w|}$, with equality only for the monomials $cz^{|w|}$ or $c\bar z^{|w|}$, $|c|=1$.
3. For rational data only those monomials occur.
4. For any nonmonomial, $k>1/3$ and $\log(|C|/k)$ on the unit circle takes both signs. The analytic function
$$
   W(z)=1+k^2-(P(z)-P(qz))(N(z)-N(qz))
$$
hits the open real segment $(-2k,2k)$ inside the unit disk.

## 1. Winding

In the closed annulus $q\le |z|\le1$,
$$
    C(z)\big(N(z)+P^*(q/z)\big)=k^2
$$
by holomorphic continuation from $|z|=r$. Thus $C$ has no zeros there. On $|z|=1$,
$$
      C(qz)=k^2/\overline{C(z)},\qquad
      C(z)+C(qz)=A(z)+F(qz).
$$
The sum on the left has the phase of $C(z)$, and the sum on the right has the winding of $A$ since $|F(qz)|<k$. This proves part 1.

## 2. Strict convexity

Write $F(e^{i\theta})=\sum_{j\in\mathbb Z}a_j e^{ij\theta}$. By harmonic extension,
$F(r e^{i\theta})=\sum_j r^{|j|}a_j e^{ij\theta}$. Thus
$$
 \pi_j=k^{-2}q^{|j|}|a_j|^2
$$
is a probability distribution with mean $w$ by integrating $\overline F\partial_\theta F/(i k^2)$ on the inner circle. Now
$$
 \frac1{k^2}=\sum_j\pi_j q^{-|j|}
              \ \ge\ q^{-\sum_j\pi_j|j|}
              \ \ge\ q^{-|w|}.
$$
Equality needs constant $|j|$ and common sign on the support. Hence a single nonzero frequency. The winding used here can be taken from the inner circle alone.

For rational $P,N$, [M183, Theorem D.2](../M183/result.md) already gives $k=r^{|w|}$. Part 2 therefore proves part 3, including arbitrary orders and multiplicities of the zeros and poles. In M183's reduction the nonzero holomorphic derivative at zero selects $F=cz$.

## 3. A remaining crossing

On $|z|=1$ let $V=A\overline C$, of winding zero by part 1. Then
$$
 W=V+k^2/V,\qquad
 \Re W=1+\Re(\overline A F(qz)).
$$
The latter follows by multiplying $C(z)+C(qz)$ by $\overline A$ and taking real parts. In particular $\Re W>1-k$ throughout the disk.

Suppose $|V|\ge k$ everywhere on the boundary, or $|V|\le k$ everywhere. If $|V|\equiv k$, $W$ is real on the boundary with values at most $2k$, impossible at $W(0)=1+k^2$. Otherwise there are finitely many boundary contacts by analyticity. For any $c\in(-2k,2k)$ other than their images, let $\alpha,\beta$ be the two roots of $v+k^2/v=c$. They have modulus $k$. The winding of $W-c=(V-\alpha)(V-\beta)/V$ is zero. Indeed each numerator factor has winding either that of $V$ or zero by the one-sided modulus condition and homotopy. The argument principle and open mapping then show that $W$ avoids the entire closed cut $[-2k,2k]$ in the open disk.

If $W$ avoids this cut in the disk, the unique solution $v$ to $v+k^2/v=W$ with $|v|>k$ is holomorphic there. Its boundary modulus is the larger of $|V|$ and $k^2/|V|$ by continuity of the unordered pair of moduli. Also $v(0)=1$. Under either one-sided condition above, taking the logarithmic mean gives
$$
         \big\langle |\log(|V|/k)|\big\rangle=\log(1/k).
$$
But $|V|=|C|$, and its signed logarithmic mean relative to $k$ is $w\log(1/r)$ by zero freeness of $C$ in the annulus and its winding. Thus a one-sided sign forces equality in part 2.

For $k\le1/3$ the bound $\Re W>1-k$ already excludes any boundary contact $|V|=k$, hence gives the same conclusion.

Conversely if $W$ avoided the cut in the open disk, the same $v$ would equal one of the two analytic roots $V$ or $k^2/V$ on a thin interior collar, using $V(z)=A(z) C^*(1/z)$ there. The roots are distinct in that collar, so the choice is fixed by connectedness. This precludes any sign change on the boundary. Since $W$ is nonconstant when the sign changes, the open mapping theorem gives a value in the open cut even if the first contact in the interior is an endpoint. This proves part 4.

## 4. Monotone winding one

**Proposition 6.** If the phase on the outer circle is monotone of winding $1$ or $-1$, then $F$ is a monomial. No rationality or size assumption. It suffices that the outer trace be a homeomorphism. This includes weak monotonicity at degree one since the trace is analytic.

Conjugate if necessary to take positive winding. Here is an elementary disk argument for univalence. For each unit vector $e$ and any given interior point, compose the real harmonic function $u=e\cdot F$ with a disk automorphism taking zero to that point. On the boundary $u-u(0)$ changes sign precisely twice, since $|F|<1$ inside and the boundary map is a homeomorphism. There is a real affine function on the plane with the same boundary signs, using the chord through the two zeros. Its integral against $u-u(0)$ on the circle is strictly positive. By the mean value identity the constant term contributes zero, so a first harmonic is nonzero and the gradient at zero is nonzero. Varying $e$ proves that $F$ is a local diffeomorphism. It maps the disk properly to the disk, hence bijectively and orientation preservingly by degree one. In particular $|P'|>|N'|$ inside.

Fix $|z|=1$, and put $D=P(z)-P(qz)$, $E=N(z)-N(qz)$, $w_*=F(z)-F(qz)$. Lift the straight segment of velocity $w_*$ from $F(qz)$ to $F(z)$ by this inverse, giving a path $\gamma$ ending at $z$ by the boundary homeomorphism. At each parameter $0\le t<1$ we have
$$
      2\Re\{\overline{w_*}\,(P\circ\gamma)'\}-|w_*|^2
                      =|(P\circ\gamma)'|^2-|(N\circ\gamma)'|^2>0 .
$$
Integration and passage to the endpoint give $|D|^2-|E|^2=2\Re(\overline{w_*}D)-|w_*|^2>0$.

Now $D=A-C(qz)$, $\overline E=A-C(z)$. Writing $x=|C(z)|$, $y=k^2/x$, the common phase of $C(z)$ and $C(qz)$ gives
$$
      |D|^2-|E|^2=(x-y)\frac{1-|F(qz)|^2}{x+y}.                    \tag{1}
$$
This follows by subtracting the two squared distances and using $C(z)+C(qz)=A(z)+F(qz)$. Hence $|C|>k$ on the whole boundary, and Proposition 5 concludes.

## 5. Counterexamples to the general conjecture

**Proposition 7.** For *every* $0<r<1$, there are nonconstant real-analytic complex harmonic functions of constant modulus on the two circles, with $P'(0)\ne0$, winding zero and $k$ arbitrarily close to one. In particular the [M183 §5.5 conjecture](../M183/result.md) without a winding or monotonicity condition is false. All these examples are nonrational by Proposition 5.

Fix $a>0$. Use the real-even space of Fourier series with absolutely summable coefficients weighted by $e^{a|j|}$, and write $\mathcal P$ for harmonic extension evaluated on the circle of radius $r$. It multiplies mode $j$ by $r^{|j|}$. In the complex Fourier spaces this maps width $a$ boundedly into width $a+\log(1/r)$, and each such space is a Banach algebra. Let $\Pi_*$ omit the constant coefficient. With $f(\theta)=\cos\theta+v(\theta)$, $v$ real even with modes $j\ge2$ in cosine notation, solve
$$
     \mathcal G(\epsilon,v)=
           \Pi_*\,\frac{|\mathcal P\exp(i\epsilon f)|^2}{\epsilon^2}=0 .
$$
This is real analytic into the mean-zero real-even space of the larger width, including at $\epsilon=0$ where it equals $\Pi_*[(\mathcal P f)^2-\mathcal P(f^2)]$. The numerator vanishes to order at least two by reality and the removal of its constant. At $(0,0)$ the value is zero. Its $v$-derivative there acts by
$$
 \cos(j\theta)\longmapsto
 2\Pi_*\left(r\cos\theta\,r^j\cos(j\theta)
                 -\mathcal P(\cos\theta\cos(j\theta))\right)
       =-(1-r^2)r^{j-1}\cos((j-1)\theta),\qquad j\ge2 .
$$
This is an isomorphism between the specified spaces because the weight gain exactly cancels the diagonal factors, up to fixed constants. The analytic implicit function theorem supplies $v(\epsilon)$ near zero with $v(0)=0$, even in $\epsilon$ by uniqueness.

Take $F$ to be the disk harmonic extension of $\exp(i\epsilon f)$. It is analytic beyond the closed disk, with
$$
 P'(0)=i\epsilon/2+O(\epsilon^2),\qquad
                  k^2=1-(1-r^2)\epsilon^2/2+O(\epsilon^4).
$$
Thus small nonzero real $\epsilon$ works. Its phase on the outer boundary oscillates with zero winding, as does the inner trace by part 1.

## 6. What this means in the X144 limiting test

In the [M183 §4](../M183/result.md) single-frequency necessary problem, where the leading positive time frequency has nonzero positive first meridional coefficient, the two windings always agree. With monotone outer phase and winding $\pm1$, only $cz$ survives. In particular a pair cannot use the negative degree-one spacing of X144, even with arbitrary analytic waveform at that frequency. For this conclusion the outer phase must be monotone, as required in the regular limiting selection below. The result is a rigidity statement for the harmonic test only.

To see why Proposition 7 does not construct an angular QS pair, use [the one-turn selection test](../../knowledge/graph/93bf8dad.md) with $t=m\tau$ and a nonvanishing coefficient of $e^{it}$ whose phase is $K(s)$. In the seed scaling of [X144 (1) and §5](../X144/transverse.md), the actual magnetic covector on a section curve evaluates as $\beta_s=m\epsilon_{\rm tube}^2 b_s$ with $b_s$ bounded in a regular limit. Multiplying the phase equation (1.1) of M183 by $m$ gives
$$
                 K'-\kappa b_s=(w-\kappa\langle b_s\rangle)\alpha',
                  \qquad \alpha'>0 ,
$$
since $m^2\epsilon_{\rm tube}^2=\kappa$ and the winding is $w$. Thus under $C^1$ convergence of the lifted phases as $\kappa\to0$ and bounded $b_s$, the limiting phase is weakly monotone in the direction of $w$ when $w\ne0$. At $w=0$ it is constant, since one side bounds $K'$ by a quantity tending to zero, with the sign fixed on each circle, and $K'$ has zero mean. This contradicts the nonconstant outer trace of Proposition 7. That proposition addresses a genuine mathematical gap in the modulus test, not the physical question. X169 [double.md](../X169/double.md) excludes nonmonomial leading data even at multiple winding by the second fast harmonic under its hypotheses.
