# X145 · No qualifying single torus in the listed families

**Main result (CLAIM, internally checked).** Every regular pressure torus in scope fails even the scalar triple-product identity. In the López class with arbitrary annular holomorphic $g$, that identity on **one** compact invariant torus already forces the ordinary azimuthal vacuum up to translation. Its field has continuous rotational symmetry. Thus the covered families give no example for [Question 2](../../OPEN_QUESTIONS.md), 2.a or either version of 2.b. No common helicity, small-radius limit or uniform parameter bound was imposed.

## Results and evidence

Here $F=|\mathbf B|^2$, $G=\mathbf B\cdot\nabla F$. All theorem statements are **CLAIM** pending independent review. The proofs are analytic. The exact computations below check identities used in them.

| File | Result |
|---|---|
| [surface.md](surface.md) | Angular QS requires $d_S F\wedge d_S G=0$. With $\nabla p\ne0$, resonance on one torus forces isodynamicity by the commuting current flow and circulation. In the common-time charts the scalar identity alone forces either linewise constancy or translated profiles. |
| [pressure.md §§1–2](pressure.md#1-all-three-arbitrary-period-families) | All three arbitrary-period Issan families, both signs, all allowed integers and every regular contour in the displayed chart. The power at $N$ cannot be constant at any fixed pressure. The stretched families fail by the fourth harmonic. |
| [pressure.md §3](pressure.md#3-sheared-equilibria-including-arbitrary-real-phase) | Sheared Landreman and Issan, $\epsilon,S,\lambda>0$, $\tau_1\in\mathbb R$, $0<k=\sqrt{2\psi}<1$, $\arcsin k<S$. One continued section suffices to contradict the scalar identity, including rational transforms. Also verifies the proposed two-section constant and its sign. |
| [vacuum.md §§1–5](vacuum.md) | Single-valued nonzero simple branch, $\mathbf B=\nabla\arg z$, arbitrary $g$ holomorphic on a circular annulus containing the root values, any compact regular invariant torus. The only surviving $g=c_0+c_1 z-\bar c_0 z^2$ with $c_1$ real gives resonant $(1,0)$ in the meridian and azimuth marking. No transverse solution. |
| [vacuum.md §6](vacuum.md#6-extension-to-a-finite-covering-of-the-root-angle) | Additional variant with $N(z^d)$ and the same potential for integer $d>1$. Single-valuedness rules out even the azimuthal exception. |
| [check.py](check.py) and [check.txt](check.txt) | **Exact**, internally checked in SymPy. Fourier coefficients, confocal geometry and field restrictions, both section derivative calculations, root frame, translation, sparse coefficient and all signed top terms. |

Reproduce from the repository root with

    SW_MEM_GB=2 swarm/sw run X145 swarm/X145/check.py > swarm/X145/check.txt 2>&1

The run finished with PASS. No unfinished runs or pending cluster requests.

## What the single-level test changes

The [S5 proposals](../../rounds/R21/strategy/strategy.tex#L276) check out within their stated scope. For arbitrary periods the slope in pressure alone cannot decide a fixed level. After eliminating the vertical label, constancy would be a real rational identity contradicted by a sign-definite divergence. For shear the unequal axis strengths alone cannot decide a finite radius. At the continued sections the horizontal terms in $G_\chi$ decay and the vertical term tends to $-2k^2/\lambda^2$. Separating the two real signs of $\cos 2\zeta$ removes metric branch choices.

In vacuum an open-set coefficient comparison is unavailable. Compactness supplies two lines at each interior root radius. Equality of the mean forces the labels to coalesce at the ends. A varying relative shift forces more zeros of each high difference coefficient than its six monomials permit. This reduces arbitrary Laurent support to a finite one. A highest-harmonic modulus argument alone would require care when both extreme modes occur, particularly at index two. The phase comparison needs only a nonzero identical harmonic on the two lines, which survives all such cancellations. These deductions concern one torus and do not rely on QS in a collar.

**Structural interpretation (heuristic).** The useful feature in these closed-line examples is a label entering a time waveform through a low-degree polynomial. Equality of the average and the relation between opposite branches of its level curve can constrain the full phase even when no radial derivative is known.

## Scope and next work

No assertion is made about the other pressure constructions, the Jacobi webs, multivalued or singular root choices, or general vacuum potentials. The argument does not conflict with [X141's resonant example](../X141/proof.md#8-intrinsic-symmetry-filling-and-the-boozer-condition). The azimuthal survivor fails the field-only asymmetry requirement, so there is no candidate to submit for a filled-core acceptance check.

I would first have a referee rederive the shear derivatives and the paired-line phase proof from the field formulas (about one hour, one workstation core, 2 GB). A further direction would be to vary the holomorphic potential in [C7](../C7/harmonic_morphism_class.md) beyond the logarithm. The quadratic leading coefficient of inverse strength then depends on time, and the uniform zero bound for the difference is missing. I would test finite Fourier data for the normal map in potential coordinates first (several hours of analysis and symbolic algebra, one core, 2 GB). That extension was outside this lane.
