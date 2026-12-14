# The first simultaneous scale of two reciprocal factors

**CLAIM, internal proof.** A nonlocal exclusion for **arbitrary finite bandwidth and pole order**, allowing analytic coefficients with persistent moving alignments. It addresses the exceptional alignments left by [monodromy.md](monodromy.md) and [equality.md](equality.md). A simple special case only needs the orders of the Fourier coefficients. A more general version uses the two polynomials on a first scale where their roots can collide. It is important that a whole group of leading positions can be treated together, even if the leading projection is many-to-one.

## 1. The family and a test using only orders

Use the analytic nonrotational filling with nonconstant pressure, one resonant QS torus, and the angular coordinates of [poles.md, §1](poles.md). Suppose contrary to the zero-shear conclusion that the direction $q$ is a regular label. Write $Z=e^{ix},W=e^{it}$ with direction $(q,1)$ and $q=0$ the selected torus. Work on just the side $q>0$, by reversing $x$ if necessary. Assume on that side
$$
 \begin{split}
 |B|^2=P^k,\quad &P=A(q,Z)\,U(q,Z,W)\,V(q,Z,W),\qquad V=U^*,\\
 &U=1+\sum_{(a,j)\in S} c_{aj}(q)Z^a W^j,\qquad j>0,\quad
              c_{aj}(q)\sim b_{aj} q^{\nu_{aj}},\quad \nu_{aj}>0 .
 \end{split}                                                    \tag{1}
$$
Here $k$ is any positive integer, $S$ is finite nonempty, $b_{aj}\ne0$, coefficients have convergent Puiseux expansions, and star is conjugation and inversion of both characters on real parameters. The univariate Laurent polynomial $A$ is real positive on the circle, also with Puiseux coefficients and a nonconstant positive limit. First assume its absolute degree stays equal to that of its limit. We relax this below. The cases $k=1,2$ include squared strength and strength respectively. No irreducibility or reducedness of $U$ is assumed. Unlike a general spectral factorization in $W$, the constant row of $U$ here is identically one **as a function of $Z$**.

Suppose at least two slopes $a/j$ occur. Define
$$
 \lambda=\min_{a/j>b/h}
 \frac{\nu_{aj}/j+\nu_{bh}/h}{a/j-b/h}>0,\qquad
 \sigma=\max_{a,j}(a\lambda-\nu_{aj})/j
        =\min_{b,h}(b\lambda+\nu_{bh})/h .                         \tag{2}
$$
The pairs run through $S$. Equality of the last two quantities follows by the definition of the minimum. All these numbers are rational. They give the first scale, in increasing $\lambda$ from zero, at which the two systems of inequalities cease to have strict simultaneous solutions.

**Theorem 1.** If **a unique ordered pair of terms** realizes the minimum in (2), nonzero shear is impossible.

For example take any fixed positive nonconstant $A(Z)$ and
$$
                U=1+q^\nu A(Z) Z^b H(W),                           \tag{3}
$$
where $\nu$ is a positive integer, $b$ is any integer, and $H$ is any nonzero polynomial in strictly positive powers. For $b\ne0$ the minimum is unique. Indeed writing $d=\deg A$, the maximum and minimum in (2) use the $Z$ exponents $b+d,b-d$, respectively. For $b>0$ the maximizing numerator at the first meeting is positive, so it uses the smallest $W$ index, and the minimizing one uses the largest. For $b<0$ the signs and choices reverse. The case $b=0$ with an arbitrary fixed $H$ is also excluded by the argument in §5. The extra factor $A$ in (3) makes the vertical residue test automatic for $k=1$ and simple roots. More generally (2) allows arbitrary entering orders in the coefficients of $U$, with no algebraicity in the direction parameter. The unique-pair test is unaffected by arbitrary Puiseux perturbations preserving the leading terms of a fixed support.

The factorization (1) is also a necessary form in the pure-selection regime on both sides of resonance from [twosides.md, §3](twosides.md). It arises before any disjointness conclusion there. In applications starting from an arbitrary finite polynomial one must separately justify this factorization, for instance by [monodromy.md, §§2–5](monodromy.md) under its pure-selection hypotheses, or [triple.md](triple.md) at equality. A nonvertical factor whose limiting row has more than one monomial need not have this form.

## 2. A more general test

Set $Z=q^{-\lambda}\xi$, $W=q^\sigma y$. In this scaling $U,V$ have finite limits
$$
 B(\xi,y)=1+\sum_{\max}b_{aj}\xi^a y^j,\qquad
 C(\xi,y)=1+\sum_{\min}\overline{b_{bh}}\xi^{-b}y^{-h}.             \tag{4}
$$
The two sums are over the respective extremizers in (2). This notation $B,C$ is local to the polynomial argument. For $A$ write
$$
              q^\kappa A(q,q^{-\lambda}\xi)\longrightarrow A_*(\xi)
$$
with the unique $\kappa$ giving a finite nonzero Laurent polynomial. For fixed degree $d$ this is $\kappa=\lambda d$, $A_*=A_d(0)\xi^d$. Otherwise allow any finite bound on its support assuming $A_*$ is nonzero at every intersection of $B,C$ in the algebraic torus.

We use two tests on (4).

1. The affine intersections $B=C=0$ in $(\mathbb C^*)^2$ are transverse.
2. For every real $p$, maximize the exponent of $\xi$ plus $p$ times the exponent of $y$ in each polynomial separately. Set $\xi=1$ in the maximizing faces. The two resulting polynomials in $y$ have **no common root in $\mathbb C^*$**. Only finitely many $p$ need be examined, since a monomial never vanishes there.

**Theorem 2.** These tests exclude nonzero shear under (1)–(2), allowing also the extension for $A$ just stated. Test 1 admits a weakening in §5. The theorem includes Theorem 1 since for two binomials the exponent vectors of the nonconstant terms are linearly independent. In that case both tests follow at once, even with many affine points above a single $\xi$.

## 3. Passing aligned principal parts to a limiting trace

At any small positive rational $q=m/n$ in lowest terms, the line integral of $P^{-k}$ is constant by [poles.md, §2](poles.md). In the unimodular characters of [trace.md, §2](trace.md) select the time roots inside the unit disk over a regular point of the base circle $|Z^nW^{-m}|=1$. Every root of $V$ is selected, no root of $U$ is selected. Indeed all nonconstant exponents of $U$ have strictly positive pairing with $(m,n)$ for $q$ small and the sum of the coefficient moduli is less than one. Thus on the base circle $U$ has no root in the closed time disk. Reciprocation proves the assertion for $V$. Each vertical component has pure selection too. The two selections have no common component, by the unit-circle test and the monomial extreme time coefficients at high primitive height. Clearing fixed powers and using resultants, one can shrink the interval so the same absence of common components holds throughout. In fact the coefficient germs are convergent Puiseux germs and a persistent common component is impossible at the rationals. The $W^0$ row of $U,V$ excludes vertical factors in them.

The sum of time residues on the selected components is a meromorphic function of the base, constant by that line integral. At a finite nonzero base point a singularity can occur only at an affine intersection of opposite selections. A full local cluster contributes a holomorphic function by contour integration. There are no escaping roots over such a base point by the monomial extreme coefficients. At each of the finitely many distinct affine intersection positions $(Z_i,W_i)$ compute the principal part of the sum of the local selected residues in
$$
        \ell=\log(Z/Z_i)-q\log(W/W_i),\qquad
                         \text{time differential }d\log W.         \tag{5}
$$
The local relative coordinates vanish at the indicated point. As in [equality.md, §1](equality.md), both conversions to the true base and time are the same for every position over one projected value. The positions have Puiseux expansions by elimination. The coefficients of the principal parts are analytic on a small punctured interval with bounded order, by Weierstrass preparation and separating the two pole groups by a resultant as in that section. Equivalently one can use convergent series around each position over the field of meromorphic germs in a finite root of $q$. The relative monomials are $\exp(a\ell+(aq+j)\log(W/W_i))$ times Puiseux coefficients, so the needed finite coefficients are meromorphic over that field. None of the time restrictions is identically zero for generic $q$ by distinctness of the directional frequencies.

Apply the alignment lemma of [trace.md, §5](trace.md) at each negative Laurent order. The principal parts must add to zero **separately in every class**
$$
                \log(Z_i/Z_j)-q\log(W_i/W_j)
                             \equiv2\pi i(u+v q),\quad u,v\in\mathbb Z.
                                                                    \tag{6}
$$
Such positions have the same leading monomial of $Z$ and the same order of $W$. Indeed exponentiation first gives $Z_i/Z_j\to1$. Taking the regular logarithm of this ratio, a nonzero order of $W_i/W_j$ would introduce an uncancellable $q\log q$. This uses no algebraicity of the coefficient functions.

Take any affine intersection $(\xi_0,y_0)$ in (4). By test 1 it has a unique nearby position in the scaled family. All partners under (6) must be above the **same limiting $\xi_0$**, with finite nonzero scaled $y$, so are of this kind too. There is no vertical contribution there because $A_*(\xi_0)\ne0$. Now multiply the principal parts by $q^{-k\kappa}$ and pass to the limit. We give details to justify convergence also when one projection is ramified. Near the point use (5) and $w=\log(y/y_i)$, so $\xi=\xi_i\exp(\ell+q w)$. In these coordinates the two scaled factors are holomorphic including the limit and restrict at $q=0,\ell=0$ to non-identically-zero functions of $w$ by their constant rows. Take a small circle in $w$ isolating the intersection roots. For all small parameters and $\ell$ they stay off the boundary. The sum of the residues in this disk on $V$ is holomorphic for $\ell\ne0$ small, since the two groups can meet only at the unique intersection, at $\ell=0$. On a small fixed circle in $\ell$ these sums converge uniformly to the corresponding sums for $C$ in
$$
                  \frac{d\log y}{(A_*(\xi) B(\xi,y) C(\xi,y))^k},
                 \qquad \ell=\log(\xi/\xi_0).
$$
Indeed separate the two groups by local contours at each point of the fixed circle and use compactness. This proves convergence of every principal coefficient by contour integration. Summing the zero identities in all the classes over $\xi_0$ now shows that the full limiting trace
$$
             T(\xi)=\sum_{C=0}
                  \operatorname{Res}\frac{d\log y}{(B C)^k}         \tag{7}
$$
has no pole at $\xi_0$, since the common factor $A_*^{-k}$ is a unit near that value. This use of the **whole principal part** deals with arbitrary powers.

The trace is a rational function by symmetry of roots. It is regular at all other finite nonzero $\xi$ as well. The constant term of $C$ at $y=\infty$ is one, and that of $B$ at $y=0$ is one. Roots of $C$ can disappear at zero, but enclosing them and zero in one small circle gives a regular contribution, since generically the differential has no pole at zero. Thus $T$ would be regular on $\mathbb C^*$.

## 4. Why the limiting trace has a pole

Make a finite cover and a monomial change
$$
           \xi=t^L,\qquad y=t^{-L\sigma/\lambda} z
$$
with $L>0$ integral and $L\sigma/\lambda$ integral. Every nonconstant term of **both** polynomials now has strictly positive $t$ degree, by (2) and $\nu>0$. For $t\to0$ all roots of $C$ are inside $|z|=1$, and all roots of $B$ outside. This follows by the respective constant rows and the uniform smallness of the other terms on the circle. The full trace (7) is the normalized integral there and tends to **one**.

At $t\to+\infty$ it tends to **zero**. Here is the root count argument in the original variables. For $\xi\to+\infty$ use the finitely many scales $y=\xi^p z$ at which the maximum exponent $h_C$ in test 2 is attained by two or more terms. On compact subannuli in $z$,
$$
              \xi^{-h_C} C(\xi,\xi^p z)\to C_p(z),
       \qquad \xi^{-h_B} B(\xi,\xi^p z)\to B_p(z)
$$
with the face polynomials of test 2. All roots of $C$ are captured on small fixed circles about nonzero roots of the $C_p$, by the argument principle. Indeed the differences of extreme $y$ indices on consecutive maximizing faces telescope to the full $y$ width as $p$ increases from minus infinity to plus infinity. By test 2 the circles can be chosen to enclose no roots of $B$. On each circle the integral is $O(\xi^{-k(h_C+h_B)})$. Both maxima are nonnegative by the constant terms and at least one is positive: if $p\ge-\sigma/\lambda$ every nonconstant term of $B$ has positive exponent, and otherwise the same holds for $C$. This proves the assertion.

A rational function regular on $\mathbb C^*$ cannot have those two different finite limits at zero and infinity. This contradiction completes the proof. $\square$

## 5. Weaker tests and the centered example

The transversality in test 1 was used solely for the **unique position** in each small scaled neighbourhood. Persistent higher contact at a single position works just as well, by the same argument with contours. If a limiting intersection splits into several nearby ones, the following more general condition suffices. Require the limiting intersections isolated. For each common limiting $\xi_0$ choose one local logarithm of $y$ in each small disk about a limiting $y_0$. Require that for all pairs aligned by (6) above this $\xi_0$,
$$
            \log(\xi_i/\xi_0)-q\log y_i
              =\log(\xi_j/\xi_0)-q\log y_j
$$
in these choices, using the small logarithms of the $\xi$ ratios. Thus no extra turns are needed to match aligned relative bases. Then in each disk use $\ell=\log(\xi/\xi_0)-q\log y$ as the common base coordinate before taking principal parts. The sums of the local selected traces over these disks are holomorphic on a fixed small base disk for small $q>0$ since the principal parts at each moving center cancel by (6). The contour limit on a fixed $\ell$ circle gives the same result. If there is just one position near each limiting point, no choice of lifts is needed by §3.

For $b=0$ in (3), $\lambda=\nu/d,\sigma=0$. Up to a common nonzero factor in the nonconstant terms, (4) is
$$
       B=1+a_d \xi^d H(y),\qquad C=1+a_d \xi^d H^*(y),
          \qquad a_d=A_d(0).
$$
Test 2 need not hold, since the two $H$ polynomials may vanish simultaneously. But the conclusion of §4 that $T$ has a finite nonzero pole still holds. Vary $a_d \xi^d=-r$ for real $r>0$. Let $a$ be the largest positive real value attained by $H$ on the closed unit disk, positive by openness at zero and attained on the circle. For $0<r<1/a$ the trace is the circle average of $|1-rH(y)|^{-2k}$ by the same root separation as at $r=0$. At $r\uparrow1/a$ it diverges. For example near a boundary preimage $e^{i\theta_0}$ bound the modulus above by a constant times $1/a-r+|\theta-\theta_0|$. This proves that $T$ has a pole without any simplicity assumption there.

For (3) itself the actual intersections satisfy $H(W)=H^*(W)$, independent of $q$, so each scaled position in the algebraic torus persists **without splitting**, since the equation in $\xi$ has a simple root. Thus (3) is excluded also for $b=0$. More generally for analytic perturbations of the centered leading data one can use the same pole and the condition on the lifts just given, or simply require every preimage intersection over the pole to be transverse. The divergence proof uses the full leading polynomial, including all its phases.

For $b\ne0$ the example calculation for (3) also works with $A$ of stable degree varying analytically in $q$. At $b=0$ it still works with such $A$ and the fixed $H$. Outside the single-pair test, a common root of faces at infinity or splitting with incompatible logarithmic lifts can still foil this method. The whole result concerns necessary line means at accumulating rational surfaces, without a restriction on the Cartesian shape of the torus.
