# Exactly quasisymmetric vacuum fields near a magnetic axis: results

Working time: 2026-11-30 19:58 – 2026-12-01 (12 h limit). Everything below was produced in this session.
Code is in `code/`; every computation quoted here has a command (Section 9); the exact ones rerun in at most two
minutes.

## 0. Summary

**Not proved:** (N) and (N$_\sigma$) remain open in general. I found no argument that forces $\mathbf u$ to be Killing for a
general pair. What is proved is local rigidity at the symmetric solutions (Thms 5–7); by a global argument on the
closed axis, (N) to all orders of perturbation theory around the axisymmetric vacuum fields, for families that are
regular on a fixed tube (Thms 8, 8′, 8″); and, in the last hours of the session, **(N) for an open class near the
circle (Thm 13): there is no pair as in (N) whose field is a vacuum field with a fixed bound on a tube of fixed
radius around the axis and whose axis is $H^8$-close to a circle** (closeness depending on the radius and the bound;
nothing is assumed about the region where $\mathbf u$ exists, and no family is involved). The path to it, in the order
of discovery (Thms 9, 9′, 9″, Cor 9.1, Thms 10–12, Section 7f): **within formal one-parameter
families (power series in a parameter $\varepsilon$) of closed axes converging to a circle, with $W|_\Gamma\not\equiv0$ and bounded
4-jet of the potential at the axis, the axis is hyperbolic: no closed elliptic axis bifurcates from a circle in
this way (Cor 9.1); this is decided by the equations up to third order in the distance from the axis (levels
$\le4$) alone**, by Fourier analysis around the closed axis and three signs. With $g=\varepsilon^p(\gamma_p+\dots)$ the leading term
of the transverse gradient of $G=\mathbf B(|\mathbf B|^2)$ on the axis ($W|_\Gamma=4\operatorname{Im}(\bar Kg)$): $h_F=\varepsilon^{2p}|\gamma_p|^2/k_0^2+\dots>0$. More is
true when $W|_\Gamma\to0$ (Thm 10, formal rigidity of the circle): **the axis is a circle to all orders in $\varepsilon$, and
the data $K,g,Q$ and the multipoles up to order 4 are constant along it; in particular the strain of $\mathbf u$
vanishes on the axis to all orders.** This applies to every family of pairs whose near-axis data are $C^\infty$ in
the parameter up to the limit, with axes converging to a circle and $W|_\Gamma$ not flat in the parameter (Remark after
Cor 9.1); nothing is assumed on the limit field. If the family is real-analytic in the parameter, $\mathbf u$ is
Killing for small values of the parameter (Cor 10.1). By the curve selection lemma this gives a statement about
actual solutions, without families (Thm 11, Cors 11.1, 11.2): **in every finite-dimensional real-analytic family
of closed curves containing a circle, a neighbourhood of the circle contains no axis of a pair as in (N) with
sextupole and octupole bounded by a given constant; in that neighbourhood, quasisymmetry with small $W|_\Gamma\ne0$,
small $\langle\operatorname{Re}(g/K)\rangle$ and bounded sextupole and octupole forces $\mathbf u$ to be Killing** (the neighbourhood depends on the family and on
the bound; the bound holds, for instance, when $\mathbf B$ is a bounded vacuum field on a tube of fixed radius around
the axis).
A second, independent proof by compactness (Thm 12) gives the same conclusions for all closed curves in an
$H^8$-neighbourhood of the circle whose deviation from the circle satisfies a bound on its frequency content
($\|\cdot\|_{H^9}\le\Lambda\|\cdot\|_{H^8}$; the neighbourhood depends on $\Lambda$ and on the bound on the multipoles). For a field
that is a bounded vacuum field on a tube of fixed radius around the axis, the bounds on the multipoles hold by
interior estimates and the bound on the frequency content follows from the analyticity of the axis and the
ellipticity of the linearised level-4 equations: this is Thm 13.
What is not reached: fields that are not controlled on a tube of fixed radius (unbounded sextupole or octupole,
or deviations of the axis at frequencies comparable to $1/|W|_\Gamma|$, where the system has real characteristics),
and axes far from the circle.
On the way: at the first two orders of that expansion levels $\le4$ show nothing
(Props 7.8, 7.9), because at leading order they collapse to one conservation law, for any axis shape (Prop 7.10);
the deciding conditions are one order further and are linear (Props 7.11, 7.12), with an exceptional set that is
removed at second order (Prop 7.13). The three polynomials that decide the first-order part coincide with those of
an independent Cartesian computation (Prop 7.6). When $g/K$ is real to leading order ($W|_\Gamma$ of higher order than
$g$) a shear of the invariant coordinates $(F,G)$ restores the structure exactly (Prop 7.15, Thm 9″). (Status of
Thms 9, 9′, 9″, 10, 11, 12, 13: found in the last six hours of the session, Thms 9″, 10–13 in the last four. Every polynomial
identity used is asserted by an exact program, the expansions were also checked in floating point against direct
evaluation, and two mistakes of mine in this part were found and corrected on the way (Prop 7.8(d); a premature
negative remark on the shear); the bookkeeping of orders and frequencies in the proofs is by hand; the proof of
Thm 9′ was reread line by line, those of Thms 9″, 10, 11 and 12 once or twice. Nobody else has read them. Thm 10
rests on the same machine identities as Thms 9′, 9″; its additional content is a bookkeeping of frequencies.
Thm 11 adds the implicit function theorem for one scalar Riccati equation and the classical curve selection
lemma. Thm 12 does not use Thms 9–11: it is a compactness argument on top of Props 7.12, 7.14, 7.15, written in
the last hours. Thm 13 is Thm 12 plus standard analytic facts that are quoted and not proved in this text
(listed in Remark (3) after it); it was written last and read twice.)

**Proved** (complete arguments below; "CA" = uses exact computer algebra with rational arithmetic; no floating
point enters a proof):

| | statement | status |
|---|---|---|
| Thm 1 | The flat-metric form of BRIEF item 3 is correct, with converse; equivalent first-order "embedding" systems $F X_\chi+GX_F+hX_G=w\,X_F\times X_G$, $\det=1/w$ and (Boozer-type) $X_\psi\times X_t=FX_\chi+X_t$, $\det=1$. | proved by hand |
| Thm 2 | **Negative result.** In $\mathbb R^{2,1}$ there is a pair satisfying all of 1–4 (closed axis, Killing $\mathbf u$, definite flux Hessian, $h_F<0$); equivalently a complex-valued solution on a real Euclidean tube. So no argument that uses only the algebraic/differential identities following from 1–3 and nondegeneracy can prove (N): the *definiteness* of the Euclidean metric must enter, both for (N) and for the step "Killing $\Rightarrow$ contradiction". | proved by hand (+ exact check) |
| Thm 3 | First-order structure on the axis in closed form: the axis data are a curve $z(s)$ in the hyperbolic plane; strain of $\mathbf u$ on the axis $=$ velocity of that curve; $S_{nm}=\Omega\cosh d-\tau$; Killing on the axis $\iff$ constant curve $\Rightarrow$ the axis is a circular helix with $\tau=\Omega\cosh d\neq0$. Linear (Floquet, $SU(1,1)$) form. | proved by hand, checked numerically |
| Thm 4 | **Near-axis hierarchy.** Every multipole of order $n\ge3$ of the potential is determined *algebraically* by lower data and the Taylor coefficients of $w$. At level 3 (sextupole, second order in the distance) the three scalar conditions collapse to **one explicit real differential polynomial identity $\mathcal C_3=0$** (35 terms, second order) on the first-order data. It has an infinite-dimensional solution set, including an explicit non-Killing family. So no argument through second order in the distance can prove (N) or "Killing". | CA (exact) |
| Thm 5 | **Local rigidity at third order.** Helically symmetric / axisymmetric (Killing) solutions are *isolated*: for an open set of Killing data (containing explicit examples: elliptic helical axis; hyperbolic helical axis; hyperbolic axisymmetric axis), every pair satisfying 1–2 whose 12-jet of $\mathbf B$ at one axis point is close enough to the Killing one has $\mathbf u$ Killing. Consequently (N) holds on this open class of tubes. Rigidity fails one order lower (Thm 4). The rank condition fails at Killing data with vanishing on-axis quadrupole (there the equations are singular: the top jet drops out) and **at all stellarator-symmetric Killing data** (one extra first-order deformation, Section 7b, Lemma 7.2); near the latter, see Thm 7. | CA (exact rank over $\mathbb Q(i)$) |
| Thm 6 | **(N) for quadrupole-free axes.** An elliptic germ whose potential has vanishing Hessian on the normal planes along the axis ($Q\equiv0$) has $\mathbf u$ Killing; hence no such pair with closed axis exists. | proved by hand from the level-3/4 polynomials (CA for these) |
| Thm 7 | **Local rigidity in the stellarator-symmetric class (second order).** Every stellarator-symmetric Killing solution with elliptic axis and $Q\ne0$ has a non-Killing first-order deformation through level 4, tangent to an explicit family (parity removes half of the first-order conditions; Lemma 7.2, by hand). At explicit symmetric helical Killing jets this deformation is *obstructed at second order* once 12-jets are used (and unobstructed for 11-jets, where non-Killing symmetric jet solutions exist). Hence: a stellarator-symmetric pair satisfying 1–2 whose 13-jet of $\mathbf B$ at a symmetric axis point is close to that of such a helically symmetric field has $\mathbf u$ Killing; **(N$_\sigma$) holds on this open class.** For non-symmetric perturbations of symmetric Killing fields rigidity is not proved (only: no branch leaves transversally). | CA (exact, $\mathbb Q(i)$) + proof by hand |
| Thm 8, 8′, 8″, Cor 7.7 | **No analytic family of counterexamples starts at an axisymmetric vacuum field.** A closed elliptic axis can approach a symmetric field only if that field is axisymmetric with vanishing poloidal field *and* vanishing quadrupole on the axis circle ($W=0$ there; Thms 5, 7 do not apply): the purely toroidal field $c\nabla\phi$, or $c\nabla(\phi+f)$ with $f=O(\text{dist}^3)$. If $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$ is an analytic family of pairs satisfying 1–2 on a fixed solid torus and $\mathbf B_0$ is such a field, then every $\mathbf B_\varepsilon$ has a continuous symmetry and $\mathbf u_\varepsilon$ is Killing where $W\ne0$; so no member of the family is as in (N). Global argument: Fourier modes around the closed axis (integrality of the mode number), induction on the order in $\varepsilon$; the linearised problem has only rigid motions (toroidal field: by hand, first order due to Plunk–Helander 2018; $f\ne0$: Prop 7.6, exact elimination). For the toroidal field the hypotheses can be put on the fields alone (Thm 8″): if $\mathbf B_\varepsilon$ is an analytic family of vacuum fields with $\mathbf B_0=c\nabla\phi$, no sequence $\mathbf B_{\varepsilon_j}$, $\varepsilon_j\to0$, consists of fields of pairs as in (N) whose tubes of closed $\mathbf u$-orbits contain a fixed open set. Not a neighbourhood theorem. | proved by hand (Thm 8); by hand + exact CA (Prop 7.6, Thm 8′) |
| Sec 7b | **Test of 22:11 (one hour, numerical + exact ranks).** (R4) over $\mathbb C$ not decided: no non-Killing solution found; the walk-down reached only $N\le10$ of the 13–14 conditions needed. Exact by-products: complex Killing solutions with closed elliptic axis are generically isolated; stellarator-symmetric Killing solutions have exactly one non-Killing first-order deformation through level 4 (resolved at second order in Thm 7). | evidence (T1, T2, T5); exact (T3, T4) |
| Sec 7c | **Closed axis.** Natural variables (curve in the unit disc relative to a rotation), first integrals, loop identities with signs. In particular $-h_F\oint\kappa^2=\oint(\kappa'^2+\kappa^2\tau^2-4\kappa^2\vert \tilde Q\vert ^2)\,ds$: (N) is *equivalent* to the inequality $\oint(\kappa'^2+\kappa^2\tau^2)\le4\oint\kappa^2\vert \tilde Q\vert ^2$ for QS germs along closed axes. No proof of the inequality. | proved by hand (short), checked numerically |
| Prop 7.1 | Levels $\le4$ are exactly three real ODEs: second order ($h_{FF}$ constant), third order, and a quadratic equation for $\operatorname{Im}(\bar QQ'')$ ($h_{FFF}$ constant). Reduced problem (R4): a vector field on a 9-dimensional space with 7 parameters and one function that must be conserved. | CA (exact) |
| Prop 7.8, 7.9 | **Closed axis near a circle with small $W$ (no regularity on a fixed tube assumed): levels 3, 4 to first and second order in the deviation from the circle.** In the natural scaling (logarithmic derivatives of $w$ of size $\varepsilon^{-2}$, axis $\varepsilon$-close to a circle) the level-4 equations force the axis to be a circle to first order unless $(w^2)_{FG}=(w^2)_{GG}=0$ at leading order ("case II"); in that case all level-4 equations degenerate to the level-3 equation, which leaves one free function, elliptic axes are possible, and **all second-order compatibility conditions vanish identically** (the mean equations reproduce the ellipticity formula). So levels $\le4$ show no obstruction through second order in the perturbation (the obstruction is one order further: Props 7.11–7.13, Thm 9); a necessary condition for counterexamples is identified. | CA (exact) + short hand computation |
| Prop 7.10 | **Small-$W$ limit for an axis of arbitrary shape.** With small $W$ on the axis, level 3 is at leading order an exact derivative, $\mathcal C_3=2\vert K\vert ^4\frac{d}{ds}I_3$ (an explicit first integral $I_3$ of the curve), and the leading parts of all three level-4 equations are explicit; either the axis is a circle to leading order, or case II holds and levels 3 and 4 together reduce to the *single* equation $I_3=$ const (with the value of the constant fixed by level 4). This is why Props 7.8, 7.9 see no obstruction. Case II is the neighbourhood of the axisymmetric fields with a hexapole on the axis circle ($w^2=144(\alpha^2+\beta^2)(F-1)^2+96\alpha G+\dots$). | CA (exact) + proof by hand |
| Prop 7.11, 7.12 | **The next order: linear conditions, and a sign.** After elimination of the first integral the level-4 conditions at the next order are linear in the first-order deformation of the axis (five real ODEs; fifteen real linear equations per Fourier mode for five unknown constants). Two explicit combinations contain no unknown: $-\Gamma a_G\mathcal P_\nu$ with $\mathcal P_\nu>0$, and a polynomial that reduces for $a_G=0$ to a quadratic $\mathcal Q_\nu(\Gamma^2a_F^2)$. So a mode $\nu$ survives iff $a_G=0$ (pure $\beta$-hexapole), $\vert \nu\vert \ge3.57k_0$ ($\vert n\vert \ge4$) and $\mathcal Q_\nu(\Gamma^2a_F^2)=0$. Under the dictionary $\alpha=\Gamma^2a_G/3$, $\beta=\Gamma(a_F+a_G\gamma_r)/3$ the polynomials $\mathcal P_\nu$, $\mathcal Q_\nu$ and the level-3 row are exactly $\mathcal P$, $q_n$ and the first constraint of Prop 7.6 (Cartesian elimination at degree 4): two independent computations agree. | CA (exact) |
| Prop 7.13 | **The exceptional first-order solutions do not extend to second order** (levels $\le4$): the six equations at the second harmonic are incompatible; the obstruction is an explicit polynomial $\Phi$ whose resultant with $\mathcal Q_\nu$ is positive for $\vert \nu\vert \ge k_0$. | CA (exact); floating-point validation of the expansion |
| **Thm 9, 9′, 9″, Cor 9.1** | **No closed elliptic axis bifurcates from a circle within a formal family with bounded 4-jets (levels $\le4$ only).** For a formal family (power series in $\varepsilon$) of solutions of levels $\le4$ along closed axes with $K=k_0+\varepsilon K_1+\dots$, $W\vert _\Gamma\not\equiv0$, bounded sextupole and octupole, and $g=\varepsilon^p(\gamma_p+\dots)$, $\gamma_p\ne0$ ($g$: transverse gradient of $\mathbf B(\vert \mathbf B\vert ^2)$ on the axis; $W\vert _\Gamma=4\operatorname{Im}(\bar Kg)$): the coefficients $K_m$, $m<p/2$, are constant and $h_F=\varepsilon^{2p}\vert \gamma_p\vert ^2/k_0^2+\dots>0$: the axis is hyperbolic (Cor 9.1). Cases: $p=1$: level 2 alone (Thm 9 (i)); $\operatorname{Im}\gamma_p\ne0$: Thm 9 ($p=2$) and Thm 9′ (all $p$; the constants $h_F,h_{FF},h_{FFF}$ are then large in the scaling of $W$, but they enter the equations only through the first integral); $\gamma_p$ real, i.e. $W\vert _\Gamma$ of higher order than $g$: Thm 9″, by a shear $g=c_1K+\epsilon'^2G$ of the invariant coordinates, under which the polynomials of levels 3, 4 acquire no new singular terms, the conservation law deforms to $(D+3c_1)\hat I=0$, and the remaining singular terms are a shift of two constants (Prop 7.15). No regularity on a fixed tube and no assumption on the limit field. Not covered: unbounded multipoles; families that are not power series; not a neighbourhood theorem. Prop 7.14: the corresponding statement for the limit equations themselves, and a second derivation of Prop 7.13. The level-2 input is the loop identity $h_F=\langle(\operatorname{Re}\tfrac gK)^2\rangle+\omega_0^2\langle\kappa^{-4}\rangle-2\omega_0\langle\tau\kappa^{-2}\rangle$, valid for every closed axis (means over the axis; $\omega_0=W\vert _\Gamma/4$; it is the mean of the Riccati equation of Thm 3(b) and contains the torsion balance of the attached note). | by hand from Props 7.8, 7.10–7.15 (exact CA; floating-point checks of the expansions) |
| **Thm 10, Cor 10.1** | **Formal rigidity of the circle (levels $\le4$ only).** For a formal family as in Cor 9.1 with $W\vert _\Gamma\to0$ ($g=O(\varepsilon)$): $K$, $g$, $Q$ are constant along the axis to all orders in $\varepsilon$. So the axes are circles, the strain of $\mathbf u$ vanishes on the axis, the multipoles up to order 4 are those of an axisymmetric field along the axis, and $h_F=\vert g\vert ^2/\kappa^2>0$. The proof is that of Thms 9′, 9″ with the restriction on the order of the deformation removed: the remainders have no part at the frequencies used (first order: the frequencies of the deformation; second order: twice the largest one). Cor 10.1: if a family of pairs (QS germs along closed axes) is real-analytic in the parameter, converges to a circle with $W\vert _\Gamma\to0$, $W\vert _\Gamma\ne0$, and has bounded sextupole and octupole, then $\mathbf u$ is Killing for small values of the parameter (no fixed tube, no assumption on the limit field). | by hand from Thms 9′, 9″, Prop 7.15 (exact CA; floating-point check of the new regime) |
| **Thm 11, Cor 11.1, 11.2** | **The circle is isolated in every finite-dimensional analytic family of axis curves; (N) and "quasisymmetric $\Rightarrow$ Killing" there.** Let $z\mapsto\Gamma_z$ be a real-analytic family of closed curves ($z\in\mathbb R^D$; e.g. curves with a fixed number of Fourier harmonics), $\Gamma_{z_0}$ a circle. For every $M$ there is a neighbourhood $Z_0$ of $z_0$ such that a solution of levels $\le4$ along $\Gamma_z$, $z\in Z_0$, with small non-zero $W\vert _\Gamma$, small $\langle\operatorname{Re}(g/K)\rangle$ and sextupole, octupole bounded by $M$ exists only if $\Gamma_z$ is a circle. Consequently no pair as in (N) with sextupole and octupole bounded by $M$ has its axis in $\{\Gamma_z:z\in Z_0\}$ (for elliptic axes near a circle the smallness conditions are automatic, by the level-2 loop identity), and every pair satisfying 1–2 along $\Gamma_z$, $z\in Z_0$, with these bounds has $\mathbf u$ Killing (Lemma 6.1(ii)). Proof: the solutions form a semianalytic subset of a finite-dimensional space, in bounded variables provided by Prop 7.15; curve selection gives an analytic arc; Thm 10 excludes it. | by hand from Thm 10, Prop 7.15 and the curve selection lemma (Łojasiewicz) |
| **Thm 12** | **The circle is isolated among axes with bounded frequency content (a neighbourhood in a function space).** For every $N,M,\Lambda$ there is $\delta>0$: a solution of levels $\le4$ along a closed curve of length $2\pi N$ with $\Vert \operatorname{dev}\Vert _{H^8}\le\delta$, $\Vert \operatorname{dev}\Vert _{H^9}\le\Lambda\Vert \operatorname{dev}\Vert _{H^8}$ ($\operatorname{dev}=(\kappa-\langle\kappa\rangle,\tau)$), small non-zero $W\vert _\Gamma$, small $\langle\operatorname{Re}(g/K)\rangle$ and sextupole, octupole bounded by $M$ is a circle with constant data. Hence (N), and "quasisymmetric $\Rightarrow$ Killing", for pairs with such axes. Proof by compactness: the normalised deformations converge to a solution of the linearised equations (first-order certificates), and the second harmonic gives the second-order obstruction; independent of Thms 9–11. | by hand from Props 7.12, 7.14, 7.15 (exact CA) and a compactness argument |
| **Thm 13** | **(N) on an open class near the circle.** For every $N,r_0,B_{\max}$ there is $\delta>0$: no pair as in (N) whose field is a vacuum field with $\vert \mathbf B\vert \le B_{\max}$ on the tube of radius $r_0$ around its axis (axis of length $2\pi N$, $\vert \mathbf B\vert =1$ on it) has $\Vert \kappa-1\Vert _{H^8}+\Vert \tau\Vert _{H^8}\le\delta$. More generally a pair satisfying 1–2 along such an axis, with $W\vert _\Gamma\ne0$ and $\langle\operatorname{Re}(g/K)\rangle$ small compared with $1/\log(1/\Vert \operatorname{dev}\Vert )$, has $\mathbf u$ Killing. Proof: the tube gives the bounds on sextupole and octupole (interior estimates) and the analyticity of the axis, which confines its deviation to frequencies $\lesssim\log(1/\Vert \operatorname{dev}\Vert )$; there the linearised level-4 system is elliptic, so the high frequencies are quadratically small and Thm 12 applies. | by hand from Thm 12 and standard analytic facts (quoted, not proved here) |

**What this says about (N).** By Thm 5 the equations at orders $\le 3$ in the distance from the axis (levels $\le4$)
already cut the solutions near the Killing ones down to the Killing ones. They are three real ODEs for one curve in
the hyperbolic plane, two of third order and one of fourth order (Prop 7.1). I could not decide whether that system
has non-constant solutions far from the Killing family; if it has none, (N) follows from Thm 3 (Sections 7, 8).
A one-hour numerical test (Section 7b) did not decide it either, and showed that for (N$_\sigma$) the linearised
rigidity fails at the symmetric Killing solutions. Thm 7 supplies the second-order argument there: in the
stellarator-symmetric class the symmetric Killing solutions are isolated as well, but only from jet order 12 on.
So (N) is known near the generic Killing solutions (Thm 5), (N$_\sigma$) near the generic stellarator-symmetric
Killing solutions (Thm 7), and both for quadrupole-free axes (Thm 6). These are local statements on the axis; the
Killing solutions with elliptic axis are helical, so a closed axis can be near them only on an arc. The symmetric
fields that a *closed* elliptic axis can approach globally are degenerate axisymmetric ones ($W=0$ on the axis: the
purely toroidal field and the fields with a hexapole or higher multipole on the axis circle); for all of these
Thms 8, 8′ show by a global Fourier argument that no analytic family of counterexamples starts there (Cor 7.7):
(N) holds to all orders of perturbation theory around every axisymmetric vacuum field, on a fixed tube (for the
toroidal field: as soon as the tubes of closed $\mathbf u$-orbits do not collapse, Thm 8″). What remains near the
circle are families that are not regular on a fixed tube, or whose limit is not known to be axisymmetric. For
these the near-axis equations through level 4 were expanded in the natural small-$W$ scaling (Section 7f). To
first order they force the axis to be a circle unless $(w^2)_{FG}=(w^2)_{GG}=0$ at leading order; in that case they
collapse, at leading order and for any axis shape, to one conservation law (Prop 7.10), which is why they leave a
free function and are consistent through second order near the circle (Props 7.8, 7.9). The conditions that
discriminate are one order further; they are linear in the deformation, exclude everything except Fourier modes
$|n|\ge4$ at two special hexapole strengths (Props 7.11, 7.12; the same exceptional set as in Prop 7.6), and the
exceptional solutions fail at second order (Prop 7.13). Together with the level-2 formula for $h_F$ this gives
Thm 9: in this regime the axis is hyperbolic, and the reduced problem (R4) suffices to see it. Thm 9′ extends this
to $W|_\Gamma$ of any order in the deviation, and Thm 9″ to the case where $W|_\Gamma$ is of higher order than $g$ (Cor 9.1);
Thm 10 shows that such a family consists, to all orders, of circles with constant data, and Thm 11 turns this
into a statement without families: in any finite-dimensional analytic family of curves the circle has a
neighbourhood free of axes of pairs as in (N) with bounded sextupole and octupole; Thm 12 gives the same in a
function-space neighbourhood for deviations with bounded frequency content; and Thm 13 shows that for fields
which are bounded vacuum fields on a tube of fixed radius around the axis both conditions hold by themselves.
So near the circle (N) is now proved for all pairs whose field is controlled on a fixed tube, and open only for
sequences of pairs whose fields degenerate (unbounded sextupole or octupole, or oscillations of the axis at
ever higher frequencies). For tubes far from all symmetric fields nothing is proved; the "degenerate-axis problem"
of Section 7f (item 6) is the form of the question that I would attack next.

Sections: 1 conventions; 2 Thm 1; 3 Thm 2; 4 hierarchy and Thm 3; 5 Thm 4; 6 Thm 5; 7 the reduced problem;
7b the test of 22:11; 7c structure for the closed axis; 7d Thm 7 (symmetric class); 7e Thms 8, 8′, 8″ (analytic families through axisymmetric fields); 7f closed axes with small $W$: near the circle and for arbitrary shape (Props 7.8–7.15, Thms 9, 9′, 9″, Cor 9.1, Thms 10–13); 8 what failed, what is open, ideas not pursued, next steps; 9 code and commands.

---

## 1. Conventions and standing facts

$\mathbf B=\nabla\chi$ locally; $\beta=\mathbf B\cdot d\mathbf x$; $F=|\mathbf B|^2$, $G=\mathbf B(F)$, $H=\mathbf B(G)$,
$W=\det(\nabla F,\nabla G,\mathbf B)$, $S=\operatorname{sym}\nabla\mathbf u$.

**QS germ.** A pair $(\mathbf B,\mathbf u)$ of analytic fields satisfying items 1 and 2 of the brief on a neighbourhood of
a compact arc (or closed curve) $\Gamma_0$ of a field line of $\mathbf B$, with $\mathbf B\ne0$,
$\mathbf u\parallel\mathbf B$ and $W\neq0$ on $\Gamma_0$. Ellipticity and closedness are *not* part of the definition.
A pair as in (N) is a QS germ along its axis (BRIEF item 2). The arguments of `notes/torsion-obstruction.tex` are local
and give for every QS germ:

* (S1) $\mathbf u(F)=\mathbf u(G)=\mathbf u(H)=0$, $S\mathbf B=0$; on $\Gamma_0$: $\mathbf u=\mathbf B/F$, hence $F\equiv b^2$,
  $G=H=0$, and $\nabla F=2b^2\kappa\,n$, so $\kappa>0$ (because $W\ne0$).
* (S2) $(\chi,F,G)$ are coordinates on a tube around $\Gamma_0$; there $\mathbf u=\partial_\chi$, $H=h(F,G)$, $W=w(F,G)$,
  $\mathbf B=F\partial_\chi+G\partial_F+h\partial_G$, volume form $W^{-1}d\chi\,dF\,dG$, and
  $\operatorname{div}\mathbf B=0$ reads
  $$\partial_F(G/w)+\partial_G(h/w)=0\iff h_G=G\,\partial_F\log w+h\,\partial_G\log w .\tag{D}$$
  At the axis point $(b^2,0)$: $h=0$, $h_G=0$.
* (S3) $d\psi=\iota_{\mathbf u}\iota_{\mathbf B}\mu=(h\,dF-G\,dG)/w$; the axis is elliptic iff $h_F(b^2,0)<0$.

**Normalisation.** $(\mathbf B/b,\,b\,\mathbf u)$ is again a QS germ, with $b=1$. Under it
$F,G,H,W,h_F\mapsto F/b^2,G/b^3,H/b^4,W/b^6,h_F/b^2$. From Section 4 on, $b=1$.

**Frenet convention** as in the notes: $T'=\kappa n$, $n'=-\kappa T+\tau m$, $m=T\times n$, $T=\mathbf B/b$ on the axis.

---

## 2. Theorem 1: the flat-metric form and two equivalent first-order systems

**Theorem 1.** Let $(\mathbf B,\mathbf u)$ be a QS germ and $X=(x,y,z)$ the Cartesian coordinates as functions of
$(\chi,F,G)$.

1. *(flat-metric form)* The Gram matrix of $d\chi,dF,dG$ (the inverse Euclidean metric in these coordinates) is
   $$g^{-1}=\begin{pmatrix}F&G&h\\ G&a&c\\ h&c&e\end{pmatrix},\qquad \det g^{-1}=w(F,G)^2,$$
   with $a=|\nabla F|^2$, $c=\nabla F\cdot\nabla G$, $e=|\nabla G|^2$.
2. *(converse)* Let $D\subset\{F>0\}\subset\mathbb R^2$ be a disc, $h,w$ functions on $D$ with $w\ne0$ and (D), and
   let $g$ be a flat Riemannian metric on $I\times D$ ($I$ an interval or a circle of values of $\chi$) whose inverse
   has first row $(F,G,h)$ and determinant $w^2$. Put $\mathbf B=\nabla_g\chi$, $\mathbf u=\partial_\chi$. Then
   $\mathbf B=F\partial_\chi+G\partial_F+h\partial_G$, $d(\mathbf B^\flat)=0$, $\operatorname{div}_g\mathbf B=0$,
   $\operatorname{div}_g\mathbf u=0$, $[\mathbf u,\mathbf B]=0$, $g(\mathbf u,\mathbf B)=1$, and
   $|\mathbf B|_g^2=F$, $\mathbf B(F)=G$, $\mathbf B(G)=h$. Hence items 1–2 of the brief hold on the developed tube
   (the image of a developing map, a local isometry to $\mathbb R^3$). If $I$ is a circle, the developing map is
   defined on $I\times D$ itself (not only on its universal cover) iff the holonomy of $g$ around the circle is trivial;
   it is then an immersion, and an embedding of a thinner tube if the core curve is embedded.
3. $\mathbf u$ is a Killing field iff $\partial_\chi g_{ij}=0$.
4. *(embedding system)* $X$ satisfies
   $$F X_\chi+G X_F+h X_G=w\,X_F\times X_G,\qquad X_\chi\cdot(X_F\times X_G)=\frac1w. \tag{E}$$
   Conversely an immersion $X$ of $I\times D$ satisfying (E), with $h,w$ as in 2, gives $g=X^*g_{\rm Eucl}$ as in 2.
5. *(Boozer-type form)* On an open set of the quotient where $d\psi\ne0$ choose $t$ with $(G\partial_F+h\partial_G)t=1$.
   Then $d\psi\wedge dt=dF\wedge dG/w$, the volume form is $d\chi\wedge d\psi\wedge dt$,
   $\mathbf u=\partial_\chi$, $\mathbf B=F\partial_\chi+\partial_t$ with $F=F(\psi,t)$, and
   $$X_\psi\times X_t=F X_\chi+X_t,\qquad \det(X_\chi,X_\psi,X_t)=1. \tag{E'}$$
   With $p=|\nabla\psi|^2$, $q=\nabla\psi\cdot\nabla t$ the Euclidean metric is
   $$g=\frac{d\chi^2}{F}+\frac pF\Big(d\chi-F\,dt+\frac{Fq}{p}\,d\psi\Big)^2+\frac{d\psi^2}{p}. \tag{M}$$
   So the unknowns are two functions $p,q$ of $(\chi,\psi,t)$ and one function $F$ of $(\psi,t)$;
   $\mathbf u$ is Killing iff $p_\chi=q_\chi=0$; the metric induced on a flux surface is
   $F^{-1}[d\chi^2+p\,(d\chi-F\,dt)^2]$.

*Proof.* 1. $g^{\chi\chi}=|\nabla\chi|^2=F$, $g^{\chi F}=\nabla\chi\cdot\nabla F=\mathbf B(F)=G$,
$g^{\chi G}=\mathbf B(G)=H=h$. The determinant of the Gram matrix of three vectors is the square of their determinant:
$\det(\mathbf B,\nabla F,\nabla G)^2=W^2=w^2$.

2. $\mathbf B=g^{-1}d\chi$ has components $(F,G,h)$. $\mathbf B^\flat=d\chi$ is closed. $\sqrt{\det g}=1/|w|$ and $w$ has a
constant sign, so $\operatorname{div}_g\mathbf B=|w|\,[\partial_\chi(F/|w|)+\partial_F(G/|w|)+\partial_G(h/|w|)]=0$ by (D), and
$\operatorname{div}_g\partial_\chi=|w|\partial_\chi(1/|w|)=0$. The components of $\mathbf B$ do not depend on $\chi$, so
$[\partial_\chi,\mathbf B]=0$. $g(\partial_\chi,\mathbf B)=d\chi(\partial_\chi)=1$, $|\mathbf B|^2_g=d\chi(\mathbf B)=F$,
$\mathbf B(F)=G$, $\mathbf B(G)=h$. A flat metric on a simply connected set is the pull-back of the Euclidean metric by
a developing map, unique up to a rigid motion; around the circle the developing map is single valued iff the holonomy is trivial.

3. $\mathcal L_{\partial_\chi}g$ has components $\partial_\chi g_{ij}$.

4. $\mathbf B=dX(\mathbf B)=FX_\chi+GX_F+hX_G$. By the chain rule $\nabla\chi\cdot X_\chi=1$,
$\nabla\chi\cdot X_F=\nabla\chi\cdot X_G=0$, so $\nabla\chi=(X_F\times X_G)/\det(X_\chi,X_F,X_G)$, and
$\det(X_\chi,X_F,X_G)=1/\det(\nabla\chi,\nabla F,\nabla G)=1/w$. Conversely, (E) says that the vector
$w\,X_F\times X_G$, which is $\nabla_g\chi$ for $g=X^*g_{\rm Eucl}$, has components $(F,G,h)$, and that
$\det g=w^{-2}$.

5. $d\psi(\bar{\mathbf B})=0$ for $\bar{\mathbf B}=G\partial_F+h\partial_G$ by (S3). For any $v$:
$(d\psi\wedge dt)(\bar{\mathbf B},v)=-d\psi(v)$ and $(dF\wedge dG)(\bar{\mathbf B},v)/w=(G\,dG(v)-h\,dF(v))/w=-d\psi(v)$,
which proves $d\psi\wedge dt=dF\wedge dG/w$ (both are 2-forms in two variables and $\bar{\mathbf B}\ne0$). Hence
$\partial(F,G)/\partial(\psi,t)=w$, $\det(X_\chi,X_\psi,X_t)=1$, $\nabla\chi=X_\psi\times X_t$; and
$\mathbf B(\chi)=F$, $\mathbf B(\psi)=0$, $\mathbf B(t)=1$ give $\mathbf B=F\partial_\chi+\partial_t$. The inverse metric
in $(\chi,\psi,t)$ is $\begin{pmatrix}F&0&1\\0&p&q\\1&q&r\end{pmatrix}$ with $F(pr-q^2)-p=1$. For the coframe
$\theta^1=d\chi/\sqrt F$, $\theta^2=d\psi/\sqrt p$, $\theta^3=\sqrt{p/F}\,(d\chi-F\,dt+\tfrac{Fq}{p}d\psi)$ one has
$d\chi=\sqrt F\theta^1$, $d\psi=\sqrt p\,\theta^2$, $dt=\theta^1/\sqrt F+q\,\theta^2/\sqrt p-\theta^3/\sqrt{Fp}$, whose Gram
matrix (for $\theta^i$ orthonormal) is exactly this inverse metric; this proves (M). The rest is read off from (M). $\square$

**Remark 2.1 (what the forms say).** (E') is the classical statement that $(\chi,\psi,\alpha)$ with
$\alpha=\int F\,dt-\chi$ are Boozer–Clebsch coordinates ($\mathbf B=\nabla\chi=\nabla\psi\times\nabla\alpha$) and that
$|\mathbf B|$ depends on $(\chi,\alpha)$ only through $\chi+\alpha$. In (E) the first equation is an evolution
equation in $\chi$ for the surface $(F,G)\mapsto X$ (normal speed $F^{-1/2}$, tangential shift $-(G\partial_F+h\partial_G)/F$)
and the second is a constraint: prescribed area element $\sqrt F/|w|$. It is a Cauchy problem for the Laplace
equation with infinitely many differential constraints on the initial surface.

**Proposition 2.2 (an identity for every vacuum field).** $\mathbf B(W)=\det(\nabla F,\nabla H,\mathbf B)$.

*Proof.* $W\mu=dF\wedge dG\wedge\beta$ with $\mu$ the volume form. $\mathcal L_{\mathbf B}\mu=0$,
$\mathcal L_{\mathbf B}\beta=dF$, $\mathcal L_{\mathbf B}dF=dG$, $\mathcal L_{\mathbf B}dG=dH$. So
$\mathbf B(W)\mu=dG\wedge dG\wedge\beta+dF\wedge dH\wedge\beta+dF\wedge dG\wedge dF=dF\wedge dH\wedge\beta$. $\square$

Consequently, if $H=h(F,G)$ then $\mathbf B(\log W)=h_G(F,G)$: along field lines $W$ solves a linear ODE whose
coefficient is a function on the quotient. This is why, in the hierarchy of Section 5, the "$H$–equations" of each
order are almost entirely consequences of the "$W$–equations" (verified there by exact computation).

---

## 3. Theorem 2: the signature must be used

**Theorem 2.** On $\mathbb R^{2,1}$ with metric $dR^2+R^2d\phi^2-dz^2$ and volume form $R\,dR\wedge d\phi\wedge dz$ let
$$\chi=\phi+\tfrac12(R^2-R_0^2)\,z+\tfrac13z^3,\qquad \mathbf B=\nabla\chi,\qquad \mathbf u=\partial_\phi ,
\qquad \Gamma=\{R=R_0,\ z=0\}.$$
Then: $\mathbf B$ is a gradient with $\operatorname{div}\mathbf B=0$; $\mathbf u$ is a Killing field with
$\operatorname{div}\mathbf u=0$, $[\mathbf u,\mathbf B]=0$, $\langle\mathbf u,\mathbf B\rangle=1$; on the closed spacelike curve
$\Gamma$: $\mathbf B=R_0^{-2}\mathbf u\neq0$; $\iota_{\mathbf u}\iota_{\mathbf B}\mu=d\psi$ with
$$\psi=\tfrac18(R^2-R_0^2)^2+\tfrac12R^2z^2,$$
which has a strict minimum along $\Gamma$ with Hessian $R_0^2\,(dR^2+dz^2)$ on the normal planes. Moreover $W\ne0$ on
$\Gamma$, $F=R_0^{-2}$ there, and in the coordinates $(\chi,F,G)$: $\mathbf u=\partial_\chi$, $H=h(F,G)$, $W=w(F,G)$,
the Gram matrix of $(d\chi,dF,dG)$ has first row $(F,G,h)$ and determinant $-w^2$, and
$$h_F(R_0^{-2},0)=-R_0^2<0 .$$
Equivalently ($z\mapsto -iz$): $\chi_{\mathbb C}=\phi+i\,[\tfrac13z^3-\tfrac12(R^2-R_0^2)z]$ is a complex-valued harmonic
function on a real Euclidean tube around the real circle $\Gamma$, and $(\nabla\chi_{\mathbb C},\partial_\phi)$ satisfies
1–3 of the brief (complex bilinear dot product) with the same function $h$ (and $w$ multiplied by $\pm i$); in
particular $h_F<0$.

*Proof.* $\nabla\chi=R^{-2}\partial_\phi+Rz\,\partial_R-(\tfrac12(R^2-R_0^2)+z^2)\partial_z$, so
$\operatorname{div}\nabla\chi=R^{-1}\partial_R(R^2z)-\partial_z(\tfrac12(R^2-R_0^2)+z^2)=2z-2z=0$.
$\partial_\phi$ is Killing; the components of $\nabla\chi$ do not depend on $\phi$; $d\chi(\partial_\phi)=1$.
On $\Gamma$ the $R$- and $z$-components vanish. Contracting,
$\iota_{\mathbf u}\iota_{\mathbf B}\mu=R\,[B^R\,dz-B^z\,dR]=R^2z\,dz+R(\tfrac12(R^2-R_0^2)+z^2)\,dR=d\psi$.
$\psi_{RR}=\tfrac12(3R^2-R_0^2)+z^2$, $\psi_{zz}=R^2$, $\psi_{Rz}=2Rz$ give the Hessian.
$F=R^{-2}+R^2z^2-(\tfrac12(R^2-R_0^2)+z^2)^2$. To first order at $\Gamma$, with $r=R-R_0$:
$F-R_0^{-2}=-2R_0^{-3}r$, $G=\mathbf B(F)=-2R_0^{-2}z$, $H=\mathbf B(G)=2R_0^{-1}r$. Hence
$dF\wedge dG\wedge d\chi\neq0$ on $\Gamma$ ($W=-4R_0^{-6}$), and $H=-R_0^2(F-R_0^{-2})+O(2)$. The statements about
$(\chi,F,G)$ follow as in (S2) and Theorem 1.1, whose proofs use only non-degeneracy of the metric; the
determinant of the Gram matrix is $\det(g^{-1})\cdot(\partial(\chi,F,G)/\partial(R,\phi,z))^2=-R^{-2}\cdot R^2W^2$.
The complex version is the same computation with $z$ replaced by $-iz$. $\square$

*Exact check.* For $R_0=1$, on $z=0$: $F=1-\rho+\tfrac34\rho^2+O(\rho^3)$, $H=\rho+O(\rho^3)$ with $\rho=R^2-1$, so
$h(F,0)=-(F-1)+\tfrac34(F-1)^2+\dots$, i.e. $h_F=-1$, $h_{FF}=\tfrac32$. `code/check_complex_solution.py` verifies with
exact arithmetic that the corresponding complex axis data ($K=\bar K=1$, $Q=-\tfrac12$, "$\bar Q$"$=+\tfrac12$,
$C=\tfrac5{24}$, "$\bar C$"$=-\tfrac5{24}$) satisfy the hierarchy of Section 5 through level 4 and returns the same $h_{FF}=\tfrac32$.

**Consequences (the precise negative result).**

1. Every identity that follows from 1–3 by differentiation, algebra and integration by parts holds verbatim for this
   example (complexify). Hence *no argument of that type can prove (N)*, and none can prove the step "Killing
   $\Rightarrow$ no elliptic axis". A proof must use an inequality that is true only for a definite metric
   (maximum principle, positivity of a square, hyperbolic geometry of the disc $|\varsigma|<1$ of Section 4, ...).
2. In the flat-metric form the signature enters only through the sign of the determinant ($+w^2$ versus $-w^2$) and the
   positivity of the lower block. With the other sign there are solutions with closed axis and trivial holonomy.
3. In the near-axis language of Section 4: for Killing data $h_F=4Q\bar Q-\tau_0^2$ (Lemma 6.1). A closed orbit of a
   Killing field needs $\tau_0=0$, so $h_F=4|Q|^2\ge0$ in the real case; the example has "$Q\bar Q$"$=-\tfrac14R_0^4<0$.
   So the reality condition $\bar Q=\overline{Q}$ is exactly what excludes the Killing solutions with closed elliptic
   axis, and any proof that non-Killing solutions do not exist must be compatible with their existence over $\mathbb C$
   being undecided.

---

## 4. The near-axis hierarchy; Theorem 3 (first order)

From here on $b=1$ (Section 1).

### 4.1 Bishop coordinates and multipoles

Let $s$ be arclength on $\Gamma_0$ (oriented by $\mathbf B$) and $(T,e_1,e_2)$ a positively oriented parallel frame:
$e_j'=-\kappa_jT$, $T'=\kappa_1e_1+\kappa_2e_2$. Put
$$K=\kappa_1+i\kappa_2=\kappa\,e^{i\Theta},\quad \Theta'=\tau,\qquad x=\gamma(s)+y_1e_1(s)+y_2e_2(s),\quad \zeta=y_1+iy_2 .$$
($n=\cos\Theta\,e_1+\sin\Theta\,e_2$; Frenet normal coordinates are $x_1+ix_2=e^{-i\Theta}\zeta$.) The frame is unique up to
a constant rotation, under which a quantity "of weight $k$" is multiplied by $e^{-ik\theta}$; $K$ has weight 1.
The Euclidean metric is $h^2ds^2+|d\zeta|^2$ with $h=1-\rho$, $\rho=\tfrac12(\bar K\zeta+K\bar\zeta)$, so for functions $f,k$
$$\nabla f\cdot\nabla k=\frac{f_sk_s}{h^2}+2(f_\zeta k_{\bar\zeta}+f_{\bar\zeta}k_\zeta),\qquad
\Delta f=\frac1h\Big[\partial_s\frac{f_s}{h}+4hf_{\zeta\bar\zeta}-Kf_\zeta-\bar Kf_{\bar\zeta}\Big],$$
$$\det(\nabla f_1,\nabla f_2,\nabla f_3)=\frac1h\frac{\partial(f_1,f_2,f_3)}{\partial(y_1,y_2,s)},\qquad
\{f,k\}:=f_{y_1}k_{y_2}-f_{y_2}k_{y_1}=2i(f_{\bar\zeta}k_\zeta-f_\zeta k_{\bar\zeta}).$$
Since $\nabla\chi=T$ on $\Gamma_0$, the potential has a convergent expansion $\chi=s+\sum_{n\ge2}\chi_n$, with $\chi_n$
homogeneous of degree $n$ in $(\zeta,\bar\zeta)$ and coefficients analytic in $s$.

**Lemma 4.1 (Laplace).** $\chi_n=P_n+\tfrac12(c_n\bar\zeta^{\,n}+\bar c_n\zeta^n)$, where $c_n(s)$ is a complex function
(weight $n$) and $P_n$ is divisible by $\zeta\bar\zeta$ with coefficients that are differential polynomials in
$K,c_2,\dots,c_{n-1}$ and conjugates. $P_2=0$, $P_3=\tfrac18(A\zeta^2\bar\zeta+\bar A\zeta\bar\zeta^2)$,
$A=K\bar Q-\tfrac12\bar K'$. Notation: $Q=c_2$ (quadrupole), $C=c_3$ (sextupole), $O=c_4$ (octupole).
In the Frenet frame $\tilde c_n:=c_ne^{-in\Theta}$; $\tilde Q=Q\bar K/K=\tfrac12(\chi_{nn}+i\chi_{nm})$.

*Proof.* The degree-$(n-2)$ part of $h\Delta\chi=0$ reads $4\partial_\zeta\partial_{\bar\zeta}\chi_n=R_{n-2}$ with
$R_{n-2}$ built from $\chi_k$, $k<n$, and $K$. Integrating monomials gives $P_n$; the kernel of
$\partial_\zeta\partial_{\bar\zeta}$ on real homogeneous polynomials of degree $n$ is spanned by $\zeta^n,\bar\zeta^n$. $\square$

**Lemma 4.2 (the $W$-equation determines every multipole of order $n\ge3$).** For a QS germ and $n\ge3$, the coefficient of
$\bar\zeta^{\,n-2}$ in the degree-$(n-2)$ part of $W$ is
$$-2i\,n(n-1)\,\bar K^2c_n+R_n ,$$
where $R_n$ is a differential polynomial in $K,c_2,\dots,c_{n-1}$ and conjugates. The degree-$(n-2)$ part of $w(F,G)$
does not contain $c_n$. Hence $c_n$ is determined by $K$, $c_2,\dots,c_{n-1}$, their derivatives, and the Taylor
coefficients of $w$ at $(1,0)$ of order $\le n-2$; the formula is a polynomial in these and $1/\bar K$, of weight $n$.

*Proof.* $F=\chi_s^2/h^2+4\chi_\zeta\chi_{\bar\zeta}$ contains $c_n$ only in degree $\ge n$.
$G=\chi_sF_s/h^2+2(\chi_\zeta F_{\bar\zeta}+\chi_{\bar\zeta}F_\zeta)$ contains $c_n$ in degree $\ge n-1$, and in degree
$n-1$ only through $2(\partial_\zeta\chi_n\,\partial_{\bar\zeta}F_1+\partial_{\bar\zeta}\chi_n\,\partial_\zeta F_1)$ with
$F_1=\bar K\zeta+K\bar\zeta$, i.e. through $n(K\bar c_n\zeta^{n-1}+\bar Kc_n\bar\zeta^{\,n-1})$.
$W=h^{-1}[F_s\{G,\chi\}-G_s\{F,\chi\}+\chi_s\{F,G\}]$. A bracket lowers the degree by 2, $F_s,G_s$ have degree $\ge1$, so in
degree $n-2$ the only term containing $c_n$ is $\{F_1,G_{n-1}\}$, whose $\bar\zeta^{\,n-2}$-coefficient is
$2i\cdot(-\bar K)\cdot n(n-1)\bar Kc_n$. On the right side, $w(F,G)$ in degree $n-2$ involves $F_k,G_k$ with
$k\le n-2$. $\square$

*The hierarchy.* "Level $n$" is the set of conditions that $H-h(F,G)$ vanishes to order $n-1$ and $W-w(F,G)$ to order
$n-2$ along $\Gamma_0$. By Lemma 4.2 the unknown at level $n\ge3$ is eliminated, so *all conditions of all levels are
ordinary differential equations for the complex function $Q(s)$* (given $K$ at one point and the constants).

### 4.2 Theorem 3: level 2

**Theorem 3.** Let $(\mathbf B,\mathbf u)$ be a QS germ, $b=1$.

(a) $F=1+F_1+\dots$, $G=G_1+\dots$, $H=H_1+\dots$ with $F_1=\bar K\zeta+K\bar\zeta$, $G_1=\bar g\zeta+g\bar\zeta$,
$H_1=(\bar g'+2g\bar Q)\zeta+(g'+2\bar gQ)\bar\zeta$, where $g:=K'+2\bar KQ$ (weight 1). The germ satisfies
$$K'=g-2\bar KQ,\qquad g'=h_FK-2\bar g\,Q,\qquad 4\operatorname{Im}(\bar Kg)=w_0:=W|_{\Gamma_0}\ne0 \ \text{(a constant)}. \tag{L2}$$

(b) *(hyperbolic form.)* Put $\omega_0=w_0/4$ and $z:=-\bar g/(\omega_0\bar K)=a+i\,y$. Then $y=\kappa^{-2}>0$,
$\nabla G=2\omega_0(m/\kappa-a\kappa\,n)$, and (L2) is equivalent to
$$z'=\omega_0z^2-\frac{h_F}{\omega_0}+4i\,y\,\overline{\tilde Q},\qquad\text{i.e.}\qquad
a'=-\frac{2\tau}{\kappa^2}+\omega_0\Big(\frac1{\kappa^4}+a^2\Big)-\frac{h_F}{\omega_0},\quad
\operatorname{Re}\tilde Q=-\tfrac12\Big(\frac{\kappa'}\kappa+\omega_0a\Big),\quad
\operatorname{Im}\tilde Q=\tfrac12\Big(\frac{\omega_0}{\kappa^2}-\tau\Big).$$
Thus level 2 imposes no condition: an arbitrary curve $z(s)$ in the upper half plane and two constants
$\omega_0\ne0,h_F$ determine $\kappa=y^{-1/2}$, $\tau$ and $\tilde Q$, and conversely.

(c) *(strain.)* On $\Gamma_0$, in the Frenet frame,
$$S=-\frac{\kappa'}{\kappa}\,(n\otimes n-m\otimes m)+\tfrac12\kappa^2a'\,(n\otimes m+m\otimes n),\qquad
|S|^2=\tfrac12\,\frac{|z'|^2}{y^2}.$$
So $\sqrt2\,|S|$ is the speed of $z(s)$ in the hyperbolic metric $|dz|/y$, and $S|_{\Gamma_0}=0$ iff $z$ is constant.

(d) *(elliptic case, $h_F<0$.)* Put $\Omega=\operatorname{sgn}(\omega_0)\sqrt{-h_F}$, $\tilde z=(\omega_0/\Omega)z=\tilde a+i\tilde y$ and
$d=\operatorname{dist}_{\mathbb H}(\tilde z,i)$, $\cosh d=(1+|\tilde z|^2)/(2\tilde y)$. Then
$$\Delta\psi|_{\Gamma_0}=-(2\tau+\kappa^2a')=-2\Omega\cosh d,\qquad S_{nm}=\tfrac12\kappa^2a'=\Omega\cosh d-\tau ,$$
the eigenvalues of the normal Hessian of $\psi$ are $-\Omega e^{\pm d}$, and the cross-sections of the flux surfaces
are, to leading order, ellipses with axis ratio $e^{d}$.

(e) *(Floquet form, $h_F<0$.)* With $\lambda=\tfrac12(K+ig/\Omega)$, $\mu=\tfrac12(K-ig/\Omega)$ (weight 1), (L2) is the linear system
$$\lambda'=-i\Omega\lambda-2Q\bar\mu,\qquad \mu'=i\Omega\mu-2Q\bar\lambda,\qquad K=\lambda+\mu,\qquad
|\mu|^2-|\lambda|^2=\omega_0/\Omega>0 .$$
$Z:=\Omega(F-1)+iG=2\Omega(\bar\mu\zeta+\lambda\bar\zeta)+O(2)$ satisfies $\mathbf B(Z)=-i\Omega Z+O(2)$, i.e. $(\lambda,\bar\mu)$
is a Floquet solution of the adjoint of the linearised field-line flow $\dot\zeta=2Q\bar\zeta$. The point
$\varsigma:=\bar\lambda/\bar\mu$ of the unit disc is the same hyperbolic point: $\tilde z=i(1-\varsigma)/(1+\varsigma)$,
and $\kappa^2=(\omega_0/\Omega)\,|1+\varsigma|^2/(1-|\varsigma|^2)$.

*Proof.* (a) With $\chi_2=\tfrac12(Q\bar\zeta^2+\bar Q\zeta^2)$: the degree-1 part of $\chi_s^2/h^2$ is $2\rho=F_1$.
For a degree-1 function $f$, the degree-1 part of $\mathbf B(f)$ is $f_s+2(\bar Q\zeta f_{\bar\zeta}+Q\bar\zeta f_\zeta)$. Applied
to $F_1$ and then $G_1$ this gives $G_1$ and $H_1$ as stated. By (S2), $H=h(F,G)$ with $h(1,0)=h_G(1,0)=0$, so
$H_1=h_FF_1$: $g'+2\bar gQ=h_FK$. On $\Gamma_0$, $W=\{F_1,G_1\}=2i(K\bar g-\bar Kg)$, and $W=w(F,G)$ is constant on
$\Gamma_0$ (also directly: $(\bar Kg)'=\bar K'g+\bar Kg'$ has zero imaginary part by (L2)).
(`code/theorem4_check.py`, part 1, re-derives $F_1,G_1,H_1,W|_{\Gamma_0}$ symbolically.)

(b) $\operatorname{Im}z=\operatorname{Im}(\bar Kg)/(\omega_0\kappa^2)=\kappa^{-2}$. $G_1=2\operatorname{Re}(\bar g\zeta)$ means that
$\nabla G$ has complex coordinate $2g$ in the Bishop frame, $2ge^{-i\Theta}=2\bar Kg/\kappa=-2\omega_0\kappa\bar z$ in the Frenet
frame. From $\bar z=-g/(\omega_0K)$ and (L2),
$$\bar z'=-\frac{g'K-gK'}{\omega_0K^2}=-\frac{h_F}{\omega_0}+\omega_0\bar z^2-\frac{2\bar KQ}{K}(z-\bar z),$$
which is the displayed equation. Its real and imaginary parts, with $y'=-2y\kappa'/\kappa$ and
$\kappa^2\tau=\operatorname{Im}(\bar KK')=\omega_0-2\kappa^2\operatorname{Im}\tilde Q$, are the three scalar relations.
Conversely, given $z(s)$, $\omega_0$, $h_F$, define $\kappa,\tau,\tilde Q$ by them; then $K=\kappa e^{i\int\tau}$,
$g=-\omega_0K\bar z$, $Q=\tilde QK/\bar K$ satisfy (L2).

(c) As in `notes/torsion-obstruction.tex`: the vector fields $X=2\partial_F$ and $Y=\tfrac{w_0}{2}\partial_G$ commute with
$\mathbf u$ and are normal along $\Gamma_0$; $dF(X)=2$, $dG(X)=0$, $dF(Y)=0$, $dG(Y)=w_0/2$. With $\nabla F=2\kappa n$ and
$\nabla G$ from (b): $Y=\kappa m$, $X=n/\kappa+a\kappa m$ with the same $a=\operatorname{Re}z$. As $\mathbf u=T$ on $\Gamma_0$
and $[\mathbf u,X]=[\mathbf u,Y]=0$: $D_X\mathbf u=X'$, $D_Y\mathbf u=Y'$ (derivatives in $s$). Hence
$D_m\mathbf u=\tfrac{\kappa'}\kappa m-\tau n$, $D_n\mathbf u=-\kappa T-\tfrac{\kappa'}{\kappa}n+(\tau+\kappa^2a')m$,
$D_T\mathbf u=\kappa n$, and symmetrising gives $S$. $|S|^2=2(\kappa'/\kappa)^2+\tfrac12\kappa^4a'^2$ and
$y'/y=-2\kappa'/\kappa$, $a'/y=\kappa^2a'$.

(d) $\Delta\psi=-\mathbf B\cdot\operatorname{curl}\mathbf u=-(\langle D_n\mathbf u,m\rangle-\langle D_m\mathbf u,n\rangle)=-(2\tau+\kappa^2a')$
on $\Gamma_0$. By the Riccati equation $2\tau+\kappa^2a'=(\omega_0^2|z|^2-h_F)/(\omega_0y)=\Omega(|\tilde z|^2+1)/\tilde y$.
In the basis $(X,Y)$, which has unit area, the Hessian of $\psi$ is $\operatorname{diag}(h_F/\omega_0,-\omega_0)$ by (S3), so
the product of its eigenvalues with respect to the Euclidean metric is $-h_F=\Omega^2$ and their sum is $\Delta\psi$.

(e) Direct substitution; $|\mu|^2-|\lambda|^2=\operatorname{Im}(\bar Kg)/\Omega$. $\square$

*Numerical checks* (`code/check_firstorder.py`): on the exact helical field
$\chi=z+\epsilon I_1(kr)\sin(\phi-kz)$ the Hessian of $\psi$ computed by finite differences gives
$\tau/\Omega=\cosh d$ and $\operatorname{tr}=-2\tau$, $\det=\Omega^2$ to $10^{-6}$; (b)–(d) are checked to $10^{-11}$ on
synthetic non-Killing data.

**Corollary 3.1 (Killing on the axis).** If $S=0$ on an arc of the axis of an elliptic QS germ (in particular if $\mathbf u$ is
Killing), then $\kappa$ and $\tau=\Omega\cosh d\ne0$ are constant there: the axis is a circular helix. Hence for a pair as in
(N) (closed axis) $S\not\equiv0$ on $\Gamma$; this re-proves the Killing case of the brief on the axis alone. Without the
ellipticity assumption: if $S=0$ on an arc then $\kappa$, $a$ and $\tau$ are constant with
$2\tau/\kappa^2=\omega_0|z|^2-h_F/\omega_0$ (Riccati equation with $a'=0$); a Killing germ whose axis is a circle has
$\tau=0$, hence $h_F=\omega_0^2|z|^2>0$ (hyperbolic). In the variables of Lemma 6.1 this is $h_F=4|Q|^2-\tau^2$.

**Corollary 3.2 (how far from Killing; Mercier-type formula).** For a pair as in (N), with axis length $L$:
$$\oint_\Gamma\tau\,ds=\Omega\oint_\Gamma\cosh d\,ds-\tfrac12\mathcal A,\qquad
\mathcal A:=\oint\frac{d\tilde a}{\tilde y}\ \ (\text{signed hyperbolic area enclosed by the closed curve }\tilde z),$$
$$\oint_\Gamma|S|\,ds\ \ge\ \sqrt2\,\Big|\,\Omega\oint_\Gamma\cosh d\,ds-\oint_\Gamma\tau\,ds\Big| .$$

*Proof.* Integrate $\tau=\Omega\cosh d-\tilde a'/(2\tilde y)$ ((d), with $\kappa^2a'=\tilde a'/\tilde y$); $d(d\tilde a/\tilde y)$
is the hyperbolic area form. $|\tilde a'|/\tilde y$ is at most the hyperbolic speed $\sqrt2|S|$. $\square$

(The identity $\oint(\Delta\psi+2\tau)/\kappa^2=-\oint a'=0$ of the torsion note is the real part of (b).)

---

## 5. Theorem 4: second order in the distance (level 3), and level 4

Constants (Taylor coefficients at the axis point $(F,G)=(1,0)$; all are invariants of the germ):
$$h_F,\ h_{FF}=\partial_F^2h,\qquad \omega_F=\partial_F\log w,\ \ \omega_G=\partial_G\log w,\qquad
h_{FFF},\ \ \ell_{FF},\ell_{FG},\ell_{GG}=\text{second derivatives of }\log w .$$
Differentiating (D) at the axis point gives the remaining derivatives of $h$:
$h_{FG}=h_F\omega_G$, $h_{GG}=\omega_F$, $h_{FFG}=h_{FF}\omega_G+2h_F\ell_{FG}$,
$h_{FGG}=\ell_{FF}+h_{FG}\omega_G+h_F\ell_{GG}$, $h_{GGG}=2\ell_{FG}+h_{GG}\omega_G$.

**Theorem 4 (level 3).** Let $(\mathbf B,\mathbf u)$ be a QS germ, $b=1$, with data $K,g,Q$ as in Theorem 3. Then

1. *(the sextupole is algebraic)* $\bar K^2C=c$, where, with $w_0=4\operatorname{Im}(\bar Kg)$,
$$c=\tfrac13\bar K\big(|K|^2Q-Q''-8|Q|^2Q\big)+\tfrac43K(|Q|^2)'+\tfrac13Q'\bar g-\tfrac23|Q|^2g-\tfrac16K^3\bar Q
+\tfrac{17}{24}K^2\bar g-\tfrac34|K|^2g+\tfrac{i\,w_0}{12}(\omega_FK+\omega_Gg).$$
2. *(one real constraint)* After substituting $C=c/\bar K^2$, the degree-2 part of $H-h(F,G)$ equals
$$\frac{\mathcal C_3}{2K^2}\,\zeta^2+\frac{\mathcal C_3}{|K|^2}\,\zeta\bar\zeta+\frac{\mathcal C_3}{2\bar K^2}\,\bar\zeta^2 ,$$
with the **real** differential polynomial (35 monomials; $A_1=K\bar Qg+\bar KQ\bar g$, $A_2=K^3\bar Q\bar g+\bar K^3Qg$,
$A_3=K^2\bar Q+\bar K^2Q$)
$$\begin{aligned}
\mathcal C_3={}&8|K|^2(|Q|^2)''+16A_3(|Q|^2)'-|K|^2(\bar K^2Q'+K^2\bar Q')+4(K\bar Q\bar g\,Q'+\bar KQg\,\bar Q')\\
&+4|K|^2|Q|^2(|K|^2-h_F)-8|Q|^2A_1-2(K^4\bar Q^2+\bar K^4Q^2)+\tfrac{17}2A_2-\tfrac{23}2|K|^2A_1+4|K|^2|g|^2+5h_F|K|^4\\
&-h_{FF}|K|^4-\omega_F\big[|K|^2|g|^2-2|K|^2A_1+2A_2\big]
-\omega_G\big[h_F|K|^2(\bar Kg+K\bar g)-2|K|^2(Q\bar g^2+\bar Qg^2)+2|g|^2A_3\big].
\end{aligned}$$
Hence the germ satisfies $\mathcal C_3=0$ identically in $s$, and levels $\le3$ are equivalent to (L2), 1. and $\mathcal C_3=0$.
3. *(no rigidity at this order)* $\mathcal C_3=0$ is one real ODE, of second order in $Q$ (it contains second derivatives only through
$(|Q|^2)''$), for the two real unknown functions in $Q$. Its solutions depend on one arbitrary real function.
Explicitly: for $Q\equiv0$, $\mathcal C_3=|K|^2[(4-\omega_F)|g|^2-\omega_Gh_F(|K|^2)'+(5h_F-h_{FF})|K|^2]$, and (L2) reads
$K''=h_FK$. So for every $\alpha,\beta\in\mathbb C$, $|\alpha|\neq|\beta|$, $\Omega\ne0$,
$$Q\equiv0,\qquad K=\alpha e^{i\Omega s}+\beta e^{-i\Omega s},\qquad h_F=-\Omega^2,\ \ \omega_F=4,\ \omega_G=0,\ h_{FF}=5h_F$$
satisfies levels 2 and 3. For $\alpha\beta\ne0$ it is not Killing ($|K|=\kappa$ is not constant, Theorem 3(c)), and the three
constants are forced. This family does **not** survive level 4 (for $\alpha=1,\beta=\tfrac12,\Omega=1$ the level-4
equations at five points are an inconsistent linear system for the four level-4 constants).

*Proof.* 1. and 2. are identities in the differential ring generated by $K,g,Q$ and conjugates, with derivation defined
by (L2); they are verified by exact computer algebra: `code/level4.py` builds $\chi$ by Lemma 4.1, then
$F,G,H,W$ to the required degree from the formulas of 4.1, solves the $\bar\zeta$-coefficient of $W_1-w_0(\omega_FF_1+\omega_GG_1)$
for $C$ (Lemma 4.2, $n=3$), and asserts the three coefficient identities of 2.; `code/theorem4_check.py` asserts that
$c$ and $\mathcal C_3$ are the displayed expressions, the formula for $Q\equiv 0$, and the inconsistency at level 4
(rank 4 against augmented rank 5, exact over $\mathbb Q(i)$, at $e^{is}\in\{1,\tfrac{3+4i}5,\tfrac{5+12i}{13},\tfrac{8+15i}{17},\tfrac{7+24i}{25}\}$).
That the constants are forced when $\alpha\beta\ne0$: $|g|^2=\Omega^2(A-2R)$, $|K|^2=A+2R$ with $A=|\alpha|^2+|\beta|^2$,
$R=\operatorname{Re}(\alpha\bar\beta e^{2i\Omega s})$; $1,\cos2\Omega s,\sin2\Omega s$ are independent, which gives
$\omega_G=0$, $(4-\omega_F)\Omega^2=\pm(5h_F-h_{FF})$ with both signs, hence both sides vanish. $\square$

*Independent validation of the computer algebra.* (i) `code/test_helical.py`: the series for $F,G,H$ through degree 3
produced by the same code agree with the exact helical field $\chi=z+\epsilon I_1(kr)\sin(\phi-kz)$ to $2\cdot10^{-9}$
(all 27 coefficients; this tests every $s$-derivative term, since in the Bishop frame the data rotate).
(ii) `code/test_level4.py`: for that field the level-3 and level-4 equations hold with residual $2\cdot10^{-16}$
(8 real equations, 4 fitted constants). (iii) `code/check_complex_solution.py`: the explicit solution of Theorem 2
satisfies levels 2–4 exactly and returns $h_{FF}=\tfrac32$, the value computed by hand in Section 3.

**Proposition 5.1 (level 4; computed, not displayed).** With $C$ eliminated, the $\bar\zeta^2$-coefficient of
$W_2-w(F,G)_2$ is $-24i\bar K^2O+\dots$ and determines the octupole $O$. The remaining level-4 conditions are
the real equation $w_{11}=0$ (the $\zeta\bar\zeta$-coefficient of the $W$-equation; 126 monomials, third order in $Q$,
containing third derivatives only through $\operatorname{Im}(\bar QQ''')$) and the complex equations $e_{03}=0$, $e_{12}=0$
(the $\bar\zeta^3$- and $\zeta\bar\zeta^2$-coefficients of $H-h(F,G)$; 363 and 331 monomials, fourth order in $Q$).
They are produced by `code/level4.py` (0.3 s). At Killing data they are 5 real linear equations of rank 2 for the 4
new constants (exact, `code/rigidity_cert.py`), in agreement with the count "$n-2$ new real conditions at level $n$".

**Remark 5.2 (structure of all levels).** Every condition says that a Taylor coefficient of $h$ or $\log w$, computed in
the invariant coordinates $(F,G)$ from the multipoles at the point $s$, does not depend on $s$. At level 3 the single
condition is "$h_{FF}$ is constant" ($\mathcal C_3$ is affine in $h_{FF}$ with coefficient $-|K|^4$). By
Proposition 2.2 the other components of the $H$-equation of each order follow from the $W$-equations of that order;
this was verified at level 3 (item 2) and is consistent with the ranks found at level 4.

**What Theorem 4 excludes.** No argument that uses the field only through second order in the distance from the
axis (first and second order of Garren–Boozer) can prove (N) or force $\mathbf u$ to be Killing, even locally near a Killing
solution: there the solution set is infinite dimensional. The first possible rigidity is at third order (level 4).
It does hold there, near the Killing solutions of Theorem 5.

**Theorem 6 (quadrupole-free axes; proved by hand from the level-3 and level-4 polynomials).** Let $(\mathbf B,\mathbf u)$ be an
elliptic QS germ whose potential has no quadrupole on the axis: $Q\equiv0$ on an arc, i.e. the Hessian of $\chi$
restricted to the normal planes of the axis vanishes there. Then $\mathbf u$ is a Killing field and the axis is a circular
helix with torsion $\pm\sqrt{-h_F}$ (units $b=1$). In particular **(N) and (N$_\sigma$) hold for pairs with $Q\equiv0$**.

*Proof.* (L2) gives $K'=g$, $g'=h_FK=-\Omega^2K$, so $K=\alpha e^{i\Omega s}+\beta e^{-i\Omega s}$, $|\alpha|\ne|\beta|$ because
$w_0=4\Omega(|\alpha|^2-|\beta|^2)\neq0$. If $\alpha\beta=0$, then $\kappa=|K|$ and $\tau=\pm\Omega$ are constant and $\tilde Q=0$:
$\mathbf u$ is Killing by Lemma 6.1(ii). Suppose $\alpha\beta\ne0$. By Theorem 4.3, $\omega_F=4$, $\omega_G=0$, $h_{FF}=5h_F$. For
these values and $Q\equiv0$ the level-4 polynomials reduce to (exact identities, `code/theorem4_check.py`, part 5)
$$w_{11}=-\tfrac{w_0}{2}\big[(8+2\ell_{FF})|K|^2+h_F+2\ell_{GG}|g|^2+2\ell_{FG}(|K|^2)'\big],$$
and, when $\ell_{FG}=0$ and $\ell_{FF}=-4-h_F\ell_{GG}$,
$$8\bar K\,e_{12}=(44h_F-4h_{FFF})|K|^4-(K\bar g-\bar Kg)^2=(44h_F-4h_{FFF})|K|^4+\tfrac14w_0^2 .$$
With $|K|^2=A+2R$, $|g|^2=\Omega^2(A-2R)$, $(|K|^2)'=2R'$, where $A=|\alpha|^2+|\beta|^2$ and
$R=\operatorname{Re}(\alpha\bar\beta e^{2i\Omega s})$, and since $1,R,R'$ are linearly independent functions, $w_{11}=0$ forces
$\ell_{FG}=0$ and $8+2\ell_{FF}=2\Omega^2\ell_{GG}=-2h_F\ell_{GG}$. Then $e_{12}=0$ says that $|K|^4$ is constant, which
contradicts $\alpha\beta\ne0$. $\square$

(Theorem 6 covers the degenerate Killing jets of Theorem 5(c)(i) inside the class $Q\equiv0$. At a Killing jet with
$Q=0$ the two-mode direction $\delta K=\delta\beta\,e^{-i\Omega s}$ satisfies the linearised level 3 only if $\omega_F=4$, $\omega_G=0$:
$\delta\mathcal C_3=|\alpha|^2\Omega^2[-4(4-\omega_F)R+2\omega_GR']$ with $R=\operatorname{Re}(\alpha\overline{\delta\beta}e^{2i\Omega s})$.)

---

## 6. Theorem 5: third order in the distance (level 4) is rigid near the Killing solutions

### 6.1 Killing germs

**Lemma 6.1.** (i) If $(\mathbf B,\mathbf u)$ is a QS germ ($b=1$) with $\mathbf u$ Killing, then $\kappa=\kappa_0$, $\tau=\tau_0$ and all
Frenet multipoles $\tilde c_n$ are constant; in a Bishop frame
$$K=\kappa_0e^{i(\tau_0s+\theta)},\quad c_n=\tilde c_ne^{in(\tau_0s+\theta)},\quad g=i\tau_0K+2\bar KQ,\quad
h_F=4|Q|^2-\tau_0^2,\quad w_0=4\kappa_0^2(\tau_0+2\operatorname{Im}\tilde Q).$$
(ii) Conversely, if $\kappa,\tau,\tilde Q$ of a QS germ are constant on an arc, then $\mathbf u$ is a Killing field.
(iii) For all $\kappa_0>0$, $\tau_0\in\mathbb R$, $\tilde Q,\tilde C,\tilde O\in\mathbb C$ with $\tau_0+2\operatorname{Im}\tilde Q\ne0$
there is a QS germ with $\mathbf u$ Killing and these values of $\kappa,\tau,\tilde c_2,\tilde c_3,\tilde c_4$.

*Proof.* (i) $\mathbf u=T$ on $\Gamma_0$, so $\Gamma_0$ is an orbit of the one-parameter group $\Phi_t$ of rigid motions generated by
$\mathbf u$: $\kappa,\tau$ are constant and $\Phi_t$ maps Frenet frames to Frenet frames, i.e. it is $s\mapsto s+t$ in Frenet
coordinates $(s,x_1,x_2)$. $\mathbf u(\chi)=1$ gives $\chi\circ\Phi_t=\chi+t$, so the expansion of $\chi-s$ in $(x_1,x_2)$ has
constant coefficients. Then $K'=i\tau_0K$, $g'=i\tau_0g$, and (L2) gives
$h_FK=i\tau_0(i\tau_0K+2\bar KQ)+2(-i\tau_0\bar K+2K\bar Q)Q=(4|Q|^2-\tau_0^2)K$; $\bar Kg=\kappa_0^2(i\tau_0+2\tilde Q)$.

(ii) By Lemma 4.2 and induction on $n$, $c_n=\tilde c_ne^{in\Theta}$ with $\tilde c_n$ constant on the arc for all $n$: the
formula for $c_n$ has weight $n$, and functions of the form $\text{const}\cdot e^{ik\Theta}$ with $\Theta'=\tau_0$ constant are
stable under products, conjugation and $d/ds$. So in Frenet coordinates $\chi=s+f(x_1,x_2)$, hence
$\chi\circ\Phi_t=\chi+t$ for the screw motions (rotations if $\tau_0=0$) $\Phi_t$ along the helix through the arc. Their
generator $\mathcal Z$ is a Killing field with $\mathcal Z(\chi)=1$; so $\operatorname{div}\mathcal Z=0$, $[\mathcal Z,\mathbf B]=0$,
$\mathcal Z\cdot\mathbf B=1$, $\mathcal Z(F)=\mathcal Z(G)=0$, and $\mathcal Z=\mathbf u$ because $W\ne0$.

(iii) In Frenet coordinates along a helix with curvature $\kappa_0$ and torsion $\tau_0$, the equation $\Delta(s+f(x_1,x_2))=0$
is a linear second-order equation for $f$ with analytic coefficients, elliptic near $x=0$ (principal symbol
$h|\xi|^2+\tau_0^2h^{-1}(x_2\xi_1-x_1\xi_2)^2$, $h=1-\kappa_0x_1$). By Cauchy–Kovalevskaya there is an analytic solution with
arbitrary polynomial Cauchy data $f(x_1,0)$, $\partial_{x_2}f(x_1,0)$. By Lemma 4.1 the degree-$n$ part of $f$ is
$\tilde P_n+\operatorname{Re}(\tilde c_n(x_1-ix_2)^n)$ with $\tilde P_n$ determined by lower degrees, so the coefficients of
$x_1^n$ in $f(x_1,0)$ and of $x_1^{n-1}$ in $\partial_{x_2}f(x_1,0)$ are $\operatorname{Re}\tilde c_n$ and
$n\operatorname{Im}\tilde c_n$ plus known terms: every $(\tilde c_2,\tilde c_3,\tilde c_4)$ is attained, with $f=O(|x|^2)$. Then
$\chi=s+f$, $\mathbf B=\nabla\chi$, $\mathbf u=\partial_s$ (the screw field) satisfy items 1–2, $\mathbf B=T=\mathbf u$ on the axis,
and $W=w_0\ne0$ there. $\square$

### 6.2 The theorem

*Jet space.* $J_m=\{(K,g,Q_0,\dots,Q_m;\ h_F,h_{FF},\omega_F,\omega_G,h_{FFF},\ell_{FF},\ell_{FG},\ell_{GG})\}
=\mathbb C^*\times\mathbb C^{m+2}\times\mathbb R^8$, of real dimension $2m+14$. For a QS germ, an axis point $s$ and a
Bishop frame, $j_m(s)\in J_m$ is the point $(K,g,Q,Q',\dots,Q^{(m)})(s)$ together with the eight constants of the germ; it is
a rational function of the $(m+2)$-jet of $\chi$ (the $(m+1)$-jet of $\mathbf B$) at the axis point, regular where
$\kappa\ne0$, $W\ne0$. Let $D$ be the total derivative on functions on $J_m$:
$DK=g-2\bar KQ_0$, $Dg=h_FK-2\bar gQ_0$, $DQ_j=Q_{j+1}$, so that $(D\phi)(j(s))=\tfrac{d}{ds}\phi(j(s))$ along every germ.
$$\mathcal F_m=\{D^j\mathcal C_3\ (j\le m-2),\quad D^jw_{11}\ (j\le m-3),\quad D^je_{03},\ D^je_{12}\ (j\le m-4)\}$$
is a set of $6m-15$ real functions on $J_m$ ($e_{03},e_{12}$ count twice); $Z_m$ is its zero set. By Theorem 4 and
Proposition 5.1, $j_m(s)\in Z_m$ for every QS germ. $\mathcal K_m\subset Z_m$ denotes the set of jets of QS germs with
Killing $\mathbf u$ (Lemma 6.1).

**Theorem 5.** (a) Let $p_0\in J_{11}$ be the Killing jet with
$$K=1,\ \tau_0=1,\ Q_j=(2i)^j\tfrac{1+2i}{10},\ g=\tfrac{1+7i}5,\ h_F=-\tfrac45,\ h_{FF}=-\tfrac{616}{125},\ \omega_F=\tfrac3{10},\
\omega_G=-\tfrac15,\ h_{FFF}=\tfrac{1424911}{21875},\ \ell_{FF}=-\tfrac{11241}{700},\ \ell_{FG}=\tfrac25,\ \ell_{GG}=\tfrac12$$
(an elliptic helical axis; $W|_{\Gamma}=\tfrac{28}5$). The differential of $\mathcal F_{11}$ at $p_0$ has rank
$27=\dim J_{11}-9$, and $\mathcal K_{11}$ is a 9-dimensional submanifold near $p_0$.
The same holds at three further Killing jets: a second elliptic helix, a helix with hyperbolic axis, and an
axisymmetric datum ($\tau_0=0$, $K=1$, $Q=\tfrac{1+2i}{10}$, $h_F=\tfrac15$: a circle that is a hyperbolic axis).

(b) Call a Killing jet $p\in\mathcal K_{11}$ *nondegenerate* if the two properties in (a) hold at $p$. Then there is a
neighbourhood $U$ of $p$ in $J_{11}$ such that $Z_{11}\cap U=\mathcal K_{11}\cap U$, and
**every QS germ with $j_{11}(s_0)\in U$ for some axis point $s_0$ and some frame has $\mathbf u$ Killing**
(it is helically symmetric or axisymmetric).

(c) The nondegenerate Killing jets form an open subset of $\mathcal K_{11}$. It is not all of $\mathcal K_{11}$:
(i) at the Killing jet with $K=1,\tau_0=1,Q=0$ the differential of $\mathcal F_m$ has rank $\dim J_m-11$ for
$m=11,12,14,16,18$. Here the two extra kernel directions are $\partial_{Q_m},\partial_{\bar Q_m}$, the top jet
(`code/q0_kernel.py`, $m=11,12,14$): the top jet enters every prolonged constraint with a coefficient that vanishes
with $Q_0$ (for $D^{m-2}\mathcal C_3$ it is $8|K|^2\bar Q_0$), i.e. the ODEs (I)–(III) of Section 7 are singular at $Q=0$.
The image of $\ker d\mathcal F_{m+1}$ in $TJ_m$ is the 9-dimensional Killing tangent space, so there is no genuine
first-order deformation; but the argument of (b) does not apply there; (ii) **at stellarator-symmetric Killing jets the rank is
$\dim J_m-10$** (one extra infinitesimal deformation, itself stellarator-symmetric; Section 7b, T4; proved for all
symmetric elliptic Killing jets with $Q\ne0$ in Lemma 7.2; second-order analysis in Theorem 7). In 12
further random rational Killing jets (`code/rigidity_random.py`) the rank was $\dim-9$ every time.

*Proof.* (a) Exact computation over $\mathbb Q(i)$, `code/rigidity_cert.py` (2 s). It checks: the four polynomials are
homogeneous for the weights (0, 0, 3, 1), so that they and all $D^j$ of them vanish along the helical solution through
$p_0$; $\mathcal C_3=w_{11}=e_{03}=e_{12}=0$ and (L2) hold exactly at $p_0$; the Jacobian matrix
($51\times36$ over $\mathbb C$, with $K,\bar K,\dots$ as independent variables, which has the same rank as the real
Jacobian) has rank 27; its kernel contains the nine tangent directions of the Killing family. The Jacobian is computed
as follows: a tangent vector is a variation of $K(s_0),g(s_0)$, of the Taylor polynomial of $Q$ of degree 11 at $s_0$, and
of the constants; $\delta K(s),\delta g(s)$ are obtained from the linearised (L2) as power series; the entries are the
Taylor coefficients in $s$ of the linearised polynomials (for a family of functions,
$\tfrac{d}{d\epsilon}(D^j\phi)(j(s_0))=\tfrac{d^j}{ds^j}\delta\phi(s_0)$). The exact ranks for $m=5,\dots,13$ are
$9,12,15,18,21,24,27,29,31$, i.e. $3m-6$ for $5\le m\le 11$ and $2m+5=\dim J_m-9$ for $m\ge11$. For $5\le m\le10$
the same ranks were obtained independently from the symbolically prolonged polynomials $D^j\phi$, evaluated in
floating point (`code/rigid_jet_probe.py`, `code/rigid_jet_probe2.py`).

$\mathcal K_{11}$ near $p_0$: by Lemma 6.1 the Killing jets are the points with $g=i\tau_0K+2\bar KQ_0$,
$Q_j=(2i\tau_0)^jQ_0$, $h_F=4|Q_0|^2-\tau_0^2$ whose remaining constants are those of a Killing germ with data
$(K,\tau_0,Q_0,C_0,O_0)$. These constants satisfy the affine equations $c=\bar K^2C_0$, $\mathcal C_3=0$ (3 real equations for
$\omega_F,\omega_G,h_{FF}$) and $O=O_0$, $w_{11}=e_{03}=e_{12}=0$ (7 real equations for
$h_{FFF},\ell_{FF},\ell_{FG},\ell_{GG}$). At $p_0$ the two coefficient matrices have ranks 3 and 4 (certificate), hence also
nearby; so the constants are uniquely determined analytic functions of $(K,\tau_0,Q_0,C_0,O_0)\in\mathbb C^*\times\mathbb R\times\mathbb C^3$,
solutions exist by Lemma 6.1(iii), and $p_0$ itself is a Killing jet (its constants solve the two systems). Conversely
$(K,\tau_0,Q_0,C_0,O_0)$ are continuous functions of the jet. So $\mathcal K_{11}$ is an embedded 9-dimensional submanifold near $p_0$.

(b) Choose 27 functions in $\mathcal F_{11}$ with independent differentials at $p$. Near $p$ their common zero set $Z'$ is
a 9-dimensional submanifold, and $\mathcal K_{11}\subset Z_{11}\subset Z'$. A 9-dimensional submanifold of a 9-dimensional
manifold is open in it, so $Z'\cap U=\mathcal K_{11}\cap U=Z_{11}\cap U$ for a neighbourhood $U$, which we may take invariant
under frame rotations. Let a QS germ have $j_{11}(s_0)\in U$. For $s$ near $s_0$, $j_{11}(s)\in Z_{11}\cap U$ is a Killing
jet, with some $\tau_0(s)$; hence $K'(s)=(DK)(j(s))=i\tau_0(s)K(s)$, $K''(s)=(D^2K)(j(s))=-\tau_0(s)^2K(s)$ and
$Q'(s)=2i\tau_0(s)Q(s)$. Differentiating the first relation and comparing with the second gives $\tau_0'K=0$. So
$\tau_0$ is constant, $K=K(s_0)e^{i\tau_0(s-s_0)}$, $Q=Q(s_0)e^{2i\tau_0(s-s_0)}$: $\kappa,\tau,\tilde Q$ are constant near $s_0$, and
$\mathbf u$ is Killing by Lemma 6.1(ii) and analyticity.

(c) The rank of a differential is lower semicontinuous and is at most $\dim J_{11}-9$ on $\mathcal K_{11}$ where the latter is a
9-dimensional manifold; the ranks 3 and 4 in the proof of (a) are also stable. The degenerate example is the output of
the same program at $Q=0$ (command in Section 9). $\square$

**Corollary 5.1 (an open class for (N)).** Let $(\mathbf B_0,\mathbf u_0)$ be a helically symmetric or axisymmetric QS germ whose
axis jet is nondegenerate (for instance any germ with the jet $p_0$; it exists by Lemma 6.1(iii)). There is
$\varepsilon>0$ such that: if $(\mathbf B,\mathbf u)$ satisfies items 1–2 of the brief near a field line arc on which
$\mathbf u\parallel\mathbf B$, and at one point $x$ of that arc the 12-jet of $\mathbf B$ (normalised to $|\mathbf B(x)|=1$) is
$\varepsilon$-close to the 12-jet of $R_*\mathbf B_0$ at $x$ for some rigid motion $R$ taking an axis point of $\mathbf B_0$ to $x$,
then $\mathbf u$ is a Killing field. In particular **no pair as in (N) or (N$_\sigma$) has an axis point with this
property**: (N) holds on the open set of tubes that, at some axis point, are $C^{12}$-close to a nondegenerate
Killing germ. (For such tubes the conclusion is stronger than (N): the field is symmetric.)

*Proof.* $W\ne0$ at $x$ for small $\varepsilon$, so $(\mathbf B,\mathbf u)$ is a QS germ near $x$, and $j_{11}$ depends continuously
on the 13-jet of $\chi$. Apply Theorem 5(b); if $\mathbf u$ is Killing near $x$ it is Killing on the tube, and a pair as in (N)
with $\mathbf u$ Killing does not exist (brief; or Corollary 3.1). $\square$

**Remark 6.2 (sharpness and meaning).** (1) *Order.* By Theorem 4.3 the statement is false if only levels $\le3$
are used. Level 4 is the third order in the distance from the axis, the order at which Garren and Boozer found the
near-axis equations overdetermined; Theorem 5 turns that count into a theorem near the symmetric solutions.
(2) *Why jet order 11.* At a nondegenerate Killing jet the rank of $d\mathcal F_m$ is $3m-6$ for $5\le m\le11$: the
chains $D^j\mathcal C_3$ ($j\le m-2$), $D^jw_{11}$ ($j\le m-3$) and one real equation from $D^j(e_{03},e_{12})$ ($j\le m-4$),
cf. Proposition 7.1, for the two real unknowns in $Q$. Each new order brings two unknowns and three
equations, i.e. one new compatibility condition, until at $m=11$ only the 9-dimensional Killing family is left.
(3) *The axisymmetric case.* Axisymmetric vacuum fields have hyperbolic axes ($h_F>0$). Theorem 5 at the axisymmetric
datum says: a QS vacuum field that is $C^{12}$-close, at a point of a nondegenerate hyperbolic axis circle, to an
axisymmetric one is axisymmetric. This is a nonperturbative version, at nondegenerate X-point axes, of the statement
that exact quasisymmetry cannot be reached by deforming axisymmetry. **Caution:** up–down symmetric axisymmetric fields
are stellarator-symmetric and therefore degenerate (Section 7b, T4); the statement covers only axisymmetric fields
without that symmetry. For the symmetric ones Theorem 7(d) gives the same conclusion within the class of
stellarator-symmetric perturbations (jet order 12). For analytic families of pairs through axisymmetric fields, a
different (global) argument is given in Section 7e: Theorems 8, 8′ for the degenerate axes, and Remark (vi) there
for three sample X-point axes including an up–down symmetric one.
(4) *What it does not give.* Theorem 5 says nothing about germs whose jets stay away from the Killing family, and
by Corollary 5.1 the jets of a hypothetical pair as in (N) do stay away from $U$. It shows that the Killing solutions form
an isolated part of $Z_{11}$ near nondegenerate points; other components of $Z_{11}$ are not excluded.

---

## 7. The reduced problem

By Theorem 3(b) the level-2 data of a QS germ are an arbitrary curve $z(s)$ in the upper half plane together with
$\omega_0,h_F$ ($Q$ contains $z'$). Killing germs are exactly the constant curves (Lemma 6.1, Theorem 3(c)).
By Theorem 4 and Proposition 5.1, levels 3 and 4 are the ODEs $\mathcal C_3=w_{11}=e_{03}=e_{12}=0$.

**Proposition 7.1 (levels $\le4$ are three real ODEs; exact computer algebra, `code/reduce4.py`).** In the differential
ring of Section 5 localised at $K$ and $Q$, modulo $\mathcal C_3,D\mathcal C_3,D^2\mathcal C_3,w_{11},Dw_{11}$:
$$e_{12}=3\frac{\bar K}{K}\,e_{03},\qquad \mathcal E_4:=\bar K^3e_{03}\ \text{ is real},\qquad
\mathcal E_4=\frac{8|K|^2}{3|Q|^2}\,J^2+\mathcal E_{41}J+\mathcal E_{40}-\frac{|K|^6}{6}\,h_{FFF},\qquad J:=\operatorname{Im}(\bar QQ''),$$
where $\mathcal E_{41}$ (34 monomials) and $\mathcal E_{40}$ (766 monomials) are polynomials in $K,g,Q,Q'$, $1/K$, $1/Q$,
conjugates, and the constants $h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$. Hence, where $Q\ne0$, levels $\le 4$ are
equivalent to (L2) and

* (I) $\mathcal C_3=0$: gives $\operatorname{Re}(\bar QQ'')=\tfrac12(|Q|^2)''-|Q'|^2$ in terms of $K,g,Q,Q'$ ("$h_{FF}$ is constant");
* (II) $w_{11}=0$: gives $\operatorname{Im}(\bar QQ''')$ in terms of $K,g,Q,Q',Q''$;
* (III) $\mathcal E_4=0$: a quadratic equation for $J=\operatorname{Im}(\bar QQ'')=\tfrac{d}{ds}\operatorname{Im}(\bar QQ')$
  ("$h_{FFF}$ is constant"). On Killing data $J=0$.

So on the 9-dimensional space $\mathcal W=\{(K,g,Q,Q',J)\}$ there is a vector field $X$ ((L2), (I) and $J$ give $K',g',Q''$;
(II) gives $J'$), depending on the 7 constants $h_F,h_{FF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$, and a function
$\Xi_4=6|K|^{-6}(\tfrac{8|K|^2}{3|Q|^2}J^2+\mathcal E_{41}J+\mathcal E_{40})$ such that:
**the QS germs through level 4 are the integral curves of $X$ along which $\Xi_4$ is constant** ($=h_{FFF}$).
Equivalently they lie in $\{X^k\Xi_4=0,\ k\ge1\}\subset\mathcal W\times\mathbb R^7$ (dimension 16). At a nondegenerate Killing
jet seven independent conditions cut out the 9-dimensional Killing family ($16-7=9$); this matches
the rank pattern $3m-6$, $m=5,\dots,11$, of Remark 6.2(2), one new condition per jet order.

**Problem (R4).** Does $X$ have an integral curve, other than the Killing ones, along which $\Xi_4$ is constant?
In terms of the curve $z(s)$: (I) and (III) are a third-order system $z'''=\Phi(z,z',z'')$ (two branches), and (II) is then
one scalar constraint of second order.

* If (R4) has no solution with $h_F<0$, then every elliptic QS germ is Killing, and (N), (N$_\sigma$) follow from
  Corollary 3.1. (This would be local rigidity of all elliptic axes at third order in the distance.)
* Theorem 5 says that near a nondegenerate Killing solution, in $C^{11}$, there are no others; Theorem 6 says
  there are none with $Q\equiv0$.
* What is missing is a global statement about the algebraic set $\{X^k\Xi_4=0\ \forall k\}$: that it has no component
  other than the Killing family (or none containing a closed elliptic axis). Deciding it is a finite elimination
  problem in 16 variables with polynomials of $10^3$–$10^5$ terms; I did not attempt it (the brief excludes Gröbner
  computations).

So the brief's "$\mathbf u$ must be Killing" is reduced, as a *sufficient* condition, to a problem about one polynomial
vector field and one function in dimension $9+7$. I have no proof that (R4) is *equivalent* to (N): if (R4) has
non-Killing solutions, level 5 and higher (and closedness of the axis) must be used. (Added later: Propositions 7.8, 7.9
show that near a circle with small $W$ on the axis, with constants of the natural size, (R4) has formal
closed-axis solutions with elliptic axis through second order in the deviation from the circle; but these do not
survive: by Propositions 7.11–7.13 and Theorem 9 the next orders of the same expansion exclude them. So in the one
regime where I could analyse (R4) globally, it does decide (N).)

---

## 7b. The test of 22:11 (INBOX): does (R4) have non-constant solutions over $\mathbb C$?

Time box: 22:13–23:10. **Result: not decided.** No non-Killing solution of levels $\le4$ was found, and no
evidence of one, except at first order in one special class: *the stellarator-symmetric Killing solutions are not
infinitesimally rigid* (exact computation, T4 below). Status of each item is stated; nothing in T1–T3, T5 is a proof.

**Set-up.** The reduced system of Proposition 7.1 is complexified ($K,\bar K,g,\bar g,Q,\bar Q,Q',\bar Q',J$ independent
complex variables, 7 complex constants). For a point $x$ of this 16-dimensional space, $\Phi_k(x)$ is the $k$-th Taylor
coefficient in $s$ of $\Xi_4$ along the solution of the reduced ODE through $x$ (power series in $s$, floating point).
$x$ lies on a solution of levels $\le4$ iff $\Phi_k(x)=0$ for all $k\ge1$. Put $\mathcal I_N=\{\Phi_1=\dots=\Phi_N=0\}$,
of dimension $\ge16-N$. A non-Killing solution family has dimension $\ge3$ (parameter $s$, frame phase, scaling), so it
would be a component of $\mathcal I_{13}$ on which all further $\Phi_k$ vanish.
*Validation* (`code/r4_test.py`): at the Killing jet $p_0$, $\Phi_0=h_{FFF}$ to 10 digits and $|\Phi_k|\le2\cdot10^{-11}$, $k\le16$.

**T1 (walk down the chain $\mathcal I_1\supset\mathcal I_2\supset\dots$; evidence).** From 24 random complex points,
Gauss–Newton onto $\mathcal I_1$, then $\mathcal I_2$, … (`code/r4_chain.py`, `code/r4_fast.py`). Every chain reached
non-Killing points of $\mathcal I_N$ for $N$ up to between 7 and 10 (non-Killing measure $0.3$–$2$). At every such point
the next four conditions are far from zero (scaled values $0.1$–$10^2$) and the Jacobian of $(\Phi_1,\dots,\Phi_{N+4})$
has numerically full rank: the conditions are independent there and $\dim\mathcal I_N=16-N$. No chain got beyond
$N=10$ within the time box (each stage is a new ill-conditioned nonlinear solve, about 2 s per Jacobian). **The range
$N\ge13$, where the question is decided, was not reached.**

**T2 (direct solves; inconclusive).** Newton on the square system $\Phi_1=\dots=\Phi_{14}=0$ with a normalisation
excluding Killing points: 16 random complex starts, none converged. On the stellarator-symmetric slice
(`code/r4_sym.py`; 9 real unknowns, conditions $\Phi_2,\Phi_4,\dots,\Phi_{16}$): 8 random starts, none converged.

**T3 (complex Killing solutions with closed axis; exact).** At complexified Killing jets with $\tau_0=0$ (closed
axis), $Q\bar Q<0$, $h_F<0$ and generic constants the Jacobian of Theorem 5 has rank $\dim-9$
(`python3 code/rigidity_cert.py 11 cx2`, `cx3`; also `cx4` with $\tau_0\ne0$). So Theorem 5(b) holds verbatim over
$\mathbb C$ at these jets: the complex solutions with closed elliptic axis of Theorem 2 are, generically, isolated among
complex solutions of levels $\le4$.

**T4 (stellarator-symmetric Killing jets are degenerate; exact).** A Killing jet is stellarator-symmetric at its base
point iff, in the frame with $K$ real, $Q_0$ is imaginary and $\omega_G=\ell_{FG}=0$ (then $C,O$ are imaginary).
At such jets the Jacobian of $\mathcal F_m$ has rank $\dim J_m-10$, for $m=11,13,15,17,19$ (helical, elliptic),
$m=11$ (axisymmetric, hyperbolic) and $m=11,12,14$ (the complex jet of Theorem 2):
`python3 code/sym_cert.py`, `python3 code/rigidity_cert.py 11 cx`. The kernel splits under the symmetry
involution into a symmetric part of dimension **6** (the symmetric Killing directions have dimension 5) and an
antisymmetric part of dimension 4 (all Killing). If any one of the three symmetry conditions is violated at the same
base point, the rank is again $\dim-9$. Hence:

> every stellarator-symmetric Killing solution tested has exactly one first-order deformation, through level 4, that is
> not Killing; this deformation is itself stellarator-symmetric, and it exists to every jet order tested (up to 19).

In this deformation (`code/sym_extra.py`) the five symmetric constants $h_F,h_{FF},\omega_F,\ell_{FF},\ell_{GG}$ can be kept
fixed (only $h_{FFF}$ varies); $\delta Q^{(j)}$ has the Killing pattern $\delta[(2i\tau)^jQ_0]$ with real $\delta\tau$, but
$\delta g\ne\delta[i\tau K+2\bar KQ]$: to first order the quadrupole still rotates rigidly, at a rate detuned from the
rotation of the Frenet frame of the axis, and $h_F\ne4|Q|^2-\tau^2$ for the detuned rate.
*Why symmetric jets are special:* see S2 in Section 7c (the deformation is tangent to an explicit family of level-2
solutions, and parity removes half of its first-order conditions).

**T5 (does the deformation of T4 integrate? inconclusive).** Continuation from a symmetric Killing jet along the
extra direction (`code/r4_symcont.py`, `code/r4_symcont2.py`) was numerically ill-conditioned and gave no clean
$\delta^2$ scaling of the residual in either direction. The exact answer needs the second-order obstruction
(the quadratic term of the prolonged constraints on the extra kernel vector, modulo the image of the Jacobian);
this is a finite exact computation with the present code which I did not do within the time box.
*Done afterwards (Section 7d, Theorem 7):* the deformation is unobstructed at second order on 11-jets and
**obstructed at second order on 12-jets**.

**What this means for the reduction.**

1. Nothing found contradicts "all solutions of levels $\le4$ are Killing", over $\mathbb R$ or $\mathbb C$; but the test
   did not reach the decisive range, so (R4) is open, with weaker evidence than I hoped for.
2. Theorem 5 cannot be extended to all Killing solutions by linearisation: its hypothesis fails exactly on the
   stellarator-symmetric ones (and at $Q=0$). **For (N$_\sigma$) this is the relevant class.** If the deformation of T4
   is unobstructed, the symmetric class contains non-Killing germs through level 4 near every symmetric Killing germ,
   (R4) has non-constant solutions, and (N$_\sigma$) needs level 5, or the closedness of the axis together with the
   positivity discussed in Section 7c. If it is obstructed at second order, symmetric Killing germs are isolated
   after all, but only by a second-order argument. **Theorem 7 shows that the second alternative holds** (within the
   symmetric class, at the jets tested and on an open set of symmetric Killing jets): (R4) has no non-constant
   stellarator-symmetric solutions near them.
3. The up–down symmetric axisymmetric vacuum fields with an X-point axis are stellarator-symmetric, hence
   degenerate: Remark 6.2(3) applies only to axisymmetric fields without that symmetry.

---

## 7c. Structure for the closed axis: natural variables, first integrals, loop identities, positivity

(Written after the test, as asked in the INBOX message. Everything here is proved by short hand computations from
Theorems 3–4 unless marked otherwise; numerical checks are named.)

**S1. Natural variables.** By Theorem 3 the first-order data modulo frame rotations are a curve in the hyperbolic
plane and one constant. Scale-invariant form (elliptic case): $\tilde s=\Omega s$, the point $\varsigma(s)$ of the unit
disc, and $\epsilon=\omega_0/\Omega^3$:
$$\varsigma'=2i\Omega\,\varsigma-2q\,(1-|\varsigma|^2),\qquad q:=\bar Q\mu/\bar\mu\ \ (|q|=|Q|),\qquad
\kappa^2=\frac{\omega_0}{\Omega}\frac{|1+\varsigma|^2}{1-|\varsigma|^2},\qquad
\tau=\Omega\frac{1+|\varsigma|^2}{1-|\varsigma|^2}-\frac{\operatorname{Im}(\bar\varsigma\varsigma')}{1-|\varsigma|^2}-\operatorname{Im}\frac{\varsigma'}{1+\varsigma}.$$
So $4|Q|$ is the hyperbolic speed of the curve relative to the rotation $\dot\varsigma=2i\Omega\varsigma$ about the centre
(the centre is the round cross-section, $|\varsigma|=\tanh(d/2)$); Killing germs are the fixed points. The weight-$k$
quantities ($K,g,\lambda,\mu$: weight 1; $c_n$: weight $n$) are, on a closed axis of length $L$, quasi-periodic with factor
$e^{ik\Theta_L}$, $\Theta_L=\oint\tau\,ds$; weight-0 quantities are periodic. $K$, $g$ and $\mu$ do not vanish and their
arguments increase by exactly $\Theta_L$ (because $\operatorname{Im}(\bar Kg)=\omega_0\ne0$ and $K=\mu(1+\bar\varsigma)$).
If $\varsigma\ne0$ on $\Gamma$, with winding number $w\in\mathbb Z$ about 0,
$$\Omega L=\pi w+\oint(1-|\varsigma|^2)\operatorname{Im}(q/\varsigma)\,ds ,$$
which splits the rotational transform ($\Omega L=2\pi|\iota-N|$) into the rotation of the ellipse relative to the
Frenet frame and a quadrupole term.

**S2. The detuned-rotation family (explains T4).** Let $Q=i\beta e^{2i\tau's}$ (a quadrupole of constant strength
rotating rigidly at rate $2\tau'$) and $\nu_0=\sqrt{\tau'^2-4\beta^2}$. Then (L2), in the form of Theorem 3(e), has constant
coefficients in the frame rotating at rate $\tau'$, and has the exact solutions
$$\lambda=-r_0m_0\,e^{i(\tau'+\delta\nu)s},\quad \mu=m_0\,e^{i(\tau'-\delta\nu)s},\qquad r_0=\frac{2\beta}{\tau'+\nu_0},\quad
\delta\nu=\nu_0-\Omega,\qquad\text{so}\quad \varsigma=-r_0e^{-2i\delta\nu s}.$$
For $\delta\nu=0$ ($\tau'^2-4\beta^2=\Omega^2$, Lemma 6.1) this is the stellarator-symmetric helical Killing germ. For
$\delta\nu\ne0$ it is a non-Killing, stellarator-symmetric solution of level 2: the ellipse has constant elongation and
rotates uniformly relative to the Frenet frame; $\kappa^2\propto|1-r_0e^{-2i\delta\nu s}|^2$ oscillates.
*The extra kernel vector of T4 is tangent to this family*: at the jet of `code/sym_cert.py`
($\Omega^2=\tfrac{21}{25}$, $\beta=\tfrac15$, $\tau'=1$) it is $0.01245\,\partial_{m_0}-0.00315\,\partial_{\tau'}-0.00056\,\partial_\beta$
(the four state components of the exact vector are reproduced to five digits by three coefficients), with detuning
$d\nu_0=-0.0030\neq0$.
On the family every invariant is a trigonometric polynomial in $\theta=2\delta\nu s$: $\mathcal C_3=\sum_{|k|\le2}c_ke^{ik\theta}$,
and for $\delta\nu\ne0$ *each* $c_k$ must vanish. Numerically (`code/detuned_family.py`) this fails: after fitting
$(h_{FF},\omega_F,\omega_G)$ the relative residual of $\mathcal C_3$ is $2$–$15\%$ for the sampled parameters, and it stays
$5\%$ as $\delta\nu\to0$. A formal first-order deformation only needs the vanishing of moments such as $\sum_kc_k'$ and
$\sum_kk\,c_k$ (the latter vanishes by parity in the symmetric class, which is why symmetric jets are degenerate);
at order $\delta\nu^2$ the condition $\sum_kk^2c_k=0$ on the Killing germ itself appears. So **within this family the
deformation of T4 is obstructed at second order**. A second-order correction outside the family does *not* remove
the obstruction: Theorem 7 (exact), which also contains the proof that the deformation exists at every symmetric
elliptic Killing jet with $Q\ne0$ (Lemma 7.2).

**S3. First integrals of the hierarchy.** Each constant is a function of the jets that is constant along the axis:
$\omega_0=\operatorname{Im}(\bar Kg)$; $h_F=(g'+2\bar gQ)/K$; $\omega_F,\omega_G$ (from $W_1$, equivalently from $C$);
$h_{FF}=\Xi_3$; $\ell_{FF},\ell_{FG},\ell_{GG}$ (from $W_2$); $h_{FFF}=\Xi_4$. In the hyperbolic variables of Theorem 3(b) the level-3
equation is (identity checked numerically, `code/check_hyperbolic_form.py`)
$$\frac{A_0}{\kappa^4}=h_{FF}-\omega_F\big[\omega_0^2(y^2-3a^2)+2h_F\big]-2\omega_G\omega_0^3\,a|z|^2
+\frac{d}{ds}\big[\omega_G\omega_0^2|z|^2-2\omega_F\omega_0\,a\big],$$
where $A_0$ is the part of $\mathcal C_3$ free of $h_{FF},\omega_F,\omega_G$ (first two lines of the display in Theorem 4):
the three unknown constants enter only through a cubic polynomial in the point $z=a+iy$ and an exact derivative.

**S4. Loop identities on a closed axis, and their signs.**

1. *(level 2)* For every function $f$ on the half plane, $\oint\frac{d}{ds}f(z)\,ds=0$. With $f=a$ and $f=a/y$ and the
   Riccati equation: the torsion identity in the sharp form
   $$\oint(\tau-\Omega\cosh d)\,\kappa^{-2}ds=0,\qquad\text{hence}\qquad \oint\tau\,\kappa^{-2}ds\ \ge\ \Omega\oint\kappa^{-2}ds\ >0
   \quad(\text{for }\omega_0>0;\ \Omega\text{ has the sign of }\omega_0),$$
   and
   $$-h_F\oint\kappa^2ds=\oint\big(|K'|^2-4\kappa^2|Q|^2\big)ds=\oint\big(\kappa'^2+\kappa^2\tau^2-4\kappa^2|\tilde Q|^2\big)ds .\tag{S4.1}$$
   ((S4.1) is $\oint(\operatorname{Re}\bar Kg)'ds=0$ with (L2).) It generalises $h_F=4|Q|^2-\tau_0^2$ of Lemma 6.1. Hence:
   **a closed axis of a QS germ is elliptic iff $\oint(\kappa'^2+\kappa^2\tau^2)\,ds>4\oint\kappa^2|\tilde Q|^2ds$, and (N) is
   equivalent to the inequality $\oint(\kappa'^2+\kappa^2\tau^2)\,ds\le4\oint\kappa^2|\tilde Q|^2ds$ for every QS germ along a
   closed axis.**
   For Killing pairs the left side is 0 (a closed orbit of a Killing field is a circle); this is where $Q\bar Q\ge0$,
   i.e. the definiteness, enters (Theorem 2: there $Q\bar Q<0$).
2. *(level 3)* $\varrho:=|Q|^2$ is periodic and (I) gives $\varrho''$ as a function $R_3$ of $K,g,Q,Q'$ and
   $h_F,h_{FF},\omega_F,\omega_G$. So $\oint\phi(\varrho)R_3\,ds=-\oint\phi'(\varrho)\varrho'^2ds\le0$ for every nondecreasing $\phi$,
   with equality iff $|Q|$ is constant.
3. *(level 4)* $\mathcal L:=\operatorname{Im}(\bar QQ')$ is periodic and $J=\mathcal L'$, so $\oint J\,ds=0$, and (II) gives $J'$:
   $\oint\phi(\mathcal L)J'ds=-\oint\phi'(\mathcal L)J^2ds\le0$. (III) is a quadratic equation for $J$ whose leading
   coefficient $\tfrac{8|K|^2}{3|Q|^2}$ is positive: with $J_*=-\tfrac{3|Q|^2}{16|K|^2}\mathcal E_{41}$,
   $$h_{FFF}-\Xi_4^{\min}(s)=\frac{16}{|K|^4|Q|^2}\,(J-J_*)^2\ \ge0,\qquad
   \Xi_4^{\min}:=\frac6{|K|^6}\Big(\mathcal E_{40}-\frac{3|Q|^2}{32|K|^2}\mathcal E_{41}^2\Big).$$
   This is the place where the reality of $Q$ enters level 4 (over $\mathbb C$, $Q\bar Q$ has no sign): the constant
   $h_{FFF}$ bounds a function of the first-order data from above along the whole axis.
4. *(all orders)* The definiteness also enters through the subharmonicity $\Delta F=2|\nabla\nabla\chi|^2\ge0$ (false in
   $\mathbb R^{2,1}$): for every flux surface $\oint\oint(F_\psi\,p+F_t\,q)\,d\chi\,dt=2\int_{V_\psi}|\nabla\nabla\chi|^2dV$ in the
   coordinates of Theorem 1.5 (up to the orientation of $\psi$), and similarly for $F^{1/4}$. Near the axis these are
   weighted loop integrals of the equations of the hierarchy with a signed right side (to leading order
   $4\oint(\kappa^2+4|Q|^2)ds$ times the area of the cross-section).

**S5. What is missing.** All identities above contain the constants of their level linearly, and the constants
other than $h_F$ and $\omega_0$ have no sign a priori; an identity of this kind proves (N) only if the terms with
unknown constants cancel. By S4.1 it would suffice to bound $\oint|K'|^2$ by $4\oint\kappa^2|Q|^2$ using levels 3–4; I did
not find such a combination. The other route is (R4): exclude closed orbits of the vector field $X$ of Section 7.
(In the regime where the two sides of (S4.1) nearly cancel, i.e. near the axisymmetric fields with $Q=0$ on the axis
circle, Section 7e gives a different global argument: Fourier modes around the loop, to all orders of perturbation
theory.)

---

## 7d. Theorem 7: in the stellarator-symmetric class the symmetric Killing germs are isolated (second-order rigidity)

(Added after 23:30. It settles the question left open by T4/T5 of Section 7b, for the class relevant to (N$_\sigma$).
The computation is the "second-order obstruction" announced in T5: same polynomials, same jet spaces, no new level; it
runs in half a minute.)

*The involution.* On $J_m$ let
$$\sigma(K,g,Q_j;\,h_F,h_{FF},\omega_F,\omega_G,h_{FFF},\ell_{FF},\ell_{FG},\ell_{GG})
=(\bar K,\,-\bar g,\,(-1)^{j+1}\bar Q_j;\,h_F,h_{FF},\omega_F,-\omega_G,h_{FFF},\ell_{FF},-\ell_{FG},\ell_{GG}),$$
with fixed set $J_m^\sigma=\{K\in\mathbb R,\ g\in i\mathbb R,\ Q_j\in i^{\,j+1}\mathbb R,\ \omega_G=\ell_{FG}=0\}$, of dimension $m+9$.
A QS germ is *stellarator-symmetric about the axis point $X(s_0)$* if there is a half-turn $\rho$ of $\mathbb R^3$ about a
line through $X(s_0)$ with $d\rho\,\mathbf B(x)=-\mathbf B(\rho x)$ ($\rho$ is the brief's $\sigma$; the letter $\sigma$ is
used here for its action on jets). Then also $d\rho\,\mathbf u(x)=-\mathbf u(\rho x)$, because $\rho$ acts on the coordinates
as $(\chi,F,G)\mapsto(-\chi,F,-G)$ and $\mathbf u=\partial_\chi$.

**Lemma 7.1 (symmetric germs have symmetric jets).** (i) $\mathcal C_3\circ\sigma=\mathcal C_3$, $w_{11}\circ\sigma=w_{11}$,
$e_{03}\circ\sigma=\overline{e_{03}}$, $e_{12}\circ\sigma=\overline{e_{12}}$ (exact check, `code/sym_rigidity.py`, item (0)).
(ii) If a QS germ is stellarator-symmetric about $X(s_0)$, then in the Bishop frame with $e_1(s_0)$ on the axis of $\rho$
$$j_m(s_0-s)=\sigma\big(j_m(s_0+s)\big)\quad\text{for all }s;\qquad\text{in particular } j_m(s_0)\in J_m^\sigma .$$
(iii) A pair as in (N$_\sigma$) is stellarator-symmetric about exactly two points of its axis.

*Proof.* (ii) $\rho x_0=x_0$ and $d\rho\,T(s_0)=-T(s_0)$ for $x_0=X(s_0)$, so the axis of $\rho$ is normal to $\Gamma_0$ at
$x_0$, and $\rho$ maps field lines to field lines reversing the direction: $\rho X(s_0+s)=X(s_0-s)$. Isometries preserve
normal parallel transport, and $d\rho(e_1,e_2)(s_0)=(e_1,-e_2)(s_0)$; hence $d\rho\,e_1(s_0+s)=e_1(s_0-s)$,
$d\rho\,e_2(s_0+s)=-e_2(s_0-s)$, and in Bishop coordinates $\rho(s_0+s,\zeta)=(s_0-s,\bar\zeta)$. From
$d\rho\,X''(s_0+s)=X''(s_0-s)$: $K(s_0-s)=\overline{K(s_0+s)}$. From $\nabla(\chi\circ\rho)=d\rho\,\mathbf B\circ\rho=-\mathbf B$:
$\chi\circ\rho=-\chi$ (normalising $\chi(x_0)=0$), and comparing the coefficients of $\bar\zeta^n$ in
$\chi_n(s_0-s;\bar\zeta,\zeta)=-\chi_n(s_0+s;\zeta,\bar\zeta)$ gives $c_n(s_0-s)=-\overline{c_n(s_0+s)}$; for $n=2$:
$Q^{(j)}(s_0)=(-1)^{j+1}\overline{Q^{(j)}(s_0)}$. Then $g=K'+2\bar KQ$ gives $g(s_0-s)=-\overline{g(s_0+s)}$. Finally
$F\circ\rho=F$, $G\circ\rho=-G$, $H\circ\rho=H$, $W\circ\rho=W$ ($\det d\rho=1$), so $h$ and $w$ are even in $G$:
$\omega_G=\ell_{FG}=0$.
(iii) By hypothesis $\rho(\Gamma)=\Gamma$, and $\rho$ reverses the orientation of $\Gamma$ given by $\mathbf B$; an
orientation-reversing involution of a circle has exactly two fixed points, and these lie on the axis of $\rho$. $\square$

**Lemma 7.2 (the detuned direction; why all symmetric Killing jets are degenerate).** For real $m_0,\tau',\beta,\delta$
with $\beta\ne0$, $\tau'^2>4\beta^2$, put $\nu_0=\sqrt{\tau'^2-4\beta^2}$, $r_0=2\beta/(\tau'+\nu_0)$, $\Omega=\nu_0-\delta$ and
$$Q=i\beta e^{2i\tau's},\qquad K=m_0e^{i\tau's}\big(e^{-i\delta s}-r_0e^{i\delta s}\big),\qquad
g=i\Omega\,m_0e^{i\tau's}\big(e^{-i\delta s}+r_0e^{i\delta s}\big),\qquad h_F=-\Omega^2 .$$
(a) This is an exact solution of (L2) (the family of S2, Section 7c), symmetric about $s=0$ in the sense of
Lemma 7.1(ii); for $\delta=0$ it is the Killing datum $\kappa_0=m_0(1-r_0)$, $\tau_0=\tau'$, $\tilde Q=i\beta$ of Lemma 6.1, and
every stellarator-symmetric Killing datum with $Q\ne0$, $h_F<0$ is of this form.
(b) Let $p\in\mathcal K_m\cap J_m^\sigma$ be a Killing jet with $Q_0\ne0$, $h_F<0$, and let $T_{\det}(p)\subset T_pJ_m^\sigma$ be the
9-dimensional space spanned by the jets at $s=0$ of $\partial_{m_0},\partial_{\tau'},\partial_\beta,\partial_\delta$ of the family
(at $\delta=0$) and by $\partial_{h_{FF}},\partial_{\omega_F},\partial_{h_{FFF}},\partial_{\ell_{FF}},\partial_{\ell_{GG}}$
(the first four are independent: look at their components $\delta K,\delta Q_0,\delta Q_1,\delta h_F$). Then
$d\mathcal F_m(p)$ has rank $\le3$ on $T_{\det}(p)$. Consequently
$$\dim\big(\ker d\mathcal F_m(p)\cap T_pJ_m^\sigma\big)\ \ge\ 6\qquad\text{for every such }p\text{ and every }m,$$
one more than the dimension 5 of the symmetric Killing family.
(c) The same holds at symmetric Killing jets with $Q_0\ne0$ and $h_F>0$ (hyperbolic axes).

*Proof.* (a) With $E=e^{i\tau's}$: $K'+2\bar KQ=im_0E[(\tau'-\delta-2\beta r_0)e^{-i\delta s}+(2\beta-(\tau'+\delta)r_0)e^{i\delta s}]$, and
$2\beta r_0=\tau'-\nu_0$, $2\beta=r_0(\tau'+\nu_0)$ turn this into $g$. Next $g'=-\Omega m_0E[(\tau'-\delta)e^{-i\delta s}+(\tau'+\delta)r_0e^{i\delta s}]$
and $h_FK-2\bar gQ=-\Omega m_0E[(\Omega+2\beta r_0)e^{-i\delta s}+(2\beta-\Omega r_0)e^{i\delta s}]$; they agree by the same two
relations. Symmetry: $K(-s)=\overline{K(s)}$, $Q(-s)=-\overline{Q(s)}$. For $\delta=0$: $|K|$ is constant and
$g=i\tau'K+2\bar KQ$, $h_F=4\beta^2-\tau'^2$.

(b) All jet variables have a weight ($K,g$: 1; $1/K$: $-1$; $Q_j$: 2; conjugates: opposite; constants: 0), and along the
Killing solution each is $e^{i(\text{weight})\tau's}\times$ constant. The first-order variation of each variable along a
vector of $T_{\det}$ is $e^{i(\text{weight})\tau's}\times$ (affine function of $s$): differentiate the displayed formulas at
$\delta=0$ (for instance $\partial_\delta K=-i\,m_0(1+r_0)\,s\,e^{i\tau's}$, and $\partial_{\tau'}$ of a phase factor gives a
factor $i\,(\text{weight})\,s$). Each of $\mathcal C_3,w_{11},e_{03},e_{12}$ is homogeneous (weights $0,0,3,1$), so its
first-order variation along the family is $e^{i(\text{weight})\tau's}(\alpha+\gamma s)$, with $\alpha,\gamma$ linear on $T_{\det}$.
The members of the family (with $\omega_G=\ell_{FG}=0$) are symmetric about $s=0$, so by Lemma 7.1(i)
$\delta\mathcal C_3$ and $\delta w_{11}$ are even functions of $s$: they are constants, and they vanish on a subspace $N\subset T_{\det}$ of
dimension $\ge7$. On $N$ the linearisation of Proposition 7.1 at the Killing solution (where all constraints vanish,
and $\delta(D^k\phi)=\tfrac{d^k}{ds^k}\delta\phi=0$ for $\phi=\mathcal C_3,w_{11}$) gives $\delta e_{12}=3(\bar K/K)\delta e_{03}$ and
$\delta\mathcal E_4:=\bar K^3\delta e_{03}$ real; $\delta\mathcal E_4$ is affine in $s$, and even by Lemma 7.1(i), hence constant; it
vanishes on a subspace $N'\subset N$ of dimension $\ge6$. For a vector in $N'$ the variations of all four polynomials
vanish identically in $s$, so it lies in $\ker d\mathcal F_m(p)$ for every $m$ (the entries of $d\mathcal F_m$ are the Taylor
coefficients of these variations, proof of Theorem 5(a)).

(c) *(hyperbolic and complex jets.)* The computations in (a), (b) are algebraic identities for complex
$m_0,\tau',\beta,\delta$ and $\nu_0=\sqrt{\tau'^2-4\beta^2}\in\mathbb C^*$, when $\bar K,\bar g,\bar Q$ are replaced by the formal
conjugates $\bar K=m_0e^{-i\tau's}(e^{i\delta s}-r_0e^{-i\delta s})$, $\bar g=-i\Omega m_0e^{-i\tau's}(e^{i\delta s}+r_0e^{-i\delta s})$,
$\bar Q=-i\beta e^{-2i\tau's}$, and $\sigma$ by its complex-linear extension. So at every complexified symmetric Killing jet
with $Q_0\ne0$, $\tau'^2\ne4\beta^2$ the even part of the complexified kernel has $\dim_{\mathbb C}\ge6$; for a real jet (elliptic
or hyperbolic) it is the complexification of the real one. $\square$

(So the degeneracy found in T4 is forced by parity: on symmetric affine variations each of the three scalar equations
of Proposition 7.1 gives one condition instead of two. `code/sym_rigidity.py`, item (3), confirms at five jets,
elliptic and hyperbolic, that $T_{\det}$ contains the kernel and that the rank on it is exactly 3.)

**Theorem 7.** Let $p_B\in J_{12}^\sigma$ be the stellarator-symmetric Killing jet with
$$K=1,\ \tau_0=1,\ Q_j=(2i)^j\tfrac{3i}{10},\ g=\tfrac{8i}5,\ h_F=-\tfrac{16}{25},\ h_{FF}=-\tfrac{5008}{625},\ \omega_F=\tfrac3{10},\
h_{FFF}=\tfrac{144616}{3125},\ \ell_{FF}=-\tfrac{55491}{2500},\ \ell_{GG}=\tfrac12,\ \omega_G=\ell_{FG}=0$$
(an elliptic helical axis, $\Omega=\tfrac45$, $W|_\Gamma=\tfrac{32}5$).

(a) *(exact)* $\mathcal K_{12}$ is a 9-dimensional manifold near $p_B$; $d\mathcal F_{12}(p_B)$ has rank $28=\dim J_{12}-10$;
its kernel is $T_{p_B}\mathcal K_{12}\oplus\mathbb R v_e$ with $\sigma v_e=v_e$, $v_e\in T_{\det}(p_B)$, and $T_{p_B}\mathcal K_{12}$ splits into
5 even and 4 odd directions.

(b) *(exact; the second-order obstruction)* $D^2\mathcal F_{12}(p_B)[v_e,v_e]\notin\operatorname{Im}d\mathcal F_{12}(p_B)$.
(For the 11-jets it does lie in the image.)

(c) There is a neighbourhood $U$ of $p_B$ in $J_{12}$ such that $Z_{12}\cap J_{12}^\sigma\cap U=\mathcal K_{12}\cap J_{12}^\sigma\cap U$, and
**every QS germ that is stellarator-symmetric about an axis point $X(s_0)$ and has $j_{12}(s_0)\in U$ (frame of
Lemma 7.1) has $\mathbf u$ Killing.**

(d) (a)–(c) hold in the same way at the symmetric Killing jets A ($Q_0=\tfrac i5$, the jet of T4), C
($K=2$, $\tau_0=\tfrac53$, $Q_0=\tfrac{2i}3$, $\omega_F=-\tfrac25$, $\ell_{GG}=\tfrac32$) and D ($K=1$, $\tau_0=1$, $Q_0=-\tfrac{2i}5$,
$\omega_F=\tfrac17$, $\ell_{GG}=-1$) of `code/sym_rigidity.py`, and on an open subset of the symmetric Killing jets
(the conditions in (a), (b) are open on $\mathcal K_{12}\cap J_{12}^\sigma$, given Lemma 7.2). They also hold at two
*hyperbolic* symmetric Killing jets: E ($K=1$, $\tau_0=0$, $Q_0=\tfrac i5$, $h_F=\tfrac4{25}$: an axisymmetric field with an
up–down symmetric X-point circle) and H ($K=1$, $\tau_0=\tfrac35$, $Q_0=\tfrac i2$, $h_F=\tfrac{16}{25}$: a helix), with
Lemma 7.2(c) in Step 2. So: *a stellarator-symmetric pair satisfying 1–2 that is close, in the sense of (c), to an
up–down symmetric axisymmetric vacuum field with such an X-point axis is axisymmetric.*
Finally (a), (b) hold at the **complex** symmetric Killing jet T of Theorem 2 ($K=\bar K=1$, $\tau_0=0$, $Q_0=-\tfrac12$,
$\bar Q_0=\tfrac12$, $h_F=-1$; the program reproduces $h_{FF}=\tfrac32$, $h_{FFF}=-\tfrac{39}4$, $\ell_{FF}=\tfrac92$ of Section 3), and
Steps 1–3 work verbatim for complex-analytic sets: *the complex solution of Theorem 2, with its closed "elliptic"
axis, is isolated among the complex solutions of levels $\le4$ that are fixed by the (complex-linear) involution
$\sigma$.* Together with T3 of Section 7b: no branch of non-Killing complex solutions was found at the complex Killing
solutions with closed axis either.

(e) *(jet order 12 is necessary.)* Near the jet A, $Z_{11}\cap J_{11}^\sigma$ is a 6-dimensional manifold containing the
5-dimensional $\mathcal K_{11}\cap J^\sigma_{11}$: there are non-Killing symmetric solutions of all conditions on 11-jets
arbitrarily close to the Killing jet. In particular the conclusion of Theorem 5(b) is false at symmetric Killing
jets, not only its proof.

*Proof.* (a), (b): `python3 code/sym_rigidity.py 12 B`, exact over $\mathbb Q(i)$ (30 s). As in Theorem 5 the computation
is done in the complexification ($K,\bar K,\dots$ independent), where ranks and membership in the image are the same
as over $\mathbb R$, and the even non-Killing kernel direction is unique modulo Killing directions and scaling. The
Jacobian is the one of Theorem 5; $D^2\mathcal F$ is computed in the same way from the exact gradients and Hessians of the four polynomials at
the jet and from the first- and second-order variations of $(K,g)$, which are power series solutions of (L2)
linearised to second order. As a check of this machinery the program verifies $D^2\mathcal F[k,k']\in\operatorname{Im}d\mathcal F$
for Killing directions $k,k'$ (necessary because $\mathcal F$ vanishes on the manifold $\mathcal K_{12}$), and
$D^2\mathcal F[v_e,k]\in\operatorname{Im}d\mathcal F$ for even Killing $k$ (necessary by Lemma 7.2, see Step 2 below). The manifold
property of $\mathcal K_{12}$ near $p_B$ is the rank condition $(3,4)$ of the proof of Theorem 5(a), checked in item (0).

(c) Write $F=\mathcal F_{12}|_{J_{12}^\sigma}$ and $\mathcal K^\sigma=\mathcal K_{12}\cap J_{12}^\sigma$.
*Step 1.* $\sigma$ maps Killing jets to Killing jets (if $(\mathbf B,\mathbf u)$ is a Killing germ, so is
$(-d\rho\,\mathbf B\circ\rho,\,-d\rho\,\mathbf u\circ\rho)$ for the half-turn $\rho$ about the $e_1$-axis at the base point, and
its jet is $\sigma(j)$ by the proof of Lemma 7.1). So $\mathcal K^\sigma$ is the fixed set of an involution of the manifold
$\mathcal K_{12}$: a submanifold with tangent space the even part of $T\mathcal K_{12}$, of dimension 5. The kernel of $dF(p_B)$
is the even part of $\ker d\mathcal F_{12}(p_B)$, i.e. $T_{p_B}\mathcal K^\sigma\oplus\mathbb Rv_e$, of dimension 6.
*Step 2.* For $q\in\mathcal K^\sigma$ near $p_B$: $\dim\ker dF(q)\ge6$ by Lemma 7.2 and $\le6$ by semicontinuity. So $dF$
has constant rank 15 along $\mathcal K^\sigma$ near $p_B$, and $\ker dF(q)=T_q\mathcal K^\sigma\oplus\mathbb Rv(q)$ with an analytic vector
field $v$ along $\mathcal K^\sigma$, $v(p_B)=v_e$. (Differentiating $dF(q)v(q)=0$ along $\mathcal K^\sigma$ shows
$D^2F[v,k]\in\operatorname{Im}dF$ for $k\in T\mathcal K^\sigma$; and $D^2F[k,k']\in\operatorname{Im}dF$ for $k,k'\in T\mathcal K^\sigma$. So the class
of $D^2F[v_e,v_e]$ modulo $\operatorname{Im}dF(p_B)$ does not depend on the choice of $v_e$ modulo $T\mathcal K^\sigma$.)
*Step 3.* Let $q(k)$, $k\in\mathbb R^5$, parametrise $\mathcal K^\sigma$ near $p_B=q(0)$, let $w_1,\dots,w_{15}$ span a complement of
$\ker dF(p_B)$ in $T_{p_B}J^\sigma_{12}$, and use the chart $x=q(k)+a\,v(q(k))+\sum n_iw_i$ of $J_{12}^\sigma$ near $p_B$. Put
$f(k,a,n)=F(x)$. Then $f(k,0,0)=0$, $\partial_af(k,0,0)=0$, and $N(k):=\partial_nf(k,0,0)$ is injective. Let $L$ be a
left inverse of $N(0)$. By the implicit function theorem $Lf(k,a,n)=0$ is equivalent, near 0, to $n=n^*(k,a)$ with
$n^*$ analytic; $n^*(k,0)=0$, and $\partial_an^*(k,0)=0$ because $\partial_af(k,0,0)=0$ and $LN(k)$ is invertible.
Hence $\phi(k,a):=f(k,a,n^*(k,a))$ satisfies $\phi(k,0)=0$, $\partial_a\phi(k,0)=0$, so $\phi=a^2\phi_2(k,a)$ with
$\phi_2$ analytic and
$$2\phi_2(0,0)=\partial_a^2f(0,0,0)+N(0)\,\partial_a^2n^*(0,0)\ \in\ D^2\mathcal F_{12}(p_B)[v_e,v_e]+\operatorname{Im}d\mathcal F_{12}(p_B),$$
which is not zero by (b). So $\phi_2\ne0$ near $(0,0)$. If $F(x)=0$ for a point $x$ of the chart, then $n=n^*(k,a)$ and
$a^2\phi_2(k,a)=0$, hence $a=0$, $n=n^*(k,0)=0$ and $x\in\mathcal K^\sigma$.
*Step 4 (germs).* Let a symmetric QS germ have $j_{12}(s_0)\in U$. By Lemma 7.1 $j_{12}(s_0)\in Z_{12}\cap J^\sigma_{12}\cap U$, so
it is the jet of a Killing germ. By Proposition 7.1 the curves $s\mapsto(K,g,Q,Q',J)(s)$ of both germs are integral
curves of the same vector field $X$ (same 7 constants), which is analytic where $K\ne0$, $Q\ne0$ (the equations
$\mathcal C_3=0$, $D\mathcal C_3=0$, $w_{11}=0$ are solved for the top derivatives with the coefficients $8|K|^2$ and $16i$,
`code/reduce4.py`), and they pass through the same point at $s_0$. So $K,g,Q$ of the given germ coincide with the Killing
data near $s_0$: $\kappa,\tau,\tilde Q$ are constant and $\mathbf u$ is Killing by Lemma 6.1(ii) and analyticity.

(d) The same program at the jets A, C, D (and at B for $m=13$). Openness: constant rank and $\phi_2\ne0$ are open
conditions along $\mathcal K^\sigma$.

(e) By Proposition 7.1, near a jet with $K\ne0$, $Q_0\ne0$ the ideal of $\mathcal F_m$ is generated by: the equations
giving $Q_2,\dots,Q_m$ as functions of the state $(K,g,Q_0,Q_1,J)$ and the constants, the equation $h_{FFF}=\Xi_4$, and
$X^k\Xi_4$, $1\le k\le m-4$. On $J_m^\sigma$ ($J=0$; 9 remaining variables $K,g,Q_0,Q_1,h_F,h_{FF},\omega_F,\ell_{FF},\ell_{GG}$) the
solution curves are symmetric, $\Xi_4$ is even in $s$, and the $X^k\Xi_4$ with odd $k$ vanish identically. For $m=11$
this leaves the three functions $X^2\Xi_4,X^4\Xi_4,X^6\Xi_4$ of 9 variables; their differentials at the jet A are
independent, because the kernel of $d\mathcal F_{11}$ on $T J_{11}^\sigma$ has dimension 6 (`python3 code/sym_rigidity.py 11 A`).
So $Z_{11}\cap J_{11}^\sigma$ is a 6-dimensional manifold near A. $\square$

*How the pieces fit.* In the symmetric class there are 9 unknowns and one condition $X^{2j}\Xi_4=0$ for every second
jet order; the Killing family has dimension 5, so at least four conditions are needed, i.e. $m\ge12$ (in the general
class: 16 unknowns, 7 conditions, $m=11$, Remark 6.2(2)). By Lemma 7.2 the differentials of *all* $X^{2j}\Xi_4$ span
only a 3-dimensional space at a symmetric Killing jet; (b) says that the fourth condition, $X^8\Xi_4$, restricted
to the 6-dimensional zero set of the first three, vanishes on the Killing family to exactly second order.

**Corollary 7.3 (an open class for (N$_\sigma$)).** Let $p$ be a symmetric Killing jet as in Theorem 7 (for instance
A, B, C, D; a stellarator-symmetric helically symmetric germ with this jet exists: take the part of $f$ in
Lemma 6.1(iii) that is odd in $x_2$). There is $\varepsilon>0$ such that no pair as in (N$_\sigma$) has, at one of its two
symmetric axis points, a 13-jet of $\mathbf B$ (normalised to $|\mathbf B|=1$ there, in the frame of Lemma 7.1) that is
$\varepsilon$-close to that of the helically symmetric germ. More generally a stellarator-symmetric pair satisfying items
1–2 near an arc with $\mathbf u\parallel\mathbf B$ that is $\varepsilon$-close in this sense has $\mathbf u$ Killing.

*Proof.* As Corollary 5.1, with Theorem 7(c) and Lemma 7.1(iii). $\square$

**Remark 7.4 (what is still open at the symmetric Killing germs).** Theorem 7 concerns symmetric germs. For
*non-symmetric* germs near a symmetric Killing jet the same program gives (exactly, at A–D):
$D^2\mathcal F[v_e,k]$, $k$ an odd Killing direction, spans a line $\mathbb R e$ modulo $\operatorname{Im}d\mathcal F$, and for $m\ge12$ the
classes of $e$ and of $D^2\mathcal F[v_e,v_e]$ are independent. So for $m\ge12$ the second-order cone
$\{x\in\ker d\mathcal F:\ D^2\mathcal F[x,x]\in\operatorname{Im}d\mathcal F\}$ is exactly $T\mathcal K_{12}$: no analytic curve in $Z_{12}$ leaves
$\mathcal K_{12}$ transversally at a symmetric jet. For $m=11$ the cone is the union of $T\mathcal K_{11}$ and a second hyperplane of the
kernel, in agreement with (e). Curves tangent to $\mathcal K_{12}$ are not excluded by second-order information
(example: $a(a-k^2)=0$); to prove $Z_{12}=\mathcal K_{12}$ near the symmetric jets a third-order computation would be
needed, which I did not do. At the degenerate jets with $Q=0$ there is no genuine first-order deformation
(Theorem 5(c)(i)) and Theorem 6 gives a direct proof for germs with $Q\equiv0$; a neighbourhood statement there needs
a blow-up in $Q$ (Section 8.2).

---

## 7e. Theorems 8, 8′, 8″: no analytic family of pairs as in (N) starts at an axisymmetric vacuum field (a global argument: Fourier modes around the closed axis)

Where can a closed elliptic axis be close to a symmetric solution? A Killing pair with a closed symmetry orbit is
axisymmetric, and on its axis circle $h_F=4|\tilde Q|^2\ge0$ (Lemma 6.1 with $\tau_0=0$; the relation $g'+2\bar gQ=h_FK$
of (L2) passes to limits of jets, also where $W\to0$). Ellipticity is $h_F<0$, so pairs as
in (N) can only approach axisymmetric fields with $\tilde Q=0$ on the axis circle: $\chi_0=c\,\phi+f(R,z)$ with $f=O(\text{dist}^3)$,
where $W=4\kappa_0^2(\tau_0+2\operatorname{Im}\tilde Q)=0$ on the circle and Theorems 5, 7 do not apply
(Corollary 7.7 below has the details). The basic case is $f=0$, the purely toroidal field
$\mathbf B_0=c\nabla\phi$: this is the limit of weakly non-axisymmetric vacuum stellarators with small rotational transform.
There $W\equiv0$ and $\mathbf u$ is not unique:

**Lemma 7.5.** On a rotation-invariant connected open set, the fields $\mathbf u$ with $\operatorname{div}\mathbf u=0$,
$[\mathbf u,\nabla\phi]=0$, $\mathbf u\cdot\nabla\phi=1$ are exactly $\mathbf u=\partial_\phi+b(R)\,\partial_z$ with an arbitrary function $b$
($\partial_\phi=R\,e_\phi$). They are Killing iff $b$ is constant, and $\mathbf u\parallel\nabla\phi$ on a circle $R=R_0$ iff $b(R_0)=0$.

*Proof.* In the coordinate basis $(\partial_R,\partial_\phi,\partial_z)$, $\nabla\phi=R^{-2}\partial_\phi$ and $u^\phi=1$;
$[\mathbf u,R^{-2}\partial_\phi]=(-R^{-2}\partial_\phi u^R,\,-2R^{-3}u^R,\,-R^{-2}\partial_\phi u^z)$, so $u^R=0$, $u^z=b(R,z)$, and
$\operatorname{div}\mathbf u=\partial_zb=0$. $\square$

(These are the pairs with $W\equiv0$ mentioned in the brief: non-Killing, but without flux surfaces.)

**Theorem 8.** Let $D$ be a simply connected domain in the half plane $\{(R,z):R>0\}$, $N=\{(R,\phi,z):(R,z)\in D\}$
the corresponding solid torus in $\mathbb R^3$, and $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$, $|\varepsilon|<\varepsilon_0$, a family of pairs satisfying
items 1–2 of the brief on $N$, real-analytic in $(x,\varepsilon)$, with
$$\mathbf B_0=c\,\nabla\phi\ \ (c\ne0),\qquad \mathbf u_0\parallel\mathbf B_0\ \text{ at one point of }N.$$
Then there is an analytic family $V_\varepsilon$ of Killing fields of $\mathbb R^3$ with $V_0=\partial_\phi$ and
$L_{V_\varepsilon}\mathbf B_\varepsilon=0$ on $N$ for all small $\varepsilon$: every $\mathbf B_\varepsilon$ is axisymmetric or helically symmetric. On
the set where $W_\varepsilon\ne0$, $\mathbf u_\varepsilon$ is a constant multiple of $V_\varepsilon$, hence Killing. Consequently
**no $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$ with $\varepsilon$ small is a pair as in (N) (or (N$_\sigma$)) with axis in $N$**: there is no
analytic family of counterexamples to (N) that starts at the purely toroidal field.

(The hypothesis on $\mathbf u_0$ holds if $\mathbf u_{\varepsilon_j}\parallel\mathbf B_{\varepsilon_j}$ on closed curves $\Gamma_{\varepsilon_j}\subset N$ that converge to a
circle in $N$ for some sequence $\varepsilon_j\to0$; e.g. the axes of pairs as in (N). Without it the conclusion $V_0=\partial_\phi$
fails: the helically symmetric fields $\phi+\varepsilon f(R,z-b_0\phi)$, $f$ of period $2\pi b_0$ in the second argument, with the
screw field $\mathbf u=\partial_\phi+b_0\partial_z$.)

*Proof.* Scale so that $c=1$ and, replacing $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$ by $(\lambda_\varepsilon\mathbf B_\varepsilon,\lambda_\varepsilon^{-1}\mathbf u_\varepsilon)$ with an
analytic $\lambda_\varepsilon$, that the circulation of $\mathbf B_\varepsilon$ around $N$ is $2\pi$. Then
$\mathbf B_\varepsilon=\nabla(\phi+\sum_{j\ge1}\varepsilon^j\chi_j)$, $\mathbf u_\varepsilon=\sum_{j\ge0}\varepsilon^j\mathbf u_j$ with $\chi_j$ single-valued harmonic
functions and $\mathbf u_j$ analytic vector fields on $N$; by Lemma 7.5, $\mathbf u_0=\partial_\phi+b(R)\partial_z$ with $b$ analytic
and $b(R_0)=0$ for some $R_0$. Everything is expanded in Fourier modes $e^{in\phi}$, vector fields in the basis
$(\partial_R,\partial_\phi,\partial_z)$; "axisymmetric" means: only the mode $n=0$. On functions of mode $n$,
$\mathbf u_0$ acts as $\mathcal D:=in+b(R)\partial_z$.

*Step 1 (exact relations).* Items 1–2 give $\mathbf u(F)=0$ and $\mathbf u(G)=0$ for $F=|\mathbf B|^2$, $G=\mathbf B(F)$
(because $(L_{\mathbf u}g)(\mathbf B,\cdot)=L_{\mathbf u}d\chi-(L_{\mathbf u}\mathbf B)^\flat=d(\mathbf u\cdot\mathbf B)=0$). For the toroidal field
$F_0=R^{-2}$ and $G_0=0$.

*Step 2 (one order).* Suppose that $\chi_j$ and $\mathbf u_j$ are axisymmetric for $1\le j<k$ (no assumption if $k=1$). In the
relations of order $\varepsilon^k$ all products of terms of orders strictly between 0 and $k$ are axisymmetric. So for
$n\ne0$ the modes $\chi_k^n$, $\mathbf u_k^n$ satisfy the equations linearised at $(\phi,\mathbf u_0)$:
$$F_k^n=\frac{2in}{R^2}\chi_k^n,\qquad G_k^n=\nabla\phi\cdot\nabla F_k^n+\nabla\chi_k^n\cdot\nabla F_0
=-\frac2{R^3}\,\eta,\qquad \eta:=\partial_R\chi_k^n+\frac{n^2}R\chi_k^n ,$$
and, from $\mathbf u(G)=0$ at order $k$ (where $\mathbf u_k(G_0)=0$): $\ \mathcal D\eta=in\,\eta+b(R)\,\partial_z\eta=0$.
*Claim: $\eta=0$.* If $b\equiv0$ this is clear. Otherwise $R_0$ is an isolated zero of $b$; for $R\ne R_0$ near $R_0$,
$\partial_z^m\eta=(-in/b(R))^m\eta$, and since $\partial_z^m\eta$ is bounded near $(R_0,z)$,
$|\eta(R,z)|\le C_m|b(R)|^m$ for every $m$: $\eta(\cdot,z)$ vanishes to infinite order at $R_0$, so $\eta=0$ near the circle
$R=R_0$ and then on $D$, by analyticity.
Hence locally $\chi_k^n=c_n(z)R^{-n^2}$, and $\Delta(\chi_k^ne^{in\phi})=0$ reads $c_n''+n^2(n^2-1)R^{-2}c_n=0$ for all $R$ in
an interval; so (on $D$, by analyticity)
$$\chi_k^n=0\ \ (|n|\ge2),\qquad \chi_k^{\pm1}=(\alpha_\pm+\beta_\pm z)/R .$$
The real functions $R^{-1}\cos\phi,\ R^{-1}\sin\phi,\ zR^{-1}\cos\phi,\ zR^{-1}\sin\phi$ are $V\phi$ for the Killing fields
$V=\partial_y,\ -\partial_x,\ -(y\partial_z-z\partial_y),\ -(z\partial_x-x\partial_z)$. So the non-axisymmetric part of $\chi_k$ is $V_k\phi$ for a
unique $V_k$ in the span $\mathfrak m$ of these four fields. (Up to here this is the first-order computation of Plunk and
Helander, J. Plasma Phys. 84 (2018), eqs. (34), (82), (83), who work with the weak form of quasi-axisymmetry; in the
present strong form one also has to deal with $b$.)

*Step 3 (removing the rigid motion).* Apply the formal isometry $\exp(-\varepsilon^kL_{V_k})$ to the family (Lie series on the
formal power series in $\varepsilon$; the coefficients remain analytic on $N$ and the relations of items 1–2 are preserved
because $V_k$ is Killing). Orders $<k$ are unchanged and $\chi_k$ becomes $\chi_k-V_k\phi$, which is axisymmetric. Then
$\mathbf u_k$ is axisymmetric as well: for $n\ne0$, $\mathbf u\cdot\mathbf B=1$ gives $u_k^{\phi,n}=-\mathcal D\chi_k^n=0$; $\mathbf u(F)=0$
gives $-2R^{-3}u_k^{R,n}=-\mathcal DF_k^n=0$; and the $z$-component of $[\mathbf u,\mathbf B]=0$ gives
$-inR^{-2}u_k^{z,n}=-(\mathcal D\partial_z\chi_k^n-b'\partial_R\chi_k^n)=0$.

*Step 4 (induction).* By Steps 2–3 for $k=1,2,\dots$: with $U_k:=\exp(-\varepsilon^kL_{V_k})\cdots\exp(-\varepsilon L_{V_1})$, the formal field
$U_k\mathbf B_\varepsilon$ is axisymmetric modulo $\varepsilon^{k+1}$. Hence $\hat V:=\lim_kU_k^{-1}\partial_\phi\in\mathfrak{se}(3)[[\varepsilon]]$ (the limit exists
coefficientwise) satisfies $L_{\hat V}\mathbf B_\varepsilon=0$ as a formal power series, and $\hat V(0)=\partial_\phi$.

*Step 5 (convergence).* For $V\in\mathfrak{se}(3)\cong\mathbb R^6$ the condition $L_V\mathbf B_\varepsilon=0$ on $N$ is the vanishing of all
Taylor coefficients at one point: countably many linear equations $a_i(\varepsilon)\cdot V=0$ with $a_i\in\mathbb R\{\varepsilon\}^6$
(convergent on a common disc). The module generated by the $a_i$ is finitely generated, and by the Smith normal form
over the discrete valuation ring $\mathbb R\{\varepsilon\}$ the formal solutions of a finite linear system are the
$\mathbb R[[\varepsilon]]$-span of finitely many convergent solutions $q_1(\varepsilon),\dots,q_d(\varepsilon)$ whose values at $\varepsilon=0$ are linearly
independent. As $\hat V$ is a formal solution, $\partial_\phi=\sum c_iq_i(0)$ with constants $c_i$, and
$V_\varepsilon:=\sum c_iq_i(\varepsilon)$ is the required family.

*Step 6 ($\mathbf u$).* $V_\varepsilon$ is Killing and preserves $\mathbf B_\varepsilon$, so $V_\varepsilon(F)=V_\varepsilon(G)=0$ and
$d(V_\varepsilon\cdot\mathbf B_\varepsilon)=L_{V_\varepsilon}\mathbf B_\varepsilon^\flat=0$: $V_\varepsilon\cdot\mathbf B_\varepsilon=:\gamma_\varepsilon$ is constant. Where $W_\varepsilon\ne0$, both
$V_\varepsilon$ and $\mathbf u_\varepsilon$ are multiples of $\nabla F\times\nabla G\neq0$, so $V_\varepsilon=\gamma_\varepsilon\mathbf u_\varepsilon$ there (and
$\gamma_\varepsilon\ne0$, since a Killing field does not vanish on an open set). A pair as in (N) is a QS germ along its
axis ($W\ne0$), so its $\mathbf u$ would be Killing near the axis, which is excluded by the Killing case of the brief
(Corollary 3.1). $\square$

**Remarks.** (1) *What is new and what is not.* The first-order statement is due to Plunk and Helander (formal
expansion). Theorem 8 adds: all orders (the induction works because all lower-order terms are axisymmetric, so that
the non-axisymmetric modes of each order see the *same* linear operator), the treatment of the non-unique $\mathbf u_0$,
and convergence. It is a statement about analytic families; it is not a neighbourhood theorem. A sequence of pairs as
in (N) converging to the toroidal field is excluded only if the argument can be made quantitative, which I did not
do (high Fourier modes $R^{\pm n}e^{in\phi}$ concentrate at the boundary of $N$ and escape a simple compactness argument).
(2) *Closedness is essential here.* The argument uses that the fields are single-valued around the whole torus
(the Fourier modes; on a sector $\phi\in I$ the equation $\mathcal D\eta=0$ has the analytic solutions
$\eta=\hat\eta(R,z-b(R)\phi)$), and with a translation as holonomy the helically symmetric fields are counterexamples.
This is in contrast to Theorems 5–7, which are local on the axis.
(3) *A reformulation of first-order deformations at any Killing pair.* Let $(\mathbf B_0,\mathbf u_0)$ be a Killing pair
with $W_0\not\equiv0$ and let $(\mathbf B_1,\mathbf u_1)$ solve the linearised items 1–2 with $L_{\mathbf u_0}=i\lambda\ne0$ on it (a Fourier mode
along the symmetry). Then $\Xi:=-\mathbf u_1/(i\lambda)$ satisfies
$$\operatorname{div}\Xi=0,\qquad(\operatorname{sym}\nabla\Xi)\,\mathbf B_0=0,\qquad \mathbf B_1=L_\Xi\mathbf B_0=\nabla(\Xi\cdot\mathbf B_0),$$
and conversely every such $\Xi$ gives a first-order deformation: *to first order, a non-symmetric quasisymmetric
deformation is the transport of $\mathbf B_0$ by a volume-preserving vector field whose strain annihilates $\mathbf B_0$*; it is
trivial iff $\Xi$ is Killing (modulo fields commuting with $\mathbf B_0$). (Proof: the linearised equations are
$i\lambda\mathbf B_1+[\mathbf u_1,\mathbf B_0]=0$, $\operatorname{div}\mathbf u_1=0$, $i\lambda\chi_1+\mathbf u_1\cdot\mathbf B_0=0$; and
$\nabla(\Xi\cdot\mathbf B_0)=L_\Xi\mathbf B_0^\flat=2(\operatorname{sym}\nabla\Xi)\mathbf B_0+(L_\Xi\mathbf B_0)^\flat$.) For $\mathbf B_0=\nabla\phi$ and mode
$n$ these four equations give $\Xi^\phi=c(z)R^{-n^2}$, $c''=0=(n^2-1)c$ directly. (The extra deformation of Lemma 7.2 is
not of this type: it is affine in $s$ in the co-rotating frame, i.e. it belongs to a Jordan block of $L_{\mathbf u_0}$ at
$\lambda=0$, and $L_{\mathbf u_0}$ of it is a variation inside the Killing family.)
(4) *The other axisymmetric fields that a closed elliptic axis can approach* ($f=O(\text{dist}^3)$, $f\ne0$) are
treated in Proposition 7.6 and Theorem 8′ below.
(5) *Smooth families.* Steps 1–4 use only the Taylor expansion at $\varepsilon=0$. So for a family that is only
$C^\infty$ in $\varepsilon$ the conclusion is: there is a formal family of rigid motions after which the non-axisymmetric part
of $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$ vanishes to infinite order at $\varepsilon=0$.
(6) *The hypothesis on $\mathbf u_\varepsilon$.* In Theorem 8 analyticity of $\mathbf u_\varepsilon$ at $\varepsilon=0$ is an assumption;
Theorem 8″ below replaces it, for pairs as in (N), by a non-collapse condition. Background: if only $\mathbf B_\varepsilon$ is
analytic and $W_\varepsilon\not\equiv0$ for $\varepsilon\ne0$, then $\mathbf u_\varepsilon=\nabla F\times\nabla G/W$ is meromorphic in $\varepsilon$ and may
have a pole: $\mathbf u_\varepsilon=\varepsilon^{-m}(c(R)\partial_z+O(\varepsilon))$ (the leading term is found as in Lemma 7.5). Example:
the translation-symmetric fields $\phi+\varepsilon(g(x,y)+bz)$ with $\mathbf u=(\varepsilon b)^{-1}\partial_z$. In this case the first-order
equations admit the $z$-independent multipoles $(\alpha R^{|n|}+\beta R^{-|n|})e^{in\phi}$, and I did not analyse the higher
orders. For pairs as in (N) a pole means that the orbits of $\mathbf u_\varepsilon$, which are closed with period tending to
$2\pi c$, move vertically with speed of order $\varepsilon^{-m}$ wherever $c(R)\ne0$ and the expansion is valid, although they
stay on flux tori inside $N$; Theorem 8″ makes this precise (a pole cannot occur if the tubes contain a fixed open
set; the point is that the leading coefficient of $W_\varepsilon$ is constant along the limiting orbits, so that these do
not run into its zero set). Heuristically a pole forces the
flux tubes to have radial thickness $O(\varepsilon)$ around a zero of $c$: the regime in which the distance from the axis is
comparable to the size of the perturbation, between the fixed-tube regime of Theorems 8, 8′ and the near-axis
regime of Sections 4–7. (If $G_\varepsilon=\varepsilon^kG_k+\dots$ with $G_k\not\equiv0$, then $W_\varepsilon=2\varepsilon^kR^{-4}\partial_zG_k+\dots$ and
$\nabla F\times\nabla G=-2\varepsilon^kR^{-3}(R^{-1}\partial_\phi G_k\,e_z-\partial_zG_k\,e_\phi)+\dots$: there is no pole if $\partial_zG_k\not\equiv0$, and
then $b=-\partial_\phi G_k/\partial_zG_k$; there is a pole if $G_k$ depends on $\phi$ but not on $z$.) The hypothesis that the pair is defined and analytic on the fixed
solid torus $N$ also contains the requirement that $\nabla F\times\nabla G/W$ stays regular on the zero set of $W_\varepsilon$,
which passes near $\Gamma_0$ for small $\varepsilon$ (because $W_0=0$ on $\Gamma_0$): the theorems say nothing about families whose
region of quasisymmetry shrinks to the axis as $\varepsilon\to0$. If only $\mathbf B_\varepsilon$ is given, analytic in $\varepsilon$, and
$\mathbf B_{\varepsilon_j}$ belongs to a pair for a sequence $\varepsilon_j\to0$, then $dF\wedge dG\wedge dH=0$ and
$dF\wedge dG\wedge dW=0$ for all $\varepsilon$ (their Taylor coefficients are analytic in $\varepsilon$), so $\mathbf u_\varepsilon$ exists for all
$\varepsilon$ where $W_\varepsilon\ne0$; what has to be assumed is its regularity.

**Theorem 8″ (toroidal field: hypotheses on $\mathbf B_\varepsilon$ only).** Let $N$ be as in Theorem 8 and let $\mathbf B_\varepsilon$,
$|\varepsilon|<\varepsilon_0$, be a family of vacuum fields on $N$ ($\operatorname{curl}\mathbf B_\varepsilon=0$, $\operatorname{div}\mathbf B_\varepsilon=0$), real-analytic in
$(x,\varepsilon)$, with $\mathbf B_0=c\nabla\phi$, $c\ne0$. Then there is **no** sequence $\varepsilon_j\to0$ with the following property:
$\mathbf B_{\varepsilon_j}$ belongs to a pair $(\mathbf B_{\varepsilon_j},\mathbf u_j)$ as in (N) whose coordinate tube $\Omega_j$ (the tube around the axis on
which $(\chi,F,G)$ are coordinates, BRIEF item 2; it is filled by closed orbits of $\mathbf u_j$, all of period equal to the
circulation of $\mathbf B_{\varepsilon_j}$) satisfies
$$U\subset\Omega_j\subset N'\qquad\text{for a fixed non-empty open set }U\text{ and a fixed compact set }N'\subset N .$$
(So neither analyticity of $\mathbf u$ in $\varepsilon$ nor a limit of $\mathbf u_j$ is assumed; what is assumed is that the region of
quasisymmetry does not collapse.)

*Proof.* Suppose there is such a sequence; scale $c=1$.
(1) $\Phi_\varepsilon=\det(\nabla F,\nabla G,\nabla H)$ and $\Psi_\varepsilon=\det(\nabla F,\nabla G,\nabla W)$ are analytic in $(x,\varepsilon)$. On $\Omega_j$,
$\mathbf u_j$ annihilates $F,G,H,W$ and $\mathbf u_j\ne0$, so $\Phi_{\varepsilon_j}=\Psi_{\varepsilon_j}=0$ on $U$. For $x\in U$ the analytic functions
$\varepsilon\mapsto\Phi_\varepsilon(x),\Psi_\varepsilon(x)$ have zeros accumulating at 0; hence $\Phi\equiv\Psi\equiv0$ on $U$ and then on $N$, for all $\varepsilon$.
(2) $W\not\equiv0$ because $W_{\varepsilon_j}\ne0$ on $\Omega_j$. Write $W_\varepsilon=\varepsilon^m(W_*+O(\varepsilon))$ with $W_*\not\equiv0$,
$\Sigma=\{W_*=0\}$, and put $\mathbf u_\varepsilon:=\nabla F\times\nabla G/W$ where $W_\varepsilon\ne0$. There $\mathbf u(F)=\mathbf u(G)=0$,
$\mathbf u\cdot\mathbf B=1$, and by (1) $\mathbf u(H)=\mathbf u(W)=0$; so $[\mathbf u,\mathbf B]$ annihilates the coordinates $\chi,F,G$ and
$\operatorname{div}\mathbf u=-\mathbf u(W)/W=0$: $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$ satisfies items 1–2 on $\{W_\varepsilon\ne0\}$, and $\mathbf u_{\varepsilon_j}=\mathbf u_j$ on $\Omega_j$.
On $N\setminus\Sigma$: $\mathbf u_\varepsilon=\varepsilon^{-p}(\mathbf v_0+\varepsilon\mathbf v_1+\dots)$ with $\mathbf v_i$ analytic on $N\setminus\Sigma$,
$\mathbf v_0=\mathbf N_*/W_*\not\equiv0$ ($\mathbf N_*$ the leading coefficient of $\nabla F\times\nabla G$), uniformly on compact subsets;
$p\ge0$ because $\mathbf u\cdot\mathbf B=1$. The lowest order of $\mathbf u(W)=0$ is $\mathbf v_0(W_*)=0$.
(3) *No pole.* Let $p\ge1$. The lowest orders of items 2 are $\mathbf v_0\cdot\nabla\phi=0$, $[\mathbf v_0,\nabla\phi]=0$,
$\operatorname{div}\mathbf v_0=0$, so $\mathbf v_0=c_0(R)\partial_z$ locally (as in Lemma 7.5). Take $x\in U\setminus\Sigma$ with
$\mathbf v_0(x)\ne0$. Along the vertical line through $x$, $c_0$ and $W_*$ are constant, so the line stays in $N\setminus\Sigma$
until it leaves $N$; in particular it leaves $N'$. The orbit of $\mathbf u_{\varepsilon_j}$ through $x$, in the time $\varepsilon_j^{-p}t$, is an
integral curve of $\mathbf v_0+O(\varepsilon_j)$ and converges to this line on compact parameter intervals; so it leaves $N'$
for large $j$. But it lies in $\Omega_j\subset N'$.
(4) *$\mathbf u_0=\partial_\phi$.* So $p=0$, and $\mathbf u_0:=\mathbf v_0$ satisfies items 2 for $\nabla\phi$ on $N\setminus\Sigma$: locally
$\mathbf u_0=\partial_\phi+b(R)\partial_z$, and $\mathbf u_0(W_*)=0$. For $x\in U\setminus\Sigma$ the orbit of $\mathbf u_0$ is the helix
$(R,\phi+t,z+b\,t)$; it stays in $N\setminus\Sigma$ while it is in $N$ (again $b$ and $W_*$ are constant along it). The orbits
of $\mathbf u_{\varepsilon_j}$ through $x$ are closed, with periods $P_j\to2\pi$ (the circulation), lie in $N'$, and converge to the
helix uniformly on compact time intervals in which the helix stays in $N$. If $b(R(x))\ne0$, either the helix
leaves $N'$ before the time $2\pi+1$, or its point at time $2\pi$ differs from $x$ by $2\pi b\,e_z$; both contradict
the convergence. So $b=0$ on $U\setminus\Sigma$, i.e. $\mathbf N_*=W_*\partial_\phi$ on an open set and hence on $N$:
$\mathbf u_0=\partial_\phi$ on $N\setminus\Sigma$, and $\partial_\phi W_*=0$, so $\Sigma$ is rotation-invariant.
(5) Now Steps 2–6 of the proof of Theorem 8 apply with $b=0$ on the rotation-invariant open dense set $N\setminus\Sigma$:
the $\chi_k$, $F_k$, $G_k$ are analytic on $N$ and the $\mathbf u_k$ on $N\setminus\Sigma$; in Step 2 the relation $in\,G_k^n=0$ holds
on $N\setminus\Sigma$, hence on $N$; Step 3 is used on $N\setminus\Sigma$; Steps 4–5 involve only $\mathbf B_\varepsilon$. So for small $\varepsilon$ there is
a Killing field $V_\varepsilon$ with $L_{V_\varepsilon}\mathbf B_\varepsilon=0$, and by Step 6 $\mathbf u_j$ is Killing on $\Omega_j$ for large $j$,
which is impossible for a pair as in (N). $\square$

(For the fields $c\nabla(\phi+f)$, $f\ne0$, of Theorem 8′ the same reduction gives $\mathbf u_\varepsilon$ analytic at $\varepsilon=0$ only
outside $\{W_0=0\}$, a set that contains $\Gamma_0$, while Proposition 7.6 is applied at $\Gamma_0$; there I keep the hypothesis
that the pair is analytic on $N$.)

### 7e.2 The degenerate axisymmetric fields: $\chi_0=\phi+f$, $f=O(\text{dist}^3)$

Units: the circle is $\Gamma_0=\{R=1,z=0\}$ and $\mathbf B_0=\nabla(\phi+f)$; $x=R-1$. An axisymmetric harmonic function with
$\nabla f=0$, $\nabla\nabla f=0$ on $\Gamma_0$ has the Taylor expansion (solve $(1+x)(f_{xx}+f_{zz})+f_x=0$ degree by degree)
$$f=\alpha(x^3-3xz^2)+\beta(3x^2z-z^3)-\tfrac32\alpha x^2z^2-\beta xz^3+\tfrac12\alpha z^4+\gamma(x^4-6x^2z^2+z^4)+\delta(4x^3z-4xz^3)+O(5),$$
with arbitrary real $\alpha,\beta,\gamma,\delta$ (a hexapole-type and an octupole-type poloidal field around the circle). If
$f\not\equiv$ const, then $W_0\not\equiv0$ (its leading part is $-4f_{Rz}$), so $\mathbf u_0=\partial_\phi$ is the only field with
items 2. By Remark (3) a first-order deformation in the mode $n\neq0$ is a field $\Xi=(A,P,Z)(x,z)\,e^{in\phi}$ (components
in the basis $\partial_R,\partial_\phi,\partial_z$) with $\operatorname{div}\Xi=0$, $[\Xi,\mathbf B_0]=\nabla(\Xi\cdot\mathbf B_0)$, i.e.
$$\begin{aligned}
&R^3(f_xP_x+f_zP_z)+2inRP+2A+inR(Af_x+Zf_z)=0,\qquad &&A+RA_x+inRP+RZ_z=0,\\
&R^2(2f_xA_x+f_zA_z+f_zZ_x)+inA+R^2P_x=0,\qquad &&R^2(f_xZ_x+2f_zZ_z+f_xA_z)+inZ+R^2P_z=0 .
\end{aligned}\tag{$\Xi$}$$
(The rigid motion $\partial_x$ gives $(A,P,Z)=(\tfrac12,\tfrac i{2R},0)$, $n=1$, which solves ($\Xi$) for every $f$.)

**Proposition 7.6 (linearised rigidity at the degenerate axisymmetric fields).** Let $f$ be as above (any
$\alpha,\beta,\gamma,\delta$ and any terms of higher degree) and $n\in\mathbb Z\setminus\{0\}$. Consider formal power series solutions
$(A,P,Z)$ of ($\Xi$) in $(x,z)$, and put $c_0=P(0,0)$, $c_1=\partial_zP(0,0)$.

(a) A formal solution is determined by $(c_0,c_1)$, and a formal solution with $c_0=c_1=0$ vanishes.

(b) For $n=\pm1$ the formal solutions are exactly the rigid motions (the modes $\pm1$ of the four Killing fields of
Theorem 8, Step 2).

(c) **For $|n|\ge2$ the only formal solution is $0$.**

*Proof.* (a) Let all coefficients of degree $<d$ of $(A,P,Z)$ vanish, $d\ge2$. As $f_x,f_z=O(2)$, the parts of degree
$d$, $d-1$, $d-1$ of the first, third and fourth equation of ($\Xi$) are $2inP_d+2A_d=0$, $\partial_xP_d=0$,
$\partial_zP_d=0$; so $P_d=A_d=0$. Then the second equation in degree $d-1$ gives $\partial_zZ_d=0$, $Z_d=e\,x^d$, and
the fourth and third in degree $d$ give $\partial_zP_{d+1}=-in\,e\,x^d$, $\partial_xP_{d+1}=0$, hence $e=0$. So a solution whose
coefficients of degree $\le1$ vanish is zero. That these twelve coefficients are linear functions of $(c_0,c_1)$
follows from the elimination described next.

*Degree 4.* Gaussian elimination in the equations of degree $\le3$ for the coefficients of degree $\le4$, over the ring
$\mathbb Q[i,n,n^{-1},\alpha,\beta,\gamma,\delta]$ and pivoting only on units (`python3 code/multipole_sym.py`, exact, 0.1 s; 37 pivots),
leaves three linear equations for $(c_0,c_1)$. The first is
$(n^2-1)\big[(24i\alpha n-2n^2)c_0-24i\beta n^{-1}c_1\big]=0$ (it agrees with a computation by hand to first order in $f$), and
the $2\times2$ minors formed with the second and with the third are $(n^2-1)^2X_n$ and $(n^2-1)^2Y_n$,
$$\begin{aligned}
X_n&=2n^4-1152(\alpha\gamma+\beta\delta)-432\alpha^2(2n^2+1)-288\beta^2(3n^2+1)
-i\Big[\tfrac{1728}{n}\alpha(\alpha^2+\beta^2)+48\alpha n(2n^2+1)+96\gamma n\Big],\\
Y_n&=-144\alpha\beta+1152(\alpha\delta-\beta\gamma)+i\Big[\tfrac{5184}{n}\beta(\alpha^2+\beta^2)+24\beta n(2n^2+5)+96\delta n\Big].
\end{aligned}$$
(The terms of degree $\ge5$ of $f$ do not enter.) For $n=\pm1$ all three equations vanish identically; the possible
$(c_0,c_1)$ form a 2-dimensional space, which the rigid motions fill (translation: $c_0\ne0=c_1$; tilt: $c_1\ne0$):
this is (b). For $|n|\ge2$, if $(X_n,Y_n)\ne(0,0)$ the three equations have rank 2, so $c_0=c_1=0$ and (c) holds by (a).

*The exceptional set.* Suppose $X_n=Y_n=0$. The imaginary parts give
$\gamma=-\alpha[18\rho n^{-2}+\tfrac12(2n^2+1)]$, $\delta=-\beta[54\rho n^{-2}+\tfrac14(2n^2+5)]$ with $\rho=\alpha^2+\beta^2$, and then (identities
asserted by the same program)
$$Y_n=\alpha\beta\big[576n^2-1008-41472\rho n^{-2}\big],\qquad \alpha X_n=\alpha\,\mathcal P-\beta Y_n,\qquad
\mathcal P:=2n^4+20736\rho^2n^{-2}+144\rho(2n^2+1)>0 .$$
So $\alpha\ne0$ is impossible, and for $\alpha=0$: $\gamma=0$ and $X_n=q_n(\beta^2)$ with
$q_n(t)=62208\,t^2n^{-2}-288(n^2-4)\,t+2n^4$. Thus
$$X_n=Y_n=0\iff\alpha=\gamma=0,\quad\delta=-\beta\big[54\beta^2n^{-2}+\tfrac14(2n^2+5)\big],\quad q_n(\beta^2)=0 ,$$
which happens only for $|n|\ge4$ ($(n^2-4)^2\ge6n^2$), at two values of $\beta^2$ for each $n$ (the smallest is
$\beta^2\approx0.1878$ for $n=4$). There the three equations have rank 1, with kernel spanned by
$(c_0,c_1)=(12i\beta,-n^3)$.

*Degree 5 on the exceptional set.* For $\alpha=\gamma=0$ and an arbitrary quintic part of $f$ (two more free coefficients
$\epsilon_5,\epsilon_5'$ of $\operatorname{Im}(x+iz)^5$, $\operatorname{Re}(x+iz)^5$), the same elimination in the equations of degree $\le4$
(`python3 code/multipole_sym5.py`, exact, 0.2 s; 54 pivots) leaves six linear equations for $(c_0,c_1)$, the first
three being those of degree 4. The sum of the fourth and the sixth, evaluated on $(12i\beta,-n^3)$, does not contain
$\epsilon_5,\epsilon_5'$; on the exceptional set it equals $i\beta\,(T_0+T_1\beta^2+T_2\beta^4)$ with polynomials $T_j(n)$, i.e.
$i\beta\,(\mathsf A(n)+\mathsf B(n)\beta^2)$ modulo $q_n(\beta^2)$, and it vanishes at a root of $q_n$ only if the resultant
$62208\mathsf A^2n^{-2}+288(n^2-4)\mathsf A\mathsf B+2n^4\mathsf B^2$ vanishes. This resultant is a polynomial of degree 12 in $n$ whose
real roots have modulus $\le428$ (Cauchy bound), and it is not zero for the integers $4\le n\le428$ (exact
evaluation). As $\beta\ne0$ on the exceptional set, the six equations have rank 2 there, for every $n\ge4$ and all
$\epsilon_5,\epsilon_5'$. The mode $-n$ is the complex conjugate of the mode $n$. This proves (c). $\square$

(Independent checks: `code/multipole_lin.py` solves the truncated system over $\mathbb Q(i)$ for sample values and
truncation degrees up to 6: the space of 1-jets of solutions has dimension 2 for $n=1$ and 0 for $n=2,3,4,7$ from
degree 4 on. At the exceptional points ($n=4,5,7$, two quintic parts) the admissible $(c_0,c_1)$ form numerically a
space of dimension 1 at degree 4 and 0 at degrees 5, 6 (`code/multipole_exc_check.py`, SVD). The
component form ($\Xi$) is checked against Cartesian finite differences in `code/toroidal_check.py`.)

*Explicit sufficient conditions at degree 4* (not needed for the proof): $(X_n,Y_n)\ne(0,0)$ for all $|n|\ge2$ if
$\alpha^2+\beta^2\le\tfrac1{243}$ and $|\alpha\gamma+\beta\delta|<\tfrac1{72}$; or if $\alpha\ne0$; or if $\alpha=0$ and $\beta^2\le\tfrac3{16}$.

**Theorem 8′.** Let $N$ be as in Theorem 8 with $\Gamma_0=\{R=1,z=0\}\subset N$, and let $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$ be a family of
pairs satisfying items 1–2 on $N$, real-analytic in $(x,\varepsilon)$, with $\mathbf B_0=c\nabla(\phi+f)$, where $f\not\equiv$ const is
axisymmetric and harmonic on $N$ with $\nabla f=0$ and $\nabla\nabla f=0$ on $\Gamma_0$. Then the conclusions of Theorem 8 hold:
there is an analytic family of Killing fields $V_\varepsilon$, $V_0=\partial_\phi$, with $L_{V_\varepsilon}\mathbf B_\varepsilon=0$; $\mathbf u_\varepsilon$ is Killing
where $W_\varepsilon\ne0$; no $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$ with small $\varepsilon$ is a pair as in (N) with axis in $N$.

*Proof.* Scale $c=1$; $\mathbf u_0=\partial_\phi$. As in the proof of Theorem 8, with Step 2 replaced by: if $\chi_j,\mathbf u_j$ are
axisymmetric for $0<j<k$, then for $n\ne0$ the modes of order $k$ satisfy the linearised equations at
$(\mathbf B_0,\mathbf u_0)$, i.e. $\Xi:=-\mathbf u_k^n e^{in\phi}/(in)$ solves ($\Xi$) and $\chi_k^ne^{in\phi}=\Xi\cdot\mathbf B_0$ (Remark (3)). The Taylor
series of $\Xi$ at $\Gamma_0$ is a formal solution, so by Proposition 7.6 and analyticity $\Xi=0$ for $|n|\ge2$, and for
$n=\pm1$ it is the mode of a Killing field $V_k\in\mathfrak m$; then the non-axisymmetric part of $\chi_k$ is $V_k\chi_0$.
Steps 3–6 are unchanged. $\square$

**Corollary 7.7 ((N) near axisymmetric vacuum fields, to all orders of perturbation theory).** Let
$(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$, $|\varepsilon|<\varepsilon_0$, be a family of pairs satisfying items 1–2 on a solid torus $N$ as in Theorem 8,
real-analytic in $(x,\varepsilon)$, such that $\mathbf B_0$ is axisymmetric (about the axis of $N$). Then there is no sequence
$\varepsilon_j\to0$ for which $(\mathbf B_{\varepsilon_j},\mathbf u_{\varepsilon_j})$ is a pair as in (N) (or (N$_\sigma$)) whose axis $\Gamma_j\subset N$ converges to a closed
curve $\Gamma_0\subset N$. **In short: no analytic family of counterexamples to (N) starts at an axisymmetric vacuum field.**

*Proof.* Suppose there is such a sequence. $\mathbf B_0=\nabla\chi_0$ and $\nabla(\partial_\phi\chi_0)=L_{\partial_\phi}\mathbf B_0=0$, so
$\chi_0=c\phi+f_0(R,z)$. The axes $\Gamma_j$ are closed field lines of $\mathbf B_{\varepsilon_j}$; so $\Gamma_0$ is a closed field line of
$\mathbf B_0$, the convergence holds with all derivatives, $\mathbf u_0\parallel\mathbf B_0$ on $\Gamma_0$, and $c\ne0$ (the circulation of
$\mathbf B_0$ along $\Gamma_0$ is not zero); write $\chi_0=c(\phi+f)$. If $f$ is constant, all field lines are circles and
Theorem 8 gives a contradiction. Otherwise $\mathbf u_0=\partial_\phi/c$, so $\Gamma_0$ is an orbit of $\partial_\phi$, a circle
about the symmetry axis, and $\nabla f=0$ on $\Gamma_0$; choose units with $\Gamma_0=\{R=1,z=0\}$. The data $K,Q,g=K'+2\bar KQ$
and $h_F=(g'+2\bar gQ)/K<0$ of the pairs at $\varepsilon_j$ converge; in the limit $K$ and $Q$ are constant (in the frame
$e_R,e_z$), so $\lim h_F=4|Q|^2\le0$: $Q=0$, i.e. $\nabla\nabla f=0$ on $\Gamma_0$. Now Theorem 8′ gives a contradiction. $\square$

*Remarks.* (i) $f=O(\text{dist}^3)$ means that the limit field has a monkey-saddle (or higher) poloidal flux at the
circle; the purely toroidal field is the only one of these fields without a poloidal field. So the only symmetric
fields that closed elliptic axes can approach are these, and no analytic family reaches them.
(ii) Corollary 7.7 is a statement about analytic families on a fixed solid torus (formal power series in $\varepsilon$
suffice for the formal conclusion, Remark (5)); see Remark (1) for what is missing for a neighbourhood theorem. It
does not contradict the near-axis constructions of approximately quasisymmetric fields, in which the region where
the conditions hold shrinks with $\varepsilon$. Heuristically (hand computation with the leading terms of $\mathcal C_3$, not
checked by machine): if $g=O(\varepsilon^2)$, $W|_\Gamma=O(\varepsilon^2)$ and $\partial_Fw=O(1)$, the leading part of the level-3 equation is
$-2\operatorname{Re}\tilde Q_1'+2\kappa_0^{-2}(\partial_Fw)\operatorname{Im}\tilde Q_1=$ const, which only relates the first-order curvature and
torsion variations of the axis; in an analytic family on a fixed tube $\partial_Fw=O(\varepsilon)$ and the equation forces the
curvature variation to vanish.
(iii) The half-turn symmetry plays no role in these theorems. (The exceptional set of the degree-4 computation
consists of stellarator-symmetric fields; it disappears at degree 5.)
(iv) *Several parameters.* Theorems 8, 8′ and Corollary 7.7 hold with the same proofs for families that are analytic
in finitely many parameters $\varepsilon\in\mathbb R^k$: the induction runs over the total degree in $\varepsilon$ (the homogeneous part
of degree $m$ of the non-axisymmetric modes solves the linearised equations, with coefficients that are polynomials
in $\varepsilon$), and in Step 5 one uses that $\mathbb R[[\varepsilon]]$ is flat over $\mathbb R\{\varepsilon\}$ instead of the Smith normal form. So
inside any finite-dimensional analytic family of pairs on a fixed solid torus, the members close to an axisymmetric
one are symmetric.
(v) *Only the jets along $\Gamma_0$ matter.* The proofs use the fields only through their Taylor expansions in the normal
directions along the circle $\Gamma_0$: Proposition 7.6 is about formal power series, and so is Step 2 of Theorem 8
(for $n\ne0$ and $b(R_0)=0$ the operator $in+b(R)\partial_z$ is invertible on formal power series in $(x,z)$, because
$b\,\partial_z$ does not lower the degree; then $\chi_k^n=c_n(z)R^{-n^2}$ and harmonicity are identities of formal series).
So the solid torus $N$ can be replaced by the formal neighbourhood of $\Gamma_0$: *there is no family of near-axis
expansions (formal in the distance from $\Gamma_0$, with coefficients that are functions on the circle and analytic or
formal in $\varepsilon$) of pairs satisfying 1–2, through an axisymmetric vacuum field, other than symmetric ones.* What cannot
be dropped is the regularity of the coefficients of $\mathbf u_\varepsilon$ at $\varepsilon=0$ (Remark (6)).
(vi) *X-point axes.* For axisymmetric fields $\phi+f$ whose critical circle is a nondegenerate X-point
($f=q_1(x^2-z^2)+2q_2xz+\dots$; these cannot be approached by pairs as in (N)) the same analysis was carried out at
three sample fields: $q_2=0$, where $W=0$ on the circle; $q_1=0$, the up–down symmetric case in which Theorem 5 fails;
and a generic one. Part (a) of Proposition 7.6 holds for these $f$ as well (in its proof the equations of degree $d$ now
give $\partial_xP_{d+1}=-f_z^{(1)}e\,d\,x^{d-1}$, $\partial_zP_{d+1}=-in\,e\,x^d-f_x^{(1)}e\,d\,x^{d-1}$ with the linear parts
$f_x^{(1)},f_z^{(1)}$ of $f_x,f_z$, and the compatibility of these two requires $in=-(d+1)f_{xx}(\Gamma_0)$ unless $e=0$). The
elimination at degree 4, with $n$ as a symbol, leaves 6 linear equations for 5 unknowns ($c_0,c_1$ and the
coefficients of $x,x^2,x^3$ in $Z$); for every integer $|n|\ge2$ one of the $5\times5$ minors is not zero (exact;
`code/xpoint_sym.py`: polynomials of degree $\le16$ in $n$, Cauchy bound and exact evaluation), and for $n=\pm1$ all
minors vanish (rigid motions). `code/xpoint_lin.py` confirms this numerically-exactly for $n=1,2,3$. Hence at these
three fields the only formal first-order deformations are rigid motions, and **Theorem 8′ holds for analytic
families through them** (same proof). In particular the extra first-order deformation of Lemma 7.2 does not survive
periodicity around the circle (it is secular), and at the up–down symmetric X-point field the conclusion holds for
all perturbations in an analytic family, not only for stellarator-symmetric ones as in Theorem 7(d). A proof for
all such $f$ at once, which would give Theorem 8′ for every axisymmetric vacuum field with a critical circle, was
not done (the pivots now depend on $q_1,q_2$).

---

## 7f. Closed axes with small $W$ in the near-axis hierarchy: the scaling (T) near a circle, and the limit for an arbitrary axis (levels 3, 4)

Theorems 8–8″ concern families in which the pair is regular on a fixed tube as $\varepsilon\to0$. The near-axis
hierarchy has no such restriction (it is formal in the distance from the axis). What do levels $\le4$ say about a
closed axis that is $\varepsilon$-close to a circle, when the constants are allowed to be as singular as they can be?

**Results of this section (Theorems 9–13 and their corollaries, in its second half).** Let a family of solutions of
levels $\le4$ along closed axes be given, formal in $\varepsilon$, with $K=k_0+\varepsilon K_1+\dots$ (the axes converge to a circle),
$W|_\Gamma\not\equiv0$, and bounded sextupole and octupole. Then $h_F>0$ for small $\varepsilon\ne0$: the axis is hyperbolic, not elliptic.
(With $g=\varepsilon^p(\gamma_p+\dots)$, $\gamma_p\ne0$: Theorem 9 for $p\le2$, Theorem 9′ for $\operatorname{Im}\gamma_p\ne0$, Theorem 9″ for real $\gamma_p$.)
If moreover $W|_\Gamma\to0$, then $K,g,Q$ are constant along the axis to all orders in $\varepsilon$ (Theorem 10). Without
families: in every finite-dimensional real-analytic family of closed curves, the circle has a neighbourhood that
contains no other axis of a solution of levels $\le4$ with small $W|_\Gamma\ne0$ and bounded sextupole and octupole, and
no axis of a pair as in (N) with bounded sextupole and octupole (Theorem 11, Corollary 11.1); the same holds in an
$H^8$-neighbourhood of the circle for curves whose deviation has bounded frequency content (Theorem 12, an
independent proof by compactness); and for pairs whose field is a bounded vacuum field on a tube of fixed
radius around the axis both restrictions are automatic: **no such pair as in (N) has its axis $H^8$-close to a
circle (Theorem 13).**

*Road map.* The proof uses: the level-2 loop identity for $h_F$ (Proposition 7.8(d), with the total torsion of the
closed curve); the conservation law $J$ to which levels 3 and 4 collapse at leading order (Proposition 7.10); the
level-4 equations with $J$ eliminated, their linearisation at the circle and two polynomial certificates
(Proposition 7.12); the second-order obstruction on the exceptional set (Proposition 7.14); and, for $p>2$, the fact
that $h_F,h_{FF},h_{FFF}$ enter the eliminated equations only through $J$ (Theorem 9′, fact (B)); and, when $g/K$ is
real to leading order, a shear of the coordinates $(F,G)$ (Proposition 7.15, Theorem 9″). Propositions 7.8,
7.9, 7.11, 7.13 are the earlier, more special computations (first two orders; the sub-case $a_G=0$; the direct
form of the second-order obstruction); they are kept because they are independent checks and because 7.8 and 7.9
show why nothing is visible at the first two orders. The order of the text is the order of discovery
(Propositions 7.10–7.13 and Theorem 9: 02:00–02:40; Proposition 7.14, Theorem 9′ and a correction of
Proposition 7.8(d): after 03:00; Proposition 7.15, Theorem 9″, Corollary 9.1 and Theorems 10, 11: after 04:00;
Theorems 12, 13: after 05:00); the
conclusions are collected in Corollary 9.1, Theorems 10–13 and "What this says" at the end of the section.

*Logical dependencies (for a reader who wants the shortest path).* Theorem 13 (pairs with field regular on a
fixed tube) $\Leftarrow$ Theorem 12 (compactness) $\Leftarrow$ the analytic system in bounded variables (proof of Theorem 11,
step (1), from Proposition 7.15), the first-order certificates (Proposition 7.12(b)) and the second-order
obstruction (Proposition 7.14, with $\Phi\ne0$ from Proposition 7.13). This path uses neither formal families nor
Theorems 9–11. The other path: Theorem 11 (finite-dimensional families of curves) $\Leftarrow$ curve selection and
Theorem 10 (formal rigidity) $\Leftarrow$ the steps of Theorems 9′, 9″, which rest on Propositions 7.10, 7.12, 7.14, 7.15.
Every polynomial identity in these propositions is asserted by a program of Section 9.

*Terminology.* A *solution of levels $\le4$ along a closed axis* is: a closed curve in $\mathbb R^3$ of length $L$ with
non-vanishing curvature, given by its function $K=\kappa e^{i\Theta}$, $\Theta'=\tau$ (weight 1: $K(s+L)=e^{i\Theta_L}K(s)$,
$\Theta_L=\oint\tau\,ds$), together with functions $g$ (weight 1), $Q$ (weight 2) and real constants
$h_F,h_{FF},h_{FFF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG}$ such that (L2), $\mathcal C_3=0$, $w_{11}=0$, $e_{03}=0$, $e_{12}=0$ hold and
$\omega_0=\operatorname{Im}(\bar Kg)\ne0$; the sextupole $C$ and the octupole $O$ are then given by Theorem 4.1 and Proposition 5.1. Every QS
germ along a closed axis ($b=1$) defines one. A *family, formal in $\varepsilon$*, is such an object over the ring of formal
power series in $\varepsilon$: $K,g,Q$ are power series with smooth coefficients, the constants are Laurent series, the
equations hold order by order, and so do the closing conditions of the curve (used through: weight-0 quantities
are periodic, and the total torsion of a closed curve at distance $O(\varepsilon^m)$ from a circle is $O(\varepsilon^{2m})$). The
arclength is normalised to a fixed period. "Bounded" means: no negative powers of $\varepsilon$.

*Scaling ansatz (T).* A family, formal in $\varepsilon$, of solutions of levels $\le4$ along closed axes with (frame with
$K_0=k_0$ real)
$$K=k_0+\varepsilon K_1(s)+\dots,\quad Q=\varepsilon Q_1(s)+\dots,\quad g=\varepsilon^2(\gamma+\varepsilon g_3(s)+\dots),\quad \Gamma:=\operatorname{Im}\gamma\ne0,\quad h_F=\varepsilon^4\eta,$$
$$\omega_F=\varepsilon^{-2}a_F,\quad\omega_G=\varepsilon^{-4}a_G,\quad \ell_{FF}=\varepsilon^{-4}b_{FF},\quad\ell_{FG}=\varepsilon^{-6}b_{FG},\quad\ell_{GG}=\varepsilon^{-8}b_{GG},\quad
h_{FF}=O(\varepsilon^2),\quad h_{FFF}=O(1),$$
all rescaled constants being $O(1)$ (with expansions in $\varepsilon$). These are the exponents of a structure that varies
on the scale $\varepsilon^2$ around the axis: $W|_\Gamma=4\operatorname{Im}(\bar Kg)=O(\varepsilon^2)$, and $h=\varepsilon^6\hat h(\hat F,\hat G)$,
$w=\varepsilon^2\hat w(\hat F,\hat G)$ with $\hat F=(F-1)/\varepsilon^2$, $\hat G=G/\varepsilon^4$. (The constants are logarithmic derivatives of $w$
at the axis point $(F,G)=(1,0)$, so they are this large as soon as $w$ has a zero at distance $O(\varepsilon^2)$ from the
axis point in the $(F,G)$-plane. This happens for pairs that are perfectly regular on a fixed tube: see item 4 of
"What this says". For the families of Theorem 8, which start at the purely toroidal field, the products
$\Gamma a_F$, $\Gamma^2a_G$ tend to zero.) $K_1=\kappa_1+ik_0\Theta_1$, $\Theta_1'=\tau_1$: first-order
curvature and torsion of the axis ($k_0>0$). By (L2), $Q_1=-K_1'/(2k_0)$ and $g_3=\bar\gamma K_1/k_0+$ const. Put
$\alpha_0=a_F^2+b_{FF}$, $\alpha_1=a_Fa_G+b_{FG}$, $\alpha_2=a_G^2+b_{GG}$ (the rescaled $w_{FF}/w$, $w_{FG}/w$, $w_{GG}/w$) and $\gamma=\gamma_r+i\Gamma$.

**Proposition 7.8 (levels 3 and 4 at leading order; exact computer algebra, `code/thin_tube.py`).** Under (T):

(a) $\mathcal C_3=\varepsilon\,[\dots]+O(\varepsilon^2)$, $w_{11}=\varepsilon^{-2}[\dots]+\varepsilon^{-1}[\dots]+\dots$, $e_{03},e_{12}=\varepsilon^{-1}[\dots]+\dots$; the
coefficient of $\varepsilon^{-2}$ in $w_{11}$ contains no perturbation and gives the *background relation*
$$\alpha_0k_0^2+2\alpha_1k_0\gamma_r+\alpha_2|\gamma|^2=0 ;$$
all other displayed coefficients are linear in $(K_1,Q_1,g_3)$.

(b) *(dichotomy.)* If $(\alpha_1,\alpha_2)\ne(-a_Fa_G,-a_G^2)$, then $K_1$ is constant: the axis is a circle to first order and
$Q_1=0$. (For a Fourier mode $K_1=Ae^{i\nu s}+Be^{-i\nu s}$, $\nu\ne0$, the leading parts of $e_{12}$ and $\overline{e_{12}}$ are
$\tfrac{2i\nu\Gamma^2}{k_0}[(\alpha_1+a_Fa_G)k_0+(\alpha_2+a_G^2)\gamma]\,\bar B$ and, up to sign, the conjugate expression times $A$.)

(c) If $\alpha_1=-a_Fa_G$ and $\alpha_2=-a_G^2$, i.e. **$(w^2)_{FG}=(w^2)_{GG}=0$ at leading order** ("case II"), then the leading
parts of $w_{11},e_{03},e_{12}$ and of their conjugates are, for every $\nu$, multiples of the leading part of $\mathcal C_3$
(those of $e_{12}$ vanish). So through level 4 the only condition on the first-order axis is the leading part of
$\mathcal C_3=0$:
$$\kappa_1''+\frac{4a_G\Gamma^2}{k_0^2}\,\kappa_1'=\frac{4\Gamma\,(a_Fk_0+a_G\gamma_r)}{k_0}\,\tau_1 ,$$
which leaves one periodic function free (and is compatible with the closing conditions of the curve: if $\kappa_1$ has
no Fourier modes $0,\pm1$, neither has $\tau_1$).

(d) *(ellipticity; by hand from (S4.1).)* Let $\Theta_L=\oint\tau\,ds=\varepsilon^2\theta_2+O(\varepsilon^3)$ be the total torsion (the holonomy of the
parallel frame; $K_1$ is periodic and $K_2=ik_0\theta_2s/L+$ periodic). Then
$$\eta k_0^2=|\gamma|^2+\frac{2\Gamma}{k_0L}\Big[\oint\operatorname{Im}(\bar K_1K_1')\,ds-k_0^2\theta_2\Big],\qquad \oint\operatorname{Im}(\bar K_1K_1')\,ds=2k_0\oint\kappa_1\tau_1ds .$$
For a closed curve $\theta_2$ is determined by $K_1$: $\theta_2=-\tfrac1{k_0}\oint\kappa_1\,\mathcal T\tau_1\,ds$, where $\mathcal T$ multiplies the Fourier mode
$n=\nu/k_0$ by $1/(n^2-1)$; so the bracket is $2k_0\oint\kappa_1\mathcal W\tau_1ds$ with the multiplier $\mathcal W=1+\tfrac12\mathcal T$:
$n\mapsto\tfrac{2n^2-1}{2(n^2-1)}$. So an elliptic axis ($\eta<0$) needs a non-constant $K_1$, hence case II; and in case II,
$\eta k_0^2=|\gamma|^2-\tfrac{k_0}{a_Fk_0+a_G\gamma_r}\,\langle\kappa_1'\,\mathcal W\kappa_1'\rangle$ ($\langle\cdot\rangle$ the mean over the axis; $\langle\kappa_1'\mathcal W\kappa_1'\rangle\ge\langle\kappa_1'^2\rangle$): the
axis is elliptic at this order iff $\langle\kappa_1'\mathcal W\kappa_1'\rangle>|\gamma|^2(a_Fk_0+a_G\gamma_r)/k_0$.
(In the first version of this proposition the term $\theta_2$ was missing: I had taken $K_2$ to be periodic. This changes
the constant in front of the curvature term by the factor $\mathcal W$, not its sign; nothing else in this section used it.)

*Proof.* (a)–(c): the program substitutes (T) into the exact polynomials $\mathcal C_3,w_{11},e_{03},e_{12}$ and their formal
conjugates, collects powers of $\varepsilon$, checks the orders and the linearity, inserts a Fourier mode, and asserts the
displayed rows and, in case II, that every row is a multiple of the row of $\mathcal C_3$, identically in $\nu$ and in
the remaining constants. For (b): with the background relation, the bracket in the $e_{12}$-row is
$2i\Gamma[(\alpha_1+a_Fa_G)k_0+(\alpha_2+a_G^2)\gamma]$, which vanishes only in case II because $\gamma\notin\mathbb R$; so $A=B=0$ for
every $\nu\ne0$. The equation in (c) is the row of $\mathcal C_3$ written with $\kappa_1,\tau_1$.
(d) $-h_F\oint\kappa^2=\oint(|g|^2-4\operatorname{Re}(K\bar Qg))$ by (S4.1) and $g=K'+2\bar KQ$ ($\bar Kg$ has weight 0, so it is periodic);
equivalently, since $2K\bar Q=\bar g-\bar K'$, the exact loop identity $h_F\oint\kappa^2ds=\oint|g|^2ds-2\operatorname{Re}\oint\bar K'g\,ds$.
Weight-$k$ quantities have the factor $e^{ik\Theta_L}$ over one period (S1), so $K_1,Q_1,Q_2,g_3$ are periodic and
$\oint K_2'ds=ik_0\theta_2$. With (T) and $K_2'=\gamma-2k_0Q_2-2\bar K_1Q_1$: the order $\varepsilon^3$ integrates to zero, and at order $\varepsilon^4$:
$|\gamma|^2L-4[\tfrac12|\gamma|^2L-\tfrac12k_0\theta_2\Gamma+\tfrac{\Gamma}{2k_0}\oint\operatorname{Im}(\bar K_1K_1')]$. *Closed curve:* by Gauss–Bonnet for the tangent
indicatrix, $\Theta_L=\oint T_z\,d\tilde\phi$ ($T_z$: the component of the unit tangent along the axis of the limiting circle;
$\tilde\phi$: the longitude of $T$). For the curve $(k_0^{-1}+\varepsilon\xi)e_R+\varepsilon\zeta e_z$ (functions of $\phi=k_0s$; dots: $d/d\phi$):
$T_z=\varepsilon k_0\dot\zeta(1-\varepsilon k_0\xi)+O(\varepsilon^3)$, $\tilde\phi=\phi+\tfrac\pi2-\varepsilon k_0\dot\xi+O(\varepsilon^2)$, hence $\theta_2=-k_0^2\oint\dot\zeta(\xi+\ddot\xi)d\phi$; and
$\kappa_1=-k_0^2(\xi+\ddot\xi)$, $\tau_1=k_0^2(\dddot\zeta+\dot\zeta)$, so $k_0^2\dot\zeta=-\mathcal T\tau_1$ and $\theta_2=-\tfrac1{k_0}\oint\kappa_1\mathcal T\tau_1ds$ (checked numerically,
`code/total_torsion_check.py`). In case II, $\oint\kappa_1\mathcal W\tau_1=-c_2^{-1}\oint\kappa_1'\mathcal W\kappa_1'$ with $c_2=4\Gamma(a_Fk_0+a_G\gamma_r)/k_0$ ($\mathcal W$ is
real, even, and commutes with $d/ds$). $\square$

(Independent check, `code/thin_tube_num.py`: the exact polynomials, evaluated in floating point on the first-order
ansatz for $\varepsilon=10^{-1},10^{-2},10^{-3}$, have the predicted orders: in case II on a first-order solution
$\mathcal C_3=O(\varepsilon^2)$ and $w_{11},e_{03},e_{12}=O(1)$; in case II off the solutions $\mathcal C_3\sim\varepsilon$, $w_{11},e_{03}\sim\varepsilon^{-1}$,
$e_{12}=O(1)$; for other constants $w_{11},e_{03},e_{12}\sim\varepsilon^{-1}$ even on the solutions of the level-3 equation.)

**Proposition 7.9 (second order: no obstruction; exact computer algebra, `code/thin_tube2.py`).** In the setting of
Proposition 7.8, case II (constants at their leading values), expand one order further:
$K=k_0+\varepsilon K_1+\varepsilon^2K_2$, $Q=\varepsilon Q_1+\varepsilon^2Q_2$, $g=\varepsilon^2(\gamma+\varepsilon g_3+\varepsilon^2g_4)$, with
$Q_2=(\gamma-K_2'-2\bar K_1Q_1)/(2k_0)$ and $g_4'=\eta k_0-2\bar\gamma Q_2-2\bar g_3Q_1$ from (L2). Let $K_1$ be a first-order solution
(a sum of Fourier modes, each satisfying the equation of Proposition 7.8(c)).

(a) The second-order fields enter the next coefficients of $\mathcal C_3,w_{11},e_{03},e_{12}$ through the same rows as the
first-order fields, and **all compatibility conditions at non-zero frequencies vanish identically**: for two modes of
arbitrary frequencies $n_1,n_2$ (symbols; $n_1=n_2$ gives the second harmonic), the parts of frequency $n_1+n_2$ of the
second-order equations of $w_{11},e_{03},e_{12}$ and their conjugates are consequences of that of $\mathcal C_3$.

(b) For a one-mode $K_1$ of frequency $\nu$ and amplitude $t$ (normalised as in the program) the mean parts are
consistent: $w_{11}$ involves only free shifts of $k_0,\gamma$; $\operatorname{Re}e_{12}=3\operatorname{Re}e_{03}$ determines $h_{FFF}$;
$\mathcal C_3$ determines $h_{FF}$; and the two remaining equations are both
$$(a_Fk_0+a_G\gamma_r)\,\big[\eta k_0^2-|\gamma|^2+8\Gamma^2|t|^2\nu^4k_0^3(a_Fk_0+a_G\gamma_r)+2k_0\Gamma\,\theta_2/L\big]=0 ,$$
where $\theta_2/L$ is the mean torsion at second order (kept as a free constant in the program: the mean of $K_2'$ is
$ik_0\theta_2/L$). This is the formula of Proposition 7.8(d) (here $\langle\kappa_1'^2\rangle=8\Gamma^2k_0^2\nu^4(a_Fk_0+a_G\gamma_r)^2|t|^2$ and
$\oint\operatorname{Im}(\bar K_1K_1')ds=-4L\Gamma\nu^4k_0^4(a_Fk_0+a_G\gamma_r)|t|^2$): an independent machine derivation of (d), including the
term with $\theta_2$, from the level-4 equations.

(c) Consequently every one-mode first-order solution with $|n|\ge2$ extends to second order: $K_2$ is determined, up to
the same kind of freedom, by the second-order part of $\mathcal C_3=0$ alone. With $a_Fk_0+a_G\gamma_r>0$ and $|t|$ large
enough the axis is elliptic. (This concerns the coefficients of $\varepsilon^{-2},\varepsilon^{-1},\varepsilon^0$ of the level-4 equations in the
scaling (T), i.e. the conservation law of Proposition 7.10 to second order in the deformation. The coefficients
of $\varepsilon^1$ exclude all these solutions: Propositions 7.11–7.13 and Theorems 9, 10 below.)

*Proof.* The program expands the four polynomials to the required order, checks the structure
(constants) + (linear in second-order fields) + (quadratic in first-order fields), inserts the mode amplitudes
(including the quadratic terms of $Q_2$ and $g_4$), and asserts the vanishing of the compatibility conditions and the
two polynomial identities behind (b). For (c): the row of $\mathcal C_3$ does not vanish at a non-zero frequency for generic
constants, and the closing conditions of the curve concern the modes $0,\pm1$ of $(\kappa_2,\tau_2)$, which are not excited
by a single mode $|n|\ge2$. $\square$

**Proposition 7.10 (the small-$W$ limit for an axis of arbitrary shape: level 3 is a conservation law, and in case II
level 4 adds nothing at leading order; exact computer algebra, `code/small_w.py`).** *Scaling (S):* as (T), but without
assuming that the axis is close to a circle: $K$, $Q$ arbitrary of order 1, $g=\varepsilon^2G$, $h_F=\varepsilon^4\eta$,
$h_{FF}=O(\varepsilon^2)$, and the other constants as in (T). Put
$$d:=G\bar K-\bar GK=2i\operatorname{Im}(\bar KG)\ \ (\text{a non-zero constant; }w_0=-2i\varepsilon^2d),\qquad
\delta_1:=\alpha_1+a_Fa_G,\quad\delta_2:=\alpha_2+a_G^2$$
(case II of Proposition 7.8 is $\delta_1=\delta_2=0$), let $D_0$ be the derivation of the limit of (L2),
$D_0K=-2\bar KQ$, $D_0G=-2\bar GQ$, $D_0Q^{(j)}=Q^{(j+1)}$, and
$$I_3:=\frac{4\,(|Q|^2)'}{|K|^2}-\frac{\operatorname{Re}(\bar K^2Q)}{|K|^2}-a_F\operatorname{Re}\frac GK-\frac{a_G}{2}\Big|\frac GK\Big|^2,\qquad
J:=2a_G\,I_3+\alpha_0 .$$

(a) *(level 3.)* $\mathcal C_3=2|K|^4\,D_0I_3+O(\varepsilon^2)$.

(b) *(level 4.)* With $X:=K^2J+2\delta_1GK+\delta_2G^2$,
$$w_{11}=\frac{2i\,d}{\varepsilon^{2}}\big[\,|K|^2J+2\delta_1\operatorname{Re}(\bar KG)+\delta_2|G|^2\big]+O(1),\qquad
e_{12}=\frac{\bar Q\,d}{\varepsilon^{2}\bar K}\,X+O(1),$$
$$e_{03}=\frac{d}{\varepsilon^{2}}\Big[\frac{K^2}{6\bar K}D_0J+\frac13\Big(\frac{K^3\bar Q}{\bar K^2}-2KQ\Big)J
+\frac{2\delta_1}{3}\Big(\frac{GK^2\bar Q}{\bar K^2}-\frac{2Q\operatorname{Re}(\bar KG)}{\bar K}\Big)
+\frac{\delta_2}{3}\Big(\frac{G^2K\bar Q}{\bar K^2}-\frac{2|G|^2Q}{\bar K}\Big)\Big]+O(1),$$
and for the multipoles of the potential: $O=\dfrac{d}{24\varepsilon^2\bar K^2}X+O(1)$,
$\bar K^2C=\tfrac d6(a_FK+a_GG)+(\text{terms that vanish with }Q)+O(\varepsilon^2)$.

(c) *(dichotomy for an arbitrary axis.)* Let $(K_\varepsilon,Q_\varepsilon,\varepsilon^2G_\varepsilon)$ be solutions of levels $\le4$ on an interval, with
constants as in (S), converging with their derivatives to $(K,Q,G)$ as $\varepsilon\to0$, the rescaled constants
converging too. If $(\delta_1,\delta_2)\ne(0,0)$, then $Q\equiv0$ and $K$ is constant: to leading order the axis is an arc of a
circle. If $\delta_1=\delta_2=0$ (case II), then *all* conditions of levels 3 and 4 at leading order reduce to the single
equation
$$J=0:\qquad I_3=-\frac{\alpha_0}{2a_G}\ \ (a_G\ne0),\qquad\text{resp.}\qquad \alpha_0=0\ \text{ and }\ I_3=\text{const}\ \ (a_G=0),$$
and the octupole $O$ stays bounded as $\varepsilon\to0$.

(d) *(in terms of the curve.)* In the limit $Q=-K'/(2\bar K)$, so with $K=\kappa e^{i\Theta}$, $\Theta'=\tau$:
$\operatorname{Re}(\bar K^2Q)/|K|^2=-\kappa'/(2\kappa)$ and $4|Q|^2=\kappa'^2/\kappa^2+\tau^2=|(\log K)'|^2$. The function
$m:=\operatorname{Re}(G/K)$ satisfies $m'=2\hat\omega\tau/\kappa^2$ with the constant $\hat\omega:=\operatorname{Im}(\bar KG)=w_0/(4\varepsilon^2)$, and
$|G/K|^2=m^2+\hat\omega^2/\kappa^4$. Hence
$$I_3=\frac{(\kappa'^2/\kappa^2+\tau^2)'}{\kappa^2}+\frac{\kappa'}{2\kappa}-a_F\,m-\frac{a_G}{2}\Big(m^2+\frac{\hat\omega^2}{\kappa^4}\Big),\qquad
m'=\frac{2\hat\omega\,\tau}{\kappa^2},$$
and on a closed axis $\oint\tau\,\kappa^{-2}ds=0$ in the limit (periodicity of $m$; this is the limit $\Omega\to0$ of the
torsion identity of S4.1). Linearised at the circle, $I_3'=0$ is the equation of Proposition 7.8(c).

*Proof.* (a), (b): the program substitutes (S) into the exact polynomials $\mathcal C_3,w_{11},e_{03},e_{12}$ and into the
formulas for $C$ and $O$, collects powers of $\varepsilon$, and asserts the displayed identities as identities of polynomials
in $K,\bar K,1/K,1/\bar K,G,\bar G$, the jets of $Q,\bar Q$ and the constants (derivatives are taken with $D_0$; the limit of
(L2) is $K'=-2\bar KQ$, $G'=-2\bar GQ$ because $g=\varepsilon^2G$, $h_F=\varepsilon^4\eta$). (c) Multiply the level-4 equations by $\varepsilon^2$
and let $\varepsilon\to0$; $d\ne0$ and $K\ne0$. From $e_{12}$: $\bar QX=0$. On an interval where $Q\ne0$ this gives
$J+2\delta_1\mu+\delta_2\mu^2=0$ with $\mu:=G/K$, $\operatorname{Im}\mu=\hat\omega/|K|^2\ne0$, and $J$ is real; the imaginary part is
$\delta_1+\delta_2\operatorname{Re}\mu=0$. From $w_{11}$: $J+2\delta_1\operatorname{Re}\mu+\delta_2|\mu|^2=0$; subtracting the real part of the previous
equation leaves $2\delta_2(\operatorname{Im}\mu)^2=0$. So $\delta_2=0$ and then $\delta_1=0$. Hence, if $(\delta_1,\delta_2)\ne(0,0)$, $Q$ vanishes
identically and $K'=-2\bar KQ=0$. In case II every leading coefficient in (b) is a multiple of $J$ or of $D_0J$, and (a)
is $D_0J=0$ when $a_G\ne0$; $w_{11}$ gives $J=0$. For $a_G=0$, $J=\alpha_0$ is a constant, $w_{11}$ gives $\alpha_0=0$, and (a) says
that $I_3$ is constant. The statement on $O$ follows from the formula in (b). (d) Substitution; $m'$ from
$D_0(\bar KG)=-4\operatorname{Re}(\bar K\bar GQ)$ and $D_0|K|^2=-4\operatorname{Re}(\bar K^2Q)$. $\square$

So, at leading order in the small-$W$ scaling, *case II is the only alternative to the circle, for every axis shape,
and in case II levels 3 and 4 together impose one third-order ODE on the pair $(\kappa,\tau)$*. This explains
Proposition 7.8(c) (all rows are multiples of the row of $\mathcal C_3$) and Proposition 7.9(a) (the compatibility
conditions vanish identically): at these orders the expansion near the circle only sees the conservation law.
The conditions that can distinguish solutions come from the coefficients of order $\varepsilon^0$ in $w_{11},e_{03},e_{12}$.

**Proposition 7.11 (the next order in the sub-case $a_G=0$: the exceptional set of Proposition 7.6; exact computer
algebra, `code/thin_tube3.py`).** In the setting (T) let the constants be in case II with $a_G=0$ at leading order and
$a_F\ne0$; precisely (with $O(1)$ numbers $a_G',d_{FF},d_{FG},d_{GG}$)
$$\omega_F=\frac{a_F}{\varepsilon^{2}},\quad \omega_G=\frac{a_G'}{\varepsilon^{2}},\quad \ell_{FF}=\frac{-a_F^2+\varepsilon^2d_{FF}}{\varepsilon^{4}},\quad
\ell_{FG}=\frac{d_{FG}}{\varepsilon^{4}},\quad \ell_{GG}=\frac{d_{GG}}{\varepsilon^{6}}$$
(to leading order these are the logarithmic derivatives of $w=c\,(F-F_*)$ at $F=1$, with $F_*=1-\varepsilon^2/a_F$). Put
$U:=d_{FF}k_0^2+2d_{FG}\gamma_rk_0+d_{GG}\gamma_r^2+2a_Fa_G'\gamma_rk_0$ and $D:=\Gamma^2d_{GG}$.

(a) $w_{11},e_{03},e_{12}$ have no terms of order $\varepsilon^{-2},\varepsilon^{-1}$. Their terms of order $\varepsilon^0$ contain no perturbation and
give the background relations $U+D=6a_Fk_0^2$ and $h_{FFF}k_0^2=3a_F^2|\gamma|^2$ (leading value of $h_{FFF}$). Their terms of
order $\varepsilon^1$ are *linear* in $(K_1,Q_1,g_3)$: no second-order field and no product of first-order fields enters.

(b) Let $K_1=Ae^{i\nu s}+Be^{-i\nu s}$, $\nu\ne0$, be a first-order solution of level 3 ($\kappa_1''=4\Gamma a_F\tau_1$, i.e.
$(A,\bar B)=t\,(2\Gamma a_F-\tfrac12k_0\nu,\ 2\Gamma a_F+\tfrac12k_0\nu)$, $t\in\mathbb C\setminus\{0\}$). The terms of order $\varepsilon^1$ of
$w_{11},e_{03},\overline{e_{03}},e_{12},\overline{e_{12}}$ (ten real equations, affine in $d_{FF},d_{FG},d_{GG},a_G',h_{FFF}$) vanish for
some values of the constants **if and only if**
$$\mathcal Q_\nu(y):=384\,y^2+(64k_0^2\nu^2-16\nu^4)\,y+k_0^2\nu^6=0,\qquad y:=\Gamma^2a_F^2 .$$
Then $d_{FG}k_0+d_{GG}\gamma_r=-2a_Fa_G'k_0$ and $U-D=6a_Fk_0^2+3a_F\nu^2-\dfrac{k_0^2\nu^4}{16\Gamma^2a_F}$, and $a_G'$ remains free.

(c) On a closed axis $\nu=nk_0$ with $n\in\mathbb Z$ (to leading order), and $\mathcal Q_{nk_0}$ has a positive root iff $|n|\ge4$:
$y_\pm=\tfrac1{48}k_0^4n^2\big[(n^2-4)\pm\sqrt{(n^2-4)^2-6n^2}\,\big]$. So, in this sub-case and to this order: **the modes
$|n|=2,3$ are excluded by level 4, and a mode $|n|\ge4$ is possible only for the two special values
$\Gamma^2a_F^2=y_\pm(n)$.**

(d) *(the same set as in Proposition 7.6.)* For $k_0=1$, $\nu=n$: $\mathcal Q_n(9t)=\tfrac12n^2q_n(t)$, where $q_n$ is the polynomial
of Proposition 7.6, whose roots $t=\beta^2$ are the exceptional hexapole strengths found there by Cartesian elimination
at degree 4. The identification $y=9\beta^2$ is not a fit: for the axisymmetric field $\chi_0=\phi+\beta(3x^2z-z^3)+\dots$ of
Section 7e.2 one finds $W=\pm12\beta\,(F-1)\,(1+O(\text{dist}))$, i.e. $w=c\,(F-F_*)$ with $c=\pm12\beta$; a pair near it with
axis value $F_\Gamma$ of $F$ has $\omega_F=1/(F_\Gamma-F_*)$, $\ell_{FF}=-\omega_F^2$, $\omega_G=\ell_{FG}=\ell_{GG}=0$ to leading order, which are the
constants above with $F_\Gamma-F_*=\varepsilon^2/a_F$, and $w_0=c\,(F_\Gamma-F_*)=4k_0\Gamma\varepsilon^2$ gives $|\beta|=|\Gamma a_F|/3$ for $k_0=1$. Independently, the
sextupole of the hierarchy on the circle is $C=i\Gamma(a_Fk_0+a_G\gamma)/(3k_0)$ by Proposition 7.10(b) ($d=2i\Gamma k_0$), and
$\beta(3x^2z-z^3)+\alpha(x^3-3xz^2)=\operatorname{Re}(\bar C\zeta^3)$ with $C=-\alpha+i\beta$ in the frame $e_1=-e_R$, $e_2=e_z$.

*Proof.* (a) The program substitutes the ansatz and the constants into the exact polynomials and their formal
conjugates and checks the orders and the degrees in the perturbation. (b) It inserts the mode and the kernel vector
of the $\mathcal C_3$-row, and asserts the following identities for the five complex numbers (per unit $t$); all symbols
are real, $R_1,\dots,R_5$ denote the real parts of $w_{11}$, $\tfrac12(e_{03}+\overline{e_{03}})$, $\tfrac12(e_{03}-\overline{e_{03}})$,
$\tfrac12(e_{12}+\overline{e_{12}})$, $\tfrac12(e_{12}-\overline{e_{12}})$ (bars: the rows of the conjugate polynomials at the same frequency):
the five imaginary parts are $E_1:=2a_Fa_G'k_0+d_{FG}k_0+d_{GG}\gamma_r$ times
$-8\Gamma^2\nu k_0$, $\tfrac43\Gamma^3a_F\nu/k_0$, $\tfrac13\Gamma^2\nu^2$, $4\Gamma^3a_F\nu/k_0$, $\Gamma^2\nu^2$; and
$$R_1=-16\Gamma^2a_F(U-D)+96\Gamma^2a_F^2k_0^2+48\Gamma^2a_F^2\nu^2-k_0^2\nu^4,\qquad 3R_2-R_4=\Gamma\nu^2\,(U+D-6a_Fk_0^2),$$
$$T:=\frac{4R_5}{k_0\nu}+\frac{R_1}{2k_0^2}=h_{FFF}k_0^2-3a_F^2|\gamma|^2,\qquad
R_5-R_3=\frac{\nu}{k_0}\Big[\tfrac43\Gamma^2a_F(U+D-6a_Fk_0^2)-\tfrac1{12}R_1\Big],$$
$$32\,\Gamma a_F\,R_4+96\,y\,T+\nu^2R_1=-\mathcal Q_\nu(y).$$
The last identity shows that $\mathcal Q_\nu(y)=0$ is necessary. Conversely, if $\mathcal Q_\nu(y)=0$, choose the constants with
$E_1=0$, $U+D=6a_Fk_0^2$, $R_1=0$ and $h_{FFF}k_0^2=3a_F^2|\gamma|^2$ (four linear conditions which determine
$d_{GG},d_{FG},d_{FF},h_{FFF}$ for every $a_G'$, because $\Gamma k_0\ne0$); then $R_5=0$, $R_3=0$, $R_4=0$, $R_2=0$ by the identities, in this
order. The same choice satisfies the background relations of (a). (c) The discriminant of $\mathcal Q_{nk_0}$ is
$256k_0^8n^4[(n^2-4)^2-6n^2]$, negative for $|n|=2,3$ and positive for $|n|\ge4$ and for $|n|=1$; the sum of the roots is
$\tfrac1{24}k_0^4n^2(n^2-4)$ and their product is positive, so for $|n|=1$ both roots are negative. (d) The polynomial
identity is asserted by the program; $W=\det(\nabla F,\nabla G,\mathbf B)$ with $F=R^{-2}+|\nabla f|^2$, $G=-2f_x+\dots$, $x=R-1$, gives
$W=\mp4f_{xz}+\dots$ and $F-1=-2x+\dots$. $\square$

**Proposition 7.12 (the next order for arbitrary $a_G$: elimination of the first integral, and a sign; exact computer
algebra, `code/thin_tube4.py`).** Let the constants be as in (S) and in case II up to corrections of relative order
$\varepsilon^2$: $\delta_1=\varepsilon^2d_{FG}$, $\delta_2=\varepsilon^2d_{GG}$, $\alpha_0=\alpha_0^0+\varepsilon^2d_{FF}$; $a_F$, $a_G$ arbitrary.

(a) *(for an axis of arbitrary shape.)* With $d$, $J$ as in Proposition 7.10, $m_0:=\tfrac13(K^3\bar Q/\bar K^2-2KQ)$, and $'$ the
exact derivation given by (L2), the combinations
$$X_1:=2iK\bar K^2\,e_{12}-\bar QK^2\,w_{11},\qquad
X_2:=e_{03}-\frac{a_G\,d\,K^2}{6\,\varepsilon^2\bar K|K|^4}\,\mathcal C_3-\frac{m_0}{2i|K|^2}\,w_{11},\qquad
X_3:=\Big(\frac{w_{11}}{|K|^2}\Big)'-\frac{2i\,d\,a_G}{\varepsilon^2|K|^4}\,\mathcal C_3$$
have no terms of negative order in $\varepsilon$ ($J$ is eliminated). Their coefficients of order $\varepsilon^0$, $E_1$, $E_2$ (complex)
and $E_3$ (real), are polynomials (139, 140, 120 terms) in $K,\bar K,1/K,1/\bar K,G,\bar G$, the jets of $Q,\bar Q$ and the
constants $a_F,a_G,\alpha_0^0,d_{FG},d_{GG},\eta$, $a_{FF}:=\lim h_{FF}/\varepsilon^2$, $h_{FFF}$; $d_{FF}$ does not occur. So the limit $(K,Q,G)$
of a family of solutions in case II satisfies, besides $J=0$, the five real ODEs $E_1=0$, $E_2=0$, $E_3=0$.
(For arbitrary $\delta_1,\delta_2$: $X_1=\varepsilon^{-2}\,2i\,d^2\bar QK(\delta_1K+\delta_2G)+O(1)$.)

(b) *(linearised at the circle.)* In the setting (T) let $K_1$ contain a Fourier mode $Ae^{i\nu s}+Be^{-i\nu s}\ne0$, $\nu\ne0$;
by Proposition 7.8 $(A,\bar B)$ spans the kernel of the row of $\mathcal C_3$. The parts of order $\varepsilon^0$ of
$E_1,E_2,E_3$, and their parts of order $\varepsilon^1$ and frequency $\nu$ together with those of $\bar E_1,\bar E_2$, are fifteen real
equations, affine in the five constants $(d_{FG},d_{GG},h_{FFF},a_{FF},\eta)$, with coefficients polynomial in
$k_0,\gamma_r,\Gamma,a_F,a_G,\nu$. (The three constants $h_{FFF},a_{FF},\eta$ enter only through two combinations: the direction
$(d_{FG},d_{GG},h_{FFF},a_{FF},\eta)=(0,0,3a_G(a_G|\gamma|^2+2a_F\gamma_rk_0)/k_0^2,\,2a_F,\,1)$ is in the kernel of the coefficient matrix,
identically in the parameters.) Put $b:=a_Fk_0+a_G\gamma_r$ and $Y:=\Gamma^2(b^2+\Gamma^2a_G^2)$. Two combinations of the fifteen equations,
with coefficients that are polynomials in the parameters and in $1/k_0,1/\nu,1/\Gamma$, contain none of the five constants.
They are
$$-\Gamma\,a_G\,\mathcal P_\nu,\qquad \mathcal P_\nu:=\tfrac14k_0^6\nu^6+(4k_0^2\nu^4+2k_0^4\nu^2)\,Y+32\,Y^2\ >0,$$
$$-\frac{k_0^2\nu}{16\,\Gamma}\Big[k_0^6\nu^6+(64k_0^4\nu^2-16k_0^2\nu^4)\Gamma^2b^2+384\,\Gamma^4b^4
+a_G^2\Gamma^4\big(16k_0^2\nu^4+8k_0^4\nu^2+512\,\Gamma^2b^2+128\,\Gamma^4a_G^2\big)\Big].$$
Hence the fifteen equations have a solution **if and only if $a_G=0$ and $\mathcal Q_\nu(\Gamma^2a_F^2)=0$** ($\mathcal Q_\nu$ as in
Proposition 7.11; for $a_G=0$ the bracket is $k_0^4\mathcal Q_\nu(\Gamma^2a_F^2)$). For $a_G\ne0$ the obstruction is the sign of
$\mathcal P_\nu$: here the reality of the data is used.

(c) *(comparison with Proposition 7.6.)* For $k_0=1$, $\nu=n$ and with $\alpha=\tfrac13\Gamma^2a_G$, $\beta=\tfrac13\Gamma b$ (so $Y=9\rho$,
$\rho=\alpha^2+\beta^2$): $\mathcal P_n=\tfrac18n^2\,\mathcal P$, where $\mathcal P=2n^4+20736\rho^2n^{-2}+144\rho(2n^2+1)$ is the positive polynomial by which
Proposition 7.6 excludes $\alpha\ne0$. Also the row of $\mathcal C_3$, $(12i\alpha n-n^2)\hat\kappa_1-12\beta\hat\tau_1$, has the form of the first
constraint there, $(24i\alpha n-2n^2)c_0-24i\beta n^{-1}c_1$. So the level-4 equations of the hierarchy and the Cartesian
elimination at degree 4 give the same three polynomials (this row, $\mathcal P$, and $q_n$).

*Proof.* (a) The program forms $X_1,X_2,X_3$ from the exact polynomials (with the exact derivation), expands, and
asserts that no negative power of $\varepsilon$ occurs; this is Proposition 7.10(b),(a): the leading parts of $w_{11}$, $e_{12}$,
$e_{03}$ are $2id|K|^2J$, $(\bar Qd/\bar K)K^2J$, $d[\tfrac{K^2}{6\bar K}D_0J+m_0J]$, and $a_G\mathcal C_3=|K|^4D_0J+O(\varepsilon^2)$. On a family of
solutions $X_j=0$, hence $E_j=O(\varepsilon^2)$. (b) The program linearises $E_1,E_2,E_3$ and the conjugates at the circle
($K=k_0+\varepsilon K_1$, $Q=\varepsilon Q_1$, $G=\gamma+\varepsilon\bar\gamma K_1/k_0$; $\alpha_0^0=(2a_Fa_G\gamma_rk_0+a_G^2|\gamma|^2)/k_0^2$, which is $J=0$ on the circle),
inserts the mode and the kernel vector of the $\mathcal C_3$-row, and lists the equations. It asserts that the equations
of $E_3$ are $8\Gamma^2k_0\nu^3(k_0d_{FG}+\gamma_rd_{GG})+\dots$ and $32\Gamma^4\nu^2(-a_Gd_{FG}+a_Fd_{GG})+\dots$ (determinant
proportional to $b$), that two of the equations of order $\varepsilon^0$ are $\Gamma a_Gk_0^5(a_{FF}-2a_F\eta)+\dots$ and $-k_0^6h_{FFF}+\dots$,
and that $b$ times the real, resp. imaginary, part of the $E_1$-equation, plus multiples of these four, equals the
first, resp. second, displayed expression. As $\Gamma\ne0$ and $\mathcal P_\nu>0$ for real parameters, a solution requires
$a_G=0$, and then $\mathcal Q_\nu(\Gamma^2a_F^2)=0$. Conversely, let $a_G=0$ and $\mathcal Q_\nu(\Gamma^2a_F^2)=0$. Then $a_F\ne0$ (because
$\mathcal Q_\nu(0)\ne0$), $b=a_Fk_0\ne0$, the two $E_3$-equations determine $d_{FG},d_{GG}$, one equation of order $\varepsilon^0$ determines
$h_{FFF}$, the constants $a_{FF},\eta$ do not occur, and the program asserts that after these eliminations every
remaining equation is a multiple of one of the two displayed expressions. (c) Polynomial identity asserted by
the program; $\hat\kappa_1=\tfrac12(A+\bar B)$, $\hat\tau_1=\tfrac n2(A-\bar B)$ for $k_0=1$. $\square$

(Independent check, `code/thin_tube4_num.py`: for constants with $a_G\ne0$ and arbitrary $d_{FG},d_{GG},\eta,a_{FF},h_{FFF}$ the
exact polynomials are evaluated in floating point on the first-order ansatz, $X_1$, $X_2$ and their conjugates are
formed numerically, and their Fourier coefficients at the frequency $\nu$, divided by $\varepsilon$, agree with the symbolic
first-order values of $E_1,E_2$ up to relative differences of about $10^{-1}$, $10^{-2}$, $10^{-3}$ for
$\varepsilon=3\cdot10^{-2},10^{-2},3\cdot10^{-3}$. The agreement of $\mathcal P_\nu$, $\mathcal Q_\nu$ with Proposition 7.6 checks the whole chain.)

**Proposition 7.13 (the exceptional first-order solutions do not extend to second order; exact computer algebra,
`code/thin_tube5.py`; floating-point validation `code/thin_tube5_num.py`).** In the setting of Proposition 7.11 let
$\mathcal Q_\nu(\Gamma^2a_F^2)=0$, let the constants be those of Proposition 7.11(b) ($a_G'$ arbitrary), and
$K_1=Ae^{i\nu s}+Be^{-i\nu s}$ with $(A,\bar B)=t\,(2\Gamma a_F-\tfrac12k_0\nu,\ 2\Gamma a_F+\tfrac12k_0\nu)$. Expand one order further ($K_2,Q_2,g_4$ as in
Proposition 7.9). The parts of order $\varepsilon^2$ and frequency $2\nu$ of $\mathcal C_3,w_{11},e_{03},\overline{e_{03}},e_{12},\overline{e_{12}}$ are six linear
equations
$$r^A_j(2\nu)\,A_2+r^B_j(2\nu)\,\bar B_2+t^2S_j=0,\qquad j=1,\dots,6,$$
for the amplitudes $(A_2,B_2)$ of $K_2$ at $e^{\pm2i\nu s}$; the rows $r_j(2\nu)$ are the first-order rows at the frequency $2\nu$.
Put $a:=\Gamma a_F$. Modulo $\mathcal Q_\nu(a^2)$, the $3\times3$ minors of the matrix $(r^A,r^B,S)$ formed with the rows of $\mathcal C_3$, $w_{11}$
and one of $e_{12},\overline{e_{12}},e_{03},\overline{e_{03}}$ are $(1,1,\tfrac13,\tfrac13)\cdot\dfrac{\nu^7}{k_0}\,\Phi$, where
$$\Phi:=k_0^2N-a^2D,\qquad N:=\nu^4\big(18\nu^4+\tfrac{667}{8}k_0^2\nu^2-\tfrac{325}{16}k_0^4\big),\qquad
D:=288\nu^6-250k_0^2\nu^4-4086k_0^4\nu^2+754k_0^6$$
(they do not depend on $\gamma_r$, $\Gamma$, $a_G'$). The resultant of $\Phi$ and $\mathcal Q_\nu$ is
$$D^2\,\mathcal Q_\nu\!\big(k_0^2N/D\big)=\nu^6k_0^{14}\,R(\nu^2/k_0^2),\qquad
R(x)=1714176\,x^4+3602688\,x^3-7925328\,x^2+\tfrac{7153887}{2}\,x-411684 ,$$
and $R(x)>0$ for $x\ge1$. Hence $\Phi\ne0$ at every exceptional point, and **the six equations have a solution only
if $t=0$.**

*Proof.* The program expands the six polynomials to order $\varepsilon^2$ on the second-order ansatz, checks the structure
(constants) + (linear in second-order fields) + (quadratic in first-order fields), inserts the mode and the kernel
vector, asserts that the rows are the first-order rows at $2\nu$, inserts the constants of Proposition 7.11(b), reduces
modulo $\mathcal Q_\nu(a^2)$ (it first asserts that the five first-order values vanish modulo $\mathcal Q_\nu(a^2)$: Proposition 7.11 again),
and asserts the displayed formulas for the minors and for the resultant. $R(1+u)$ has the coefficients
$\tfrac{1113591}{2},\tfrac{10782111}{2},13167792,10459392,1714176$, all positive. If the six equations had a solution
with $t\ne0$, the matrix would have rank $\le2$, so $\Phi=0$; with $\mathcal Q_\nu(a^2)=0$ this gives $D^2\mathcal Q_\nu(k_0^2N/D)=0$ (also when
$D=0$, because then $N=0$), which is impossible for $|\nu|\ge k_0$; and exceptional points have $|\nu|\ge3.57\,k_0$. $\square$

(Independent check, `code/thin_tube5_num.py`: at an exceptional point the exact polynomials are evaluated in
floating point on the second-order ansatz, with $Q$ computed from (L2) by spectral differentiation; the Fourier
coefficients at the frequency $2\nu$, divided by $\varepsilon^2$, agree with $r^A_jA_2+r^B_j\bar B_2+t^2S_j$ up to relative differences
$2\cdot10^{-2}$, $2\cdot10^{-3}$, $2\cdot10^{-4}$ for $\varepsilon=10^{-1},3\cdot10^{-2},10^{-2}$, for arbitrary $(A_2,B_2)$; the first-order parts vanish.)

**Theorem 9 (closed axes near a circle with $W|_\Gamma$ of the order of the squared deviation: levels $\le4$ exclude an
elliptic axis).** Let a family of solutions of levels $\le4$ along closed axes be given, formal in $\varepsilon$, with
$$K=k_0+\varepsilon K_1+\dots\ \ (k_0>0),\qquad Q=\varepsilon Q_1+\dots,\qquad g=\varepsilon\gamma_1+\varepsilon^2\gamma_2+\dots .$$

(i) *(level 2.)* $\gamma_1$ is constant and $h_F=\varepsilon^2|\gamma_1|^2/k_0^2+O(\varepsilon^3)$. So an elliptic axis requires $\gamma_1=0$; then
$\gamma:=\gamma_2$ is constant, $W|_\Gamma=4k_0\operatorname{Im}\gamma\,\varepsilon^2+O(\varepsilon^3)$ and
$h_F=\varepsilon^4\big[|\gamma|^2+\tfrac{4\operatorname{Im}\gamma}{L}\oint\kappa_1\,\mathcal W\tau_1\,ds\big]/k_0^2+O(\varepsilon^5)$ ($\mathcal W$ as in Proposition 7.8(d)).

Let now $\gamma_1=0$, $\Gamma:=\operatorname{Im}\gamma\ne0$, and let the rescaled constants $\varepsilon^2\omega_F,\varepsilon^4\omega_G,\varepsilon^4\ell_{FF},\varepsilon^6\ell_{FG},\varepsilon^8\ell_{GG}$ be formal power
series in $\varepsilon$ (this is (T); see Remark 1). Then:

(ii) If $K_1$ is constant, $h_F=\varepsilon^4|\gamma|^2/k_0^2+O(\varepsilon^5)>0$: the axis is not elliptic.

(iii) *(first order.)* If $K_1$ is not constant, then $\delta_1,\delta_2=O(\varepsilon^2)$ (case II), $a_G=O(\varepsilon^2)$, the leading value of $a_F$ is
not $0$, and every Fourier mode of $K_1$ of frequency $\nu\ne0$ satisfies $\mathcal Q_\nu(\Gamma^2a_F^2)=0$, which requires
$|\nu|\ge\tfrac12(\sqrt6+\sqrt{22})\,k_0\approx3.57\,k_0$ (for axes converging to the simply covered circle: $\nu=nk_0$, $|n|\ge4$,
$\Gamma^2a_F^2=y_\pm(n)$).

(iv) *(second order.)* The situation of (iii) does not occur: $K_1$ is constant.

Consequently $h_F=\varepsilon^4|\gamma|^2/k_0^2+O(\varepsilon^5)>0$: **no such family has elliptic axes.** In words: a closed elliptic axis
of a quasisymmetric germ cannot bifurcate from a circle in such a way that $W$ on the axis is of the order of the
square of the deviation from the circle and the Taylor coefficients of the potential at the axis up to order 4
remain bounded; and this is decided by the equations up to third order in the distance from the axis.
Together with (i), which settles $\gamma_1\ne0$ and also $\gamma_1=0$ with $\gamma_2$ real and non-zero ($h_F=\varepsilon^4\gamma_2^2/k_0^2+\dots>0$):
**for a formal family of closed axes converging to a circle, with bounded 4-jets (Remark 1), the axis can be
elliptic only if $\gamma_1=\gamma_2=0$, i.e. $g=O(\varepsilon^3)$.** Theorems 9′ and 9″ below exclude this too (Corollary 9.1).

*Proof.* $K_1$ and $Q_1$ are periodic: weight-$k$ quantities are quasi-periodic with factor $e^{ik\Theta_L}$ (S1), and
the total torsion $\Theta_L$ of a closed curve near a plane circle vanishes to first order (for a displacement $z$ along the
binormal, $\tau_1=(z'''+k_0^2z')/k_0$; see also the proof of Proposition 7.8(d)). The mean of $K_1$ can be put into $k_0$ and
into a constant rotation of the frame, so
"$K_1$ constant" means "$K_1=0$". The arclength is rescaled to a fixed period; the rescaling factor $1+O(\varepsilon)$ multiplies
every derivative and is one more parameter of the family (it shifts the frequencies at order $\varepsilon$). (i) (L2) at order $\varepsilon$: $K_1'=\gamma_1-2k_0Q_1$ and $\gamma_1'=k_0\lim h_F/\varepsilon$; the mean over the
closed axis gives $h_F=o(\varepsilon)$ and $\gamma_1'=0$. At order $\varepsilon^2$: $g_2'=k_0h_F/\varepsilon^2-2\bar\gamma_1Q_1$, and the mean, with
$\oint Q_1=\oint(\gamma_1-K_1')/(2k_0)=\gamma_1L/(2k_0)$, gives $h_F/\varepsilon^2\to|\gamma_1|^2/k_0^2$. If $\gamma_1=0$, then $g'=h_FK-2\bar gQ=O(\varepsilon^3)$, so
$\gamma_2$ is constant; the formula for $h_F$ is Proposition 7.8(d), whose proof does not use $\Gamma\ne0$. (ii) If $K_1=0$,
the axes are closed curves at distance $O(\varepsilon^2)$ from a circle, so their total torsion $\oint T_zd\tilde\phi$ is $O(\varepsilon^4)$:
$\theta_2=0$, and the formula gives $h_Fk_0^2=\varepsilon^4|\gamma|^2+O(\varepsilon^5)$. (Here the closedness of the curve in space is used, not
only the periodicity of its curvature and torsion: for a helix of small pitch the same formula gives the elliptic
Killing solutions.)

(iii) By Proposition 7.8(b) the leading values of $\delta_1,\delta_2$ vanish. Write $\delta_j=\varepsilon\beta_j+O(\varepsilon^2)$. By Proposition 7.12(a),
$X_1=\varepsilon^{-2}\,2id^2\bar QK(\delta_1K+\delta_2G)+O(1)$, where the term $O(1)$ is constant on the circle; so the part of order $\varepsilon^0$
and non-zero frequency of $X_1=0$ is $2id^2k_0\,\bar Q_1(\beta_1k_0+\beta_2\gamma)=0$. As $K_1$ is not constant, $Q_1=-K_1'/(2k_0)\ne0$, and
$\gamma\notin\mathbb R$; hence $\beta_1=\beta_2=0$. Now Proposition 7.12(a) applies: $E_1,E_2,E_3=O(\varepsilon^2)$ along the family. Their parts of
order $\varepsilon^0$, and of order $\varepsilon^1$ and frequency $\nu$, involve only $k_0$, $\gamma$, the mode of $K_1$ and the leading values of
the constants (the parts of order $\varepsilon$ of the constants and of $k_0,\gamma,\nu$ contribute at order $\varepsilon^1$ only at frequency 0,
and second-order fields only at order $\varepsilon^2$); these are the fifteen equations of Proposition 7.12(b), which gives
$a_G=O(\varepsilon)$ and $\mathcal Q_\nu(\Gamma^2a_F^2)=0$ for the leading values. Moreover $a_G=O(\varepsilon^2)$: the parts of order $\varepsilon^1$ and frequency 0,
and of order $\varepsilon^2$ and frequency $\nu$, of $E_j=O(\varepsilon^2)$ consist of the first-order rows applied to the second-order
field of frequency $\nu$ and of the first-order field times the parts of order $\varepsilon$ of the constants and parameters
(products of two first-order fields do not have the frequency $\nu$: for $y>0$ the equation $\mathcal Q_\nu(y)=0$,
$k_0^2x^3-16yx^2+64k_0^2yx+384y^2=0$ in $x=\nu^2$, has at most two positive roots, because the product of its three roots is
negative; so $K_1$ has at most two positive frequencies $\nu_a<\nu_b$, and $\nu_b\ne2\nu_a$ because $\mathcal Q_\nu$ and $\mathcal Q_{2\nu}$ have no
common root when $\nu/k_0$ is rational, `code/thin_tube7.py`, item (3); hence the frequencies $0,2\nu_a,2\nu_b,\nu_b\pm\nu_a$ of the
products differ from $\nu_a,\nu_b$); by the $\mathcal C_3$-equation at that order the mode of
frequency $\nu$ stays in the kernel of the $\mathcal C_3$-row for the parameters of the family up to $O(\varepsilon^2)$. So these parts
are the derivatives with respect to $\varepsilon$ of the fifteen equations along the family of parameter values, and
differentiating the first identity of Proposition 7.12(b), which holds identically in the parameters and in the
five constants, gives $-\Gamma\,\mathcal P_\nu\,\tfrac{d}{d\varepsilon}a_G|_{\varepsilon=0}=0$. The discriminant of $\mathcal Q_\nu$ is $256\nu^4[(\nu^2-4k_0^2)^2-6k_0^2\nu^2]$ and
the sum of its roots is $\tfrac1{24}\nu^2(\nu^2-4k_0^2)$; a positive root exists iff $\nu^2-4k_0^2\ge\sqrt6\,k_0|\nu|$. The rest is
Proposition 7.11(c).

(iv) By (iii), $a_G=O(\varepsilon^2)$ and $\delta_1,\delta_2=O(\varepsilon^2)$; then $J=\alpha_0+O(\varepsilon^2)$, and the parts of order $\varepsilon^{-2},\varepsilon^{-1}$ of $w_{11}=0$
on the circle give $\alpha_0=O(\varepsilon^2)$. So the constants are as in Proposition 7.11, with $a_G'=\lim a_G/\varepsilon^2$. By (iii) the
frequencies of $K_1$ are among the at most two positive solutions $\nu$ of $\mathcal Q_\nu(\Gamma^2a_F^2)=0$ (a cubic equation for $\nu^2$).
Let $\nu>0$ be the largest frequency occurring in $K_1$, with amplitude $t\ne0$; for this $\nu$, Proposition 7.11(a),(b) gives
$\mathcal Q_\nu(\Gamma^2a_F^2)=0$ and determines the leading values of $d_{FF},d_{FG},d_{GG},h_{FFF}$. The parts
of order $\varepsilon^2$ and frequency $2\nu$ of the six polynomials contain the amplitudes of $K_2$ at $\pm2\nu$ linearly, the square
of the mode $\nu$ of $K_1$, and nothing else: products of other pairs of modes have smaller frequency, the parts of
order $\varepsilon$ of the constants multiply first-order fields (frequencies $\le\nu$), and the corrections of relative order
$\varepsilon^2$ of the constants multiply the circle (frequency 0). These are the six equations of Proposition 7.13, so
$t=0$, a contradiction. $\square$

*Remarks.* (1) *The hypothesis on the constants is a hypothesis on the field.* By Proposition 7.10(b) (exactly:
the $W$-equation is linear in the constants) $\bar K^2C=\tfrac d6(a_FK+a_GG)+c_0$ with $c_0$ free of constants, and
$O=\varepsilon^{-2}\tfrac{d}{24\bar K^2}X+O_0$, $w_{11}=\varepsilon^{-2}2id[\,|K|^2J+2\delta_1\operatorname{Re}(\bar KG)+\delta_2|G|^2]+w_0$ with $O_0,w_0$ free of
$\alpha_0,\delta_1,\delta_2$. Since $\operatorname{Im}(G/K)\ne0$: if $K,Q,G$ and the sextupole $C$ stay bounded as $\varepsilon\to0$, so do $a_F,a_G$; if
moreover the octupole $O$ stays bounded, then $X=O(\varepsilon^2)$, and with the $w_{11}$-equation (as in the proof of
Proposition 7.10(c)) $\delta_1,\delta_2=O(\varepsilon^2)$ and $\alpha_0$ is bounded. So (T) is the regime in which the Taylor coefficients of
the potential at the axis up to order 4 remain bounded while $W|_\Gamma\to0$ like the square of the deviation from the
circle; no regularity on a fixed tube is assumed, and the limit is not assumed to be an axisymmetric field (only
the axis tends to a circle). The sizes $h_F=O(\varepsilon^4)$, $h_{FF}=O(\varepsilon^2)$, $h_{FFF}=O(1)$ used in (T) are not hypotheses: $h_F$ by
(i); $h_{FF}$ and $h_{FFF}$ enter $\mathcal C_3$, resp. $e_{03},e_{12}$, linearly with coefficients $-|K|^4$, resp. $-\tfrac16K^3$, $-\tfrac12K^2\bar K$, and
all other terms of these equations are bounded on the circle (the coefficients of $\varepsilon^{-2}$ in $e_{03},e_{12}$ vanish with
$Q$), so larger parts of $h_{FF},h_{FFF}$ would have to vanish order by order.

(2) *Not covered by Theorem 9.* (a) $\gamma_1=\gamma_2=0$, i.e. $g=\varepsilon^p(\gamma_p+\dots)$ with $p\ge3$: $W|_\Gamma=O(\varepsilon^p)$ is small compared with
the square of the deviation. (If $\gamma_1=0$ and $\gamma_2\ne0$ is real, the axis is hyperbolic by (i).) By (S4.1), as in
Proposition 7.8(d), $h_Fk_0^2=\varepsilon^{2p}|\gamma_p|^2+\varepsilon^{p+2}\tfrac{4\operatorname{Im}\gamma_p}{L}\oint\kappa_1\mathcal W\tau_1ds+\dots$; for $p\ge3$ the second term dominates and has
no sign, so this is the regime in which level 2 allows ellipticity most easily. It is *not* simply the limit
problem of Proposition 7.14 below: with $\epsilon'^2:=\varepsilon^p$ in the role of $\varepsilon^2$, the constant $\eta=h_F/\epsilon'^4$ is of order $\varepsilon^{2-p}$, not
bounded, and with it $h_{FF}/\epsilon'^2$ and part of $h_{FFF}$. **All cases $p\ge3$ with $\operatorname{Im}\gamma_p\ne0$ are settled by Theorem 9′
below**: the large constants enter the equations with $J$ eliminated only through $J$ itself, which is $O(\epsilon'^2)$ on
solutions. A *real* leading coefficient $\gamma_p\ne0$ with $p\ge3$ (then $W|_\Gamma$ is of higher order than $g$, $G=g/\epsilon'^2$ is
unbounded in the scaling of $W$, and the terms of (S4.1) with $\gamma_p$ and with $\operatorname{Im}g$ can compete) is settled by
Theorem 9″, after a shear. (b) Unbounded multipoles of order $\le4$ (genuinely thin tubes). (c) Families that are
not power series in $\varepsilon$. Neither (b) nor (c) is covered by Theorems 9′, 9″.

(3) *Scope and comparison.* The theorem is about formal one-parameter families; it is not a neighbourhood
theorem. Compared with Theorem 8′ it assumes much less (only levels $\le4$, i.e. the equations up to third order
in the distance; bounded 4-jets instead of regularity on a fixed tube; no assumption on the limit field) and
concludes less (the axis is hyperbolic; nothing about the symmetry of the field). The first-order part (iii)
reproduces the three polynomials of Proposition 7.6 (the row, $\mathcal P$, $q_n$) by a different computation; the exceptional
set, which Proposition 7.6 removes at degree 5, is removed here at second order within levels $\le4$. Reality enters
twice: through the sign of $\mathcal P_\nu$ (for $a_G\ne0$) and through the sign of $R$ (for the exceptional set), in addition to
the sign of $|\gamma|^2$ in (ii).

**Proposition 7.14 (the limit problem near the circle; exact computer algebra, `code/thin_tube4.py`,
`code/thin_tube6.py`).** Consider the limit equations of the small-$W$ scaling in case II: functions $K,Q,G$ of $s$
with $K'=-2\bar KQ$, $G'=-2\bar GQ$, $\operatorname{Im}(\bar KG)\ne0$, and real constants $a_F,a_G,\alpha_0,d_{FG},d_{GG},\eta,a_{FF},h_{FFF}$ such that
$D_0I_3=0$, $J=0$, $E_1=E_2=0$, $E_3=0$ (Propositions 7.10, 7.12(a)). Let a family of closed solutions be given, formal in $\delta$,
with $K=k_0+\delta K_1+\dots$, $G=\gamma+\delta G_1+\dots$, $\operatorname{Im}\gamma\ne0$, the constants being power series in $\delta$. Then $K_1$ is constant.

*Proof.* As for Theorem 9 (iii), (iv), without remainders. First order: the row of $\mathcal C_3$ (i.e. of $J$) and the
fifteen equations of Proposition 7.12(b) give $a_G=O(\delta)$ and $\mathcal Q_\nu(\Gamma^2a_F^2)=0$ for every frequency of $K_1$; the
differentiation argument gives $a_G=O(\delta^2)$. Second order, for the largest frequency $\nu$ of $K_1$: a term
$a_G\cdot(\dots)$ with $a_G=O(\delta^2)$ contributes at order $\delta^2$ only on the circle (frequency 0), so the parts of order $\delta^2$ and
frequency $2\nu$ of $E_1,\bar E_1,E_2,\bar E_2,E_3$ and of $D_0I_3=0$ are those at $a_G=0$. The program `code/thin_tube6.py`
expands these six equations at $a_G=0$ to second order, with $Q_2=(-K_2'-2\bar K_1Q_1)/(2k_0)$ and
$G_2'=-2\bar\gamma Q_2-2\bar G_1Q_1$, and asserts: at the exceptional constants the parts of orders $\delta^0$, $\delta^1$ vanish modulo
$\mathcal Q_\nu(a^2)$; the second-order rows are the first-order rows at $2\nu$; and the $3\times3$ minors formed with the rows of
$D_0I_3$, $E_3$ and one of $E_1,\bar E_1,E_2,\bar E_2$ are $-4\nu^8\Phi$, $4\nu^8\Phi$, $\tfrac{2i}{3}\nu^8k_0^{-3}\Phi$, $\tfrac{2i}{3}\nu^8k_0^{-3}\Phi$ modulo
$\mathcal Q_\nu(a^2)$, with the same $\Phi$ as in Proposition 7.13. As $\Phi\ne0$ there, the amplitude of the mode $\nu$ vanishes.
$\square$

(This is also a second derivation of Proposition 7.13, from different equations and by a different program:
there the six raw polynomials in the scaling (T), here the combinations with $J$ eliminated in the limit.)
Proposition 7.14 says that the "degenerate-axis problem" (item 6 of "What this says") has no formal family of
closed solutions leaving the circle at first order, when $\eta$ and the other constants stay bounded.

**Theorem 9′ ($W|_\Gamma$ of any order in the deviation).** Let a family of solutions of levels $\le4$ along closed
axes be given, formal in $\varepsilon$ (integer powers), with $K=k_0+\varepsilon K_1+\dots$, $k_0>0$ (the axes converge to a circle,
possibly multiply covered),
$$g=\varepsilon^p(\gamma+\varepsilon g_{p+1}+\dots),\qquad p\ge2,\qquad \Gamma:=\operatorname{Im}\gamma\ne0,$$
and let $\varepsilon^p\omega_F$, $\varepsilon^{2p}\omega_G$, $\varepsilon^{2p}\ell_{FF}$, $\varepsilon^{3p}\ell_{FG}$, $\varepsilon^{4p}\ell_{GG}$ be formal power series in $\varepsilon$ (as in Remark 1: bounded
sextupole and octupole, with $\epsilon'^2:=\varepsilon^p$, the scale of $W|_\Gamma$, in the place of $\varepsilon^2$). Then:

(a) the coefficients $K_m$ are constant for all $m\le p/2$;

(b) $h_F=\varepsilon^{2p}|\gamma|^2/k_0^2+O(\varepsilon^{2p+1})>0$: the axis is not elliptic.

For $p=2$ this is Theorem 9. Together with Theorem 9 (i): **let $g=\varepsilon^p(\gamma_p+\dots)$, $\gamma_p\ne0$, $p\ge1$, be the leading
term of $g$ along a formal family of closed axes converging to a circle, with bounded sextupole and octupole. If
$\operatorname{Im}\gamma_p\ne0$, or if $p\le2$, the axis is hyperbolic.** The remaining case, a real leading coefficient with $p\ge3$,
is Theorem 9″ below.

*Proof.* Put $\epsilon'^2:=\varepsilon^p$, $G:=g/\epsilon'^2$, and define $a_F,a_G,\alpha_0,\delta_1,\delta_2$ and $\eta:=h_F/\epsilon'^4$, $a_{FF}:=h_{FF}/\epsilon'^2$ with $\epsilon'$ in the
place of $\varepsilon$; also $\tilde\eta:=h_F/\epsilon'^2$, so that (L2) reads $K'=\epsilon'^2G-2\bar KQ$, $G'=\tilde\eta K-2\bar GQ$. All identities of
Propositions 7.10 and 7.12(a) are identities in these variables, for arbitrary values of the constants. Three
more facts are asserted by the programs:

(A) (`code/small_w.py`, item (7)) $\mathcal C_3,w_{11},e_{03},e_{12}$ are of joint degree 1 in $(h_F,h_{FF},h_{FFF})$, and $w_{11}$ contains
$h_F$ only in the terms of relative order $\epsilon'^4$ and higher (with factors $a_GQ$ at the first of these orders). So
$X_1,X_2$ are affine in $x:=(h_{FFF},a_{FF},\eta)$, and $X_3$ is affine up to terms $O(\epsilon'^4a_G|Q|\eta^2)$.

(B) (`code/thin_tube7.py`, item (1)) *The constants enter the equations with $J$ eliminated only through $J$ and two
combinations:* with $v:=(3\alpha_0,2a_F,1)$,
$$\partial_xE_1\cdot v=-3i|K|^6J,\qquad \partial_xE_2\cdot v=-\tfrac12K^3J,\qquad \partial_xE_3\cdot v=0,\qquad J=2a_GI_3+\alpha_0$$
(identities of polynomials). So $E_j(x)=E_j(x')+\eta\,c_jJ$ with $x':=(c_3,c_2,0)$, $c_2:=a_{FF}-2a_F\eta$, $c_3:=h_{FFF}-3\alpha_0\eta$.
(The direction $v$ is that of $\varphi'(1)$ when $h$ is written as $w\,\varphi(F)$ plus the solution of
$\partial_F(G/w)+\partial_G(h/w)=0$ that vanishes on $G=0$: $h_F=w_0\varphi'$, $h_{FF}=w_0(\varphi''+2\omega_F\varphi')$,
$h_{FFF}=w_0(\varphi'''+3\omega_F\varphi''+3(\ell_{FF}+\omega_F^2)\varphi')$, i.e. $c_2=4\hat\omega\varphi''$, $c_3=3a_Fc_2+4\hat\omega\epsilon'^2\varphi'''$.)

(C) (`code/thin_tube7.py`, item (2)) For arbitrary $\delta_1,\delta_2$ and with $h_F=\epsilon'^2\tilde\eta$: the leading coefficients of $w_{11}$
and of the octupole are as in Proposition 7.10(b), free of $\tilde\eta$; $\mathcal C_3=2|K|^4[D_0I_3-\tilde\eta(a_F+a_G\operatorname{Re}(G/K))]+O(\epsilon'^2)$,
which is $2|K|^4\,dI_3/ds$ along (L2); and
$$X_1=\epsilon'^{-2}\Big\{2id^2\bar QK(\delta_1K+\delta_2G)-3i\tilde\eta|K|^6J-2i\tilde\eta|K|^4\big[2\delta_1\bar KG+\delta_1K\bar G+\tfrac12\delta_2G^2\bar K/K+\delta_2|G|^2\big]\Big\}+O(1).$$
With the leading part of $w_{11}=0$, i.e. $|K|^2J=-2\delta_1\operatorname{Re}(\bar KG)-\delta_2|G|^2+O(\epsilon'^2)$, the brace becomes
$i\,d\,K^2(\delta_1+\delta_2G/K)(2d\bar Q-\tilde\eta\bar K^2)$.

Now let $m\le p/2$, let $K_j$ be constant for $j<m$ (their real parts are put into $k_0$, their imaginary parts into a
rotation of the frame), and suppose that $K_m$ is not constant. Then $Q=\varepsilon^mQ_m+\dots$, $Q_m=-K_m'/(2k_0)$, and
$G=\gamma+\varepsilon^m\bar\gamma K_m/k_0+\dots$.

*Step 0 (sizes).* By (S4.1), as in Proposition 7.8(d) with $(\kappa_m,\tau_m)$ in the place of $(\kappa_1,\tau_1)$:
$h_Fk_0^2=\varepsilon^{2p}|\gamma|^2+\varepsilon^{p+2m}\tfrac{4\Gamma}{L}\oint\kappa_m\mathcal W\tau_m\,ds+\dots$, so $\tilde\eta=O(\varepsilon^{2m})$; in the variables of (S) the constant $\eta=\tilde\eta/\epsilon'^2$
is *large* when $p>2m$, and so are $a_{FF}$ and $h_{FFF}$. The size of $c_2=a_{FF}-2a_F\eta$: $\mathcal C_3$ is affine in $h_{FF}$ with
coefficient $-|K|^4$, so by (C), without any assumption on $c_2$,
$\mathcal C_3=2|K|^4\,dI_3/ds-\epsilon'^2|K|^4c_2+\epsilon'^2R$, where $d/ds$ is the exact derivation and $R$ is a polynomial in bounded
quantities ($K,G$, the jets of $Q$, $a_F,a_G,\tilde\eta$; this identity is asserted by `code/shear_exact.py`, item (3), of
which it is the case $c_1=0$). $I_3$ has weight 0, so it is periodic and the mean of $dI_3/ds$
over the closed axis vanishes; the mean of $\mathcal C_3/(2|K|^4)=0$ therefore gives $c_2=\langle R/|K|^4\rangle=O(1)$. Then
$dI_3/ds=O(\epsilon'^2)$; hence the modes of $K_m$ are in the kernel of the row of $\mathcal C_3$.
Since $h_{FFF}$ enters $e_{12}$ with the coefficient $-\tfrac12K^2\bar K$, the equations on the circle give $c_3=O(1)$ once
$\delta_1,\delta_2$ are known to be $O(\epsilon'^2)$ (Step 1; before that, $c_3=O(\epsilon'^{-2}\tilde\eta\max|\delta_j|)+O(1)$, because by (C) the
singular part of $e_{12}$ on the circle is $-\epsilon'^{-2}\tilde\eta K[\tfrac32|K|^2J+\dots]$ with $J$ and the other terms linear in
$\delta_1,\delta_2$ up to $O(\epsilon'^2)$). So the large part of $x$ is $\eta\,v$.

*Step 1 ($\delta_1,\delta_2=O(\epsilon'^2)$).* By (C), $X_1=\epsilon'^{-2}\,i\,d\,K^2(\delta_1+\delta_2G/K)(2d\bar Q-\tilde\eta\bar K^2)+O(1)$. With $\delta_j=\sum_k\delta_j^{(k)}\varepsilon^k$: the
parts of order $\varepsilon^{k+m-p}$, $k=0,\dots,p-1$, and non-zero frequency of $X_1=0$ are, successively,
$2id^2k_0\,\bar Q_m(\delta_1^{(k)}k_0+\delta_2^{(k)}\gamma)=0$ (the term with $\tilde\eta$ is of higher order and constant at its leading order; the
terms $O(1)$ are constant on the circle and their non-constant parts start at order $\varepsilon^m$; $c_3$ enters $X_1$ only
as $-i|K|^6c_3$, and at the stage $k$ its singular part is $O(\varepsilon^{k-p+2m})$ by Step 0, so its non-constant
contribution is of order $\varepsilon^{k-p+3m}$, beyond the order considered). As $Q_m\ne0$ and $\gamma\notin\mathbb R$: $\delta_1,\delta_2=O(\varepsilon^p)$.

*Step 2 (the large constants drop out).* Now Proposition 7.12(a) applies: $X_j=E_j(x)+\epsilon'^2X_j^{(2)}(x)+\dots=0$, affine
in $x$ by (A). By (B), $E_j(x)=E_j(x')+\eta c_jJ$, and by the $w_{11}$-equation $J=O(\epsilon'^2)$ along the family, so
$\eta c_jJ=O(\tilde\eta)$; also $\epsilon'^2X_j^{(2)}(x)=O(\epsilon'^2)+O(\tilde\eta)$. Hence
$$X_j=E_j(x')+r_j,\qquad r_j=O(\varepsilon^{2m}),$$
where $x'=(c_3,c_2,0)$ is bounded and the part of order $\varepsilon^{2m}$ of $r_j$ is constant along the axis (it is a
polynomial in the fields and constants evaluated on the circle). So the parts of orders $<\varepsilon^{2m}$, and of order
$\varepsilon^{2m}$ and non-zero frequency, of $X_j=0$ are those of $E_j(x')=0$, an equation with bounded constants.

*Step 3 (first order).* The parts of order $\varepsilon^0$, and of order $\varepsilon^m$ and frequency $\nu$, of $E_j(x')=0$ are the fifteen
equations of Proposition 7.12(b) for the mode $\nu$ of $K_m$, with $(h_{FFF},a_{FF},\eta)$ replaced by $(c_3,c_2,0)$ (the parts
of positive order of the constants contribute at order $\varepsilon^m$ only at frequency 0). Hence the leading value of
$a_G$ is 0, $\mathcal Q_\nu(\Gamma^2a_F^2)=0$ for every frequency $\nu$ of $K_m$, and the leading values of $d_{FG},d_{GG},c_3$ are determined.

*Step 4 (second order).* For given $y$, $\mathcal Q_\nu(y)=0$ is a cubic equation for $\nu^2$, so by Step 3 $K_m$ has finitely many
(at most two) frequencies. Let $\nu_0$ be the largest one, with amplitude $t\ne0$. (As in the proof of Theorem 9 the arclength is
rescaled to a fixed period.) Below order $\varepsilon^{2m}$ the
equations are linear in the fields $K_m,\dots,K_{2m-1}$. For $0<i<m$ the part of frequency $2\nu_0$ of $K_{m+i}$ vanishes:
by induction on $i$ it satisfies the homogeneous first-order equations at the frequency $2\nu_0$ ($K_m$ has no such
mode), which require $\mathcal Q_{2\nu_0}(\Gamma^2a_F^2)=0$; but $\mathcal Q_{\nu}$ and $\mathcal Q_{2\nu}$ have a common root only if
$20480\nu^4-288128k_0^2\nu^2+81920k_0^4=0$, whose roots $\nu^2/k_0^2$ are irrational (`code/thin_tube7.py`, item (3)), while
the frequencies on a closed axis near a circle are rational multiples of $k_0$. Therefore the parts of order $\varepsilon^{2m}$
and frequency $2\nu_0$ of $E_j(x')=0$ and of level 3, $D_0I_3=\tilde\eta\,(a_F+a_G\operatorname{Re}(G/K))+O(\epsilon'^2)$ (the right side is constant at
order $\varepsilon^{2m}$), contain the amplitudes of $K_{2m}$ at $\pm2\nu_0$ linearly, the square of the mode $\nu_0$ of $K_m$, and nothing
else: terms with $a_G$ or with the parts of positive
order of the other constants multiply the circle (frequency 0) or fields without a mode $2\nu_0$; cubic terms are
of order $\varepsilon^{3m}$. With $Q_{2m}=(-K_{2m}'-2\bar K_mQ_m)/(2k_0)$ and $G_{2m}'=-2\bar\gamma Q_{2m}-2\bar G_mQ_m$ at that frequency, these are the six
equations of Proposition 7.14 at $a_G=0$ (where $\eta,a_{FF}$ do not occur), and they force $t=0$: contradiction. This
proves (a).

*Step 5.* By (a) the first non-constant coefficient $K_m$, if any, has $2m>p$. The total torsion is $O(\varepsilon^{2m})$, so
$\oint Q_j\,ds=0$ for $j<p$ and $\oint Q_p\,ds=\gamma L/(2k_0)$, and (S4.1) gives
$h_Fk_0^2L=-\varepsilon^{2p}|\gamma|^2L+4\varepsilon^{2p}\operatorname{Re}(k_0\gamma\,\overline{\oint Q_p})+O(\varepsilon^{2p+1})=\varepsilon^{2p}|\gamma|^2L+O(\varepsilon^{2p+1})$. $\square$

(Compared with the proof of Theorem 9: the step "$a_G=O(\varepsilon^2)$" is not needed when the second-order equations are
used in the form of Proposition 7.14; and the constants $h_F,h_{FF},h_{FFF}$, which are large in the scaling when
$p>2m$, are harmless because of (B). Floating-point check of (B) on the raw polynomials, `code/thin_tube4_num.py`:
with $W$-scale $\varepsilon^p$, $p=3,4,5$, deviation $\varepsilon$ and large constants $\eta\,v$ added, the first-order parts of $X_1,X_2$
evaluated directly on a first-order ansatz differ from the symbolic values for $p\ge4$ — the ansatz is not a
solution, $J$ is of second order on it — and agree with them after subtraction of $\eta c_jJ$, with $J$ evaluated
numerically.)

*The remaining case: $g/K$ real to leading order.* Then $W|_\Gamma=4\operatorname{Im}(\bar Kg)$ is of higher order than $g$, and
$G=g/\epsilon'^2$ is unbounded in the scaling of $W$. The remedy is a shear: subtract from $g$ the real multiple of $K$.

**Proposition 7.15 (the sheared form of levels 3 and 4; exact computer algebra, `code/shear_exact.py`).** Let
$c_1\in\mathbb R$, and write
$$g=c_1K+\epsilon'^2G,\qquad h_F=c_1^2+\epsilon'^4\eta,$$
so that (L2) reads $K'=c_1K+\epsilon'^2G-2\bar KQ$, $G'=\epsilon'^2\eta K-c_1G-2\bar GQ$, and $d=G\bar K-\bar GK$ is constant.
Reparametrise the constants by
$$\omega_G=\frac{a_G}{\epsilon'^4},\quad \omega_F=\frac{a_F}{\epsilon'^2}-c_1\omega_G,\quad \ell_{GG}=\frac{b_{GG}}{\epsilon'^8},\quad
\ell_{FG}=\frac{b_{FG}}{\epsilon'^6}-c_1\ell_{GG},\quad \ell_{FF}=\frac{b_{FF}}{\epsilon'^4}-\frac{2c_1b_{FG}}{\epsilon'^6}+c_1^2\ell_{GG},$$
$$h_{FF}=\epsilon'^2a_{FF}-2c_1h_F\omega_G-c_1^2\omega_F,\qquad
h_{FFF}=a_{FFF}-3c_1(h_{FF}\omega_G+2h_F\ell_{FG})-3c_1^2(\ell_{FF}+h_F\omega_G^2+h_F\ell_{GG})-c_1^3(2\ell_{FG}+\omega_F\omega_G).$$
(For given $c_1,\epsilon'$ this is a bijection between $(h_F,h_{FF},h_{FFF},\omega_F,\omega_G,\ell_{FF},\ell_{FG},\ell_{GG})$ and
$(\eta,a_{FF},a_{FFF},a_F,a_G,b_{FF},b_{FG},b_{GG})$; for $c_1=0$ it is the scaling (S). The new constants are the rescaled
Taylor coefficients of $h$ and $\log w$ in the coordinates $(F,\tilde G)$, $\tilde G:=G-c_1(F-1)$, in which
$\mathbf B(F)=\tilde G+c_1(F-1)$ and $\mathbf B(\tilde G)=h-c_1G$, computed with the relations of Section 5 for the mixed derivatives of
$h$. This is how the formulas were found; only the bijection is used below.) Define $\alpha_0,\delta_1,\delta_2$ from
$a_F,a_G,b_{FF},b_{FG},b_{GG}$ as before, $I_3$ as in Proposition 7.10, $v:=(3\alpha_0,2a_F,1)$, and
$$\hat I:=I_3-\frac{2c_1|Q|^2}{|K|^2}+\frac32c_1,\qquad \tilde J:=2a_G\hat I+\alpha_0,\qquad \tilde X:=K^2\tilde J+2\delta_1GK+\delta_2G^2 .$$
Let $D_c$ be the limit $\epsilon'\to0$ of the derivation at fixed $c_1$: $D_cK=c_1K-2\bar KQ$, $D_cG=-c_1G-2\bar GQ$. The
following are identities of polynomials in $K,\bar K,1/K,1/\bar K,G,\bar G$, the jets of $Q,\bar Q$, the constants, $c_1$ and
$\epsilon'^{\pm1}$:

(a) *(no new singular terms.)* For every power of $c_1$: $\mathcal C_3$ and $\bar K^2C$ contain no negative power of $\epsilon'$, and
$w_{11},e_{03},e_{12},O$ none below $\epsilon'^{-2}$.

(b) *(level 3 and the multipoles.)*
$$\mathcal C_3=2|K|^4\Big(\frac{d\hat I}{ds}+3c_1\hat I\Big)-\epsilon'^2|K|^4\,(a_{FF}-2a_F\eta)+T,$$
where $d/ds$ is the exact derivation, and $T=O(\epsilon'^2)$ does not contain $a_{FF}$ and contains $\eta$ only with a factor
$\epsilon'^4$; in particular $\mathcal C_3=2|K|^4(D_c+3c_1)\hat I+O(\epsilon'^2)$. Further
$$w_{11}=\frac{2id}{\epsilon'^2}\big[|K|^2\tilde J+2\delta_1\operatorname{Re}(\bar KG)+\delta_2|G|^2\big]+w_0,\qquad
O=\frac{d}{24\,\epsilon'^2\bar K^2}\,\tilde X+O_0,\qquad \bar K^2C=\frac d6(a_FK+a_GG)+c_0,$$
where $c_0$ contains no constants, and $w_0,O_0$ contain no negative power of $\epsilon'$, none of
$b_{FF},b_{FG},b_{GG},a_{FF},a_{FFF}$, and $\eta$ only with a factor $\epsilon'^2$.

(c) *(level 4 with $\tilde J$ eliminated.)* $\mathcal C_3,w_{11},e_{03},e_{12}$ are of joint degree 1 in $x:=(a_{FFF},a_{FF},\eta)$. In
case II, $\delta_1=\epsilon'^2d_{FG}$, $\delta_2=\epsilon'^2d_{GG}$, let $X_1,X_2,X_3$ be the combinations of Proposition 7.12(a), formed with
the sheared derivation. Then
$$X_j=\frac{c_1}{\epsilon'^2}\big(\Lambda_j\hat I+M_j\alpha_0\big)+X_j^0+O(\epsilon'^2),\qquad
\begin{array}{ll}\Lambda_1=2i|K|^4(2G\bar K+\bar GK)\,a_G-6i|K|^6a_F,& M_1=-2i|K|^4(2G\bar K+\bar GK),\\[2pt]
\Lambda_2=\dfrac{K^2}{3\bar K}(2G\bar K+\bar GK)\,a_G-K^3a_F,& M_2=-\dfrac{K^2}{3\bar K}(2G\bar K+\bar GK),\\[2pt]
\Lambda_3=-12i\,d\,a_G,& M_3=0 .\end{array}$$
The coefficients $X_j^0$ are polynomials in $c_1$, affine in $x$, with $X_j^0|_{c_1=0}=E_j$ (Proposition 7.12(a)), and

* (c1) $\Lambda_j-2a_GM_j=-6\,\partial E_j/\partial a_{FF}+6a_F\,\partial E_j/\partial a_{FFF}$;
* (c2) $\partial X_j^0/\partial a_{FFF}$ and $\partial X_j^0/\partial a_{FF}$ do not contain $c_1$;
* (c3) for all powers of $c_1$: $\partial_xX_j^0\cdot v=(-3i|K|^6,\ -\tfrac12K^3,\ 0)_j\,\tilde J$.

*Proof.* The program performs the substitution with $c_1$ as a symbol and asserts (a)–(c). $\square$

So, since $\alpha_0=\tilde J-2a_G\hat I$: **the singular terms of the sheared equations are a shift of the two constants
$(a_{FFF},a_{FF})$ by $(6a_F,-6)\cdot c_1\hat I/\epsilon'^2$, plus $c_1\epsilon'^{-2}M_j\tilde J$**, and fact (B) of Theorem 9′ holds for every $c_1$
with $\tilde J$ in the place of $J$. (For fixed $c_1\ne0$ the conservation law of Proposition 7.10 becomes an equation:
$(D_c+3c_1)\hat I=0$ forces $\hat I=0$ on a closed axis in the limit $\epsilon'\to0$. A first attempt at the shear, with
$h_{FF},h_{FFF}$ parametrised only approximately, seemed to leave singular terms that cannot be absorbed when $a_G\ne0$;
with the exact sheared constants there are none, by (a).)

**Theorem 9″ ($g/K$ real to leading order: $W|_\Gamma$ of higher order than $g$).** Let a family of solutions of levels
$\le4$ along closed axes be given, formal in $\varepsilon$ (integer powers), with $K=k_0+\varepsilon K_1+\dots$, $k_0>0$,
$$g=\varepsilon^p(\gamma+\dots),\quad \gamma\in\mathbb R\setminus\{0\},\qquad W|_\Gamma=4\operatorname{Im}(\bar Kg)=\varepsilon^q(w_*+\dots),\quad w_*\ne0,\quad q>p,$$
and let the sextupole $C$ and the octupole $O$ along the axis be formal power series in $\varepsilon$ (no negative powers).
Then:

(a) $K_m$ is constant for all $m<p/2$;

(b) $h_F=\varepsilon^{2p}\gamma^2/k_0^2+O(\varepsilon^{2p+1})>0$: the axis is not elliptic.

*Proof.* *Step 0 (an exact loop identity, and the shear).* $\mu:=g/K$ has weight 0, so it is periodic, and
$\operatorname{Im}\mu=\omega_0/\kappa^2$ with $\omega_0=\operatorname{Im}(\bar Kg)=W|_\Gamma/4$. By (L2), $\mu'=h_F-\mu^2+4i\omega_0Q/K^2$, and
$\operatorname{Im}(Q/K^2)=(\omega_0\kappa^{-2}-\tau)/(2\kappa^2)$ (from $Q=(g-K')/(2\bar K)$, $K=\kappa e^{i\Theta}$, $\Theta'=\tau$). Let
$c_1:=\langle\operatorname{Re}\mu\rangle$ (mean over the axis; $c_1=\varepsilon^p\gamma/k_0+O(\varepsilon^{p+1})$) and $\rho:=\operatorname{Re}\mu-c_1$. The real part
of the equation for $\mu$, and its mean, are
$$\rho'=(h_F-c_1^2)-2c_1\rho-\rho^2-\frac{\omega_0^2}{\kappa^4}+\frac{2\omega_0\tau}{\kappa^2},\qquad
h_F=c_1^2+\langle\rho^2\rangle+\omega_0^2\langle\kappa^{-4}\rangle-2\omega_0\langle\tau\kappa^{-2}\rangle. \tag{LM}$$
((LM) holds for every closed axis of a QS germ, with any sign of $h_F$: the first equation is the equation for $a'$
of Theorem 3(b), with $a=-\operatorname{Re}\mu/\omega_0$, and its mean is the torsion balance $\oint(\Delta\psi+2\tau)\kappa^{-2}ds=0$ of the attached
note `notes/torsion-obstruction.tex` with $\Delta\psi$ made explicit ($(\Delta\psi+2\tau)\kappa^{-2}=-a'$ by Theorem 3(d)). For
$h_F=-\Omega^2<0$ the second one is the torsion identity
$\oint(\tau-\Omega\cosh d)\kappa^{-2}ds=0$ of S4, item 1; it has the structure of the mean of the first-order Riccati equation of
the near-axis theory for the rotational transform on the axis, which I did not compare term by term with the
literature. **The axis is elliptic iff
$2\omega_0\langle\tau\kappa^{-2}\rangle>\langle(\operatorname{Re}\tfrac gK)^2\rangle+\omega_0^2\langle\kappa^{-4}\rangle$**; then $\Omega^2\le\langle\tau\kappa^{-2}\rangle^2/\langle\kappa^{-4}\rangle\le\langle\tau^2\rangle$ and
$|W|_\Gamma|\le8\,|\langle\tau\kappa^{-2}\rangle|/\langle\kappa^{-4}\rangle$, by maximising $2\omega_0\langle\tau\kappa^{-2}\rangle-\omega_0^2\langle\kappa^{-4}\rangle$ over $\omega_0$ and by Cauchy–Schwarz; a planar
closed axis is never elliptic.) Let $m\ge1$ be such that $K_j$ is constant for $j<m$
(these constants are put into $k_0$ and a constant rotation of the frame). Then $\tau=O(\varepsilon^m)$, $\kappa-k_0=O(\varepsilon^m)$,
and $\langle\tau\kappa^{-2}\rangle=O(\varepsilon^{2m})$, because the total torsion $\oint\tau\,ds$ of a closed curve at distance $O(\varepsilon^m)$ from a
circle is $O(\varepsilon^{2m})$ (proof of Proposition 7.8(d)) and $\tau\,(\kappa^{-2}-k_0^{-2})=O(\varepsilon^{2m})$. In the first equation of (LM) the non-constant part of the right side is
$O(\varepsilon^{q+m})$ up to the terms $2c_1\rho+\rho^2$, which are of higher order than $\rho'$ ($\rho$ has mean zero); so
$\rho=O(\varepsilon^{q+m})$. Put $\epsilon'^2:=\varepsilon^q$ and
$$G:=\frac{g-c_1K}{\epsilon'^2}=K\Big(\frac{\rho}{\epsilon'^2}+\frac{i\,\omega_0}{\epsilon'^2\kappa^2}\Big),\qquad
\tilde\eta:=\frac{h_F-c_1^2}{\epsilon'^2}=O(\varepsilon^{2m})+O(\epsilon'^2)\quad\text{by (LM)}.$$
$G$ is a formal power series, $G=\tilde\gamma+O(\varepsilon)$ with $\operatorname{Im}\tilde\gamma=w_*/(4k_0)\ne0$, and $\operatorname{Re}(G/K)=O(\varepsilon^m)$.
*(a) implies (b):* if $K_j$ is constant for all $j<p/2$, (LM) holds with some $m\ge p/2$, so
$h_F-c_1^2=O(\varepsilon^{2q})+O(\varepsilon^{q+2m})=O(\varepsilon^{2p+1})$, as $q>p$.

For (a), let $m<p/2$, let $K_j$ be constant for $j<m$, and suppose that $K_m$ is not constant. Then
$Q=\varepsilon^mQ_m+\dots$ with $Q_m=-K_m'/(2k_0)\ne0$, and $c_1=O(\varepsilon^p)$, $\epsilon'^2=O(\varepsilon^{p+1})$ are of higher order than $\varepsilon^{2m}$.
Use the parametrisation of Proposition 7.15 with these $c_1$, $\epsilon'$, $G$ (so $\eta=\tilde\eta/\epsilon'^2$, which may be large).

*Step 1 (the constants are in case II).* By Proposition 7.15(b), $\bar K^2C=\tfrac d6(a_FK+a_GG)+c_0$, where $c_0$ is a
polynomial in $K,g$ and the jets of $Q$. $K$ and $G$ are linearly independent over $\mathbb R$, uniformly in $\varepsilon$
($\operatorname{Im}(G/K)\to\operatorname{Im}\tilde\gamma/k_0\ne0$); so, $C$ being a power series, $a_F$ and $a_G$ are power series. Then $O_0$ and $w_0$ are
power series (polynomials in $K,G$, the jets of $Q$, $a_F,a_G,c_1,\epsilon'^2$ and $\epsilon'^2\eta=\tilde\eta$). So the boundedness of $O$ gives
$\tilde X=O(\epsilon'^2)$, and $w_{11}=0$ gives $|K|^2\tilde J+2\delta_1\operatorname{Re}(\bar KG)+\delta_2|G|^2=O(\epsilon'^2)$. With $z:=G/K$ and
$y:=\tilde J+2\delta_1\operatorname{Re}z+\delta_2(\operatorname{Re}z)^2$ these say $y-\delta_2(\operatorname{Im}z)^2+2i\operatorname{Im}z\,(\delta_1+\delta_2\operatorname{Re}z)=O(\epsilon'^2)$ and
$y+\delta_2(\operatorname{Im}z)^2=O(\epsilon'^2)$, and $\operatorname{Im}z\to\operatorname{Im}\tilde\gamma/k_0\ne0$. Hence, in this order, $\delta_2,\ y,\ \delta_1,\ \tilde J$ are $O(\epsilon'^2)$
(the constants are Laurent series a priori; no lower powers can occur), and $\alpha_0=\tilde J-2a_G\hat I$ is a power series. So the constants are in case II,
$\delta_1=\epsilon'^2d_{FG}$, $\delta_2=\epsilon'^2d_{GG}$ with power series $d_{FG},d_{GG}$, and $\tilde J=O(\epsilon'^2)$ along the axis.

*Step 2 (level 3).* By Proposition 7.15(b) and $\mathcal C_3=0$,
$$\frac{d\hat I}{ds}+3c_1\hat I=\epsilon'^2\Big[\tfrac12c_2-\frac{T}{2\epsilon'^2|K|^4}\Big],\qquad c_2:=a_{FF}-2a_F\eta,$$
where $T/\epsilon'^2$ is a polynomial in bounded quantities ($\eta$ enters as $\epsilon'^2\eta=\tilde\eta$) whose non-constant part is $O(\varepsilon^m)$,
and $c_2$ is a constant. $\hat I$ is periodic (weight 0). Hence: (i) $\hat I=\iota_0+O(\epsilon'^2\varepsilon^m)$ with the constant
$\iota_0:=\langle\hat I\rangle$, a power series; (ii) the mean gives $c_2-6\iota=O(1)$ with $\iota:=c_1\iota_0/\epsilon'^2$ (which may be large);
(iii) since $\hat I=I_3+O(c_1)$ and $d/ds=D_0+O(c_1)+O(\epsilon'^2)+O(\tilde\eta)$ on these quantities, $D_0I_3=O(c_1)+O(\epsilon'^2)+O(\tilde\eta)$,
which is of higher order than $\varepsilon^m$: the modes of $K_m$ are in the kernel of the row of $\mathcal C_3$ (Proposition 7.8(c) with
$\tilde\gamma$ in the place of $\gamma$).

*Step 3 (the singular terms and the large constants drop out).* Put $c_3:=a_{FFF}-3\alpha_0\eta$ and
$$x'':=(c_3+6a_F\iota,\ c_2-6\iota,\ 0),\qquad\text{so that}\qquad x=x''+\eta\,v+\iota\,(-6a_F,6,0).$$
$X_j^0$ is affine in $x$; by (c3), (c2), (c1): $X_j^0(x)=X_j^0(x'')+\eta\,c_j\tilde J-\iota\,(\Lambda_j-2a_GM_j)$ with
$c_j=(-3i|K|^6,-\tfrac12K^3,0)$. With $\alpha_0=\tilde J-2a_G\hat I$ in the singular term of Proposition 7.15(c), the equations
$X_j=0$ become
$$0=X_j^0(x'')+\frac{c_1}{\epsilon'^2}(\hat I-\iota_0)(\Lambda_j-2a_GM_j)+\frac{c_1}{\epsilon'^2}M_j\tilde J+\eta\,c_j\tilde J+\sum_{k\ge1}\epsilon'^{2k}X_j^{(2k)}(x).$$
Here $\hat I-\iota_0=O(\epsilon'^2\varepsilon^m)$ and $\tilde J=O(\epsilon'^2)$, so the second and third terms are $O(c_1)$; $\eta c_j\tilde J=O(\tilde\eta)$; the
higher coefficients are affine in $x$ (up to terms $O(\epsilon'^4\eta^2)=O(\tilde\eta^2)$ in $X_3$), so the sum is
$O(\epsilon'^2)(1+|x''|)+O(\tilde\eta)+O(\epsilon'^2\iota)$, and $\epsilon'^2\iota=c_1\iota_0=O(c_1)$; finally $X_j^0(x'')=E_j(x'')+O(c_1)(1+|x''|)$. The
second component of $x''$ is bounded by Step 2; $a_{FFF}$ enters only $E_1,E_2$, with the coefficients $-i|K|^6$,
$-\tfrac16K^3$, so the constant part of $X_1=0$ shows that the first component is bounded too. Therefore
$$X_j=E_j(x'')+r_j,\qquad r_j=O(c_1)+O(\epsilon'^2)+O(\tilde\eta)=O(\varepsilon^{2m}),$$
with bounded constants $x''$, and the part of order $\varepsilon^{2m}$ of $r_j$ comes from the terms $O(\tilde\eta)$ alone and is constant
along the axis (the coefficient of $\varepsilon^{2m}$ in $\tilde\eta$ times polynomials evaluated on the circle; $\tilde J/\epsilon'^2$ is constant on
the circle).

*Step 4.* From here the proof is that of Theorem 9′, Steps 3 and 4, with $\tilde\gamma$ in the place of $\gamma$ and $x''$ in the
place of $x'$: the parts of order $<\varepsilon^{2m}$, and of order $\varepsilon^{2m}$ and non-zero frequency, of $X_j=0$ are those of
$E_j(x'')=0$; in the sheared (L2) the terms $c_1K$, $c_1G$, $\epsilon'^2G$ are of higher order than $\varepsilon^{2m}$ and $\epsilon'^2\eta K=\tilde\eta K$ is
constant at the order $\varepsilon^{2m}$, so $Q_m$, $G_m$, $Q_{2m}$, $G_{2m}$ are related to $K_m,K_{2m}$ as there (at non-zero
frequencies); and level 3 is used in the form of Step 2 (iii). The certificates of Proposition 7.12(b) hold
identically in the five constants, so they apply with $x''$: the leading value of $a_G$ is 0 and
$\mathcal Q_\nu((\operatorname{Im}\tilde\gamma)^2a_F^2)=0$ for every frequency of $K_m$; then $\alpha_0=\tilde J-2a_G\hat I$ vanishes to leading order, as required
in Proposition 7.14, and the second-order equations at twice the largest frequency force its amplitude to
vanish. So $K_m$ is constant, a contradiction. $\square$

(Independent check of Proposition 7.15(c) and of Step 3, `code/shear_num.py`, floating point: the *original*
polynomials are evaluated with the original constants, computed from the sheared ones by the formulas of
Proposition 7.15, on a sheared first-order ansatz with $c_1=\pm\tfrac12\ldots\tfrac45\,\varepsilon^p$, $\epsilon'^2=\varepsilon^q$, $(p,q)=(3,4),(2,3)$, so that
$c_1/\epsilon'^2$ is between 10 and 80, with and without large constants along $v$, with $a_G\ne0$ and $a_G=0$. The first-order
parts of $X_1,X_2$ then differ from the symbolic first-order values of $E_1,E_2$ by factors of order 1 to 5, growing
like $c_1/\epsilon'^2$; after subtraction of $c_1\epsilon'^{-2}(\Lambda_j\hat I+M_j\alpha_0)$ and of $\eta c_j\tilde J$, evaluated numerically on the same ansatz, the
relative differences are $7\cdot10^{-2}$, $2\cdot10^{-2}$, $4\cdot10^{-3}$ in $E_1$ and $2\cdot10^{-1}$, $5\cdot10^{-2}$, $10^{-2}$ in $E_2$ for
$\varepsilon=4\cdot10^{-2},2\cdot10^{-2},10^{-2}$. Smaller $\varepsilon$ cannot be used in double precision. The loop identity (LM) reproduces
$h_F=4|Q|^2-\tau_0^2$ of Lemma 6.1 for Killing germs: there $\mu=i\tau_0+2\bar KQ/K$ is constant.)

**Corollary 9.1 (formal families of closed axes near a circle).** Let a family of solutions of levels $\le4$ along
closed axes be given, formal in $\varepsilon$ (integer powers), such that $K=k_0+O(\varepsilon)$ with a constant $k_0>0$ (the axes
converge to a circle, possibly multiply covered), $W|_\Gamma$ is not the zero series, and the sextupole and the octupole
along the axis are formal power series (bounded 4-jets of the potential at the axis). Then $h_F>0$ for small
$\varepsilon\ne0$: **the axis is hyperbolic. No elliptic axis of a quasisymmetric germ bifurcates from a circle within such a
family.** More precisely, if $g=\varepsilon^p(\gamma_p+\dots)$ with $\gamma_p\ne0$, then $\gamma_p$ is constant, $h_F=\varepsilon^{2p}|\gamma_p|^2/k_0^2+O(\varepsilon^{2p+1})$, and
the axis is a circle up to terms of order $\varepsilon^{\lceil p/2\rceil}$ in the deviation ($K_m$ is constant for $m<p/2$; by
Theorem 10 below, for $p\ge1$ it is a circle to all orders).

*Proof.* $g$ is not the zero series because $W|_\Gamma=4\operatorname{Im}(\bar Kg)$ is not; let $p\ge0$ be its order. If $p=0$: at
$\varepsilon=0$ the axis is a circle, $\tau=0$ and $\kappa=k_0$, so the first equation of (LM) (proof of Theorem 9″) is
$\rho'=\text{const}-2c_1\rho-\rho^2$, whose only periodic solution with mean zero is $\rho=0$; then (LM) gives
$h_F|_{\varepsilon=0}=c_1^2+\omega_0^2/k_0^4=|\gamma_0|^2/k_0^2>0$. Let $p\ge1$. By (L2) and the loop identity of
Proposition 7.8(d), $h_F=O(\varepsilon^{p+1})$, so $\gamma_p'=0$. If $p=1$: Theorem 9 (i). If $\operatorname{Im}\gamma_p\ne0$ and $p\ge2$: Theorems 9, 9′,
whose hypothesis on the constants follows from the boundedness of $C$ and $O$ by Remark 1 after Theorem 9
(with $\epsilon'^2=\varepsilon^p$). If $\gamma_p$ is real: $W|_\Gamma=O(\varepsilon^{p+1})$ and Theorem 9″ applies. (For $p\ge1$, Theorem 10 below gives the
statement again, in one stroke: $K,g,Q$ are constant, so $h_F=|g|^2/|K|^2$.) $\square$

*Remark (families of pairs).* The corollary applies to the Taylor series in $\varepsilon$ of an actual family. Let
$(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$, $\varepsilon\in(0,\varepsilon_0)$, be QS germs along closed axes $\Gamma_\varepsilon$ such that the Taylor coefficients of the potential
along the axis up to order 4, i.e. $K,Q,C,O$ as functions of the arclength parameter (normalised to a fixed
period), and $g$ extend to $C^\infty$ functions of $\varepsilon\in[0,\varepsilon_0)$, with $K|_{\varepsilon=0}=k_0>0$ constant (the axes converge to a
circle), and let the function $\varepsilon\mapsto W|_{\Gamma_\varepsilon}$ not be flat at $\varepsilon=0$. Then all constants of levels $\le4$ have asymptotic
Laurent expansions in $\varepsilon$: $h_F=(g'+2\bar gQ)/K$ is smooth; $\omega_F,\omega_G$ are determined by $C$, and $\ell_{FF},\ell_{FG},\ell_{GG}$ by $O$ and
$w_{11}=0$, through linear equations whose determinants are powers of $W|_\Gamma$ (Proposition 7.10(b); this is the
computation in Step 1 of the proof of Theorem 9″); $h_{FF}$ and $h_{FFF}$ are determined by $\mathcal C_3=0$ and $e_{12}=0$. So the
Taylor series form a formal family as in the corollary, $h_F(\varepsilon)=\varepsilon^{2p}|\gamma_p|^2/k_0^2+O(\varepsilon^{2p+1})$ as a function, and $\Gamma_\varepsilon$ is
hyperbolic for small $\varepsilon>0$. This is the case, for instance, for pairs $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$ with $\mathbf B_\varepsilon$ smooth in $\varepsilon$ up to $\varepsilon=0$
near a circle $\Gamma_0$ and axes $\Gamma_\varepsilon\to\Gamma_0$ depending smoothly on $\varepsilon$ up to $\varepsilon=0$: nothing is assumed on the limit field
except that $\Gamma_0$ is a circle, and no analyticity is needed. Compare Theorem 8′, which assumes an analytic family of
pairs on a fixed tube starting at an axisymmetric field, and concludes more (a continuous symmetry).

The proofs of Theorems 9′ and 9″ restrict $m$ ($m\le p/2$, resp. $m<p/2$) only for convenience: with that restriction
the remainders are of higher order than the equations used. Without it they are of the same order, but they have
no part at the frequencies used. This gives the following stronger statement, which contains part (a) of both
theorems and makes the conclusion of Corollary 9.1 a statement about the whole axis.

**Theorem 10 (formal rigidity of the circle among solutions of levels $\le4$).** Let a family of solutions of levels
$\le4$ along closed axes be given, formal in $\varepsilon$ (integer powers), with $K=k_0+O(\varepsilon)$, $k_0>0$ constant, $g=O(\varepsilon)$ (so
$W|_\Gamma\to0$), $W|_\Gamma$ not the zero series, and sextupole and octupole formal power series. Then **$K$, $g$ and $Q$ are
constant along the axis, to all orders in $\varepsilon$.** Hence, to all orders: the axes are circles; the strain of
$\mathbf u$ vanishes on the axis (Theorem 3(c): the curve $z(s)$ in the hyperbolic plane is a point); $C$ and $O$ are
constant along the axis, so the transverse 4-jet of the potential along the axis is invariant under the rotations
about the axis of the circle; and $h_F=|g|^2/\kappa^2>0$.

*Proof.* *(1) Reduction.* It suffices to show that $K_m$ is constant for every $m\ge1$. Indeed, then $\kappa$ is constant
and $\tau=0$, and the first equation of (LM) is $\rho'=\text{const}-2c_1\rho-\rho^2$ with $c_1=O(\varepsilon)$, $\rho=O(\varepsilon)$, $\langle\rho\rangle=0$; at the
lowest order at which $\rho$ does not vanish this gives $\rho_j'=$ const, so $\rho_j=0$. Hence $\rho=0$, $g/K$ is constant, and
$Q=(g-K')/(2\bar K)=g/(2\bar K)$ is constant; then $g'=0=h_FK-2\bar gQ$ gives $h_F=|g|^2/|K|^2$, and $C$, $O$ are polynomials in
constant quantities.

*(2) One setting for all cases.* Let $p\ge1$ be the order of $g$ and $q\ge p$ that of $W|_\Gamma$; put $\epsilon'^2:=\varepsilon^q$,
$c_1:=\langle\operatorname{Re}(g/K)\rangle=O(\varepsilon^p)$, $G:=(g-c_1K)/\epsilon'^2$ and $\tilde\eta:=(h_F-c_1^2)/\epsilon'^2$, as in the proof of Theorem 9″ (for $q=p$
the shear is not necessary, but Proposition 7.15 holds for every $c_1$). Let $m\ge1$, let $K_j$ be constant for $j<m$,
and suppose that $K_m$ is not constant. In the proof of Theorem 9″, Step 0 (up to the properties of $G$ and
$\tilde\eta$), Step 1, Step 2 (i), (ii) and the identity for $X_j$ in Step 3 use neither that $\gamma$ is real, nor $q>p$, nor
any relation between $m$, $p$ and $q$. They give: $c_1$, $\epsilon'^2$ and $\tilde\eta=O(\varepsilon^{2m})+O(\epsilon'^2)$ are constants of positive order in
$\varepsilon$; the constants $a_F,a_G,\alpha_0,d_{FG},d_{GG}$ and $x''$ are bounded; $G$ is bounded with $\operatorname{Im}(G/K)\to\operatorname{Im}\tilde\gamma/k_0\ne0$; and
$$X_j=E_j(x'')+c_1R_{j1}+\epsilon'^2R_{j2}+\tilde\eta R_{j3}\ \ (j=1,2,3),\qquad D_0I_3=c_1R_{01}+\epsilon'^2R_{02}+\tilde\eta R_{03},$$
$$K'+2\bar KQ=c_1K+\epsilon'^2G,\qquad G'+2\bar GQ=\tilde\eta K-c_1G,$$
where every $R$ is a polynomial, with bounded constant coefficients, in $K,\bar K,1/K,1/\bar K,G,\bar G$, the jets of
$Q,\bar Q$ and the two functions $y_1:=(\hat I-\iota_0)/\epsilon'^2$, $y_2:=\tilde J/\epsilon'^2$. (From Step 3:
$\tfrac{c_1}{\epsilon'^2}(\hat I-\iota_0)(\Lambda_j-2a_GM_j)=c_1y_1(\dots)$, $\tfrac{c_1}{\epsilon'^2}M_j\tilde J=c_1M_jy_2$, $\eta c_j\tilde J=\tilde\eta c_jy_2$,
$X_j^0(x'')=E_j(x'')+c_1(\dots)$, and $\epsilon'^{2k}X_j^{(2k)}(x)$, $k\ge1$, is $\epsilon'^2(\dots)+\tilde\eta(\dots)+c_1\iota_0(\dots)$ by the decomposition of $x$; for
level 3, Step 2 and $\hat I=I_3+c_1(\tfrac32-2|Q|^2/|K|^2)$.) Here $y_2$ is a polynomial in the fields by the $w_{11}$-equation
(Proposition 7.15(b)), and $y_1$ is the periodic solution with mean zero of $y_1'+3c_1y_1=-[T/(2\epsilon'^2|K|^4)]_{\rm osc}$.

*(3) Frequencies.* By the two equations for $K',G'$, in which $c_1,\epsilon'^2,\tilde\eta$ have positive order, the non-constant
parts of $Q$ and $G$ are determined order by order by that of $K$: they start at the order $\varepsilon^m$, and at the orders
below $\varepsilon^{2m}$ they depend linearly on the non-constant parts of $K_m,K_{m+1},\dots$ (products of two non-constant
parts have order $\ge2m$), with the limit relations $Q=-K'/(2k_0)$, $G'=-2\bar{\tilde\gamma}Q$ at the leading order. The same
holds for $y_1$ and $y_2$. Therefore, if $P$ is a polynomial in these functions with bounded constant
coefficients and $\theta$ is a constant of positive order: (i) $\theta P$ has no non-constant part at the orders $\le\varepsilon^m$;
(ii) if $\nu_0$ is the largest frequency of $K_m$ and $K_{m+1},\dots,K_{m+i-1}$ have no modes of frequency $\pm2\nu_0$, then
$\theta P$ has no part of frequency $\pm2\nu_0$ at the orders $\le\varepsilon^{m+i}$, for $i\le m$. The same is true for the terms of
$E_j(x'')$ and $D_0I_3$ that contain a part of positive order of a constant, or the constant part of $Q$ (which is
of positive order, and may be larger than $\varepsilon^m$).

*(4) Conclusion.* By (3), applied to $\theta=c_1,\epsilon'^2,\tilde\eta$: the parts of order $\varepsilon^0$; of order $\varepsilon^m$ and frequency $\nu\ne0$;
of order $\varepsilon^{m+i}$, $0<i<m$, and frequency $2\nu_0$; and of order $\varepsilon^{2m}$ and frequency $2\nu_0$, of $X_j=0$ and of level 3
are those of $E_j(x'')=0$ and $D_0I_3=0$ with the leading values of the constants, and at these orders and
frequencies $Q$, $G$ are related to $K$ by the limit relations. These are the equations used in Steps 3 and 4 of
the proof of Theorem 9′. First order: the leading value of $a_G$ is 0 and $\mathcal Q_\nu((\operatorname{Im}\tilde\gamma)^2a_F^2)=0$ for every frequency
$\nu$ of $K_m$; so $K_m$ has at most two frequencies (proof of Theorem 9 (iii)); let $\nu_0$ be the largest. By induction
on $i$, $K_{m+i}$ has no mode $\pm2\nu_0$ for $0<i<m$ (it would satisfy the homogeneous first-order equations at the
frequency $2\nu_0$, and $\mathcal Q_{\nu_0}$, $\mathcal Q_{2\nu_0}$ have no common root). Second order: the six equations of
Proposition 7.14 at the frequency $2\nu_0$ force the amplitude of the mode $\nu_0$ to vanish. This contradicts the
choice of $m$. $\square$

(Independent check of the new point, `code/thin_tube4_num.py`, last block: with $W$-scale $\epsilon'^2=\varepsilon$ and deviation
$\varepsilon$, so that $W|_\Gamma$ is much larger than the squared deviation and $Q$ has a constant part of the order of its
oscillating part, the first-order parts of $X_1,X_2$ evaluated directly agree with the symbolic first-order
values of $E_1,E_2$ up to relative differences $0.28$, $0.09$, $0.03$ for $\varepsilon=3\cdot10^{-2},10^{-2},3\cdot10^{-3}$: proportional to $\varepsilon$,
as (3) predicts. Second order, `code/thm10_num.py`: on one and the same second-order ansatz, the parts of
frequency $\pm2\nu$ and order $\varepsilon^2$ of $X_1,X_2$ are computed for the $W$-scales $\epsilon'^2=\varepsilon,\varepsilon^2,\varepsilon^3$; they differ from
each other by relative amounts proportional to $\epsilon'^2$ ($5\cdot10^{-2}$, $2\cdot10^{-2}$, $10^{-2}$ between $\epsilon'^2=\varepsilon$ and $\varepsilon^3$ for
$\varepsilon=4\cdot10^{-2},2\cdot10^{-2},10^{-2}$; $2\cdot10^{-3}$, $5\cdot10^{-4}$, $10^{-4}$ between $\varepsilon^2$ and $\varepsilon^3$), although for $\epsilon'^2=\varepsilon$ the quadrupole has
a constant part as large as its oscillating part.)

For a family of pairs as in the Remark after Corollary 9.1, with $W|_{\Gamma_\varepsilon}\to0$, this says: the curvature of $\Gamma_\varepsilon$
differs from a constant, and its torsion from zero, by functions that are flat in $\varepsilon$ at $\varepsilon=0$. If the near-axis
data are real-analytic in $\varepsilon$ at $\varepsilon=0$, uniformly along the axis, there are no flat terms: for small $\varepsilon$ the axes
$\Gamma_\varepsilon$ are circles, and $K,g,Q,C,O$ are constant along them. For a QS germ this is the Killing property, by
Lemma 6.1(ii) (constant $\kappa,\tau$ and Frenet quadrupole on an arc of the axis imply that $\mathbf u$ is Killing):

**Corollary 10.1 (analytic families of pairs near a circle are symmetric).** Let $(\mathbf B_\varepsilon,\mathbf u_\varepsilon)$, $\varepsilon\in(0,\varepsilon_0)$, be QS
germs along closed axes $\Gamma_\varepsilon$ whose near-axis data $K,g,Q,C,O$ (functions of the arclength normalised to a fixed
period) extend real-analytically in $\varepsilon$ to $\varepsilon=0$, with $\Gamma_0$ a circle, $W|_{\Gamma_\varepsilon}\to0$ and $W|_{\Gamma_\varepsilon}\ne0$. Then for small $\varepsilon$ the
field $\mathbf u_\varepsilon$ is Killing: $\Gamma_\varepsilon$ is a circle, the pair is invariant under the rotations about its axis, and the
axis is hyperbolic ($h_F=|g|^2/\kappa^2>0$).

*Proof.* The Taylor series in $\varepsilon$ form a formal family as in Theorem 10. So all Taylor coefficients of $K$ are
constant along the axis, and $K$, being analytic in $\varepsilon$, is constant along the axis for small $\varepsilon$: $\Gamma_\varepsilon$ is a circle.
On a circle $\rho'=\text{const}-2c_1\rho-\rho^2$ has only constant periodic solutions, so $g/K$ and $Q=g/(2\bar K)$ are constant.
Lemma 6.1(ii) applies. $\square$

Compared with Theorem 8′ (analytic families of pairs on a fixed tube, starting at an axisymmetric field), this
needs no tube, no assumption on the limit field and only the analyticity of the data up to order 4 on the axis;
it assumes that sextupole and octupole stay bounded.

*From families to neighbourhoods.* Theorem 10 is about one-parameter families. In a finite-dimensional
real-analytic family of curves it gives a neighbourhood statement, by the curve selection lemma.

**Theorem 11 (the circle is isolated in every finite-dimensional analytic family of axes).** Let $Z\subset\mathbb R^D$
be open and let $z\mapsto\Gamma_z$ be a real-analytic family of closed curves in $\mathbb R^3$ of length $2\pi N$ with positive
curvature, in the sense that curvature and torsion as functions of the arclength, $(\kappa_z,\tau_z)$, depend
analytically on $z$ as elements of $H^8(\mathbb R/2\pi N\mathbb Z)^2$ (for instance: curves given by trigonometric polynomials
of bounded degree in some parameter, with the coefficients as $z$, rescaled to length $2\pi N$). Let $\Gamma_{z_0}$ be the
$N$-fold unit circle. For every $M>0$ there are a neighbourhood $Z_0$ of $z_0$ and $\delta>0$ such that: if for some
$z\in Z_0$ there is a solution of levels $\le4$ along $\Gamma_z$ with
$$0<|W|_\Gamma|\le\delta,\qquad \big|\langle\operatorname{Re}(g/K)\rangle\big|\le\delta,\qquad \sup|C|\le M,\qquad \sup|O|\le M,$$
then $\Gamma_z$ is a circle (and $K,g,Q$ are constant along it).

**Corollary 11.1 ((N) near the circle, in finite-dimensional families of axis shapes).** In the situation of
Theorem 11, after shrinking $Z_0$: if $z\in Z_0$ and $\Gamma_z$ is not a circle, then $\Gamma_z$ is not the axis of a pair as in
(N) (normalised to $|\mathbf B|=1$ on the axis) whose sextupole and octupole along the axis are bounded by $M$. A
circular, indeed any planar, closed axis is never elliptic (formula (LM) with $\tau=0$). So **no pair as in (N) with
sextupole and octupole bounded by $M$ has its axis in $\{\Gamma_z:z\in Z_0\}$.**

**Corollary 11.2 (quasisymmetric implies Killing, in the same class).** In the situation of Theorem 11, let
$(\mathbf B,\mathbf u)$ be a QS germ along $\Gamma_z$, $z\in Z_0$, whose data satisfy the four inequalities of Theorem 11. Then
$\mathbf u$ is a Killing field (a rotation about the axis of the circle $\Gamma_z$).

*Proof of Corollary 11.2.* By Theorem 11 $\Gamma_z$ is a circle; by the uniqueness in (R) below, $\mathsf m=0$, so $g/K$ and
$Q=g/(2\bar K)$ are constant; Lemma 6.1(ii). $\square$

*Proof of Corollary 11.1.* For an elliptic axis $h_F<0$, so by (LM)
$c_1^2+\omega_0^2\langle\kappa^{-4}\rangle<2\omega_0\langle\tau\kappa^{-2}\rangle\le2|\omega_0|\sup|\tau|\,\langle\kappa^{-2}\rangle$. Hence $|W|_\Gamma|=4|\omega_0|<8\sup|\tau|\sup\kappa^2$ and, with
$\langle\kappa^{-2}\rangle^2\le\langle\kappa^{-4}\rangle$, $|c_1|<2\sup|\tau|$. Both are $\le\delta$ for $z$ close to $z_0$, and $W\ne0$ on the axis of a pair as in (N).
A planar closed axis has $h_F\ge0$ by (LM). $\square$

*Proof of Theorem 11.* *(1) A finite-dimensional analytic set.* Fix $\sigma=\pm1$ (the sign of $W|_\Gamma$) and put
$e:=|\omega_0|$, so that $g=c_1K+eG$ with $G=K(\mathsf m+i\sigma/\kappa^2)$, $\mathsf m:=(\operatorname{Re}(g/K)-c_1)/e$, $\langle\mathsf m\rangle=0$, and, by (LM),
$$\mathsf m'=\tilde\eta-2c_1\mathsf m-e\,\mathsf m^2-\frac{e}{\kappa^4}+\frac{2\sigma\tau}{\kappa^2},\qquad h_F=c_1^2+e\,\tilde\eta. \tag{R}$$
Conversely (R) is equivalent to (L2) for $g:=c_1K+eG$, $Q:=(g-K')/(2\bar K)$ (the imaginary part of the equation for
$g/K$ holds identically; numerical check of this and of (LM): `code/check_riccati.py`). *The periodic solution of (R) with mean zero is unique, together with $\tilde\eta$:* for two
solutions the difference $\mathsf d$ satisfies $(\mathsf dE)'=(\tilde\eta_1-\tilde\eta_2)E$ with $E=\exp\int(2c_1+e\,\mathsf m_1+e\,\mathsf m_2)>0$; $\mathsf d$ has mean
zero, so it vanishes at some $s_0$ and at $s_0+2\pi N$, and $\mathsf dE$ is monotone, hence zero. By the analytic implicit
function theorem (the linearisation of (R) at $\kappa=1$, $\tau=0$, $c_1=e=0$, $\mathsf m=0$ is $(\delta\mathsf m,\delta\tilde\eta)\mapsto\delta\mathsf m'-\delta\tilde\eta$, an
isomorphism from mean-zero functions and constants onto functions), $\mathsf m$ and $\tilde\eta$ are analytic functions of
$(z,c_1,e)$ near $(z_0,0,0)$, with values in $H^9$ and $\mathbb R$; so are $K=\kappa e^{i\Theta}$ ($\Theta'=\tau$), $G$, $g$, $Q$ and the
derivatives of $Q$ up to the fourth, as functions on $[0,2\pi N]$. Now use the constants of Proposition 7.15 (with
$\epsilon'^2=e$) and of Theorem 9″, Step 3: for given $(z,c_1,e)$ with $e>0$, the eight constants of levels $\le4$ are in
bijection with $\tilde\eta$ (determined above) and
$\vartheta:=(a_F,a_G,\alpha_0,d_{FG},d_{GG},x''_1,x''_2)\in\mathbb R^7$, where $\delta_j=e\,d_{\cdot}$ and
$x=x''+\tfrac{\tilde\eta}{e}v+\tfrac{c_1\iota_0}{e}(-6a_F,6,0)$, $\iota_0:=\langle\hat I\rangle$. Define $y_2$ by the $w_{11}$-equation,
$y_2:=-\big[\tfrac{w_0}{2id}+2d_{FG}\operatorname{Re}(\bar KG)+d_{GG}|G|^2\big]/|K|^2$ (Proposition 7.15(b); $d=2i\sigma$), and $y_1$ as the periodic
solution with mean zero of $y_1'+3c_1y_1=[\tfrac12x''_2-T/(2e|K|^4)]_{\rm osc}$ ($T/e$ is a polynomial). All these are analytic
in $(z,c_1,e,\vartheta)$ near $\{z_0\}\times\{0\}\times\{0\}\times\mathbb R^7$. By Proposition 7.15 and the computation in Step 3 of the proof
of Theorem 9″, for $e>0$ the equations of levels $\le4$ are equivalent to
$$\tilde J-e\,y_2=0,\qquad \hat I-\iota_0-e\,y_1=0,\qquad \tfrac12x''_2-\langle T/(2e|K|^4)\rangle=0,\qquad X_1^{\rm reg}=0,\quad X_2^{\rm reg}=0,$$
where $X_j^{\rm reg}:=X_j^0(x'')+c_1(\Lambda_j-2a_GM_j)y_1+c_1M_jy_2+\tilde\eta c_jy_2+\sum_{k\ge1}e^{k}X_j^{(2k)}(x)$ is a polynomial in the fields,
$y_1,y_2$ and $c_1,e,\tilde\eta,\iota_0,\vartheta$ (the coefficients $X_j^{(2k)}$ are affine in $x$ and carry the factor $e^k$, $k\ge1$).
The left sides are analytic maps $\mathfrak F_1,\dots,\mathfrak F_5$ of $(z,c_1,e,\vartheta)$ into $H^1(0,2\pi N)$ or $\mathbb R$ (compositions of the
analytic map $z\mapsto(\kappa_z,\tau_z)$, the implicit functions, products, quotients by $K,\bar K$, derivatives and means),
defined also for $e\le0$. So
$$\mathcal S:=\{(z,c_1,e,\vartheta):\ \mathfrak F=0\}=\Big\{\textstyle\sum_i\|\mathfrak F_i\|_{L^2}^2=0\Big\}$$
is the zero set of one real-analytic function on an open set of $\mathbb R^{D+9}$, its points with $e>0$ are exactly the solutions
of levels $\le4$ along the curves $\Gamma_z$ with $\operatorname{sgn}W|_\Gamma=\sigma$, and
$\mathcal S^*:=\mathcal S\cap\{e>0\}\cap\{\Gamma_z\text{ is not a circle}\}$ is semianalytic ($\Gamma_z$ is a circle iff the analytic function
$\|\kappa_z-\langle\kappa_z\rangle\|_{L^2}^2+\|\tau_z\|_{L^2}^2$ vanishes).

*(2) Bounds.* For a solution with $\sup|C|,\sup|O|\le M$ and $(z,c_1,e)$ near $(z_0,0,0)$ the vector $\vartheta$ lies in a
compact set depending only on $M$: $a_F,a_G$ by $\bar K^2C=\tfrac d6(a_FK+a_GG)+c_0$ and $\operatorname{Im}(G/K)=\sigma/\kappa^2$; then
$d_{FG},d_{GG},y_2$ by $O=\tfrac{d}{24\bar K^2}(K^2y_2+2d_{FG}GK+d_{GG}G^2)+O_0$ and the definition of $y_2$, as in Step 1 of the
proof of Theorem 9″; $\alpha_0=e\,y_2-2a_G\hat I$; $x''_2$ by the third equation; $x''_1$ by the mean of $X_1^{\rm reg}=0$, in
which it has the coefficient $-i|K|^6$.

*(3) Curve selection.* Suppose the theorem fails for some $M$. Then there are solutions with $z_j\to z_0$,
$c_{1,j}\to0$, $e_j\to0$, $e_j>0$, $\Gamma_{z_j}$ not circles, the same sign $\sigma$ for all $j$, and $\vartheta_j$ in the compact set of
(2). A subsequence converges
to a point $p_\infty=(z_0,0,0,\vartheta_\infty)$, which lies in the closure of $\mathcal S^*$. By the curve selection lemma for
semianalytic sets (Łojasiewicz, *Ensembles semi-analytiques*, 1965; for semialgebraic sets: Milnor, *Singular
points of complex hypersurfaces*, §3) there is a real-analytic arc $t\mapsto p(t)$, $t\in[0,t_0)$, with $p(0)=p_\infty$ and
$p(t)\in\mathcal S^*$ for $t>0$. Its Taylor series at $t=0$ is a formal family of solutions of levels $\le4$ along closed axes
as in Theorem 10: $K\to1$, $g=c_1K+eG=O(t)$, $W|_\Gamma=4\sigma e(t)$ is not the zero series, and $C$, $O$ are power series
because $a_F,a_G,d_{FG},d_{GG},y_2$ are analytic in $t$. By Theorem 10 all Taylor coefficients of $K$ are constant
along the axis; so the Taylor series of $\kappa_{z(t)}-\langle\kappa_{z(t)}\rangle$ and of $\tau_{z(t)}$ vanish, and these functions, being
analytic in $t$, vanish for all $t$: $\Gamma_{z(t)}$ is a circle, contradicting $p(t)\in\mathcal S^*$. $\square$

*Remarks.* (1) Theorem 11 is a statement about actual solutions, not about families; the family of curves is
only the place where the neighbourhood is taken, and $Z_0,\delta$ depend on it and on $M$. It applies to every
finite-dimensional analytic family, so: *a sequence of pairs as in (N) with bounded sextupole and octupole whose
axes converge to a circle cannot have its axes in any fixed finite-dimensional analytic family of curves.*
(2) What is missing for a neighbourhood in a function space (all closed curves $H^r$-close to a circle) is
compactness in the directions of high frequency. The linearisation of $X_1=0$ at the circle is a fourth-order
elliptic system for $(\kappa_1,\Theta_1)$ with principal symbol independent of all constants, but the nonlinear terms
contain derivatives of one order more with coefficients that vanish on the circle, such as $-8i|K|^2\bar QQ''''$
(`code/nbhd_symbol.py`): a degenerate quasilinear problem, with a loss of one derivative. See Section 8.3,
item 2(b). (3) The hypothesis on $\langle\operatorname{Re}(g/K)\rangle$ and the smallness of $W|_\Gamma$ are automatic for elliptic axes
(Corollary 11.1); the bounds on $C$ and $O$ are not. (4) Uniqueness in (R) says that on a closed axis the data
of level 2 are determined by the curve and two constants: given $\kappa,\tau$, $\omega_0$ and $c_1=\langle\operatorname{Re}(g/K)\rangle$, the functions $g$, $Q$ and
the constant $h_F$ are unique.
(5) The bounds on $C$ and $O$ are bounds on the second and third derivatives of $\mathbf B$ on the axis. They hold with
$M=M(r_0,B_{\max})$ whenever $\mathbf B$ is a vacuum field on the tube of radius $r_0$ around the axis with $|\mathbf B|\le B_{\max}$
there (interior estimates for harmonic functions); nothing is required of the region where $\mathbf u$ exists. So
Corollary 11.1 says: *for pairs as in (N) whose field extends as a vacuum field with a fixed bound to a tube
of fixed radius around the axis, the axis cannot lie in a sufficiently small neighbourhood of the circle in a
given finite-dimensional analytic family of curves* (axis of length $2\pi N$, $|\mathbf B|=1$ on it).

*A neighbourhood in a function space, under a bound on the frequency content.* The same conclusion can be
reached without Theorem 10 and without families, by a compactness argument that uses only the first-order
certificates and the second-order obstruction. It needs compactness of the normalised deformations, which is
assumed in the form of a bound on their high frequencies. For a closed curve of length $2\pi N$ put
$\operatorname{dev}:=(\kappa-\langle\kappa\rangle,\tau)$ and $\|\operatorname{dev}\|_r:=\|\kappa-\langle\kappa\rangle\|_{H^r}+\|\tau\|_{H^r}$ (Sobolev norms on $\mathbb R/2\pi N\mathbb Z$).

**Theorem 12 (the circle is isolated among axes with bounded frequency content).** Let $N\ge1$ and $M,\Lambda>0$.
There is $\delta>0$ such that every solution of levels $\le4$ along a closed curve of length $2\pi N$ with
$$|\langle\kappa\rangle-1|\le\delta,\quad \|\operatorname{dev}\|_8\le\delta,\quad \|\operatorname{dev}\|_9\le\Lambda\,\|\operatorname{dev}\|_8,\quad
0<|W|_\Gamma|\le\delta,\quad |\langle\operatorname{Re}(g/K)\rangle|\le\delta,\quad \sup|C|,\ \sup|O|\le M$$
is a circle with constant data $K,g,Q$. (The third condition holds with $\Lambda=(1+\nu_{\max}^2)^{1/2}$ when $\kappa-\langle\kappa\rangle$ and $\tau$
are trigonometric polynomials with frequencies $\le\nu_{\max}$.) Consequently, as in Corollaries 11.1 and 11.2: no pair
as in (N) with sextupole and octupole bounded by $M$ has an axis of length $2\pi N$ with $|\langle\kappa\rangle-1|\le\delta'$,
$\|\operatorname{dev}\|_8\le\delta'$ and $\|\operatorname{dev}\|_9\le\Lambda\|\operatorname{dev}\|_8$ ($\delta'$ depending on $N,M,\Lambda$), and a pair satisfying 1–2 along such an
axis, with $0<|W|_\Gamma|\le\delta$, $|\langle\operatorname{Re}(g/K)\rangle|\le\delta$ and these bounds on $C,O$, has $\mathbf u$ Killing.

*Proof.* Use the map $\mathfrak F$ of the proof of Theorem 11, with $(\kappa,\tau)\in H^8\times H^8$ in the place of $z$, and add the
component $X_3^{\rm reg}$ (same formula; $X_3$ vanishes on solutions, being a combination of $w_{11}$, its derivative and
$\mathcal C_3$). All components have weight 0, hence are periodic along a closed axis, except $X_2^{\rm reg}$, which has
weight 3 and is replaced by $\bar K^3X_2^{\rm reg}$ (on the limit circle this changes the rows only by the factor $k_0^3$). $\mathfrak F$ is analytic near $\{\kappa=k,\tau=0\}\times\{c_1=0,e=0\}\times\mathbb R^7$, with values in $H^1$, and on a circle ($\kappa$ constant,
$\tau=0$) all its components are constant along the axis. Suppose the theorem fails: there are solutions
$p_j=(\kappa_j,\tau_j,c_{1,j},e_j,\vartheta_j)$ with $\delta_j:=\|\operatorname{dev}_j\|_8\to0$, $\delta_j>0$, $\langle\kappa_j\rangle\to1$, $c_{1,j},e_j\to0$, and $\vartheta_j$ in the compact
set of step (2) of that proof. Put $\hat D_j:=\operatorname{dev}_j/\delta_j$: it has norm 1 in $H^8$ and is bounded by $\Lambda$ in $H^9$, so a
subsequence converges in $H^8$ to some $\hat D$ of norm 1; also $\vartheta_j\to\vartheta_\infty$. The mean of $\hat\tau$ is zero, because
the total torsion of a closed curve at distance $\delta_j$ from a circle is $O(\delta_j^2)$; so $\hat D=(\hat\kappa,\hat\tau)$ is not
constant. Let $\hat K=\hat\kappa+i\hat\Theta$, $\hat\Theta'=\hat\tau$, be the corresponding first-order deformation of $K$.

*First order.* Let $\mathfrak F^{\circ}_j$ be the value of $\mathfrak F$ at the circle of curvature $\langle\kappa_j\rangle$ with the constants of $p_j$. Then
$0=\mathfrak F(p_j)-\mathfrak F_j^\circ+\mathfrak F_j^\circ$, the last term is constant along the axis, and
$\mathfrak F(p_j)-\mathfrak F_j^\circ=\delta_j\,D\mathfrak F_j^\circ[\hat D_j]+O(\delta_j^2)$ in $H^1$ ($D$: derivative with respect to $(\kappa,\tau)$, uniformly bounded
second derivative). Dividing the non-constant part by $\delta_j$ and letting $j\to\infty$: the non-constant part of
$D\mathfrak F^\circ_\infty[\hat D]$ vanishes, where $\mathfrak F^\circ_\infty$ is taken at the unit circle with $c_1=e=0$ (so $\tilde\eta=0$) and $\vartheta_\infty$; and
$\mathfrak F^\circ_\infty=\lim\mathfrak F(p_j)=0$. At $c_1=e=\tilde\eta=0$ the components of $\mathfrak F$ are $J$, $I_3-\langle I_3\rangle$, a number, and
$E_1,E_2,E_3$ evaluated at $x''$ (the derivatives of the numbers $\tilde\eta,\iota_0$ in the direction $\hat D$ contribute only
to the constant parts). So the constants $\vartheta_\infty$ satisfy the background relations, and every Fourier
mode of $\hat K$ of frequency $\nu\ne0$ is in the kernel of the row of $\mathcal C_3$ and satisfies the first-order equations
of $E_1,\bar E_1,E_2,\bar E_2,E_3$: the fifteen equations of Proposition 7.12(b), with $\gamma=i\sigma$, $k_0=1$. Hence $a_G=0$ at
$\vartheta_\infty$ and $\mathcal Q_\nu(a_F^2)=0$ for every frequency $\nu$ of $\hat K$; $\hat K$ has at most two frequencies (proof of
Theorem 9 (iii)), which are multiples of $1/N$. Let $\nu_0$ be the largest, and $t\ne0$ the amplitude of that mode.

*Second order.* Take the Fourier components of frequency $\pm2\nu_0$ of
$0=\mathfrak F(p_j)-\mathfrak F_j^\circ=\delta_jD\mathfrak F_j^\circ[\hat D_j]+\tfrac12\delta_j^2D^2\mathfrak F_j^\circ[\hat D_j,\hat D_j]+O(\delta_j^3)$. The linear term is the
first-order row matrix $L_j(2\nu_0)$ (six complex rows: $\mathcal C_3,E_1,\bar E_1,E_2,\bar E_2,E_3$) applied to the amplitudes
$\mathsf a_j$ of $\operatorname{dev}_j$ at $\pm2\nu_0$; $L_j(2\nu_0)\to L_\infty(2\nu_0)$, which is injective, because a kernel at the frequency $2\nu_0$
would require $\mathcal Q_{2\nu_0}(a_F^2)=0$, and $\mathcal Q_{\nu_0},\mathcal Q_{2\nu_0}$ have no common root. The quadratic term converges to that of
$\hat D$, in which only the square of the mode $\nu_0$ has the frequency $2\nu_0$ (if $\hat K$ has a second frequency
$\nu_a<\nu_0$, the other products have frequencies $\le\nu_a+\nu_0<2\nu_0$). So $\mathsf a_j=O(\delta_j^2)$, and a limit
$\mathsf a_\infty$ of $\mathsf a_j/\delta_j^2$ satisfies $L_\infty(2\nu_0)\mathsf a_\infty+t^2S=0$: the six equations of Proposition 7.14 at the
exceptional constants, whose $3\times3$ minors are non-zero multiples of $\Phi\ne0$ (the polynomial of
Proposition 7.13). (In the parametrisation by $(\kappa,\tau)$ the source $S$ differs from that of Proposition 7.14, where
the second-order part of $K$ is the unknown, by $L_\infty(2\nu_0)$ applied to the quadratic part of $K=\kappa e^{i\Theta}$; this
does not change the rank of the matrix $(L_\infty(2\nu_0)\,|\,S)$.) Hence $t=0$, a contradiction. So for small $\delta$ the curve is a circle; then $\mathsf m=0$ by
uniqueness in (R), and $g$, $Q$ are constant. The consequences follow as Corollaries 11.1, 11.2. $\square$

(Independent check of the first-order step, `code/first_order_rank.py`, floating point: at random circle points
whose constants satisfy the background relations, the $6\times2$ matrix of the first-order rows has second singular
value $\ge0.1\,\nu^4$ for all $\nu\in\tfrac12\mathbb Z$, $\tfrac12\le\nu\le40$, tending to about $0.5\,\nu^4$ for large $\nu$; at an exceptional
point ($a_G=0$, $\mathcal Q_4=0$) it vanishes at $\nu=4$ to rounding error, and only there.)

*Remarks.* (1) Theorems 11 and 12 are logically independent proofs of statements of the same kind: Theorem 11
rests on Theorem 10 (formal families) and curve selection, Theorem 12 on Propositions 7.12, 7.14, 7.15 and
compactness. Their hypotheses differ (an analytic finite-dimensional family; a bound on the frequency content);
I did not determine whether one of them implies the other. For curves whose curvature and torsion are
trigonometric polynomials of bounded degree both apply. (2) Theorem 12 with the hypothesis
$\|\operatorname{dev}\|_9\le\Lambda\|\operatorname{dev}\|_8$ removed is the neighbourhood theorem one wants; the hypothesis is used once, to get a
non-trivial limit $\hat D$. Without it the normalised deformations may converge weakly to zero (energy escaping to
high frequencies), and the degenerate quasilinear structure (Remark (2) after Theorem 11) has to be used to
exclude this.

*Pairs whose field is regular on a tube of fixed radius.* For such pairs both hypotheses of Theorem 12 that are
not about the shape of the axis (the bounds on $C$, $O$, and the bound on the frequency content) are automatic.

**Theorem 13 ((N) near the circle for fields that are regular on a fixed tube).** Let $N\ge1$ and $r_0,B_{\max}>0$.
There is $\delta>0$ with the following property. Let $(\mathbf B,\mathbf u)$ be a pair satisfying 1–2 near a closed curve $\Gamma$ of
length $2\pi N$ with $W\ne0$ on $\Gamma$ (a QS germ along $\Gamma$, normalised to $|\mathbf B|=1$ on $\Gamma$), and suppose that $\mathbf B$
extends to a vacuum field on the tube $\{x:\operatorname{dist}(x,\Gamma)<r_0\}$ with $|\mathbf B|\le B_{\max}$ there. Put
$\mathsf d:=\|\operatorname{dev}\|_8=\|\kappa-\langle\kappa\rangle\|_{H^8}+\|\tau\|_{H^8}$.

(a) *(no elliptic axis.)* If $\|\kappa-1\|_{H^8}+\|\tau\|_{H^8}\le\delta$, the axis is not elliptic. So **there is no pair as in (N) whose
field is a vacuum field with $|\mathbf B|\le B_{\max}$ on the tube of radius $r_0$ around its axis and whose axis (of length
$2\pi N$, with $|\mathbf B|=1$ on it) satisfies $\|\kappa-1\|_{H^8}+\|\tau\|_{H^8}\le\delta$.**

(b) *(Killing.)* If $\|\kappa-1\|_{H^8}+\|\tau\|_{H^8}\le\delta$ and $\big(|W|_\Gamma|+|\langle\operatorname{Re}(g/K)\rangle|\big)\,\big(1+\log\tfrac1{\mathsf d}\big)\le\delta$ (no condition if
$\mathsf d=0$ beyond $|W|_\Gamma|+|\langle\operatorname{Re}(g/K)\rangle|\le\delta$), then $\mathbf u$ is a Killing field: $\Gamma$ is a circle and the pair is invariant
under the rotations about its axis.

No hypothesis is made on the region where $\mathbf u$ is defined. (The logarithm in (b) keeps the frequencies
allowed by the analyticity of the axis below $1/|Q|$, where the linearisation at a circle with $W\ne0$ can be
degenerate; for elliptic axes $W|_\Gamma$ and $\langle\operatorname{Re}(g/K)\rangle$ are bounded by the torsion, so the condition is automatic.)

*Proof.* Constants $C,c,\dots$ depend only on $N,r_0,B_{\max}$. Let $\mathsf d:=\|\operatorname{dev}\|_8\le\delta$ (notation of Theorem 12; $\kappa\ge\tfrac12$).

*(1) Bounds on the multipoles.* $C$ and $O$ are Taylor coefficients of $\mathbf B$ of orders 2 and 3 at the points of
$\Gamma$, so $\sup|C|,\sup|O|\le M$ by the interior estimates for harmonic functions.

*(2) Analyticity of the axis.* The components of $\mathbf B$ are harmonic, so $\mathbf B$ extends to a holomorphic map,
bounded by $CB_{\max}$, on a complex neighbourhood $\{z\in\mathbb C^3:\operatorname{dist}(z,\Gamma)<\rho\}$, $\rho=r_0/C$. $\Gamma$ is the integral curve
$\Gamma'=\mathbf B(\Gamma)$ (unit speed, since $\mathbf u=\mathbf B$ on $\Gamma$); solving the same equation in complex time, $\Gamma$ extends
holomorphically to the strip $|\operatorname{Im}s|<c$ with bounded derivatives. Then $\kappa^2=\Gamma''\!\cdot\Gamma''$ and
$\kappa^2\tau=\det(\Gamma',\Gamma'',\Gamma''')$ are holomorphic and bounded there, and so are $\kappa$ and $\tau$ on a smaller strip (as $\kappa\ge\tfrac12$
on the real axis). Hence the Fourier coefficients of $\operatorname{dev}$ satisfy $|\widehat{\operatorname{dev}}(\nu)|\le C_0e^{-c|\nu|}$. With
$\nu_\delta:=\tfrac{C}{c}\log\tfrac1{\mathsf d}$ the part of $\operatorname{dev}$ at frequencies $|\nu|>\nu_\delta$ is $\le\mathsf d^4$ in $H^{10}$.

*(3) The high frequencies are small.* Write the component $X_1^{\rm reg}$ of $\mathfrak F$ (proof of Theorems 11, 12) as
$X_1^{\rm reg}(p)=X_1^{\rm reg}(p^\circ)+L[\operatorname{dev}]+\mathcal N$, where $p^\circ$ is the circle of curvature $\langle\kappa\rangle$ with the constants of $p$, $L$
the linearisation at $p^\circ$ and $\mathcal N$ the remainder. $X_1^{\rm reg}$ is analytic from $\{\kappa\in H^{10},\tau\in H^9\}$ to $H^5$, so
$\|\mathcal N\|_{H^5}\le C(\|\kappa-\langle\kappa\rangle\|_{H^{10}}+\|\tau\|_{H^9})^2\le C(\nu_\delta^2\mathsf d+\mathsf d^4)^2$. $L$ is a Fourier multiplier; at the frequency $\nu$ it
is a $2\times2$ matrix $L(\nu)$ acting on the amplitudes of $(\kappa-\langle\kappa\rangle,\Theta)$:
$L(\nu)=\nu^4P_0+\nu^5P_1+R(\nu)$, where $P_0$ is the invertible matrix of Remark (2) after Theorem 11 (it
contains no constant), $|P_1|\le C(|Q^\circ|+|c_1|+|\tilde\eta|+e)$ with $Q^\circ=(c_1K+eG)/(2\bar K)$ the quadrupole of $p^\circ$ (the
top-order terms, `code/nbhd_symbol.py`; the terms with $y_2$; the higher coefficients in $e$), and
$|R(\nu)|\le C|\nu|^3+C(|c_1|+e)\nu^4$ for $|\nu|\ge1$ ($R$ is rational in $\nu$, because of the two scalar ODEs). On the
circle $p^\circ$: $|Q^\circ|+|\tilde\eta|\le C(|c_1|+e)$, $e=|W|_\Gamma|/4$. So, if $(|c_1|+e)\,\nu_\delta$ is small and $\nu_*$ is large, then
$|L(\nu)^{-1}|\le C\nu^{-4}$ for $\nu_*\le|\nu|\le\nu_\delta$. This smallness is the hypothesis of (b); in (a) it holds because
$|W|_\Gamma|<8\sup|\tau|\sup\kappa^2$ and $|c_1|<2\sup|\tau|$ for an elliptic axis (Corollary 11.1), so $(|c_1|+e)\nu_\delta\le C\mathsf d\log\tfrac1{\mathsf d}$. The components of frequency $\nu\ne0$ of $0=X_1^{\rm reg}(p)$ and of its conjugate give
$L(\nu)\widehat{\operatorname{dev}}(\nu)=-\widehat{\mathcal N}(\nu)$. Hence the part $h$ of $\operatorname{dev}$ at the frequencies $\nu_*\le|\nu|\le\nu_\delta$ satisfies
$\|h\|_8\le C\|\mathcal N\|_{H^5}\le C\mathsf d^2\log^4\tfrac1{\mathsf d}$ (for $\tau=\Theta'$ one power of $\nu$ is lost, which is why $H^5$ is used).

*(4) Conclusion.* By (2), (3): $\|\operatorname{dev}\|_9\le(\nu_*+1)\mathsf d+\nu_\delta\|h\|_8+\mathsf d^4\le(\nu_*+2)\,\mathsf d$ for small $\delta$. So the hypotheses of
Theorem 12 hold with $M$ from (1) and $\Lambda=\nu_*+2$ (in (a): $|W|_\Gamma|$ and $|c_1|$ are small by Corollary 11.1), and $\Gamma$
is a circle with constant $K,g,Q$. In (b), Lemma 6.1(ii) shows that $\mathbf u$ is Killing. In (a) this contradicts
the ellipticity, because a circular axis is not elliptic. (If $\mathsf d=0$, $\Gamma$ is a circle from the start.) $\square$

*Remarks.* (1) Theorem 13 is (N) on an open class: all pairs whose field is controlled on a tube of fixed
radius around the axis and whose axis is close to a circle. It uses the hierarchy only through levels $\le4$ on
the axis; the tube enters only through the bounds (1) and the analyticity (2). (2) The proof shows why
analyticity helps: it confines the deviation of the axis to frequencies $\lesssim\log(1/\delta)$, far below the
characteristic frequencies $\sim1/\delta$ of the degenerate quasilinear system (Section 8.3, item 2(b)). (3) Status: the
steps (1)–(4) use standard facts that are quoted, not proved here: interior estimates and holomorphic extension
of harmonic functions, the holomorphic dependence of solutions of ODEs on complex time, and the analyticity of
polynomial differential operators and of the solution operators of the two scalar ODEs for $\mathsf m$ and $y_1$
between Sobolev spaces. The new input is Theorem 12. (4) The norms can be weakened: by step (2) all derivatives of
$\kappa,\tau$ are bounded in terms of $r_0,B_{\max}$, so by interpolation ($\|f\|_{H^8}^2\le\|f\|_{L^2}\|f\|_{H^{16}}$) the hypothesis
$\|\kappa-1\|_{H^8}+\|\tau\|_{H^8}\le\delta$ follows from $\sup|\kappa-1|+\sup|\tau|\le\delta''(N,r_0,B_{\max})$. So Theorem 13(a) reads: *a closed
elliptic axis of a quasisymmetric vacuum field that is bounded on a tube of fixed radius around the axis cannot
have curvature uniformly close to a constant and torsion uniformly close to zero.*

(What Corollary 9.1 and Theorems 10–13 do not cover is listed in item 6 of "What this says": unbounded
multipoles (fields that are not controlled on a tube of fixed radius), and axes far from the circle; for families:
those that are not power series in $\varepsilon$. Theorems 10–12 concern the data of levels $\le4$ on the axis; for pairs
they give the Killing property through Lemma 6.1(ii).)

**What this says.**

1. *The result.* Corollary 9.1 (Theorems 9, 9′, 9″): within formal one-parameter families, a closed elliptic axis
   cannot bifurcate from a circle with bounded 4-jets of the potential at the axis; the axis of such a family is
   hyperbolic, with $h_F=\varepsilon^{2p}|\gamma_p|^2/k_0^2+\dots$ determined by the leading term of $g$. Theorem 10: if $W|_\Gamma\to0$, the
   family consists, to all orders, of circles with constant data $K,g,Q$ (formal rigidity). Theorem 11: hence, in
   every finite-dimensional analytic family of closed curves, the circle is isolated among the axes of solutions
   with small $W|_\Gamma\ne0$ and bounded sextupole and octupole, and (N) holds there (Corollary 11.1); Theorem 12 proves
   the same, by compactness instead of formal families, for all curves near the circle whose deviation has
   bounded frequency content. Theorem 13: for pairs whose field is a bounded vacuum field on a tube of fixed
   radius around the axis, these hypotheses are automatic, so (N) holds for all such pairs with axis close to a
   circle. Only the equations up to
   third order in the distance from the axis are used (levels $\le4$, i.e. the
   reduced problem (R4) of Section 7), together with the closedness of the axis (Fourier modes around the loop; the
   total torsion of a closed curve; the exact loop identity (LM) in the proof of Theorem 9″) and three signs
   ($|\gamma|^2$, $\mathcal P_\nu$, $R$). So in this regime (R4) does decide (N); the earlier reading of Propositions 7.8–7.9
   (item 3) was too pessimistic.
2. *A necessary condition, for any axis shape.* With small $W$ on the axis, either the axis is a circle to leading
   order or $(w^2)_{FG}=(w^2)_{GG}=0$ at the axis point to leading order ("case II"; Propositions 7.8(b), 7.10(c));
   $w^2$ is the determinant of the Gram matrix of $d\chi,dF,dG$ (Theorem 1).
3. *Why the first two orders show nothing.* In case II levels $\le4$ allow, to first and to second order in $\varepsilon$,
   closed curves whose first-order curvature and torsion satisfy one linear ODE, with elliptic axis if the curvature
   varies enough (Propositions 7.8, 7.9). The reason is Proposition 7.10: in case II the whole leading order of
   levels 3 and 4 is one conservation law, $J=0$, for every axis shape. An argument that uses levels $\le4$ only at
   these orders cannot work; the conditions that decide are the coefficients of order $\varepsilon^0$ of the level-4
   equations after $J$ has been eliminated (Proposition 7.12(a)): five real ODEs, linear in the first-order
   deformation of the circle. This is consistent with Garren and Boozer's count (overdetermination at third order
   in the distance) and makes it effective near the circle.
4. *What case II is: the neighbourhood of the axisymmetric fields with a hexapole.* For the axisymmetric vacuum
   fields $\chi_0=\phi+f$ of Section 7e.2, $f=\alpha(x^3-3xz^2)+\beta(3x^2z-z^3)+\dots$, one computes ($F=R^{-2}+|\nabla f|^2$, $G=-2f_x+\dots$,
   $W=\mp4f_{xz}+\dots$)
   $$w^2=144(\alpha^2+\beta^2)(F-1)^2+96\,\alpha\,G+\text{higher order}.$$
   So $W=0$ on the axis circle, $(w^2)_{FG}=(w^2)_{GG}=0$ to leading order, and a pair near such a field whose axis has
   $W|_\Gamma=O(\varepsilon^2)$ has logarithmic derivatives of $w$ of exactly the sizes in (T), in case II. The dictionary, from
   Proposition 7.10(b) (sextupole on the circle, $k_0=1$) and Proposition 7.11(d), is
   $$\alpha=\tfrac13\Gamma^2a_G,\qquad \beta=\tfrac13\Gamma\,(a_F+a_G\gamma_r) ,$$
   and in these terms the level-3 equation of Proposition 7.8(c) is $\kappa_1''+12\alpha\,\kappa_1'=12\beta\,\tau_1$. So (T) is not a
   thin-tube regime in the sense of collapsing tubes: it contains the families that start at an axisymmetric field
   with a hexapole and are regular on a fixed tube (Theorem 8′), and for those the two computations can be compared:
   the row of $\mathcal C_3$, the positive polynomial $\mathcal P$ that excludes $\alpha\ne0$, and the exceptional polynomial $q_n$ of
   Proposition 7.6 (Cartesian elimination for the linearised problem at degree 4) are exactly the three
   polynomials produced by level 4 of the hierarchy (Propositions 7.11, 7.12). For the families of Theorem 8 (start
   at the purely toroidal field) $\alpha=\beta=0$ and the level-3 equation is $\kappa_1''=0$.
5. *The exceptional set.* At first order, levels $\le4$ leave the Fourier modes $|n|\ge4$ at the two hexapole strengths
   with $q_n(\beta^2)=0$, $\alpha=0$ (the same set as in Proposition 7.6). Proposition 7.6 removes it at first order by
   going to degree 5 in the distance; Proposition 7.13 removes it by going to second order in $\varepsilon$ within levels
   $\le4$. So level 5 is not needed here.
6. *What remains open in this regime.* (i) Fields that are not controlled on a tube of fixed radius around the
   axis: unbounded multipoles, or deviations of the axis at high frequencies (Theorem 11 covers
   finite-dimensional analytic families of curves, Theorem 12 deviations with bounded frequency content,
   Theorem 13 fields that are bounded on a fixed tube; the obstacle beyond is named in Remark (2) after
   Theorems 11 and 12: energy escaping to high frequencies, in a degenerate quasilinear system with real
   characteristics at the frequencies $\sim1/|Q|$). (ii) The Killing statement of Theorem 13(b) without the
   logarithmic condition (a possible top-order resonance on circles at the frequencies $\pm\kappa^2/W|_\Gamma$).
   (iii) Axes far from the circle: the limits $\varepsilon\to0$ in (S) are formal pairs along a closed curve with $W=0$ on the
   axis, the quadrupole slaved to the curve ($Q=-K'/(2\bar K)$), the conservation law $J=0$ and five further real ODEs
   (Proposition 7.12(a); for $a_G=0$ the coefficients of order $\varepsilon^0$ of $w_{11},e_{03},e_{12}$ themselves). Is every closed
   solution of this "degenerate-axis problem" a circle? For formal families through the circle Proposition 7.14
   says yes (the linear and quadratic analysis of this problem at the circle; it is also the core of Theorems 9,
   9′, 9″). This is the simplest global form of (N) that I found: polynomial, two real functions $(\kappa,\tau)$, no
   hyperbolic variables. (Proposition 7.15 gives a one-parameter deformation of it: for $c_1\ne0$ the axis has $W=0$
   and $h_F=c_1^2>0$, and the conservation law becomes the equation $\hat I=0$.)

---

## 8. What failed, what is open, what I would do next

### 8.1 Attempts that failed (exact scope)

1. **Generalising the Killing argument (maximum principle / Ampère).** In the coordinates of Theorem 1.5 put
   $Q_*=Fp/(1+p)=F\sin^2\angle(\mathbf u,\mathbf B)$ and $\theta=dt-(q/p)d\psi$. Then (M) is
   $g=\tfrac p{Q_*}(d\chi-Q_*\theta)^2+Q_*\theta^2+d\psi^2/p$, and $d\chi-Q_*\theta=\mathbf u^\flat/|\mathbf u|^2$. For a Killing
   rotation this 1-form is $d\phi$, so $Q_*\theta$ is exact, which contradicts $\oint Q_*\,dt>0$ on the poloidal loops:
   this is the brief's argument. In general $\Delta\psi=-\mathbf B\cdot\operatorname{curl}\mathbf u$, and on an elliptic axis
   $\mathbf u\cdot\operatorname{curl}\mathbf u=-\Delta\psi=2\Omega\cosh d\ne0$ (Theorem 3(d), $b=1$): the plane field
   $\mathbf u^\perp$ is *not* integrable along the axis. So the obstruction for Killing fields (a closed orbit forces zero
   pitch) has no pointwise analogue; one would have to show that a field with non-zero helicity density on a closed
   orbit and with strain of the form $\lambda(e_1e_1-e_2e_2)$, $S\mathbf B=0$, cannot have all orbits closed. I found no
   way to do this. Scope: no maximum principle for $\psi$, $|\mathbf u|^2$, $p$, $|S|^2$ was found; none was disproved.
2. **Integral identities.** Every identity I derived from $\oint_{\mathbf u\text{-orbit}}\mathbf u(f)\,d\chi=0$ or
   $\int_{\text{flux surface}}\mathbf B(f)\,d\chi\,dt=0$ with $f$ built from $x$, $\mathbf B$, $\mathbf u$, $\psi$ (momentum,
   angular momentum, virial, vector area of the orbits, centroid of the orbits) is either a tautology of
   periodicity or valid for every vacuum field with nested flux surfaces. This agrees with BRIEF item 6, and
   Theorem 2 shows that identities without a sign cannot suffice.
3. **Averaging over the circle action.** $\bar g=\frac1P\oint\phi_s^*g\,ds$ is $\mathbf u$-invariant, has $\nabla_{\bar g}\chi=\mathbf B$ and
   $\operatorname{vol}_{\bar g}\ge\operatorname{vol}_g$ with equality iff $\mathbf u$ is Killing (concavity of $\det^{1/3}$). But $\bar g$ is not flat
   and I found no inequality in the other direction.
4. **Hodograph.** Along $\mathbf u$-orbits $\partial_\chi\mathbf B=\tfrac12\operatorname{curl}\mathbf u\times\mathbf B$ (this is $S\mathbf B=0$), so the
   orbits in $\mathbf B$-space lie on spheres and are level curves of $G$ there. No further structure was found; the
   hodograph map is singular on the axis where $\chi_{nn}=0$.
5. **Second order in the distance.** $\mathcal C_3=0$ is equivalent to a forced oscillator equation of frequency
   $\Omega$ for the coefficient of $|Z|^2$ in $F_2$ ($Z$ as in Theorem 3(e)); on a closed axis it has no solvability
   condition off resonance. So there is no integral obstruction at this order (Theorem 4.3 shows more).
6. **Searching for an exact non-Killing solution with $W\ne0$** (real, complex, or with holonomy). The two-mode
   family of Theorem 4.3 dies at level 4. A hand computation (not included) for potentials homogeneous of degree
   0, $\chi=\operatorname{Re}f(\tan\tfrac\theta2e^{i\phi})$, gave only Killing $\mathbf u$ or the fields with $W\equiv0$ of the
   brief. I know no non-Killing solution with $W\ne0$, in any signature.
7. **A first version of the shear of Proposition 7.15**, with $h_{FF},h_{FFF}$ parametrised by hand
   ($h_{FF}=2\omega_Fh_F+\dots$) instead of by the exact change of coordinates in the $(F,G)$-plane, left singular terms
   such as $a_G^2c_1^3K(G\bar K+\tfrac12\bar GK)/\epsilon'^6$ and suggested, wrongly, that $a_G\ne0$ needs a separate argument. The
   terms are produced by the singular part of the constant in $h_{FF}$, which that parametrisation hides.

### 8.2 Open

* (N) and (N$_\sigma$) in general. Known: pairs with jets near the generic Killing jets (Theorems 5, 7); pairs
  whose axis is close to a circle and whose field is a bounded vacuum field on a tube of fixed radius around the
  axis (Theorem 13). Open: axes far from all circles, and axes near a circle when the field is not controlled on
  a fixed tube. Stellarator symmetry is used only in
  Theorem 7 (where it makes the problem harder at first order, because parity removes conditions, and decidable at
  second order) and in Lemma 7.1.
* Problem (R4) of Section 7: are all solutions of levels $\le4$ Killing? Whether non-Killing QS germs with $W\ne0$
  exist at all, over $\mathbb R$ or $\mathbb C$. The sharpest form found: in the scaling (T) of Section 7f and in case II
  ($(w^2)_{FG}=(w^2)_{GG}=0$ at leading order), the first-order solutions of Proposition 7.8(c) extend to second
  order in $\varepsilon$ (Proposition 7.9), but not further (Propositions 7.11–7.13, Theorems 9, 9′, 9″): (R4) has no formal
  family of closed-axis solutions with elliptic axis that converges to a circle with bounded sextupole and
  octupole (Corollary 9.1), a formal family with $W|_\Gamma\to0$ converging to a circle consists of circles with
  constant data (Theorem 10), and in every finite-dimensional analytic family of curves, and among curves with
  bounded frequency content, the circle is isolated among the axes of such solutions (Theorems 11, 12); for
  pairs whose field is bounded on a tube of fixed radius, (N) holds near the circle (Theorem 13). Open:
  the same question for fields that are not controlled on a fixed tube, and far from the circle: the "degenerate-axis problem" of
  Section 7f, item 6(iii).
* A neighbourhood version of Theorems 8–8″: no pair as in (N) in a $C^k$- or analytic neighbourhood of the purely
  toroidal field (Remark (1) of Section 7e: the obvious iteration only shows that the non-axisymmetric part is
  smaller than every power of the distance to the toroidal field). Families whose region of quasisymmetry collapses
  as $\varepsilon\to0$ (Remark (6); thickness comparable to the perturbation). Theorem 8′ with hypotheses on the fields
  only: there the first-order deformation is $\Xi^{\rm pol}=(F_1\nabla^\perp G_0-G_1\nabla^\perp F_0)/J_0$,
  $J_0=\partial(F_0,G_0)/\partial(R,z)$, and its regularity on $\{J_0=0\}\ni\Gamma_0$ has to be proved (it follows where some
  invariant $\mathbf B_0^k(F_0)$ is not constant along the level curve of $F_0$, but for $f$ odd or even in $z$ a branch of
  $\{J_0=0\}$ is a separatrix on which all of them vanish to leading order).
* Rigidity of the stellarator-symmetric Killing germs among *non-symmetric* germs (Remark 7.4). On the 10-dimensional
  manifold cut out by six independent conditions, the even conditions $X^{2j}\Xi_4$, $j\ge4$, have the form
  $a\,(a\varphi_j+q_j(k_o,k_o)+\dots)$ in terms of the normal coordinate $a$ and the odd Killing coordinates $k_o$, so one
  needs the quadratic forms $q_j$ (cubic terms of the reduction) for at least $j=4,5,6$, i.e. jet order 16.
* Rigidity near the Killing germs with $Q=0$ (circular cross-sections; these have elliptic axes). There is no extra
  first-order deformation (Theorem 5(c)(i)), and germs with $Q\equiv0$ are Killing (Theorem 6), but the equations are
  singular at $Q=0$ and jets of the form $(K,g;0,\dots,0,Q_m)$ are not controlled; one needs a blow-up $Q=\epsilon\hat Q$
  and a rank computation for the system linearised in $\hat Q$.
* Whether the nondegenerate Killing jets are dense in $\mathcal K_{11}$ (expected by analyticity; verified at four
  points and 12 random ones; false at $Q=0$ and on the stellarator-symmetric ones), and whether the degeneracy locus
  is exactly these two sets (the mixed second-order terms of Remark 7.4 suggest that near a symmetric jet it is a
  hypersurface of $\mathcal K_{11}$ to first order).

### 8.3 Ideas not pursued, and what I would try next

1. **Make Theorem 8 quantitative.** This is the regime in which approximately quasisymmetric vacuum fields with
   closed elliptic axes exist, so it is where a counterexample to (N), or the essential difficulty of a proof, must
   sit. Two exact inputs are available: (i) all orbits of $\mathbf u$ are closed with the same period (used in
   Theorem 8″ only at leading order; quantitatively: the axisymmetric part of the poloidal drift of $\mathbf u$ is
   quadratically small in the non-axisymmetric part, and $G$, being constant on orbits, is axisymmetric up to
   (orbit displacement)$\times|\nabla G|$);
   (ii) on the axis, the near-toroidal expansion of level 2 gives $h_F=+|\gamma|^2/\kappa_0^2\ge0$ at second order
   ($g=\varepsilon\gamma+\dots$) and, when $\gamma=0$, $h_F\kappa_0^2=|\gamma_2|^2+\tfrac{2\omega_2}{\kappa_0^2L}\,A$ at fourth order, with
   $A=2\kappa_0\oint\kappa_1\mathcal W\tau_1ds$ and $\omega_0=\varepsilon^2\omega_2$ (Proposition 7.8(d); $\mathcal W$ accounts for the total torsion of
   the closed curve at second order): an
   elliptic axis needs a curvature–torsion correlation of the right sign, while Theorem 8 says that the higher
   levels force the first-order variations $\kappa_1,\tau_1$ of the axis to vanish (compare Proposition 7.8: with
   vanishing rescaled constants the leading part of $\mathcal C_3=0$ is $\kappa_1''=0$).
   A proof that works with the ODEs on the closed axis (functions on a circle, where compactness is available)
   instead of harmonic functions on the tube would avoid the loss of domain.
2. **Continue from Theorems 10 and 11.** This is what I would do first, in this order. (a) *Have the
   proofs of Theorems 9′, 9″, 10, 11 checked, and remove the hypotheses.* The bookkeeping of orders and frequencies in
   these proofs is by hand and recent (see the status note in the summary). The hypothesis "bounded sextupole and
   octupole" gives case II with bounded rescaled constants. Without it: if the rescaled constants are of size
   $\Lambda\to\infty$, products $\Lambda\cdot$(deformation) are not small and the expansion in the deformation is no longer
   perturbative. The two certificates hold for all values of the constants ($\mathcal P_\nu>0$; $\mathcal Q_\nu(y)>0$ for large $y$),
   which suggests the same conclusion, but this regime (genuinely thin tubes) needs its own analysis; I did not
   start it. The hypothesis "power series in $\varepsilon$" can be weakened to Puiseux series at once (replace $\varepsilon$ by a
   root); beyond that see (b). The case of a limit circle with $W=0$ but $g\ne0$ on it (a real quadrupole on the
   axis circle; $p=0$, $q\ge1$ in the notation of Theorem 10) is covered by Corollary 9.1 but not by Theorem 10:
   there the shear constant $c_1$ is not small, and one has to linearise the $c_1$-deformed equations of
   Proposition 7.15 at the circle with constant quadrupole. The shear should also be used far from the circle:
   $c_1=\langle\operatorname{Re}(g/K)\rangle$ is defined for every closed axis, and by the identity (LM) in the proof of Theorem 9″ the axis
   is elliptic iff $2\omega_0\langle\tau\kappa^{-2}\rangle>c_1^2+\langle\rho^2\rangle+\omega_0^2\langle\kappa^{-4}\rangle$.
   (b) *Remove the bound on the frequency content.* Theorem 11 gives a neighbourhood of the circle in every
   finite-dimensional analytic family of curves, Theorem 12 an $H^8$-neighbourhood under the condition
   $\|\operatorname{dev}\|_{H^9}\le\Lambda\|\operatorname{dev}\|_{H^8}$. For all closed curves that are $H^r$-close to a circle one needs compactness at
   high frequencies (in the proof of Theorem 12: a non-trivial limit of the normalised deformations).
   For pairs whose field is a bounded vacuum field on a tube of fixed radius this is done in Theorem 13: the
   analyticity of the axis confines its deviation to frequencies $\lesssim\log(1/\delta)$, where the linearised system
   is elliptic. What remains is the case without such a tube (the multipoles, or the frequencies, are not
   controlled), and Theorem 13(b) without the logarithmic condition. Theorem 13 should also be checked by
   someone else: its proof quotes standard estimates without proving them (Remark (3) after it).
   The facts (`code/nbhd_symbol.py`):
   the linearisation of $X_1=0$ at the circle is a fourth-order elliptic system for $(\kappa_1,\Theta_1)$ whose principal
   symbol $\nu^4\big(\begin{smallmatrix}-\frac i2k_0^3&\frac12k_0^4\\ \frac i2k_0^3&\frac12k_0^4\end{smallmatrix}\big)$ contains no constant; but the
   nonlinear terms contain derivatives of one order more, with coefficients that vanish on the circle
   ($E_1=-8i|K|^2\bar QQ''''+\dots$, $M_3=8|K|^2(|Q|^2)''+\dots$), and the combination $E_1+\tfrac i2D_0^2M_3+\tfrac14|K|^4E_3$, which has no
   fourth derivative of $Q$, loses the principal symbol. This is the singularity of the reduced system (R4) at
   $Q=0$ in another form: levels 3 and 4 determine $\bar QQ''$, not $Q''$. With $Q=\delta\hat q$ the equations are a singular
   perturbation problem ($\delta$ multiplies the highest derivatives); deformations of amplitude $\delta^2$ and frequency
   $1/\delta$ have $Q=O(\delta)$ and are outside every perturbative argument, but they are not small in $H^r$ for $r>2$.
   This is a real difficulty (`code/nbhd_symbol.py`, item (4); $k_0=1$, $Q$ frozen and of the order of $1/\nu$):
   with the top-order terms included, the rows of *all* equations ($E_1,\bar E_1,E_2,\bar E_2,E_3,M_3$) at the frequency
   $\nu$ are multiples of $(1-8i\nu\bar Q)\,A$ and of $(1-8i\nu Q)\,\bar B$; that is, the degenerate top-order terms complete
   every principal part by the same first-order factor $1-8\bar Q\,d/ds$. So the full system has real
   characteristics: at the frequencies $\nu=\pm1/(8\operatorname{Im}Q)$, at the points where $\operatorname{Re}Q=0$ (to leading order the
   critical points of the curvature). There is no elliptic regularity at frequencies of order $1/|Q|$, and
   removing the frequency bound in Theorem 12 needs an argument of a different kind, for instance that the
   fast solutions $\exp\!\int ds/(8\bar Q)$ of the factor can be periodic around the loop only if
   $\oint\operatorname{Re}Q\,|Q|^{-2}ds=0$ and $\oint\operatorname{Im}Q\,|Q|^{-2}ds\in16\pi\mathbb Z$. I did not pursue this. The same factor shows where
   non-circular solutions could branch off the circles themselves: on a circle with constant data,
   $Q=\tfrac12c_1+\tfrac{i}{8}W|_\Gamma/\kappa^2$, so for $c_1=0$ and $\kappa=1$ the linearisation degenerates at top order at the
   frequencies $\nu=\pm1/W|_\Gamma$. A floating-point scan of the full linearisation at such circles
   (`code/resonance_scan.py`; six equations, two unknown amplitudes per frequency) shows a sharp near-degeneracy
   there but no loss of rank at real frequencies for the constants tried: for $c_1=0$ the second singular value
   divided by $\nu^4$ dips to about $9\cdot10^{-5}$ near $\nu=0.97/W$ for $W=0.1$ and to $3\cdot10^{-5}$ for $W=0.05$ (against
   $0.05$–$0.09$ for the first one), and there is no dip for $c_1=0.02$. So the lower-order terms seem to remove the
   degeneracy, with an inverse that is larger by a power of $\nu$; with a proof of such a bound, uniform in the
   constants, the logarithm in Theorem 13(b) could be dropped (analyticity makes the nonlinear terms small in
   every Sobolev norm). This near-resonance is the reason for the logarithm.
   Two ways to proceed: tame estimates for this
   degenerate quasilinear system (the deformation of amplitude $\delta$ is controlled by the linear part for
   frequencies $\nu\ll1/\delta$), or a quantitative version of the proof of Theorem 10 (bounds instead of orders: the
   certificates $\mathcal P_\nu>0$, $\mathcal Q_\nu$, $R>0$ grow like $\nu^6$, $\nu^6$, $\nu^8$, which is what uniformity in the frequency
   needs). (c) *The degenerate-axis problem far from the circle*
   (Section 7f, item 6(iii)): $J=0$ and the five real ODEs of Proposition 7.12(a) for $(\kappa,\tau)$ along a closed curve.
   It is polynomial and small; a rank computation as in Theorem 5 at non-circular candidate curves, or an
   integral identity built from the conservation law $I_3$ and the loop identity $\oint\tau\kappa^{-2}ds=0$, are the
   first things to try. (d) *Level 5* is not needed in this regime: the Killing property follows from the
   constancy of the level-2 data along the axis (Lemma 6.1(ii), Corollaries 10.1, 11.2). (e) *The higher levels.* Theorems 10, 11 use only levels $\le4$. Whether the
   equations of the higher levels, which a genuine pair also satisfies, bound the sextupole and the octupole near
   the circle (and so remove that hypothesis) was not examined.
   Before these results I expected amplitude equations (cubic in $K_1$) and a sign at third order; what
   happens instead is that the deciding conditions are linear at first order and quadratic at second order, and
   the signs are those of two explicit polynomials.
3. **Decide (R4) in general.** (a) Structure first: in the hyperbolic picture $|Q|=\tfrac14|z'-V(z)|_{\rm hyp}$ with
   $V(z)=\omega_0z^2-h_F/\omega_0$ the rotation field about the point $\tilde z=i$; so in the frame rotating with $V$ the
   curve has speed $4|Q|$, and $\mathcal C_3$ is an equation for the second derivative of the squared speed. Rewrite
   $\mathcal C_3$ and $w_{11}$ in terms of speed, geodesic curvature and position, and look for a Lyapunov function or a first
   integral. (b) Otherwise an elimination: normal form $Q^{(4)}=\Psi$ from $D^2\mathcal C_3$ and $Dw_{11}$, then the
   chain of compatibility conditions; exact arithmetic at sample points is cheap with the present code. In the
   stellarator-symmetric class the count is: 9 unknowns, one condition $X^{2j}\Xi_4=0$ per $j$ (Section 7d), so
   eight conditions (jet order 20) decide the question generically.
4. **The linearised problem of Remark (3), Section 7e, at a general Killing pair:** volume-preserving fields $\Xi$
   with $(\operatorname{sym}\nabla\Xi)\mathbf B_0=0$. It is a Saint-Venant compatibility problem for a trace-free symmetric
   2-tensor on the planes $\mathbf B_0^\perp$ and should have a clean answer (only Killing fields unless the direction
   field of $\mathbf B_0$ is special). This would give linearised rigidity at all symmetric vacuum fields at once,
   without near-axis expansions.
5. **Level 5** (fourth order): three more real conditions. The same rank computation would show whether the
   degenerate Killing jets become rigid at first order, and would shorten the chain in (R4). `nearaxis.build(4)` is all
   that is needed. (Not done: excluded by the instruction of 22:11.)
6. **Closed axes, integral identities.** Combine Corollary 3.2 and (S4.1) with Fenchel/Călugăreanu–White and with
   $\mathcal C_3$ integrated against $\kappa^{-2}$; I did not find a sign. (A topological fact that may help: the field
   $Y=\kappa m$ of Theorem 3(c) commutes with $\mathbf u$, so the orbits of $\mathbf u$ near the axis are push-offs of the axis
   along the binormal, and the linking number of the axis with a nearby orbit is its self-linking number for the
   Frenet framing, $\mathrm{Wr}+\tfrac1{2\pi}\oint\tau\,ds\in\mathbb Z$; it is $0$ for pairs near the toroidal field.)
7. **Global use of Theorems 5 and 7.** If one could show that $Z_{11}$ (or the set of jets of QS germs) is connected,
   or that every component meets the nondegenerate Killing jets, (N) would follow. I see no reason for either.

---

## 9. Code and commands

All code is plain Python 3 (standard library; `numpy`/`scipy` only in the numerical tests). No CAS was available
on the machine, so `code/dalg.py` implements the exact differential algebra that is needed (sparse polynomials over
$\mathbb Q$ with $i$, a derivation, localisation at $K$, truncated series in $\zeta,\bar\zeta$). Run from this directory.

| command | what it checks | time |
|---|---|---|
| `python3 code/theorem4_check.py` | Thm 3(a) (raw ring); Thm 4: formulas for $c$, $\mathcal C_3$ (35 terms), collapse of the three equations, case $Q=0$, failure of the two-mode family at level 4 (exact); the two identities used in Thm 6 | 1 s |
| `python3 code/rigidity_cert.py 11 p0` | Thm 5(a): exact rank 27 of the $51\times36$ Jacobian at $p_0$; kernel check; also `p1`, `hyp`, `axi` | 2 s each |
| `for m in 5 6 7 8 9 10 11 12 13; do python3 code/rigidity_cert.py $m p0; done` | exact ranks 9, 12, 15, 18, 21, 24, 27, 29, 31 (Remark 6.2(2)) | 15 s |
| `python3 code/q0_kernel.py 11` (also `12`, `14`) | Thm 5(c)(i): rank dim − 11 at $Q=0$; the two extra kernel vectors are $\partial_{Q_m},\partial_{\bar Q_m}$ | 3 s |
| `python3 code/sym_cert.py` | Sec 7b T4: rank $\dim-10$ at stellarator-symmetric Killing jets, $m=11,\dots,19$; kernel split 6+4; controls | 30 s |
| `python3 code/rigidity_cert.py 11 cx` (and `cx2`, `cx3`, `cx4`) | Sec 7b T3/T4: complex Killing jets with closed axis: rank 26 at the symmetric jet of Thm 2, 27 at generic ones | 2 s each |
| `python3 code/sym_extra.py 11` | Sec 7b T4: the extra kernel vector, exactly | 5 s |
| `python3 code/sym_rigidity.py 12 B` (also `A`, `C`, `D`; hyperbolic: `E`, `H`; complex jet of Thm 2: `T`; `11 A`, `13 B`) | Thm 7 and Lemma 7.1(i), 7.2: parity of the four polynomials; rank $\dim-10$; kernel $=T\mathcal K\oplus\mathbb Rv_e$; $v_e\in T_{\det}$, rank 3 on $T_{\det}$; second-order terms: $D^2\mathcal F[v_e,v_e]\in\operatorname{Im}$ for $m=11$, $\notin\operatorname{Im}$ for $m\ge12$; mixed terms (Remark 7.4) | 30 s each |
| `python3 code/r4_test.py` | Sec 7b: validation of the reduced-system series ($\Phi_0=h_{FFF}$, $\Phi_k\approx0$ at a Killing jet) | 2 s |
| `python3 code/r4_chain.py SEED complex 16`, `python3 code/r4_fast.py SEED complex 16` | Sec 7b T1: walk-down from a random point (floating point; minutes per stage) | 5–25 min |
| `python3 code/rigidity_random.py 12` | 12 random rational Killing jets: all nondegenerate | 30 s |
| `python3 code/toroidal_check.py` | Sec 7e: validation of Lemma 7.5, of the first-order formulas in Theorem 8 and of the component form of the system ($\Xi$) of Prop 7.6 (finite differences) | 1 s |
| `python3 code/multipole_sym.py` | Prop 7.6: symbolic elimination in the linearised system ($\Xi$) at $\phi+f$ (degree 4); the three constraints on $(c_0,c_1)$; minors $(n^2-1)^2X_n$, $(n^2-1)^2Y_n$; the exceptional set | 0.1 s |
| `python3 code/multipole_sym5.py` | Prop 7.6: degree 5 on the exceptional set; the resultant (degree 12 in $n$) has no integer root $n\ge4$ | 0.2 s |
| `python3 code/multipole_exc_check.py` | Prop 7.6: floating-point cross-check at the exceptional points (dimension 1 at degree 4, 0 at degrees 5, 6) | 1 s |
| `python3 code/xpoint_sym.py` | Sec 7e.2, Remark (vi): the linear system ($\Xi$) at three sample fields with an X-point axis, for all $n$ (symbolic in $n$): rank 5 of the $6\times5$ system for $\vert n\vert \ge2$ | 1 s |
| `python3 code/xpoint_lin.py` | the same for $n=1,2,3$ by direct exact solution, truncation degrees 3–5 | 20 s |
| `python3 code/multipole_lin.py` | Prop 7.6: the same system solved exactly for sample $f$, $n\in\{1,2,3,7\}$ and truncation degrees 3–5 (dimension of the 1-jets of solutions: 2 for $n=1$, 0 for $n\ge2$ from degree 4 on) | 40 s |
| `python3 code/thin_tube.py` | Prop 7.8: leading orders of $\mathcal C_3,w_{11},e_{03},e_{12}$ in the scaling (T); rows for a Fourier mode; in case II all rows are multiples of the $\mathcal C_3$ row | 2 s |
| `python3 code/thin_tube2.py` | Prop 7.9: second order in the scaling (T), case II: compatibility conditions at the frequency $n_1+n_2$ vanish identically; the mean equations, with the second-order mean torsion as a free constant | 40 s |
| `python3 code/total_torsion_check.py` | Prop 7.8(d): total torsion of a closed curve near a circle at second order, $\oint\tau\,ds=\varepsilon^2\oint\kappa_1\dot\zeta\,d\phi+O(\varepsilon^3)$ (floating point) | 1 s |
| `python3 code/thin_tube_num.py` | Prop 7.8: floating-point validation: the exact polynomials evaluated on the first-order ansatz for $\varepsilon=10^{-1},10^{-2},10^{-3}$ have the predicted orders in $\varepsilon$ in the three cases | 5 s |
| `python3 code/small_w.py` | Prop 7.10: small-$W$ scaling with $K,Q=O(1)$: $\mathcal C_3=2\lvert K\rvert^4D_0I_3+O(\varepsilon^2)$; the coefficients of $\varepsilon^{-2}$ in $w_{11},e_{12},e_{03}$ and in the octupole; the sextupole at $Q=0$; the leading part of $X_1$ for arbitrary $\delta_1,\delta_2$ (identities of polynomials); joint degree 1 in $(h_F,h_{FF},h_{FFF})$ | 1 s |
| `python3 code/thin_tube3.py` | Prop 7.11: sub-case $a_G=0$ of case II: orders $\varepsilon^0$ (background relations) and $\varepsilon^1$ (linear) of $w_{11},e_{03},e_{12}$; the identities for $R_1,\dots,R_5$; $\mathcal Q_\nu$; $\mathcal Q_n(9t)=\tfrac12n^2q_n(t)$; positive roots iff $\lvert n\rvert\ge4$ | 1 s |
| `python3 code/thin_tube4.py` | Prop 7.12: the combinations $X_1,X_2,X_3$ have no negative powers of $\varepsilon$; $E_1,E_2,E_3$; linearisation at the circle; the fifteen equations; the two certificates ($-\Gamma a_G\mathcal P_\nu$ and the polynomial reducing to $k_0^4\mathcal Q_\nu$); the remaining equations are combinations; $\mathcal P_n=\tfrac18n^2\mathcal P$; for Thm 9′: $E_j$ affine in $(\eta,a_{FF},h_{FFF})$, $\eta$ and $a_{FF}$ only with a factor $a_G$, the direction $v$ in the kernel of all fifteen equations; exact ranks at random rational points (illustration: 4 of 5 for $a_G\ne0$, inconsistent) | 1 s |
| `python3 code/thin_tube4.py && python3 code/thin_tube4_num.py` | Prop 7.12: floating-point validation of the linearisation ($X_1$, $X_2$ evaluated directly on the first-order ansatz with $a_G\ne0$). Thm 9′: the same with $W$-scale $\varepsilon^p$, $p=3,4,5$, and large constants along $v$: the first-order parts agree with the symbolic values after subtraction of $\eta c_jJ$. Thm 10: the same with $W$-scale $\varepsilon$ (larger than the squared deviation): agreement up to relative differences proportional to $\varepsilon$ | 8 s |
| `python3 code/shear_exact.py` | Prop 7.15 (used in Thm 9″): the sheared form $g=c_1K+\epsilon'^2G$ with the exactly sheared constants, $c_1$ symbolic: no new negative powers of $\epsilon'$; $\mathcal C_3=2\lvert K\rvert^4(d\hat I/ds+3c_1\hat I)-\epsilon'^2\lvert K\rvert^4(a_{FF}-2a_F\eta)+T$; leading parts of $w_{11}$, $O$, the sextupole; the singular parts $c_1\epsilon'^{-2}(\Lambda_j\hat I+M_j\alpha_0)$ of $X_1,X_2,X_3$; (c1)–(c3) | 1 s |
| `python3 code/thin_tube4.py && python3 code/shear_num.py` | Prop 7.15(c), Thm 9″ Step 3: floating-point validation: the raw polynomials, with the original constants computed from the sheared ones, on a sheared first-order ansatz with $c_1/\epsilon'^2$ between 10 and 80: the first-order parts of $X_1,X_2$ differ from the symbolic values of $E_1,E_2$ by factors of order 1 to 5, and agree with them (relative differences $7\cdot10^{-2}$, $2\cdot10^{-2}$, $4\cdot10^{-3}$ for $\varepsilon=4\cdot10^{-2},2\cdot10^{-2},10^{-2}$ in $E_1$; about three times larger in $E_2$) after subtraction of the singular terms and of $\eta c_j\tilde J$ | 8 s |
| `python3 code/thin_tube4.py && python3 code/thm10_num.py` | Thm 10, step (3): floating-point validation of the frequency bookkeeping at second order: the parts of frequency $\pm2\nu$ and order $\varepsilon^2$ of $X_1,X_2$ on a fixed second-order ansatz, for $W$-scales $\varepsilon,\varepsilon^2,\varepsilon^3$, differ by relative amounts proportional to the $W$-scale | 8 s |
| `python3 code/check_riccati.py` | Thms 9″, 11, 12: the Riccati equation (R) for $\operatorname{Re}(g/K)$ on sample periodic $\kappa,\tau$: periodic solution, equivalence with (L2) (residual $10^{-10}$ or less), the loop identity (LM) (floating point) | 1 s |
| `python3 code/first_order_rank.py` | Thms 9–12, first-order step: the $6\times2$ matrix of first-order rows at random circle points with constants satisfying the background relations has rank 2 at all sampled frequencies (second singular value $\ge0.1\nu^4$); at an exceptional point the rank drops exactly at $\nu=4$ (floating point) | 10 s |
| `python3 code/nbhd_symbol.py` | Remark (2) after Thm 11 and Sec 8.3 item 2(b): principal symbol of the linearisation of $E_1$ at the circle; the degenerate top-order terms of $E_1,E_2,E_3,M_3$; the combination without fourth derivatives of $Q$; the frozen-coefficient rows with the common factor $1-8i\nu\bar Q$ (not used in a proof) | 1 s |
| `python3 code/resonance_scan.py` | Sec 8.3 item 2(b), exploration: the linearisation of levels $\le4$ at circles with constant data and $W\ne0$, scanned over real frequencies: near-degeneracy at $\nu\approx\pm0.97/W$ for $c_1=0$, no loss of rank (floating point; not used in a proof) | 2 min |
| `python3 code/thin_tube7.py` | Thm 9′, facts (B), (C): $\partial_xE_j\cdot v=c_jJ$; the leading coefficients of $\mathcal C_3,w_{11},e_{12},O$ and of $X_1$ for arbitrary constants with $h_F=\epsilon'^2\tilde\eta$; the resultant of $\mathcal Q_\nu$ and $\mathcal Q_{2\nu}$ | 2 s |
| `python3 code/thin_tube5.py` | Prop 7.13: second order at the frequency $2\nu$ in the exceptional case: rows, source terms, the minors modulo $\mathcal Q_\nu(a^2)$, $\Phi$, the resultant $R$ and its positivity for $x\ge1$; also Prop 7.11 again (first-order values vanish modulo $\mathcal Q_\nu$) | 40 s |
| `python3 code/thin_tube6.py` | Prop 7.14 (and Prop 7.13 again): the limit equations $E_1,E_2,E_3$, $D_0I_3$ at $a_G=0$ to second order at the circle; orders 0, 1 vanish modulo $\mathcal Q_\nu(a^2)$ at the exceptional constants; the minors at $2\nu$ are multiples of the same $\Phi$ | 6 s |
| `python3 code/thin_tube5.py && python3 code/thin_tube5_num.py` | Prop 7.13: floating-point validation of the second-order expansion by direct evaluation of the exact polynomials on the ansatz ($\varepsilon=10^{-1},3\cdot10^{-2},10^{-2}$) | 45 s |
| `python3 code/detuned_family.py` | Sec 7c S2: levels 3, 4 on the detuned-rotation family (floating point) | 5 s |
| `python3 code/check_hyperbolic_form.py` | Sec 7c S3, S4.1: hyperbolic form of the level-3 equation; the identity behind (S4.1) | 1 s |
| `python3 code/reduce4.py` | Prop 7.1: $e_{12}=3(\bar K/K)e_{03}$ and $\bar K^3e_{03}$ real modulo lower equations; $\mathcal E_4$ quadratic in $J$ | 2 s |
| `python3 code/check_complex_solution.py` | Thm 2: the complex solution satisfies levels 2–4 exactly; $h_{FF}=\tfrac32$ | 1 s |
| `python3 code/test_helical.py` | validation: series for $F,G,H$ to degree 3 against an exact helical field ($2\cdot10^{-9}$) | 1 s |
| `python3 code/test_level4.py` | validation: levels 3, 4 on the exact helical field (residual $10^{-16}$); two-mode family (floating point) | 1 s |
| `python3 code/check_firstorder.py` | validation of Thm 3(b)–(d) (Hessian of $\psi$ on the exact field; synthetic data) | 1 s |
| `python3 code/level4.py` | prints sizes of the level-4 polynomials | 1 s |

Files: `code/dalg.py` (algebra), `code/nearaxis.py` (expansion of $\chi,F,G,H,W$ in Bishop coordinates),
`code/level3.py`, `code/level3w.py`, `code/level4.py` (levels 3 and 4), `code/rigidity_cert.py` (exact certificate),
and the tests above. `code/rigid_probe.py`, `code/rigid_modes.py`, `code/rigid_jet_probe.py`, `code/rigid_jet_probe2.py`,
`code/explore4.py` are the floating-point explorations that led to Theorem 5 (not needed for any proof; they found
that the linearised system has no exponents other than $\sigma=0$ and the rank pattern $3m-6$).
`code/q0_level4.py` (level 4 on $Q=0$, behind Theorem 6), `code/r4_search.py`, `code/r4_diag.py`,
`code/r4_symkernel.py` (the numerical searches and diagnostics of the test of Section 7b) are further explorations,
not needed for any statement. The scripts `thin_tube4_num.py`, `shear_num.py`, `thm10_num.py` read a file written by
`thin_tube4.py` into `$TMPDIR` (or the current directory); `thin_tube5_num.py` one written by `thin_tube5.py`.
