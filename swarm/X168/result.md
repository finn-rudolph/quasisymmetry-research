# X168 · Rotation at a zero-Hessian core

**CLAIM, written proof, internally checked.** In the [full angular filling of X165](../X165/REVIEW.md#scope-and-evidence), with $B$ and the regular punctured label in **$C^6$**, a zero transverse Hessian of the canonical primitive implies that the magnetic core is circular and **$K$ equals its unit Euclidean rotation on a neighborhood**. The equality continues throughout the adjoining $A\ne0$ component. See [the theorem and derivative ledger](endpoint/theorem.md). This claim awaits independent review.

This matches [M184's reviewed sufficient order in the definite case](../M184/REVIEW.md#relation-to-the-graph). With [X165's other ranks](../X165/singular.md#1-circles-at-singular-ranks) the common sufficient order through local rotation in all ranks is **64**. Including [the regular pairing-zero joins](../X165/rotation.md#4-the-a0-join-using-only-bounded-radial-order) gives **520** for [X165's finite theorem, item 8](../X165/REVIEW.md#relation-to-the-graph). Those implications have the same CLAIM grade because of the new step. The smooth R22 conclusion is unchanged.

## Mechanism

Fit the unit rotation separately on each orbit and hold it fixed in all spatial derivatives. Pressure and the exact period identities force a descent on the jets of the departure. On a critical orbit the third-jet norm is comparable to the fourth-jet norm times the **square of the actual shear**. A cubic harmonic therefore carries the third jet. The pressure equations determine its gradient to lower-order errors. On the circle its two signs are almost orthogonal, even near cancellation of the angular coefficient. Crossing the gradient equations controls the shear derivative for large shear and a corrected trace derivative for tiny shear. In the latter case a short curve would reach zero slope while retaining a full-rank transverse Hessian.

The estimates are relative to the measured jets and shear on a single orbit. The initial reduction uses the universal fourth-order upper bound on the primitive difference. It needs no lower bound by a power of distance. The support selection and the cubic calculation apply with exactly the same orders to a flat primitive and to one with a nonzero quartic.

## Proof map and review priorities

Read [theorem §§1–2](endpoint/theorem.md), then the following pieces and [theorem §§3–4](endpoint/theorem.md#3-critical-selection-and-a-nonzero-variation). Unlettered equations refer to X154. The four files form the $C^6$ proof.

1. [Period bounds (E0)](endpoint/orbits.md#1-period-input) and [the cylindrical pressure kernel (P1)–(P9)](endpoint/kernel.md). The second pressure row kills the radial value by $2l^2(1+l^2)$ in a mode $l=i n$. For a surviving unit vertical value the vertical derivative gives $2(1+l^2)(l^4+l(S_{\rho yy}-Z_{yyy}))=0$ with real background coefficients. Its real part excludes $|n|>1$. The fit handles $|n|=1$. Thus on all orbits $M_{j-1}\le Cs M_j$ at $j=3,4$, where $M_j$ is the norm of the array through $j$, $d=|\nabla\Psi|$ and $s=d+|\nabla^2\Psi|$. This replaces the high-power use of (39).
2. [Critical orbit bounds (E3)–(E9)](endpoint/orbits.md#2-targets-on-a-critical-orbit). There are **two** real coefficients even when the trace matrix loses rank. Keep the weight $k$ on both and correct the Cartesian trace of $U$ by a lower row on $u$. One transverse derivative of the correction removes the free $u_5$ harmonics. Its magnetic derivative stays lower. This deals with a possibly unbounded fifth jet of $K$ and never divides by an uncontrolled $k$. The outcome is $M_3\asymp a^2M_4$ where $a=\max|\lambda|$ and $\lambda$ is the complex shear. If $M_4>0$ then $a>0$ without a displacement.
3. [Cubic gradient (G4)–(G16)](endpoint/gradient.md). The three projections are $\partial_\zeta$, $\partial_\zeta\partial_\eta$ and $\partial_\zeta^2\partial_\eta$. The opposite sign survives. The angular equation gives $|\langle\psi^2\rangle|=o(\|\psi\|_2^2)$, so a two-by-two Gram matrix separates the signs. Check the common factor $H_*$ in (G6), needed both near cancellation in (G11) and to gain two shear factors in (G13). The gradient crossing gives (G1). This replaces (60)–(71).
4. [Critical selection and corrected trace](endpoint/theorem.md#3-critical-selection-and-a-nonzero-variation). Use X154's selection with X165's finite magnetic-time interpretation. The selected current gradient excludes large shear. For small shear follow $DH=0$ using $Q=AJ-2\operatorname{Im}\lambda/\mu$ and the first derivatives in (74). This avoids the second derivative of a stationary frequency.

## What the pointwise tests say

* **Exact local example, written derivation CLAIM.** [A current-carrying cylinder](cylinder.md) has an exact linearized solution for every sufficiently large integer $n$, with $g=0$, $d\sim1/(4n^3)$, $s\asymp n^{-1}$ and $|\lambda|\sim1/(2n)$. The strain, divergence, first-order period, current and force equations, including the pressure consequences, coexist at arbitrarily high frequency. Even the pitch variation can be kept in the equations. The axial frequency $n^2$ illustrates the squared shear scale. Thus there is no gap from the small-slope critical geometry alone for this linearized system.
* **Support jets on regular angular tori, CLAIM.** [The toroidal shell construction](turning.md) matches the cylinder to any prescribed finite order at an isolated support of nonconstant strength. Changing the second derivative of the pitch then realizes even the inequalities (42) and $|\nabla J|/s\to\infty$. The mode still satisfies the linearized strain, angular and force identities and the specific undifferentiated Cartesian pressure rows (4)–(7) at the support. The first radial derivative of (4) fails for the original displacement. [The corrected mode](radial.md#4-a-mode-passing-even-the-first-radial-derivative-of-4) passes that derivative as well, but fails the first radial derivative of (5).
* **Radial model classification, CLAIM.** [The pointwise jet test](radial.md) using both radial derivatives and the specified strain and divergence rows forces the value of every $|n|\ge2$ mode to vanish at the selected geometry of this radial model. With 14 axial derivatives of the rows, axial dependence is arbitrary. A nonzero value requires a common complex root of the dispersion and its first two radial derivatives. This would force $Z''/Z'\to-9/2$, incompatible with $|\nabla J|/s\to\infty$. The exact test has no quantitative bound for general nonradial backgrounds.
* **Pointwise obstruction, CLAIM.** [The separate $C^{28}$ proof](rotation.md) uses the spatial derivatives at **one point** of the selected orbit once the fitted period estimates are available. Three transverse degrees give a logarithmic derivative whose closedness forces the stationarity estimates (R5). With $|\nabla J|/s\to\infty$ and the affine current law, the fourth primitive derivatives contradict the leaf Hessian bound. This handles arbitrarily small nonzero shear and requires no annular propagation of a frequency. It is a pointwise spatial test with orbital input. The $C^6$ proof uses a short critical curve instead.
* The exact cylinder has $|\nabla J|=O(s)$ and constant strength on each cylinder. The shells have nonconstant strength and the specified identities only at the test orbits. All backgrounds vary with $n$. Neither example gives a nested toroidal core, an exact nonlinear departure or a counterexample to the selected-point argument.

## Alternative counts and scope of failures

These are separate internally checked CLAIM variants. They are optional for the $C^6$ proof.

* [Two-degree $C^{16}$ proof](short.md), with [orbit descent](orbit.md), [polynomial lifts](amplitude.md) and [the support reduction](rotation.md#1-inputs-and-choice-of-orbit). This is the simplest version for readers willing to use wider polynomial spaces and spare derivatives. It uses just a single sign in the gradient.
* [Degree six](six.md) and [material counting](nine.md) give a $C^9$ route without overlapping signs. [Degree five](five.md) keeps small real remainders for $C^8$. [Degree four](four.md) with [critical descent](critical.md) gives $C^7$ with angular separation. These earlier counts explain which parts of the sharper proof cost work.
* At degree four, the quadratic output of (52) has four columns in a space of dimension three. The two harmonic powers and $\xi\eta$ are dependent. In particular the $k^2 E_4$ bound from the higher-degree four-column solve is unavailable. Taking the trace still isolates $2ck W_4+R E_4$, and (E8) uses that relation. At the cubic amplitude a projector annihilating all mixed negative and real terms would need more output slots. This failure is confined to that projection method. It is why (G10) is useful.
* The endpoint ledger as written cannot be used verbatim at $C^5$. In the commuted pressure calculation it would lack one derivative of the coefficients of (7) at degree five. In the Cartesian trace it would lack the sixth $B$ derivative after using $B\cdot U=0$. This gives no lower bound for a different proof. No conclusion is claimed for $C^1$ fields, weak QS, skipped isodynamic tori, a singular off-axis label or an interior shell without a filling.

## Exact checks and status

All seven scripts used exact symbolic arithmetic on one workstation process at a time. All returned exit 0, with 660 checks in total. These are internal algebra checks of specified identities. The differential estimates require independent review. The [SHA-256 manifest](checks/SHA256SUMS.txt) covers the scripts and retained outputs.

| script | retained output | coverage |
|---|---|---|
| [kernel.py](checks/kernel.py) | [79 checks](checks/kernel.txt) | physical cylindrical derivative matrices, pressure, angular recursion, vertical correction |
| [trace.py](checks/trace.py) | [88 checks](checks/trace.txt) | corrected Cartesian traces in degrees four and five, both harmonic signs, both real coefficients |
| [cubic.py](checks/cubic.py) | [97 checks](checks/cubic.txt) | harmonic and real columns at 3–5, opposite lift, projected symbol variation, wedge and exterior signs |
| [cylinder.py](checks/cylinder.py) | [20 checks](checks/cylinder.txt) | exact current-carrying linearized branch and critical asymptotics |
| [turning.py](checks/turning.py) | [68 checks](checks/turning.txt) | perturbed pitch, pressure residuals and shell equation |
| [radial.py](checks/radial.py) | [50 checks](checks/radial.txt) | radial elimination, double pressure test and corrected high mode |
| [symbols.py](checks/symbols.py) | [258 checks](checks/symbols.txt) | wider-degree projectors, highest mixed columns, frame and trace identities |

Run from the repository root.

~~~bash
export PYTHONPATH=.venv/lib/python3.12/site-packages SW_MEM_GB=2 SW_TIMEOUT=120
for check_name in kernel trace cubic symbols turning radial
do
    swarm/sw run X168 "swarm/X168/checks/$check_name.py" > "swarm/X168/checks/$check_name.txt" 2>&1 || exit 3
done
SW_TIMEOUT=150 swarm/sw run X168 swarm/X168/checks/cylinder.py > swarm/X168/checks/cylinder.txt 2>&1 || exit 3
sha256sum --check swarm/X168/checks/SHA256SUMS.txt
~~~

No unfinished run and no cluster request. The next useful check is an independent derivation of (P8), the corrected fifth trace in (E6), and the opposite-sign bounds in (G5). I would allow one mathematical review lane for two to four hours, without cluster resources. For a subsequent simplification I would try the same corrected trace on the degenerate regular joins, first checking where the top real coefficients and a critical transverse sheet survive. No transfer to those joins has been established.
