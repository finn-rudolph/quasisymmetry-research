# X145 brief notes

**Recommend launch.** X141 [established resonant angular QA](../X141/proof.md)
with a genuinely nonsymmetric field. The open targets here are a transverse
example, especially with pressure, and the scope for choosing one or more
QS leaves in a closed-line vacuum. I kept [S5 lane 6](../../rounds/R21/strategy/strategy.tex#L880),
reduced the already settled stretched case to a corollary and added an
annular extension suggested by the test below.

**Closest work.** [X72 §§6, 8](../X72/lane/result.md#L339) excludes open
pressure shells in the arbitrary-period examples and uses axis strength
for the sheared ones. The stretched fourth harmonic already varies on
each circle. [X76](../X76/lane/result.md) tests a weak generator at the
axis. [C7 §§2–4](../C7/harmonic_morphism_class.md) and [X72 §3](../X72/lane/result.md#L126)
use open sets of line labels. None of those open-set arguments decides an
isolated level. [X142](../X142/result.md) studies two traces on perturbative
branches. [X143](../X143/result.md) gives small-level bounds for different
pressure data. Here success excludes even isolated positive radii throughout
specified families, which also settles their two-torus and shell cases.

**First test, by hand, internally checked.** Can two lines at the same
$\rho=|z|$ control a Laurent tail with no highest harmonic? In X72 (7),
the difference of their $j$th coefficients of $1/|\mathbf B|^2$ is
$b(\beta_1-\beta_2)L_j$. Set $x=\rho^2$ and expand $D_{\pm j}$ there.

$$
j(1+x)^3\rho^{j-1}L_j
=c_{j+1}x^j p_j(x)-\overline{c_{1-j}}p_{-j}(x),\qquad
p_m=m(m+1)+(2m^2-4)x+m(m-1)x^2.
$$

For $j\ge2$ the extreme coefficients force both input coefficients to
vanish if this polynomial is zero. Otherwise a nonzero real or imaginary
part has at most six monomials, hence at most **five positive roots**
by Descartes' rule, uniformly in $j$. On a pair of distinct branches,
translated copies of a common profile instead give a zero every time
the relative shift crosses a multiple of $2\pi/j$. A continuous shift
varying over any fixed interval would violate this bound at sufficiently
large active indices. This tests an extension of S5 beyond polynomials.
The line geometry, constant shifts and finite support still need proof.

**Likely failure points.** For shear, continuation must preserve the
chosen inverse branches on both sections and avoid metric zeros.
For vacuum, a nonzero top coefficient for a polynomial need not survive
opposite Laurent modes. A surviving locus deserves a full phase test.
Other potentials and pressure constructions remain open either way.
