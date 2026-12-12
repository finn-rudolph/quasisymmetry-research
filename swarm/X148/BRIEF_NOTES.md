# X148 · Brief writer's notes

**Closest work.** [S5](../../rounds/R21/strategy/strategy.tex#L781)
proposes the corrected ordinary-braid test. Graph 4db99d57
([M45](../M45/theorem.md) §1) includes normal QS derivatives. Graph
0b1d2410 concerns a full solid. [X143](../X143/result.md) controls
particular de Lacy–Sato inputs near the core and [X145](../X145/result.md)
excludes listed explicit pressure families. [X141](../X141/result.md)
has a resonant vacuum example. [X144](../X144/transverse.md) pursues
transverse QH in a force-free field. None decides this pressure trace.

**New.** Test exceptional braids and the complete trace on a regular
interior solution of the linearized EPT equations. A change of framing
can matter for QH on a cover. The constant-slope family alone cannot
give shear.

## First test by hand · CLAIM

I get **full rank on any fixed finite set of poloidal harmonics** in
one fixed longitudinal sector at small thickness. This includes the
mixed first harmonics, even with no leading axis speed change.

Use [EPT](https://arxiv.org/pdf/2611.21574#page=9) (3.7)–(3.11) and
Corollary 5.10. Suppress $e^{imZ}$, take $m\ne0$ and
$\mu=m\kappa_*\notin\mathbb Z$. Write $x=y/\sigma$,
$L=Jx\cdot\partial_x-i\mu$, $c=2\kappa_*$. For any fixed homogeneous
harmonic polynomial $H(x)$ of degree $d+1\ge2$, set

$$
a=\nabla H,\qquad W=(L-J)a=\nabla(LH),\qquad
q=-c L^{-1}W_2,\qquad
\xi^y=a-\frac{im\sigma}{d+2}xq,\qquad \xi^Z=q .
$$

These are components in $(y,Z)$. The field is exactly solenoidal
since $\operatorname{div}_x(xq)=(d+2)q$. In fixed rescaled smooth norms
$w=[b,\xi]=(W,Lq)+O(\sigma)$ and the leading metric gives
$w^\flat=(W,0)+O(\sigma)$ because $Lq+cW_2=0$. Thus
$\operatorname{curl}w-[j_0,\xi]=O(1)$, since the leading planar curl
vanishes and one transverse derivative costs $1/\sigma$. Apply (5.44)
to this solenoidal defect and subtract the correction. Its bracket is
$O(\sigma)$. Its transverse displacement is also $O(\sigma)$ throughout
the disk in sup norm. Indeed the transverse bracket operator divided
by $\omega$ is $L-J$ plus an $O(\sigma^2)$ multiplication term, and
the periodic inverse of $L-J$ is bounded by integration along rotations.

For $F=|b|_{G_0}^2$ the material derivative is
$\xi F+2G_0(b,w)$ using the corrected fields. By (3.5),
$\partial_y F=-2\kappa_*^2 e_1+O(\sigma)$, $\partial_ZF=0$.
The metric pairing above is $O(\sigma)$. On $|y|=\lambda\sigma$,
$0<\lambda<1$ fixed, the response is therefore

$$
-2\kappa_*^2\partial_1 H(x)+O(\sigma).
$$

The two harmonic powers of degree $d+1$ supply both signs of frequency
$d$. For the constant row use the same calculation with $H=x_1$.
At each fixed cutoff these columns give an invertible block for small
enough $\sigma$, conditional on the EPT estimates for the chosen period.
Taking $H=x_2$ gives an extra direction invisible to leading order.
This test allows additional homogeneous solutions. It does not compute
the mixed terms of EPT's particular corrected exceptional trial.

For a separate check at rational slope, write the tangential covector
variation as $d_S h$ in a nonzero longitudinal sector, using closedness
and zero periods. Then $\dot F=v h$ in the source. Differentiating
S5's angle map at fixed Boozer angles gives, pulled back by the original
map, $\dot F-h(vF)/F=Fv(h/F)$. Indeed its differential carries $v$
to $(F/\bar F)v$. Thus a resonant part of $h/F$ is invisible in the
linear trace.

**Likely failure point.** No estimate here is uniform in $d$. Interior
trace values of the columns decay like $\lambda^d$ and a transverse
derivative can erase the thickness gain. For a possible alternative,
at fixed $m$ invert $[b,\xi]=w$ along rotations, then solve
$\operatorname{div}w=0$, $d(w^\flat)=\iota_{[j_0,\xi]}\mathrm{vol}$
on the disk. The radial homotopy for this closed two-form leaves a
free scalar potential. Its harmonic part suggests where to test the
full boundary operator and its large-frequency behavior.

**Recommendation.** Launch S5-9. Keep the exceptional profiles and
emphasize the full one-sheet trace. Passing finitely many modes may be
routine even if no kernel exists. An actual kernel would justify a
nonlinear pressure construction for §2. An exclusion for ordinary
braids alone would leave precisely the tunable profiles untouched.
