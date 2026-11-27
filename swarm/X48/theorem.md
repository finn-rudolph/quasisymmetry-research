Last updated 2026-11-27 13:12 by X48

# X48 valuation obstructions at the g edge

Let $O$ be the complete discrete valuation ring at a place above $p=65521$, with maximal ideal $\mathfrak m$ and residue field $k$. The base parameters $h,s$ are units and $0\ne g\in\mathfrak m$. All implications here use the rational row model and two-link transfer of X45. Its 34 rows, in the order of the prior-art export, consist of the 28 stage-9 rows, four corrected functionals $F_i(b)+VB_i-UJ_i/30$, the fifth row $H(b)+VB_5-UJ_5/30-\beta T/30$, and $gT-UP_5$. Denote them by $S=S_0+gS_1+\cdots$. The bounded-low case gives an integral point in these coordinates. For transfer from the nominal stage-11 system see X45's review, verdicts 1, 2 and 4.

We give exact model identities and valuation implications. All finite-field unit computations in this lane concern the lift prime and carry CLAIM grade. Residue exclusions conditional on an X45 unit retain that hypothesis.

**Conclusions.** At 65521, I105 excludes an integral bounded-low point with $\bar\kappa_6=\bar W_2=0$. The exact residue graphs cover every case, including the two vertical sheets and the rank drops on the Laurent graph. I104 excludes the sole low pole $e_{5,1}$ under the stated unit-$hs\kappa_6$ hypotheses and bound $v(e_{5,1})\ge-v(g)$. The zero-amplitude branch uses the WALLPK unit 1adf35ab. Both conclusions are at CLAIM grade.

## I105. The residue cover

Put $d=e_{3,3}$. At $\bar\kappa_6=\bar W_2=0$ the equation $gT=UP_5$ gives the union of the $\bar U=0$ and $\bar P_5=0$ branches. On $d=0$, inverting $e_{4,4}-h^3s$ in the $U$ branch gives a unit. In the $P_5$ branch that difference vanishes after unit elimination. With both cuts imposed, unit elimination also gives $U=V=T=P_5=0$.

Over
$$
 A=\mathbb Z_{(p)}[h^{\pm1},s^{\pm1},e_{3,1},e_{5,1},e_{6,4}],
$$
the equations $S_0=0$ with $d=0$, $e_{4,4}=h^3s$ and $\kappa_6=W_2=U=0$ are exactly a graph $F$. The 26 eliminations each solve a linear row with pivot a $p$-unit times a monomial in $h,s$. Back-substitution gives the graph and direct coefficient comparison checks every row and cut. For instance $e_{3,0}=-h^3/3$, $e_{3,2}=-h^2s$, $e_{4,0}=-h^5-h^3$, and $e_{4,1}=-h^4s$. See i105_exact.py and i105_exact.txt. The earlier graph coordinates $(e_{8,3},e_{6,4},e_{7,0})$ require the extra coordinate pivots $(2h+s)(3h^4+9h^2+4)$. The present coordinates cover those loci as well.

With $d\ne0$ inverted, the branch bases have 20 and 6 rows and each contains
$$
 h^2+4d^2-2d+7/16,\qquad (d-1/8)(d-3/8)^2 .
$$
Thus their residue points satisfy $4h^2+1=0$ and $d\in\{1/8,3/8\}$. The bases are non-units, and each $d$ value gives a four-dimensional graph at both roots in $k$ (three jet coordinates and unit $s$). Consequently the proposed whole-plane coverage by $F$ alone fails. The two branches have the same reduced set on the vertical pieces. For $U=0$, the $d=1/8$ graph has $e_{4,4}=hs/2+1/16$ and the additional $P_5$-inverse test is a unit at both roots. At $d=3/8$, $P_5=0$ already follows by substitution. In the $P_5=0$ branch the same substitutions give $U=0$ at both $d$ values. See i105_cover_bases.txt, i105_cover_ur_run.txt, i105_cover_cuts.txt, i105_cover_vertical.txt and i105_vertical_overlap.txt.

Both vertical graphs lift to $\mathbb Z_{(p)}[H,s^{\pm1}]/(4H^2+1)$, with $g=0$ and $h=H$. The exact elimination and substitution checks use only powers of $s$ and constants of $p$-unit algebraic norm. Their free jet coordinates are $(e_{8,4},e_{8,3},e_{6,4})$ for $d=1/8$ and $(e_{5,3},e_{8,3},e_{6,4})$ for $d=3/8$. Both graphs have $U=V=T=P_5=0$. See i105_vertical_exact.py and the two corresponding exact graph logs.

## I105. Exact first-order lift on F

Hold the five graph coordinates fixed. Let $J$ be the $34\times26$ derivative of $S_0$ in the complementary jet coordinates, evaluated on $F$, and set $b=-S_1(F)$. The 23 unit normal steps recorded by i105_exact.py reduce $(J,b)$ to $(J',b')$ with three active jet columns $(e_{3,2},e_{3,3},e_{4,4})$. Use rows $I=(8,24,27)$ of those columns as the matrix $M$ and write $\Delta=\det M$. For each of the three columns set $n_j$ to the determinant with that column replaced by $b'_I$. For every earlier pivot $(i,j)$, in reverse order use
$$
 n_j=\Delta b'_i-\sum_{k\ \mathrm{already\ solved}}J'_{ik}n_k .
$$
Set the three graph-coordinate entries of $n$ to zero. The exact certificate is $Jn=\Delta b$ in all 34 rows. The coefficient check is over $\mathbb Q$ and all denominators are $p$-units. On the open with $\bar\Delta\ne0$, the 26 pivot equations and the verified graph identify the local residue scheme with the graph and show that $F_\mathbb Q$ is a component.

Up to a Laurent unit,
$$
 \Delta=A_1 A_2 R,\quad
 A_1=17h^3s+24h^2s^2+5hs+3s^2-3h e_{3,1},\quad
 A_2=32h^4-16h^2-3.
$$
The 25-term $R$ is in i105_den.txt. In the exact Laurent ring the factors $A_1,A_2$ both divide every numerator, so normalization gives the exact tangent $(n^*,R)$ with $Jn^*+RS_1(F)=0$. All 120 nonzero maximal minors of $J'$ are divisible by $R$ with exact $p$-integral quotients. The quotients give a unit with $hs$ inverted at 65521. Thus the rank of $J$ drops precisely on $\bar R=0$. Writing $C=[J\mid S_1(F)]$, Cramer's rule gives the maximal minors using the additional column as signed products of a divided minor of $J'$ and a component of $n^*$ in the last three jet coordinates. In particular the rank of $C$ drops precisely where $R$ and those three components vanish. Call this set $K_0$. The same identity in the base field implies that the rank cannot exceed 26 on $F$.

## I105. Quadratic obstruction and the rank divisor

Set $q^*=[t^2]S(g=tR,x=F+tn^*)$. The expression and its 23-row projection are calculated in i105_order2.py. The literal last row $gT-UP_5$ has zero second coefficient there. Restricting to $\bar\Delta\ne0$, write $q'$ for the reduced $q^*$ and let $m_j$ be the Cramer numerators of $M^{-1}q'_I$. For each nonpivot row the explicit obstruction numerator is
$$
 N_i=\Delta q'_i-\sum_j J'_{ij}m_j .
$$
The compatible zero set on this open is denoted $Z_2$. The evaluated coefficients for the $g$ chart are $N_i/(\Delta R^2)$. Normalizing the exact tangent leaves their common vanishing unchanged. The $(3,7)$ fibre and the generic Z2LINE restriction are empty. Z2PLANE job 30709669 established the unit on the full selected-minor open at 65521, in 4316 seconds and 51 GB peak memory. See i105_order2_norm.txt, i105_z2_point.txt and strata.md.

More generally, off $K_0$ one can use any unit component of $(n^*,R)$. Drop this column from the normal unknowns and divide its displacement by the corresponding component evaluated at the actual fixed graph coordinates. Call the resulting parameter $\tau$. The complementary 26 columns are independent in residue characteristic, so 26 normal rows solve the other coordinates over $O[[\tau]]$. The constant term is $F$ and the exact tangent gives the coefficient of $\tau$. If $\bar q^*\notin\operatorname{im}\bar C$, a remaining row has residual $\tau^2$ times a unit. Hensel uniqueness identifies the actual point with this slice, and the residual forces $\tau=0$ and $g=0$. This contradicts the premise. The argument is valid for ramified places.

The same test on the entire relative-rank-26 open uses $g$ as parameter while avoiding auxiliary pivots $A_1,A_2$. On $\bar R=0$ off $K_0$ use a jet-coordinate parameter instead. The divided minors give one projection covering all tangent charts, which excludes every regular augmented-rank residue on $R=0$ at 65521. At rank 25 on $K_0$ the exact common linear row and the binary quadratic criterion are proved in k0.md. This method retains arbitrary drift in the base coefficients. The derivative pencils and finite exceptions close the rank-25 part over $D=0$ with CLAIM grade. See rank.md. Also $W_3=[x^3]W$ vanishes identically on $F$ over $\mathbb Q$, with no dependence on the omitted $e_{6,2}$ direction. The $Z_2$ obstruction cannot be distinguished by $W_3$. See i105_w3.py and i105_w3.txt.

For $K_0$ with $D$ a unit, the complete quadratic pencil has 16 geometric zeros, all at $h^2=-1$. The exact section in rank.md lifts every zero to $g=0$. After normalizing by $g$ and solving 25 scaled jet coordinates and $c=e_{6,4}$, the other rows vanish at $g=0$ identically on that implicit graph. Divide them by $g$ again. Their Jacobian in the six remaining variables is full rank in each residue orbit, computed from the third-order Taylor terms of the original rows. Hensel uniqueness forces $g=0$ at each of these candidates. Together with the rank-24 analysis of $K_1$ in k0.md, this closes the rank divisor with CLAIM grade.

## I105. Transverse tests on the vertical graphs

For $d=1/8$, hold $s$ and the three jet chart coordinates fixed and take $h$ as one of the 27 normal variables. The matrix of those 27 columns augmented by $S_1$ has rank 28 at both roots of $4H^2+1$ on the entire unit-$s$ locus. The 23 Laurent steps leave 252 nonzero maximal minors and the guarded ideal is a unit for both roots. Singular confirms the units at $s=7$. Hensel solves the 27 normal coordinates with $g$ as parameter and the lifted graph as constant term. Some other residual has a unit linear coefficient, so the $d=1/8$ graph is excluded. See i105_vertical_transverse.txt and i105_vertical_check.txt.

For $d=3/8$, take $\theta=h-H$ as the parameter and let the 27 normal coordinates include $g$. The unit chart fixes $s$ and the three free jet coordinates. The same rational Gaussian elimination yields an exact first-order vector with $h$ component 1 and $g$ component 0. For the last four coordinates the selected minor uses rows $(8,24,26,27)$. All 27 Cramer numerators are divisible by this minor in the quadratic Laurent ring over $\mathbb Q(H)$, with $p$-integral quotients. The exact relation is checked in all 34 rows, so there is no selected-minor guard in the vector. The second-order test is compatibility of the evaluated quadratic coefficient with the 27 remaining normal columns. Details and evidence for the two roots are in i105_v3_tangent.py, i105_v3_rank.py and i105_v3_order2.py.


At both residues of $H$, all the 210 nonzero $4\times4$ minors after 23 unit steps give a unit with $s$ inverted. Thus the normal rank is 27 on the entire vertical graph. The 252 nonzero $5\times5$ minors augmented by the quadratic coefficient also give a unit without a selected-minor guard. Both tests use exact linear algebra modulo 65521. Singular independently confirms all four units on the $s=7$ slices. Hensel with $\theta$ as parameter and the exact first-order vector then makes at least one remaining residual equal to $\theta^2$ times a unit. It forces $\theta=0$ and hence $g=0$. This excludes the entire $d=3/8$ graph with CLAIM grade. See i105_v3_rank20612.txt, i105_v3_rank44909.txt, i105_v3_normalized.txt and i105_v3_check.txt.

On the auxiliary wall $A_2=0$ with $R$ a unit, reduce the adapted compatibility coefficients modulo $A_2$, using $h^{-1}=(32h^3-16h)/3$. Use two different triples of rows of the three-column reduced normal matrix and all $4\times4$ augmented minors involving either triple. Compatibility forces all these minors to vanish. Together with the wall equation and the $hsR$ guard, the minors give a unit on the whole wall at 65521. Singular gives a unit in the lifted linear-correction system on $s=7$. This covers the intersection with $A_1=0$ and both quadratic factors of $A_2$ over the residue closure. See i105_A2_project.txt and i105_walls_samples.txt.

On $A_1=0$ with $R$ a unit, solve the wall equation for $e_{3,1}$ and descend the projected augmented minors under the common sign on $(h,s,e_{5,1},e_{6,4})$. Fourteen necessary minors give the exact zero-dimensional guarded algebra of length 317 described in a1.md. The two original normal pivots fail together on the degree-five base curve $L=0$. Adjoining 13 necessary minors from alternate pivots gives a unit in the contracted finite algebra. Singular verifies the input normal forms and the contracted length before the unit calculation. The adapted second-order argument therefore excludes the full $A_1=0$, $R\ne0$ wall with CLAIM grade. See i105_a1_algebra.txt.

## I104. The only low pole is z

Use the unit-$hs\kappa_6$ EC9 chart of X45, with its five bounded core coordinates and $z=e_{5,1}$ the only low pole. The exact triangular chart for the thirteen other low coordinates is independent of z. Its remaining row is
$$
 -768h^2s^2gz=N,\qquad Z=\operatorname{res}(gz)=\operatorname{res}(N)/(-768\bar h^2\bar s^2).
$$
The unit 14-pivot matrix of X45 is independent of z. Writing $(b,V,U)=B_0+zB_1$ and $f=f_0+zf_1$, its solution has $B_j=-M_I^{-1}(f_j)_I$. Differentiation in $g$ along the triangular low chart gives
$$
 (B_1)_1=-((M_I)_0)^{-1}\big((f_1)_{I,1}+(M_I)_1(B_1)_0\big).
$$
The coefficient of $U$ in $(B_1)_0$ is $-\kappa_6/30$. Hence $U/z$ is a unit and, from the fifth row divided by z, $T/z$ is integral. The equation $gT=UP_5$ now gives integrality of $\Pi=P_5/g$.

Write each complementary stage-9 row and the first four functionals after this substitution as $c_0(g)+zc_1(g)=0$. Over the exact Laurent EC9 chart, $c_1(0)=uP_5(0)$, where $u=0$ except in row $(9,041)$ and $F_4$. The quotient $(c_1-uP_5)/g$ is therefore integral even when $v(g)>v(p)$. These identities and the explicit first coefficients are checked in i104_sigma.py. The resulting residue equations are
$$
 \overline{c_0(0)}+
 Z\big(\overline{[g]c_1-u[g]P_5}+\bar u\,\bar\Pi\big)=0 .
$$
For the fifth row put $\beta=2240\cdot3600hs$ and let $H_{1,0}$ be its constant slope in z after setting $T=0$ and solving the 14 pivots. Its reduction after dividing by z gives
$$
 \overline{H_{1,0}}+\frac{\bar\beta\,\bar\kappa_6}{900}\bar\Pi=0 .
$$

If $Z=0$, the residuals give $c_0(0)=0$. Together with the 14 pivot rows, this is a point of WALLPK with $e_{5,1}=0$ and $P_5=0$. The WALLPK unit 1adf35ab excludes this case. This applies in particular to the strict range $-v(g)<v(z)<0$.

If $Z\ne0$, keep the same rows, the triangular amplitude equation, and the $hs\kappa_6Z$ guard. The fifth row fixes $\bar\Pi$ and thus removes that scalar from the other equations. The coefficient of $e_{3,1}$ in $P_5$ is a Laurent unit times $\kappa_6$. After solving for it, the surviving four EC9 rows and four corrected functionals are independent of $e_{4,2}$. Their plane ideal with only $hs\kappa_6$ inverted is a unit (exact msolve, jet weights 2 and guard weights 4, 15.5 s and 0.57 GB). The weaker guard covers the required $Z\ne0$ case. Singular independently gives a unit on the line $(3+5t,7+11t)$. On the same line the finite EC9 positive control has 710 distinct geometric points, and $F_1$ already excludes every verified orbit of its parametrization. The proof of I104 is complete at CLAIM grade at 65521, conditional on WALLPK in the zero-amplitude case. See i104_f1234_plane_run.txt, i104_f1234_line_singular.txt and i104_line_quotient.txt.
