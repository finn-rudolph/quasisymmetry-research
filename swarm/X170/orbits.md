# One angular QS torus with finite Fourier generator orbits

**CLAIM, internal proof.** Suppose the transform at the selected torus of the analytic [brief](BRIEF.md) is **irrational**. Let $K=N\partial_{\theta_B}+M\partial_{\phi_B}$ be its angular QS generator. The following is impossible in the nonrotational filling:

* In physical Cartesian coordinates the embedding of this **one** torus has finite Fourier spectrum in the direction $K$.

Equivalently in the primitive integral basis $(x,u)$ with $x=M\theta_B-N\phi_B$ and $\partial_u=K$, allow
$$
                   X(x,u)=\sum_{|j|\le m} X_j(x)e^{iju}
$$
for **any finite $m$**, with no bandwidth restriction whatsoever in $x$. This is automatic if each individual generator orbit is trigonometric in its own action time, even without specifying a common cutoff (see §1). The conclusion uses no pressure or shear assumption. For the isolated torus, the proof first forces invariance of the whole induced metric and then invariance of the second fundamental form. This excludes all transverse QH traces already at the level of the **single torus**, before using analytic continuation to treat QA. See [embedding.md](embedding.md) for a related single-harmonic assertion valid also at rational transform.

## 1. Magnetic time and the rotation angle

Use $t$ equal to magnetic time and $u$ equal to generator time on the universal cover. This is a reparametrization $x=x(t)$ followed by a translation of the old $u$ depending on $t$: in Boozer angles $B$ is a constant direction times its squared strength, and $x$ advances strictly. Thus finiteness in $u$ is unchanged. We have
$$
 X(t,u+2\pi)=X(t,u),\qquad X(t+L,u)=X(t,u+\eta),\qquad
 |X_t|=b(t)>0,\qquad X_t\cdot X_u=A                              \tag{1}
$$
where $\eta/(2\pi)$ is irrational and $A$ constant. The irrationality is just the irrational field direction in the new integral basis. Even if $X$ is initially given only smooth on the torus, every Fourier coefficient in $u$ is analytic in $t$ by the analytic magnetic flow with a common time radius on compact sets. If there is a finite cutoff for every $t$, there is a uniform one: otherwise outside countably many discrete zero sets infinitely many non-identically-zero coefficients would be present at one $t$.

The following argument uses bilinear squares of complex vectors. Work in Laurent polynomials or rational functions of $\zeta=e^{iu}$ with coefficients meromorphic in $t$. Degrees are growth exponents at infinity, with $-\infty$ for zero. Thus statements of degree only require the leading coefficient to be nonzero for generic $t$. Equalities obtained this way extend everywhere on the real torus by continuity.

## 2. The last metric component

Let $m>0$ be the largest harmonic of $X$, and $P=X_m$. By (1) the coefficients at $2m$ give
$$
                    P'\cdot P'=P'\cdot P=0 .
$$
Thus $P\cdot P$ is constant, necessarily zero by the irrational twist in (1). Also $P'$ is not identically zero for the same reason. Orthogonal null vectors in three dimensions are dependent, so the projective direction of $P$ is fixed. Choose real axes so it is the null direction with horizontal complex component $x+i y$ nonzero and vertical component zero.

Write $T=X_t/b$ and $W=X_u$. Use
$$
 p=T_x+iT_y,\quad z=T_{\rm vert},\qquad
 P_1=W_x+iW_y,\quad Z=W_{\rm vert}
$$
where $x,y$ subscripts in this display are Cartesian components, not derivatives. Then $\deg p=m$, $\deg P_1\le m$. The vertical component $z$ of $T$ is not identically zero (a dense line cannot stay at one height). Hence $0\le l=\deg z<m$ by reality and the chosen axes. Put
$$
 a=T\cdot W=A/b,\quad r=P_1/p,\quad \sigma=z/p,\quad
 \Delta=Z-r z.
$$
We have $W_t=b T_u$, so $T_t\cdot W=a'$ since $T$ is unit. There are two exact identities,
$$
 W\cdot W=\Delta^2+2 a r-r^2,\qquad
 a'=\frac{p_t}{p}(a-r)+p\,\sigma_t\Delta .                       \tag{2}
$$
Indeed the opposite horizontal component $T_x-iT_y=(1-z^2)/p$ and the corresponding one of $W$ follows from $T\cdot W=a$. Substitution proves both formulas. No division on the real torus at a zero of $p$ is intended.

Now $\deg r\le0$ and $\deg(p_t/p)\le0$. Also
$$
                          \deg \sigma_t=l-m .
$$
The only possible loss in this last equality is if $z_l/p_m$ is constant as a function of $t$. That is impossible because the coefficients have different twist multipliers and are not identically zero. The second identity in (2) therefore gives $\deg\Delta\le-l$. By the first identity, $|W|^2$ has degree at most zero. It is real on the real torus and Laurent polynomial, so it is independent of $u$. This is the step that uses irrationality. All three metric components in (1) are now invariant.

## 3. A finite-orbit intrinsic isometry is extrinsic

Here the twist in (1) can be arbitrary. More generally, take any immersed torus with this lattice law, finite Fourier spectrum in $u$, and $u$-independent induced metric $g$. Its unit normal
$$
                 N_*=(X_t\times X_u)/\sqrt{\det g}
$$
also has finite $u$ spectrum. Use real analytic coefficients in $t$ as above. Choose a generic constant unit vector $e$, put $q=e\cdot X$, $n=e\cdot N_*$, and assume $n$ not identically zero. We claim $\deg q\le\deg n$. Otherwise let $j=\deg q>\deg n\ge0$. The top coefficient of
$$
                    g^{ab}q_a q_b=1-n^2
$$
at degree $2j$ gives
$$
       g^{tt}(q_j')^2+2 i j g^{tu}q_j' q_j-j^2g^{uu}q_j^2=0.
$$
On an interval where $q_j\ne0$ the real part of $q_j'/q_j$ has one strict sign with magnitude $j\sqrt{\det(g^{-1})}/g^{tt}$. This bounded logarithmic derivative precludes zeros at finite endpoints, so the sign persists. It contradicts periodicity of $|q_j|$.

Let $h_{ab}$ be the second fundamental form, Laurent polynomial in $u$. The scalar Gauss formula
$$
                     q_{ab}-\Gamma^c_{ab}q_c=h_{ab} n
$$
has degree at most $\deg q$ on the left since all the Christoffel symbols are invariant. The right side has degree $\deg h_{ab}+\deg n$ whenever nonzero. Hence each $h_{ab}$ is invariant as well. The same conclusion follows on any connected analytic cover without choosing a leading sign at exceptional $t$.

It follows that every $u$-translation is induced by an ambient proper Euclidean motion. For example match one oriented point frame and use the Gauss–Weingarten equations with the identical first and second forms on the cover. Uniqueness gives a one-parameter group. It is periodic, so fixing its averaged center gives a rotation group. For an embedding the primitive period $2\pi$ makes $K$ equal up to sign to the physical rotation generator.

## 4. Application and remaining cases

This rotation preserves the trace $B=X_t$ and the primitive phase has zero degree on the rotation loops, which represent the preferred longitude. Thus the torus must be QA in the standard filling marking. At irrational transform [indicial.md, §§1–3](indicial.md) forces an analytic rotation of the actual field on the filling. This contradicts the hypotheses. The proof gives a restriction on one selected torus, including arbitrary helicities, with no condition on the spectra of neighbouring tori. The key is a condition on the **shape of the generator trajectories as parametrized**, not on $|B|$ alone. At rational transform the largest orbit harmonic can be independent of magnetic time and leading coefficient ratios can be periodic constants. These possibilities require additional arguments.

### Rational extension

Write the transform as $p_0/q_0$ in lowest terms, and $J=|M p_0-N q_0|>0$. The multiplier $e^{i\eta}$ in (1) has order exactly $J$, by unimodularity of the integral basis. The metric and extrinsic conclusions above still hold provided
$$
                   J>m,\qquad J\nmid 2m.
$$
Indeed all the positive harmonics up to $m$ have nontrivial multiplier. If $z$ vanished identically, the height of $X$ would then be constant by (1), impossible on an immersed compact torus. The same multipliers rule out the constant leading ratio in §2, and the extra condition handles the bilinear square of $P$. Thus a rational transverse QH torus of this type is also impossible, even with active pressure. For QA at nonzero shear one obtains the active-pressure discrete necessary condition of [indicial.md](indicial.md). The statement is useful for example whenever $J>2m$.

### Relation to uniform magnetic time angles

At irrational transform the hypothesis applies in particular if the embedding is trigonometric in both angles in **any** coordinates in which $B$ has constant contravariant components. In fact the $(t,u)$ coordinates of (1) descend to such coordinates on a skew flat torus. A diffeomorphism of flat tori intertwining two irrational constant flows is affine, by subtracting its linear part on the universal covers and using density. Consequently the direction $K$ is constant in any such chart.
