# A factor count at the central simple zeros

**Update.** [bandwidth.md](bandwidth.md) proves the more general $D\ge d+r_{\rm res}$, with $r_{\rm res}$ counting nonzero central residues. The equality shape for simple central zeros below uses additional information from the vertical factors.

**CLAIM, internal proof.** This strengthens the bandwidth bound of [poles.md](poles.md) without an algebraicity or regular projection hypothesis. It also determines the exceptional possible shape at equality. The argument combines the continued simple zeros at resonance with monodromy on the high rational surfaces. There is no condition on singularities, on the order of pressure flattening, on the spectrum of the Cartesian embedding, or on the complementary bandwidth.

## 1. Statements

Take an analytic nonrotational filling with nonconstant pressure as in [poles.md, §1](poles.md). Let $P=|B|^2$ be Laurent polynomial on a collar in $Z=e^{ix},W=e^{it}$, with $x$ the primitive resonant QS angle on the selected torus. Write $D$ for the maximum absolute $Z$ degree on the collar. The central Laurent polynomial $P_0(Z)$ is nonconstant of degree $d$. Let $r=2h>0$ be the number of its **distinct simple** roots in $\mathbb C^*$, including both members of each reciprocal pair.

**Theorem.** Nonzero shear requires
$$
                          D\ \ge\ 3h .
$$
Equality requires **all** central roots to be simple, hence $h=d$. In particular a simple central profile requires at least **three times** its bandwidth in the QS coordinate. In the equality case the entire family on a small punctured neighbourhood must have the form
$$
 P=A(Z)\,U\,U^*,\qquad
 U=1+A(Z) Z^b H(W),\qquad |b|\le d,                                 \tag{1}
$$
where $A$ is positive and real on the circle, Laurent of degree $d$, with $A\to P_0$. Here $H$ is a nonzero polynomial in **strictly positive** powers only, with all coefficients tending to zero. Star denotes conjugation of coefficients and inversion of characters. The two factors $U,U^*$ are distinct and irreducible. Origin, complementary marking, and orientation can be chosen before applying the test. All coefficients of (1) have convergent Puiseux germs on each side in the direction $q$ (for $A$, ordinary analytic dependence suffices).

[Equality analysis](equality.md) excludes (1) for **all** $b$ under coefficient algebraicity in $q$ or the weaker no-alignment condition there.

## 2. The cost of a nonvertical factor

Suppose there is nonzero shear. The label $q$ and analyticity are as in [poles.md, §2](poles.md), with $q=0$ the resonance and active pressure on the punctured collar. The spectrum there is two-dimensional since an angular shell in this analytic filling is excluded. By [poles.md, Theorem 1](poles.md) the simple roots continue as $r$ distinct vertical factors $Z-\zeta_i(q)$, on which the zero is still simple and the logarithmic derivative $Z P_Z$ is independent of $W$. One can take a positive real degree-$h$ Laurent factor $A_0=Z^{-h}c(q)\prod_i(Z-\zeta_i(q))$ on the circle. For example take the product of the exterior factors normalized at zero times its star. These roots remain separated from every other factor at $|W|=1$.

Use the constant factor supports on a punctured finite root cover of [twosides.md, §3](twosides.md). Normalize each Laurent factor by a Puiseux scalar so all coefficients have finite limits with some nonzero limit, keeping a global Laurent unit. Since the limit product of the factors is nonzero, the remaining scalar has order zero. Every limiting factor has width zero in $W$, since widths add and the limiting product has width zero. Shift each to make that row the $W^0$ row. Apart from the continued simple vertical factors all limiting factors are nonzero at each of the continued centers by simplicity.

Let $Q$ be any other irreducible factor. At each sufficiently small real nonzero parameter,
$$
                   Q(\zeta_i(q),W)\ \text{is constant in } W .       \tag{2}
$$
In fact the product of all the other factors on this circle, after removing the one vertical factor, is a nonzero Laurent unit in $W$ by the derivative conclusion. Thus each factor is a Laurent unit there, and the $W^0$ coefficient of $Q$ there is nonzero by its limit. This gives (2), including for escaping components that had no finite roots of their own on the central torus.

Every nonzero coefficient of $W^j$ in $Q$ for $j\ne0$ therefore has **$Z$ width at least $r$**. In particular each nonvertical component, counted with its full multiplicity, costs at least this much width. It also cannot be a binomial translate of a subtorus, since after the shift it has a zero-index row and a nonzero-index row with at least two $Z$ exponents. Let $l$ be the number of nonvertical factors counting multiplicity. Then
$$
                            2D\ \ge\ (1+l) r.                       \tag{3}
$$
Here $l\ge1$ since the support is two-dimensional.

## 3. Excluding a mixed selection

We recall precisely what is needed from [monodromy.md, §§2–4](monodromy.md). At high primitive rational directions $q=m/n$ project by $z=Z^n W^{-m}$ and select the time roots inside the unit disk, as in [trace.md, §2](trace.md). The fraction selected on any factor is given by the winding formula there. In particular a self-reciprocal irreducible factor has fraction $1/2$. On a small interval to either side the property of a factor being mixed (fraction strictly between zero and one) is constant.

Use the finite lists of singular and logarithmic critical positions of monodromy.md. The following implication from its proof is useful. Suppose that whenever a pair of position germs satisfies
$$
 \log(Z_i/Z_j)-q\log(W_i/W_j)\equiv 2\pi i(u+v q),\qquad u,v\in\mathbb Q, \tag{4}
$$
**and** its translation $(Z_i/Z_j,W_i/W_j)$ carries one nonvertical component to another, that translation is a constant pair of roots of unity. This includes taking a component to itself. Then a mixed nonvertical factor must have constant logarithmic residue on the component at a generic real transcendental parameter. In particular it cannot be a simple pole.

To see the qualification about translations, in monodromy.md one uses congruence classes of high rational sequences to separate all pairs not satisfying (4). Other projected coincidences can be retained. In the rational monodromy difference continued to a transcendental direction, [clusters.md, Lemma 5](clusters.md) separates the changed inverse germs unless the two components themselves are translates by the ratio of their positions. A translation at the limiting parameter holds identically in the parameter for a generic choice, since comparing Laurent coefficients with the given position ratios is a finite analytic test. Avoid isolated coincidences for this finite list. Thus only (4) **with** the translation property can enter a single dependence group. Under the stated hypothesis the remaining translations are torsion, and the coset sums and finite Fourier inversion of monodromy.md, §4 apply unchanged. One includes also the finitely many constant torsion translations carrying components into one another, since the stabilizer of every non-binomial component is finite. This gives constancy of the residue. For a simple factor it contradicts [clusters.md, §5](clusters.md) without needing any smoothness assumption.

If $l=1$, all possible such translations stabilize one component. Its finite stabilizer consists of roots of unity, fixed as germs by discreteness. That component is simple and self-reciprocal by reality, so this is impossible. Hence $l\ge2$, proving the bandwidth inequality by (3).

## 4. The equality case

For $D=3h$ there are precisely two nonvertical factors counting multiplicity, each of width $2h$, and the only vertical factors are the $r$ continued simple ones. In each nonvertical factor, every nonzero $W$ frequency has coefficient a constant times **one and the same** Laurent monomial times $A_0$, since the full available $Z$ interval is used up by its roots. In particular, if (4) carries one such factor to another, it carries the zero-index row to the zero-index row. To verify this last point, both position ratios have finite nonzero limits. The $Z$ ratio does by exponentiating (4), since $q\log(W_i/W_j)\to0$ for Puiseux germs. In a finite root parameter the logarithm of the $Z$ ratio is then regular. A nonzero order of the $W$ ratio would give an uncancellable $q\log q$ term, impossible. Thus multiplication by these ratios preserves the property of a row of having nonzero limit. The normalized factors have precisely one such row and the comparison scalar has order zero.

Comparing any nonzero-index row now shows that the $Z$ ratio permutes the finite set of continued centers, hence is a constant root of unity. By (4) the $W$ ratio is also a constant root of unity. Thus the implication of §3 holds on both sides of zero.

**A doubled component.** First suppose the two copies are one factor of multiplicity two. By shifting it in $Z$ to have range $[-h,h]$ we can write
$$
 P=c A_0 Q^2,\qquad Q=C(Z)+A_0 H(W),
$$
where $C$ is nonzero at all $\zeta_i$ and $H$ has nonzero frequencies. The remaining unit is a scalar by the full ranges in $Z$ and the limiting zero row in $W$. The component is self-reciprocal so its selection is mixed. Hence its residue would be constant by §3, even at a higher pole. Here is a way to exclude this **without** a smooth tangency.

At the generic transcendental parameter use the residue in the time parameter $s$ on $(Z e^{q s},W e^s)$, a common rescaling of that in clusters.md. The vertical residue at $Z=\zeta_i$ is
$$
            a_i=\frac1{q\,c\,\zeta_i A_0'(\zeta_i) C(\zeta_i)^2}.
$$
Start the time line at $(\zeta_i,W)$ and let $W\to\infty$ if $H$ has a positive frequency, otherwise $W\to0$. On a sufficiently small fixed circle about $s=0$, $Q/H(W)$ tends to $A_0(\zeta_i e^{q s}) e^{j s}$ for the extreme frequency $j$, so $P^{-1}$ tends uniformly to zero there. Inside there is precisely the vertical pole and one time root of $Q$, simple as a root of $Q$ by the argument principle and different from the vertical root by $C(\zeta_i)\ne0$. Their residues sum to a quantity tending to zero. Constancy on the doubled component therefore makes every $a_i$ equal to the same number.

This contradicts the rational trace identity [trace.md, (2)](trace.md) by taking rationals tending to that parameter on one side. Indeed the unweighted sum is zero and $Q$ has fraction $1/2$. Subtract half that sum to leave only the vertical terms. Each vertical time trace equals $|m|a_i/n$: there are $|m|$ time roots and $ds=n\,d\log w$ for the unimodular time variable $w$. The vertical fractions are one for half the centers and zero for the other half by reciprocity, so the right side tends to zero. The left side is the positive full angular mean of $P^{-1}$, continuous at the chosen parameter. This rules out the doubled case.

**Two distinct components.** Both are simple so both must have pure selection on the high rationals on both sides. As in [twosides.md, §§2–3](twosides.md) normalize by winding zero and compare their fixed supports at small positive and negative parameters. Nonvertical factors then have **strict** $W$ support on one side of the constant monomial, with no other term of $W$ degree zero. This normalization still places the limiting row at zero, by continuity of winding on the real torus. The two factors are reciprocal after normalization to constant coefficient one. Their limits are one. The full limiting profile is therefore supplied by the $r$ simple centers, proving $h=d$.

Collect the vertical factors and residual scalar into $A$, real and positive on the circle since $P>0$ and the two other factors are reciprocal. Its extremal coefficients are nonzero at zero. Normalize the positive $W$ factor to $U$. The form of its nonzero rows proved above gives (1), with $|b|\le d$ since the constant monomial must also be in its $Z$ range. $A$ and $H$ have the stated limits and Puiseux dependence. In fact $A$ is analytic by taking the exponential of the $W$ mean of $\log P$ on the real torus as in [twosides.md, (3)](twosides.md). This proves the theorem.
