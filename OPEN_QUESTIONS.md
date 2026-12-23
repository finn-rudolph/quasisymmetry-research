# Open questions on exact quasisymmetry

If you have an idea about any of these questions, please share it even if your current task is unrelated.

## Notation

Let $U\subset\mathbb R^3$ be a solid-torus neighborhood of a closed magnetic axis $\Gamma$. A smooth scalar-pressure MHD equilibrium $(\mathbf B,p)$ on $U$ satisfies

$$
\mathbf J=\nabla\times\mathbf B,\qquad
\mathbf J\times\mathbf B=\nabla p,\qquad
\nabla\cdot\mathbf B=0.
$$

Assume $\mathbf B$ is nonvanishing and $\Gamma$ is one of its field lines. Let $\psi$ label nested flux surfaces, with $\psi=0$ on $\Gamma$, $\mathbf B\cdot\nabla\psi=0$, and $p=P(\psi)$. The regular levels $S_s=\{\psi=s\}$, $0<s<s_*$, are embedded tori surrounding $\Gamma$. The equilibrium is **axisymmetric** if all rotations about some fixed line in $\mathbb R^3$ preserve the magnetic field and its flux surfaces. [Project conventions](PROBLEM_STATEMENT.md)

Write $B=|\mathbf B|$ and let $(\vartheta_B,\varphi_B)$ be $2\pi$-periodic Boozer angles. We ask for **exact quasisymmetry on $S_s$** in the following sense. For some coprime integers $(M,N)$ and a nonconstant $2\pi$-periodic function $b_s$,

$$
B(s,\vartheta_B,\varphi_B)=b_s(M\vartheta_B-N\varphi_B)
$$

at every point of $S_s$. The requirement that $b_s$ vary with its argument excludes isodynamic surfaces. For quasisymmetry throughout a region, the same pair $(M,N)$ works on every surface there, while the profile $b_s$ may vary with $s$.

## 1. Does quasisymmetry throughout a solid torus force axisymmetry?

If an MHD equilibrium is exactly quasisymmetric on every regular flux surface in $U$ with one fixed helicity $(M,N)$, must it be axisymmetric?

**Yes.** For a smooth filling by nested regular magnetic tori throughout $U\setminus\Gamma$, the axis is a circle and one rotation group preserves $\mathbf B$ and every given torus. This includes degenerate axes, closed field lines and [constant pressure with nonzero current](swarm/X164/REVIEW.md#L5). [Proof](swarm/X162/proof.md) · [Hypotheses and review](swarm/X162/REVIEW.md#L13). The [smooth extension](swarm/X186/REVIEW.md#L5) allows constant strength on an arbitrary set of regular tori. On the other tori one may choose the helicity separately in joint covariant and contravariant Boozer angles. One rotation still preserves the field and all the prescribed tori. This extension is also [proved in Lean](lean-pressure/statements/Rigidity.md#L25), with Boozer angles given on every torus. In vacuum, [QS on a shell of positive thickness](swarm/X140/REVIEW.md#L184) already forces $\mathbf B=c\nabla\phi$ about a line. See also [theorem (N)](lean/statements/N.md#L15) and the [resonant-axis theorem](swarm/X140/REVIEW.md#L38).

## 2. Can a non-axisymmetric equilibrium be exactly quasisymmetric on one flux surface?

Does there exist a non-axisymmetric MHD equilibrium on $U$ and a regular value $s_0\in(0,s_*)$ for which $S_{s_0}$ is exactly quasisymmetric? Here the field itself must not be axisymmetric: there is no line such that $\mathbf B$ is invariant under all rotations about it. An axisymmetric field with a non-symmetric choice of flux surfaces does not count; with constant pressure the field need not determine its surfaces, so such choices exist. The equilibrium must be smooth and satisfy force balance all the way to $\Gamma$, with nested flux tori filling the punctured neighborhood. Quasisymmetry is required only on $S_{s_0}$. The vacuum surface-expansion construction gives numerical solutions of the surface equations in toroidal geometry and leaves their realization in an equilibrium containing the axis open. [Sengupta, Paul, Weitzner and Bhattacharjee](refs/Exact_QS_surface.tex)

**Yes.** Fully nested examples include [resonant quasi-axisymmetry (QA) in vacuum](swarm/X141/REVIEW.md#L5), [non-resonant quasi-helical symmetry (QH) in a force-free field](swarm/X144/REVIEW.md#L5), and separate [QA and QH examples with nonzero pressure gradient](swarm/X148/REVIEW.md#L5). Non-resonance means $M\iota-N\ne0$ on the chosen torus, even when all field lines close.

**Yes also for real-analytic fields.** The non-resonant force-free QH examples and both examples with pressure gradient are [analytic in physical space through the axis](swarm/M187/REVIEW.md#L7). They have closed field lines and constant rotational transform. See the [corrected interior proof](swarm/M187/review/interior.md).

### 2.a. Can quasisymmetry hold on an interval of flux values?

If Question 2 has a positive answer, can one such equilibrium have $0<s_1<s_2<s_*$ and a single helicity $(M,N)$ for which **every** $S_s$ with $s_1<s<s_2$ is exactly quasisymmetric? This gives a toroidal shell of positive radial extent. The same equilibrium extends inward to the magnetic axis. Quasisymmetry is required only within the shell.

**Yes for smooth fields.** A [filled example](swarm/X167/REVIEW.md#L23) has a QA interval with nonzero shear and pressure gradient. The field is axisymmetric on this interval and everywhere inside it. Rotation is lost farther out, with infinite-order contact on a different torus in a band of constant rational transform. Whether a smooth shell can be quasisymmetric without being axisymmetric itself is open. In a force-free shell whose field lines are all closed with the same value of $\oint|\mathbf B|\,d\ell$, lines that are [congruent on each torus as curves parametrized by $\int|\mathbf B|\,d\ell$](swarm/M302/REVIEW.md#L28), for example all circles, force axisymmetry. **No for real-analytic fields.** [A shell forces a rotation of the field](swarm/M180/REVIEW.md#L19) throughout the connected filling. In vacuum even [accumulation at a regular interior level](swarm/X140/REVIEW.md#L184) forces the azimuthal field, allowing different helicities.

### 2.b. Can several nested surfaces be exactly quasisymmetric?

If Question 2 has a positive answer and 2.a has a negative answer, can the **same equilibrium** be exactly quasisymmetric on two distinct nested tori $S_{s_1}$ and $S_{s_2}$, with $0<s_1<s_2<s_*$? The intervening surfaces need only satisfy the equilibrium assumptions. One can ask this first allowing each torus its own helicity, and then with the additional requirement that the two helicities agree.

**Yes if a shell counts.** The [smooth QA interval](swarm/X167/REVIEW.md#L23), on which the field is axisymmetric, supplies arbitrarily many tori of the same helicity, so the negative premise about 2.a fails in general. Two isolated QS tori and two genuinely different helicities remain open. For [real-analytic fields](swarm/X169/REVIEW.md#L210), even two distinct QS tori with the same helicity remain open. If each field line is planar, a [single QS torus](swarm/X169/REVIEW.md#L9) in an analytic vacuum filling forces $\mathbf B=c\nabla\phi$ about a line. See [vacuum exclusions in a special class](swarm/M183/REVIEW.md#L113) and [the perturbative obstruction](swarm/X142/REVIEW.md#L5).

### 2.c. Does quasisymmetry on one flux surface force zero magnetic shear there?

In a non-axisymmetric equilibrium as in Question 2, let $\iota(s)$ be the rotational transform on $S_s$. If $S_{s_0}$ is exactly quasisymmetric, must $\iota'(s_0)=0$? We allow any helicity and make no assumption about quasisymmetry on neighboring tori.

**No.** In the [smooth QA example](swarm/X167/REVIEW.md#L23), $\iota'(s)\ne0$ throughout the selected interval, where the field is axisymmetric. The corresponding questions for an isolated QS torus and for a [non-resonant QH torus](swarm/X150/REVIEW.md#L219) remain open. The [real-analytic case](swarm/X170/REVIEW.md#L9) is also open. If $S_{s_0}$ is a torus of revolution with $\iota'(s_0)\ne0$ and constant pressure nearby, QA or resonant quasisymmetry on it [makes the field axisymmetric near it](swarm/M289/REVIEW.md#L44). There are [restrictions at resonance](swarm/X170/REVIEW.md#L19) when pressure is nonconstant and $|\mathbf B|^{2/k}$ has uniformly bounded Fourier support in joint Boozer angles on a collar for some positive integer $k$.

## 3. How large is the space of equilibria without imposing quasisymmetry?

Is the space of non-axisymmetric $C^1$ equilibria with nested flux tori locally finite- or infinite-dimensional? If the outer torus can move, vacuum fields already give arbitrarily many parameters. What if we require **nonconstant pressure**? What if we fix the outer torus?

[Landreman](refs/analytic_3d_equilibrium.tex) gave two analytic families with nonconstant pressure in September 2026. A promising place to look for more parameters is the deformation of the magnetic axis in [Enciso, Peñafiel-Tomás and Peralta-Salas, §§6–7](https://arxiv.org/pdf/2611.21574#page=24).

Force balance is quadratic in $\mathbf B$, so the solutions do not form a vector space. In 3 and 3.a, count $(\mathbf B,p)$ up to rigid motions and pressure shifts. Allow the axis and outer torus to move unless specified. Flux labels and coordinate choices do not count. Ask for the local manifold dimension where it exists. More generally, can smooth families of exact solutions through **one equilibrium** have arbitrarily many independent parameters?

**Arbitrarily many parameters, even at fixed boundary.** Through one smooth non-axisymmetric equilibrium with nonconstant pressure there are [smooth families of every finite rank](swarm/X167/REVIEW.md#L31) modulo rigid motions and pressure shifts. The construction fixes the outer torus, the axis and all geometric flux tori. It does not prescribe an arbitrary boundary or establish a manifold structure.

<details>
<summary>Why allowing vacuum and a moving boundary already gives arbitrarily many parameters</summary>

In cylindrical coordinates near the circle $r=1$, $z=0$, take

$$
\mathbf B=\nabla\left(\phi+z\sum_{n=1}^k a_n r^n\sin(n\phi)\right).
$$

The potential is harmonic and its gradient is single-valued. For sufficiently small coefficients, $\phi$ increases along field lines. Reflection across $y=0$ reverses the field, so the second half-turn undoes the first in $(r,z)$. Sweep a small disk in $\phi=0$ along the field. Its center traces a closed axis and concentric circles trace nested flux tori.

Fix a small $a_1\ne0$. Any continuous rotational symmetry would have to preserve the singular line $r=0$ by analytic continuation, and the angular dependence rules this out. Varying $a_2,\ldots,a_k$ gives independent field variations through the same base field for every $k$. Rigid motions remove at most six parameters.

</details>

### 3.a. How much freedom remains if one surface is quasisymmetric?

If Question 2 has a positive answer, is the space of those smooth equilibria locally finite- or infinite-dimensional? Allow the quasisymmetric torus to move with the equilibrium and fix its helicity $(M,N)$. Count each equilibrium once, even if several surfaces qualify.

**Arbitrarily many parameters at fixed helicity.** The [fixed-boundary families](swarm/X167/REVIEW.md#L31) preserve an entire QA shell. With a moving boundary, [both QA and QH examples](swarm/X148/REVIEW.md#L62) allow arbitrarily large finite rank even when the chosen torus is the only quasisymmetric pressure surface.

## 4. What structure does the space of quasisymmetric solutions carry?

Are there natural algebraic operations that produce new quasisymmetric equilibria from known ones? Allow tubes about a straight line or a helix as well as a closed axis. Given two pairs $(\mathbf B,\mathbf u)$ and $(\mathbf B',\mathbf u')$ on a common region, when can we combine their symmetry fields to obtain one for $\mathbf B+\mathbf B'$?

On open tubes one can ask for $\nabla\cdot\mathbf u=0$, $\mathbf B\times\mathbf u=\nabla\psi$, $\mathbf u\cdot\nabla B=0$ and $\mathbf B\cdot\mathbf u=C(\psi)$. On tori we still require the [Boozer form](PROBLEM_STATEMENT.md#goal), especially when all field lines close.

Force balance for the sum requires $\mathbf J\times\mathbf B'+\mathbf J'\times\mathbf B$ to be a gradient. If both fields share $\mathbf u$, it preserves the strength of their sum exactly when $\mathbf u\cdot\nabla(\mathbf B\cdot\mathbf B')=0$. What compatibility conditions suffice when the symmetry directions differ?

**Only restrictive cases are known.** If both fields share $\mathbf u$ and $\mathbf u\cdot\nabla|\mathbf B+\mathbf B'|=0$, then $\mathbf u$ [generates a rigid motion](swarm/M290/REVIEW.md#L91) wherever $\mathbf B,\mathbf B',\mathbf u$ are independent. Take the axisymmetric field $\mathbf L=J_1(\lambda r)\mathbf e_\theta+J_0(\lambda r)\mathbf e_z$ with $\nabla\times\mathbf L=\lambda\mathbf L$. Adding two small fields with the same $\lambda$ and different screw symmetries about its axis [never gives a quasisymmetric sum](swarm/M290/REVIEW.md#L99), except when one of them is an infinitesimal horizontal shift of $\mathbf L$. The known [exact sums with different symmetries](swarm/M290/REVIEW.md#L104) are symmetric themselves. For example, two axisymmetric vacuum mirror fields about parallel axes add up to one about the axis midway.

<details>
<summary>Why there is no general addition rule, even in vacuum</summary>

On a straight tube with $z$ periodic modulo $2\pi$, let $h(r)=I_3(r)=r^3/48+O(r^5)$ be the modified Bessel function of the first kind. The two vacuum fields

$$
\mathbf B_\pm=\nabla\bigl(z+h(r)\sin(z\pm3\theta)\bigr)
$$

have screw symmetries $\mathbf u_\pm=\pm\partial_z-\tfrac13\partial_\theta$. They satisfy $\mathbf B_\pm\cdot\mathbf u_\pm=\pm1$ and $\mathbf B_\pm\times\mathbf u_\pm=\nabla\psi_\pm$ with $\psi_\pm=r^2/6+rh'(r)\cos(z\pm3\theta)/3$. The leading quadratic term gives nested tubes near the axis, and the field strength varies on each.

Their mean $\mathbf b=\nabla(z+h(r)\cos(3\theta)\sin z)$ has nested tubes too, by reflection across $z=0$ as in Question 3. Set $F=|\mathbf b|^2$, $G=\mathbf b\cdot\nabla F$, $H=\mathbf b\cdot\nabla G$. A symmetry field commutes with $\mathbf b$ and preserves $F$, so it must annihilate all three functions. But along $z=0$, $\theta=\pi/6$,

$$
dF=-6h\,d\theta,\qquad dG=36(h/r)^2\,dz,\qquad H=36(h/r)^2.
$$

Since $\partial_r H\ne0$ for small $r>0$, the three differentials are independent. Thus even [weak quasisymmetry](swarm/L4/lemma1_test_structure.md) fails for the mean and hence for the sum.

</details>
