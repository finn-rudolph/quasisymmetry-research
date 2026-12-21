# Projective motions of unparameterized magnetic lines

**CLAIM. Theorem P.** In an analytic filling in [the brief](BRIEF.md) suppose a local infinitesimal projective transformation $K$ on some nonempty open subset sends magnetic lines to magnetic lines, allowing reparametrization. Thus $[K,B]$ is parallel to $B$ and in Cartesian coordinates
$$
             K(x)=a+(M-d I)x-(c\cdot x)x,\qquad
             T=\begin{pmatrix}M&a\\ c^T&d\end{pmatrix},\qquad
                       \operatorname{tr} T=0 .
$$
If $c\ne0$, one nonconstant angular QS torus suffices for a physical rotation commuting with $B$ throughout the connected solid. In fact unless $B\cdot c=0$ everywhere, even before selecting a torus the pressure is constant and current is zero. With $c=0$ use [Theorem H](motion.md) for two angular tori of independent helicity. Thus Theorem H extends to the full projective group of lines. All preservation statements there apply by [E §§1 and 5](lines.md).

Only the infinitesimal motion on the open set is assumed. The ambient fractional-linear maps need not preserve any domain, axis or level. I give the algebra and analytic continuation details since there are several ways that poles in a projective chart could invalidate a metric argument. The vacuum part uses also [projective-vacuum.md](projective-vacuum.md).

## 1. Pullback and an invariant covector

The commutator condition continues analytically to the whole solid. Use
$$
   \binom{Z}{P}=\exp(tT)\binom{x}{1},\qquad \varphi_t(x)=Z/P,
   \qquad N=P\,dZ-Z\,dP .
$$
Here $d$ on functions denotes spatial differentiation. Thus $d\varphi_t=P^{-2}N$, and the Jacobian determinant is $P^{-4}$ by the determinant-one homogeneous matrix (or by the divergence of $K$). The equations derived from the motion require only a local time interval at each point. We have
$$
 \varphi_t^*B=f P^4 B,\quad B f=0,\quad
 \varphi_t^*B^\flat=f\alpha,\quad
 \alpha=(N^T N B)^\flat,\quad V=\alpha(B),\quad U=d\log f.
$$
The second equality follows from preservation of divergence zero under pullback with the pulled-back volume. For $p_t=p\circ\varphi_t$, force balance gives
$$
        A=f^{-2}dp_t=P^4(\eta-VU),\qquad \eta=i_B d\alpha .
$$
Both $A,U$ are invariant under the magnetic flow by $B p_t=Bf=0$. Thus
$$
            (4(BP)V+P BV) U=4(BP)\eta+P\,\mathcal L_B\eta .           \tag{1}
$$

Use the exponential polynomial parameter ring of [conformal §1](conformal.md), now with coefficients in the field of fractions of analytic functions on a small connected spatial open set, complexified. All polynomial time identities are identities in this ring. The spatial derivatives act only on the coefficients. Any finite number of meromorphic functions needed can equivalently be treated as germs on a smaller patch. Factorization and valuations below are in this ordinary polynomial and Laurent polynomial ring over a field.

## 2. A moving denominator

Assume $c\ne0$ and $B\cdot c$ not identically zero. Then there is a prime factor $D$ of $P$ with $BP$ nonzero modulo $D$. Indeed $P$ is squarefree over the spatial coefficient field. Over the original complex parameter ring with the $x$ variables adjoined it is primitive and linear in $x$ and nonconstant, since the coefficient row belongs to an invertible matrix. It stays irreducible on inverting spatial polynomials, as it is not associated to a spatial polynomial by $P(0,x)=1$ and the nonconstant spatial derivative in time at zero. It is also coprime to $Z\cdot Z$. In fact at $P=0$ the three-vector $Z$ ranges over an affine plane in three-space over the parameter fraction field by invertibility. The rank-three quadratic cannot vanish on that plane. Squarefreeness and coprimality persist upon extending the rational function field in $x$ to the spatial coefficient field. For example test degree by degree in each active parameter over the fraction field of the others by discriminants and resultants. A common or repeated nonunit factor would be detected in some variable by positive degree after removal of Laurent monomials. If $P$ divided $BP$, comparison of extreme exponents in each variable would make the quotient spatial only, since the support of $BP$ is contained in that of $P$. The quotient is zero at time zero. But the first time derivative of $BP$ there is $B\cdot c$.

At the chosen factor $V=(Z\cdot Z)(BP)^2\ne0$ modulo $D$. Thus (1) gives a rational $U$ regular there. Consequently $A$ is rational and vanishes modulo $D$. A nonzero rational invariant covector cannot have strictly positive valuation at this factor. If $A=D^k A_0$ with $k>0$ and $A_0$ regular and nonzero modulo $D$, the leading derivative in $\mathcal L_B A$ is $kD^{k-1}(BD)A_0$. Here $BD$ is nonzero modulo $D$ by choice. Thus $A=0$, so $dp=0$ at the identity and throughout the solid.

Now $J=\lambda B$, $B\lambda=0$. Pullback of $dB^\flat=\lambda i_B d\mathrm{vol}$ gives
$$
                d\alpha+U\wedge\alpha=(\lambda\circ\varphi_t)i_B d\mathrm{vol}.
$$
The coefficient on the right is rational by this formula, regular at $D$ and invariant under $B$. Modulo $P$, $\alpha=(Z\cdot Z)(BP)dP$. Thus the left side wedged with $dP$ vanishes modulo $D$, including the derivative term since $\alpha$ differs from a multiple of $dP$ by a multiple of $P$. But $BP$ is nonzero modulo $D$. The same valuation argument now gives $\lambda=0$. This proves the claimed preliminary alternative without any angular assumption. If $B\cdot c=0$ identically, the plane-foliation result [X169 turning](../X169/turning.md) already suffices with the angular torus.

## 3. Vacuum normalization is rational

We may henceforth assume vacuum. We may exclude planar trajectories on any open set, by [X169 planar](../X169/planar.md), [linked](../X169/linked.md), since in vacuum the angular selection gives the azimuthal field or a contradiction in that case. Equivalently $\det(B,\nabla_B B,\nabla_B\nabla_B B)$ is not identically zero.

We claim that on a spatial patch either $U=0$ already or
$$
                    f^{-1}=I
$$
is a Laurent polynomial in the same parameters with analytic spatial coefficients, $B I=0$. Indeed the pullback of the closed vacuum form is cohomologous to the original by the local isotopy on compact curves. If all trajectories close, on a regular product patch let $\langle\cdot\rangle$ denote the magnetic time integral on a full orbit. Then $I=\langle V\rangle/\langle B^2\rangle$. These integrals have analytic coefficients locally, since the period is analytic by local return to a transverse section in a collar with common primitive class (see [finite §1](finite.md)).

If some line is nonclosed, $f$ for sufficiently small times on a compact regular collar is constant on the tori by density of irrational tori and $Bf=0$. Suppose some such $f$ has a nonzero spatial derivative. It then supplies an analytic regular label on a smaller compact collar. Use as $\langle\cdot\rangle$ the integral on each torus with volume disintegrated by this label. This measure is invariant under $B$, so again $I=\langle V\rangle/\langle B^2\rangle$ by exactness of the difference of the covectors. The coefficients are analytic in that label. For instance identify the tori by the flow of the analytic label gradient divided by its squared norm, and integrate the resulting locally uniformly analytic functions on one compact torus. If no such $f$ exists then $U=0$ on a collar for small motion times, which is sufficient.

## 4. A pole would give straight trajectories

In the second alternative of §3 we have $U=-d\log I$. Suppose there is a pole. Choose a prime $D$ dividing $I$ with $dD\ne0$ modulo $D$. Such a factor is necessary since only logarithmic derivatives of factors can have poles. Then $BD=0$ modulo $D$ by $B I=0$, so $B$ acts as a derivation on the quotient and its fraction field.

The factor $D$ does not divide $P$. Otherwise all $B^k P$ vanish modulo $D$, $k\ge1$. Since $P$ is affine in $x$, the last row's spatial part would annihilate $B,\nabla_B B,\nabla_B\nabla_B B$ modulo $D$. That row part is nonzero there by homogeneous invertibility and $P=0$. This contradicts the determinant hypothesis of §3, as every nonzero spatial coefficient remains nonzero in the parameter quotient.

Thus the projective metric $g=(d\varphi_t)^T d\varphi_t$ is invertible modulo $D$. Since $d\alpha+U\wedge\alpha=0$, taking the residue gives
$$
       dD\wedge\alpha=0\pmod{D},\qquad g(B,\cdot)=a\,dD\pmod{D}
$$
for a nonzero scalar $a$ in the quotient fraction field. This is the null normal condition on the divisor. We spell out why it forces straightness with no real-point requirement on the divisor.

Lift $a$ to a rational function regular at $D$. Then $B-a\,\operatorname{grad}_g D$ is a multiple of $D$ with regular rational coefficients. Also $g^{-1}(dD,dD)$ is a multiple of $D$ by $BD=0$ modulo $D$. Take its spatial gradient with respect to $g$ **before** reducing. By differentiation of that product the result modulo $D$ is parallel to $\operatorname{grad}_g D$. The identity
$$
    \nabla^g_{\operatorname{grad}_g D}\operatorname{grad}_g D
                  =\tfrac12\operatorname{grad}_g(g^{-1}(dD,dD))
$$
then gives $\nabla^g_B B$ parallel to $B$ modulo $D$, since differentiating a multiple of $D$ along $B$ preserves that divisibility. All formulas are rational identities for the pulled-back Euclidean metric. But
$$
                    \nabla^g_B B=\nabla_B B-2(BP/P)B
$$
by the second derivative of the projective map. Thus the spatial vector $B\times\nabla_B B$ vanishes modulo $D$ and hence identically. A nonvanishing straight trajectory contradicts bounded recurrence. This excludes every pole.

Consequently $U$ is polynomial over the Laurent ring and is zero by $I U=-dI$, comparing extreme exponents and using the value at time zero. This also covers a unit $I$. Thus $[K,B]=-(\operatorname{div}K) B+\kappa B$ with $\kappa$ a spatial constant, first on the patch and then globally by analyticity. Indeed differentiate $f$ at time zero using the Jacobian rule. The flow pullback therefore has $f=\exp(\kappa t)$ on every patch.

## 5. Compactness in four dimensions

Write $b=(B,x\times B)$, the six coordinates of $(x,1)\wedge(B,0)$ in a fixed basis, up to fixed signs and order. The three-vector $NB$ is obtained by the three exterior rows $P_t\wedge Z_{i,t}$ acting on $b$; here these symbols denote the rows of the homogeneous matrix. Unless a Euclidean Killing field is orthogonal to $B$ identically, the values of $b$ span six-space on every open subset, by analyticity. Such an orthogonal Killing field $W$ gives $[W,B]=0$ immediately by $dB^\flat=0$ and $W\cdot B=0$, so [E](lines.md) proves the conclusion in that case.

On a compact subsolid of positive volume, cohomology and solenoidality give
$$
                   e^{\kappa t}\int |N B|^2\,dx=\int |B|^2\,dx
$$
for small motion time and hence as an exponential polynomial identity for all real times. The Gram integral of $b$ is positive definite in the remaining case. Thus the three exterior rows after multiplication by $e^{\kappa t/2}$ are uniformly bounded for all real $t$. The subspace of rows with bounded two-sided orbit under the scaled exterior-square group has dimension at least five. It contains all the translates of the original three rows. At any time these span the three-dimensional space of bivectors with one factor the last row. For two independent last rows the intersection of these spaces has dimension one. Independence occurs since $c\ne0$.

The wedge pairing of signature $(3,3)$ is preserved by the unscaled group and cannot vanish on a five-dimensional subspace. Boundedness for both time directions therefore gives $\kappa=0$. In fact the unscaled exterior-square group is bounded on all six dimensions. Its real generator is skew for that nondegenerate pairing. The subspace of two-sided bounded orbits is the sum of the ordinary eigenspaces at purely imaginary eigenvalues after complexification. An eigenvalue off the imaginary axis would cost at least two dimensions by the opposite eigenvalue symmetry, and a nontrivial Jordan block at a nonzero imaginary eigenvalue would also cost at least two by conjugacy. The one remaining possibility of a single size-two block at zero with all other blocks semisimple would give odd rank, impossible for a skew operator for a nondegenerate symmetric pairing.

It follows that $\exp(tT)$ itself is bounded. Indeed its singular values have product one and all pair products are bounded above. The product of the three pair products containing the largest singular value is its square. Thus $T$ is semisimple with purely imaginary spectrum, and both
$$
           \varphi_t^* B=P^4 B,\qquad d\alpha=0
$$
hold for small times, with the second identity continuing as a polynomial one in the group entries. The remaining nonaffine compact case is excluded in [projective-vacuum.md](projective-vacuum.md).
