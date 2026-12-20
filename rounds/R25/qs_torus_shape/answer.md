# Is the selected QS torus a surface of revolution?

20 Dec 2026. A note for the coordinator. It is not a lane, has no brief and has not been refereed. Check script: [shape_check.py](shape_check.py), output [shape_check.txt](shape_check.txt).

## Answer

**Yes. In every accepted Question 2 example the selected QS torus is not a surface of revolution about any line, in both the smooth and the analytic class.** Only one case is written down in an accepted proof: X148 QA. For the other examples a short argument from accepted inputs settles it (given below, unreviewed, so graded CLAIM).

| Example | Smooth | Analytic | Reason the torus is not a surface of revolution |
|---|---|---|---|
| X141 vacuum QA, resonant [99f4cd15] | CLAIM (proof §1) | CLAIM (same field: it is harmonic, the torus is analytic) | Vacuum: a torus of revolution would force $B=c\nabla\phi$ inside |
| X144 QH $(1,2m)$ [a808ac75] | CLAIM (§2) | CLAIM, with analyticity ACCEPTED [2c218e3f] | Order-$u$ shape term $\tfrac65\cos(2m\phi-\theta)$ |
| X144 QH $(4,5m)$ [987793c5] | CLAIM (§3) | CLAIM, with analyticity ACCEPTED [2c218e3f] | Order-$u$ shape term $\approx\tfrac{8}{7\beta}\cos(5m\phi-4\theta)$ |
| X144 cable $(1,3)$ [8f47a28f] | CLAIM (§4) | open (field analyticity not asserted) | The torus is knotted (trefoil core) |
| X148 QA $(1,0)$ [d4dd018b] | **ACCEPTED** (X148 REVIEW item 6) | **ACCEPTED** (with M187 item 3, [7a6b145b]) | Shape term $2u\cos(2m\phi-\theta)$, in pressure.md §4 |
| X148 QH $(1,2m)$ [d4dd018b] | CLAIM (§6) | CLAIM, with analyticity ACCEPTED [7a6b145b] | Shape term $2\delta\cos(4m\phi-3\theta)$, from normalization (2) |

M187 contributes no new torus. It proves that the same fields are analytic. Its relabeling leaves the physical field and torus unchanged (M187 analytic.md 38–39, REVIEW item 4). So each analytic answer is the smooth answer for the same set. Analyticity of the selected torus itself is also covered: it is the regular level $S=1/2$ of analytic $p$ in X148, and the image of $r=1$ under the analytic collar chart in X144 (M187 REVIEW item 9). In X141 it is the accepted real-analytic boundary.

In plain terms, at leading order the thin X144 and X148 tori are tubes whose circular cross-section is shifted or deformed in a pattern that turns with the toroidal angle. The $(1,2m)$ and QA cases have helical-axis geometry. Each section circle is shifted by a vector that rotates $2m$ times per toroidal circuit. The $(4,5m)$ case has a rotating four-lobed section, and X148 QH has a rotating three-lobed section. The cable is a tube around a trefoil knot. X141 is a round torus with a toroidal mode-two dent.

## Axis lemma (used in §§2, 3, 5, 6)

X144 transverse.md §6 and X148 pressure.md §4 already use this step for the field, and it uses only the torus. The X144 and X148 tori are invariant under rotation by $2\pi/m$ about the $z$-axis, because the chart depends on $\tau$ only through $t=m\tau$ and the frame. Suppose such a torus $S$ is invariant under all rotations about a line $L$. These rotations fix the area centroid $c$, so $c\in L$, and $c$ lies on the $z$-axis. If $\rho_{2\pi/m}L\ne L$, $S$ would be invariant under rotations about two different lines through $c$, hence under all of $SO(3)$ about $c$. That is impossible for a torus. A line through a point of the $z$-axis that is invariant under a rotation of order $m\ge3$ is the $z$-axis. So $L$ is the $z$-axis, and $S$ would have to be independent of $\phi$. The sections are $C^1$-close to the scaled unit circle about $(R,z)=(1,0)$, so $S$ is a polar graph $\rho(\theta,\phi)$ in each meridional half-plane. Invariance means that every Fourier coefficient $\hat\rho(k,l)$ with $l\ne0$ vanishes.

In the rotating label chart $U=\mathcal R(t)(y+uY)$ the physical poloidal angle on $r=1$ is $\theta=s+t+O(u)$ and $t=m\phi+O(u)$. Hence
$$\rho(\theta,\phi)=1+u\,[y\cdot Y](\theta-m\phi,\,m\phi)+O(u^2),$$
and the label mode $e^{i(js+nt)}$ becomes the physical mode with poloidal number $j$ and toroidal number $(n-j)m$. The **non-axisymmetric** label modes are those with $n\ne j$. The script checks this map numerically on the first-order surface (part C, agreement to $10^{-5}$ relative).

## 1. X141 (vacuum, resonant QA)

**Smooth and analytic, CLAIM (proof here).** The field in the solid $\Omega$ bounded by the selected torus $S$ is its period-$2\pi$ harmonic Neumann field. This is accepted in [99f4cd15] and X141 REVIEW items 4–5. Suppose $S$ were invariant under rotations about a line $L$. A circle action on a torus has no fixed points, so $S\cap L=\emptyset$. $S$ is then the orbit of a Jordan curve in a meridional half-plane, and $\Omega$ is the corresponding solid of revolution. On a neighbourhood of $\bar\Omega$, $\nabla\phi_L$ is harmonic and tangent to $S$, with period $\pm2\pi$. Two tangent harmonic fields with equal period differ by $\nabla h$, where $h$ is single-valued, harmonic and has zero Neumann data, so $\nabla h=0$. Hence $B=\pm\nabla\phi_L$ in $\Omega$. That is a nonzero local Killing symmetry of $B$, which X141 REVIEW item 5 excludes. This is the "filling constraint" of S5 (`rounds/R21/strategy/strategy.tex` line 670, unrefereed), quoted in X141 BRIEF.md line 93. It needs no QS and no perturbation theory.

The construction is consistent with this. The first-order shape variation is the nonzero toroidal mode-two kernel (proof.md line 150). The field is harmonic, so it is analytic, and the boundary is real analytic (REVIEW item 4). The same proof covers the analytic case.

## 2. X144 transverse QH $(1,2m)$

**Smooth: CLAIM (proof here, inputs ACCEPTED).** transverse.md §2 (REVIEW item 3) states that the exact solution is the seed plus the first linear correction up to $o(\nu)$ in $C^4$, with $u=\sigma=\kappa$ and $\nu=2u$. The correction for $n=\pm1$, $j\ne1$ is forced uniquely by the trace rows (10). The only free homogeneous pair is $(1,1)$, which is axisymmetric. With $A=5\sigma+O(\nu^2)$ from (11) and $E_{-1}=1-a^2$, the $(-1,1)$ row gives $4\phi_{-1,1}=AE_{-1}/2$. So $[y\cdot\eta]_{-1,1}=\tfrac35u$. This agrees with the explicit solution in spin-checks.md (REVIEW item 1), whose $q$ has $c_1=6/5$. The script verifies its trace identity exactly. Hence
$$\rho=1+u\Big[\tfrac14+\tfrac65\cos(2m\phi-\theta)-\tfrac{12}{25}\cos(4m\phi-3\theta)+\tfrac{3}{25}\cos(6m\phi-5\theta)+\dots\Big]+o(u),$$
up to an axisymmetric $(1,1)$ term. Then $\hat\rho(-1,2m)=\tfrac35u+o(u)\ne0$ for all large $m$, and the axis lemma finishes. Part C reproduces 0.60000, −0.24000 and 0.06000 for $m=5,8$.

**Analytic: CLAIM.** It is the same torus, and the field is analytic by [2c218e3f] (M187 REVIEW item 1, ACCEPTED).

## 3. X144 transverse QH $(4,5m)$

**Smooth: CLAIM (proof here, inputs ACCEPTED).** Take the limiting solution of phase.md §1 (REVIEW item 7), which is $O(u)$-close per phase-inverse.md line 42. Then $y\cdot QY$ on $r=1$ is $\frac1a\operatorname{Re}\{e^{it}[\sum_{j\ge2}\frac{jE_j}{j-1}e^{ijs}+\sum_{j\ge1}\frac{jE_{-j}}{j+3}e^{-ijs}]\}$. The $(-4,1)$ coefficient is $2E_{-4}/(7a)$. Here $E_{-4}=1+O(\beta^2)$ because $z$ is odd, and $a=\beta/2+O(\beta^2)$. So the coefficient is $\tfrac{4}{7\beta}(1+O(\beta))\ne0$, at physical mode $(-4,5m)$. The script gives 5.70714 at $\beta=0.1$, using only the leading phase $\beta\sin5s$. The surface check in part C gives 5.70711. The axis lemma applies for odd $m\ge3$.

**Analytic: CLAIM.** It is the same torus, and the field is analytic by [2c218e3f] (M187 REVIEW item 2).

## 4. X144 resonant cable $(1,3)$

**Smooth: CLAIM (proof here).** The core offset at order one is $c(\tau)=4(\cos\tfrac{3\tau}2,\sin\tfrac{3\tau}2+\tfrac14\sin\tfrac{5\tau}2)$ for $\tau\in[0,4\pi]$ (construction.md §2). The construction preserves it (construction.md line 60). It satisfies $c(\tau+2\pi)=-c(\tau)$ and $|c|\ge3$, larger than the unit label radius. It winds 3 times while the base circle is covered twice. The straight homotopy that removes the $\sin\tfrac{5\tau}2$ term keeps both properties (part D). So the magnetic axis is a $(2,3)$ torus knot, a trefoil. Any interior leaf bounds a solid torus with that knotted core. A torus of revolution bounds a solid torus whose core is a round circle. So no leaf is a surface of revolution, and no perturbative estimate is needed.

**Analytic: open.** [8f47a28f] records that spatial analyticity is not asserted, and M187 does not treat the cable.

## 5. X148 QA $(1,0)$, active pressure

**Smooth: ACCEPTED.** pressure.md §4, last paragraph (X148 REVIEW item 6, lines 131–149), proves the field has no symmetry by exactly this route. A symmetry would preserve $p$, hence the selected torus. The axis lemma makes it the vertical rotation. Then normalization (5), $[y\cdot Y]_{-1,1}=1$, gives the section radius $1+2u\cos(2m\phi-\theta)+O(u^2)$, "contradicting vertical rotational invariance". That step is the statement asked for.

**Analytic: ACCEPTED.** It is the same torus, and $B,p$ are analytic by [7a6b145b] (M187 REVIEW item 3).

## 6. X148 QH $(1,2m)$, active pressure

**Smooth: CLAIM (proof here, inputs ACCEPTED).** helical.md §6 proves field asymmetry by a homology argument instead, so it does not state the shape result. The QA argument transfers verbatim, as follows. Normalization (2), $[y\cdot Y]_{-3,1}=1$, is imposed exactly. The solution is $O(\delta)$-close in $C^4$ with $U=\mathcal R(t)(y+\delta Y)$ (helical.md §5.5, §6; REVIEW item 5). The limiting solution has the modes $(-3,1)$, $(-1,1)$ and $(-2,2)$, all with $n\ne j$. So $\hat\rho(-3,4m)=\delta+O(\delta^2)\ne0$, and the axis lemma finishes.

**Analytic: CLAIM.** It is the same torus, and $B,p$ are analytic by [7a6b145b].

## What the graph says about QS on a torus of revolution with a nonsymmetric field

* **Vacuum, any regularity.** If the vacuum fills the solid bounded by the torus, a torus of revolution forces $B=c\nabla\phi$ there, with or without QS. This is the S5 filling constraint (§1), which is not a graph node. Near tori of revolution, QS on an inner collar forces $c\nabla\phi$ [3a5d9eb7]. So a vacuum example can never have a QS torus of revolution.
* **Resonant QS, any current or pressure** [8115bb9a], X170 C2, ACCEPTED. On the surface $B=G\rho^{-2}\partial_\phi$, and the rotation defect is flat there. Real-analytic $B$ is then rotational throughout the connected domain. Smooth $B$ only gets flatness.
* **Transverse QA.** The trace is rotation-invariant [8115bb9a] (C3). In a real-analytic filling with finite transform the field is rotational at irrational transform, and also under nonzero shear, except at rational transform with $dp\ne0$ and $\mathcal I=k(k+1)$, $k\ge2$ [5b9fce30] (C4). Smooth fields only get flatness of the defect. Rational transform with zero shear is not covered.
* **Transverse QH ($N\ne0$).** Under a finite physical azimuthal spectrum hypothesis there is rigid structure: zero pairing and $B^\flat=w(y)\,dy$ [0b4ac231] (C7). A constant Beltrami multiplier inside forces field reversal and the aspect bound $\rho_{\max}/\rho_{\min}>\sqrt e$ [f483dbba] (C8). The general case of nonzero rotational degree is **open** [68692fe3] (partial).
* **Bands and shells.** A torus of revolution with rotational strength in an angular band gives rotation [adc439ff]. Real-analytic fillings with an angular shell are rotational [da88e81d].
* **Smooth existence on the other side.** [5a842a33] (X167, ACCEPTED) is a smooth field with no continuous Euclidean symmetry. It is exactly QA on a sheared interval of tori that are tori of revolution, because the field is rotational out to a farther torus. It then loses the rotation with infinite-order contact. So in the smooth class a nonsymmetric field **can** be QS on tori of revolution, by being locally symmetric there. In the analytic class every case above is excluded except transverse QH, transverse QA at rational transform with zero shear, and the indicial exception. For those three the question is open.

## Computation

`SW_CORES=18-19 SW_MEM_GB=1 SW_THREADS=1 swarm/sw run ORCH rounds/R25/qs_torus_shape/shape_check.py` took 1.6 s. The output is in `shape_check.txt`, with the wrapper's reminder line removed, SHA-256 `654f4b077dc197ca4f67447dd5f2e15ccae9a6eb91127ae872aeef3185a806a4`. Part A is exact sympy: the trace identity and the coefficients $c_k$. Parts B and C are float64 checks of the Fourier coefficients and of the label-to-physical mode map on the **first-order** surface. They do not evaluate an exact nonlinear solution. Part D is float64.

What a referee would check is short (about 30 minutes): the axis lemma, the $(−1,1)$ row computation in §2, the $(−4,1)$ coefficient in §3, and the closeness statements quoted from transverse.md §2, phase-inverse.md line 42 and helical.md §5.5.
