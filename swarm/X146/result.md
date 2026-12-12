# X146 · No angular QS torus in either undeformed Jacobi chart

**CLAIM, internally checked, for independent review.** Let $0<k<1$, $K=K(k^2)$, $K'=K(1-k^2)$, $\kappa L=4N_fK'$ with any integer $N_f\ge1$, and take any real phase. Use the original two undeformed profiles of [Sengupta et al.](../../refs/vacuum_nested_surfaces.tex) centered at their axis $(u_0,v_0)$ in the open geometric chart. In addition to $|x|,|y|<K$ impose the following restrictions throughout the torus.

| Web | Open chart | Period |
|---|---|---|
| Paraboloidal | $u>\lvert v\rvert$ | $2\pi$ |
| Ellipsoidal, $0<m_g<1$ | $0<(u+v)/4<K_g$, $\lvert(u-v)/4\rvert<K_g$, $K_g=K(m_g)$ | $8K(1-m_g)$ |

Then **no interior regular flux torus in this chart has nonconstant strength of the angular Boozer form**, even for another smooth nested filling of the same physical field. It suffices that the candidate is a compact regular invariant torus of a smooth first integral in a neighborhood. The candidate need not encircle the original axis. The conclusion includes closed-line resonance $BF=0$, with $F=|B|^2$, as well as the finite two-term cases. This eliminates one leaf, a shell and both variants of two nested leaves in these charts. It does not decide the general Questions 2.a or 2.b.

## Proof and case split

1. [Sections §§1–3](sections.md) reconstructs the vacuum field and checks the S5 pole proof on a **single displayed leaf**. Both geometries give finite metric coefficients at the common pole and at worst a simple zero of $D$. Parallel alignment gives $D_*\ne0$, with $P$ cleared before taking the leading term. This part stands alone.
2. On any other candidate use the real sections. They are equipotentials. A transverse generator with $C\ne0$ transports every potential-time derivative along the section. If $C=0$, the full potential-time germ is common to the section circle. Parallel resonance requires a constant germ on each line. [Sections §2](sections.md) rules out $C\ne0$ if even one real section is a metric reflection and rules out the other two cases if even one is not. All real sections align only at $N_f=1$, $\delta=K'/2\bmod K'$.
3. [Periods §§1–4](periods.md) separates the field-line form into three one-variable differentials. This gives the actual return map, formula (5) for paraboloids and the **absence of any nonzero constant-transform interval on ellipsoids**. Zero transform on an ellipsoidal interval occurs precisely at $\delta=N_f K'/2\bmod K'$, by reflection and the period test. Else a varying displayed label on a compact invariant torus would give a forbidden interval relation by (4). Dense irrational displayed tori then control even the normal derivative of another first integral. Thus ellipsoids need further work only in full alignment.
4. [Lift §§1–3](lift.md) covers all paraboloids, including nonzero constant rational transform and identity return. It also handles the fully aligned ellipsoids with $2\kappa K_g/K$ irrational. Independent profile and metric periods force a lower bound on the dimension of the algebraic closure of a lifted patch. In the nonzero-$C$ case the section velocity has to translate the strength jets even at a generic boundary of this algebraic closure. The resulting pole orders are inconsistent.
5. [Commensurate §§1–3](commensurate.md) finishes fully aligned ellipsoids with $2\kappa K_g/K$ rational. An ambient rank determinant is nontrivial. A candidate with varying displayed label would therefore supply algebraic magnetic lines on the elliptic product for a continuum of levels. The three separated differentials have incompatible residues. When these residues vanish, one toroidal period diverges like $1/H$ on continuation towards $H=0$ while the other two sets of periods grow at most logarithmically.

All five parts are written mathematical arguments at the **CLAIM** level. No sampled transform or analytic regularity of a replacement filling is used in the exclusion.

## Internal numerical evidence

Reproduce from the repository root. The three completed runs are **numerical**, with no interval enclosures. All three outputs are tracked.

```bash
SW_MEM_GB=1 swarm/sw run X146 -u swarm/X146/checks.py > swarm/X146/checks.txt
SW_MEM_GB=1 swarm/sw run X146 -u swarm/X146/section_checks.py > swarm/X146/section_checks.txt
SW_MEM_GB=1 SW_THREADS=1 swarm/sw run X146 -u swarm/X146/orbits.py > swarm/X146/orbits.txt
```

* [Checks](checks.py) and [output](checks.txt), 66 decimal working digits. Includes all three fully specified examples from the paper's explicit-field appendix (paraboloid, reference ellipsoid, exact-axis-transform ellipsoid) plus shifted, aligned and repeated profiles. The checks differentiate the original Cartesian maps and potential, test divergence and the label, and compare the separated forms with the original ribbons. The largest flux-derivative discrepancy normalized by $T$ is $6.3\,10^{-61}$ or less. Changing quadrature order 58 to 88 changes $L_b/T$ by at most $4.4\,10^{-37}$. Transform magnitudes agree with $1/\sqrt5$ and $\sqrt2/7$ at the stated targets to $10^{-55}$. Potential-time jets through order three agree with separate differentiation using the transverse ODE to $10^{-64}$. The $N_f=3$ figure member lacks a full set of parameters in the supplied appendix, so no particular choice was attributed to that figure.
* [Section checks](section_checks.py) and [output](section_checks.txt), 66 digits. Two-point minors of $(YF,\sigma ZF)$ at $s_0+0.002$ on the three examples are approximately $0.005151,-0.8423,-331.04$. Tests at $t=10^{20}$ realize a simple endpoint zero of $D$ in **each** chart and separately $P_*=0$ with $D_*\ne0$ in the aligned paraboloid. Scaled leading coefficients agree to $10^{-17}$.
* [Orbit check](orbits.py) and [output](orbits.txt). Two lines per field, launched on the positive $x$ and $y$ rays at the same $s=s_0+0.012$. Direct Taylor integration of the Jacobi and magnetic-line ODEs uses 205-bit arithmetic, discards rounding radii and compares orders 32 and 42. Closure, label, circulation and moment changes are below $10^{-24}$ overall. For the paper's exact-transform ellipsoid shifted to alignment the lines close after one circuit, with magnetic times $0.31052908$ and $0.33783092$. For the paraboloid $K'/K=5/2$, $\cosh u_0=4\,\mathrm{sech}(2\pi/5)$, $v_0=\delta=0$, $N_f=1$, return closes after four circuits. The magnetic times differ by only about $4.92\,10^{-14}$, while the second moments $\int F^2\,dt_{\rm mag}$ differ by about $2.12\,10^{-8}$. These are examples of the line test on the specified contour only.

## Scope, failed routes and next steps

* **Structure (interpretation).** The shared Jacobi quartic supplies a separated differential even when the geometric weights differ. Its ordinary real periods settle when the displayed foliation is forced. In the rational cases the geometry still enters the strength jets and complex periods, giving tests on the field with no prescribed normal derivative.
* An axial strength test alone cannot test an isolated leaf. Identity return really occurs, including for every $N_f>1$ paraboloid, so density cannot justify arbitrary relabeling there. On the translating-profile branch a leading cancellation in the frozen two-pole model made even derivatives a poor test. The varying metric supplies an odd third-derivative obstruction in (8). A zero-residue argument alone misses the odd-integer commensurabilities in [commensurate §3](commensurate.md).
* No conclusion for deformed profiles, a continuation outside the chart, or other vacuum fields. I did not pursue the Gardner deformation. The first check there would be whether the two transverse profile quartics still produce a shared separated differential and where its new poles occur. A hand derivation and a one-core local high-precision test should suffice to judge that route.
* No unfinished runs and no pending cluster requests. The most useful next work is an independent re-derivation, particularly of (7)–(11), the logarithmic coefficient comparison in [periods §4](periods.md), and the transported punctured cycles in [commensurate §3](commensurate.md). No large computation appears necessary.
