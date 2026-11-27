Last updated 2026-11-27 15:28 by X51

# D1. The single \(e_{5,1}\) pole with small \(\kappa_6\)

Assume \(h,s\) are units, the core is integral, \(g\in\mathfrak m\), \(z=e_{5,1}\) has a pole and \(\kappa_6\in\mathfrak m\). The level-5 triangular row has coefficient \(-768h^2s^2 g\) on \(z\), with all other low entries integral and independent of \(z\). Set \(t=z^{-1}\), \(Z=gz\). Then \(t\in\mathfrak m\), \(Z\in O\), \(g=tZ\). Denote by \(\mathcal A\) the quotient of the remaining term of this triangular row by its Laurent-unit factor, with sign fixed by \(Z=\mathcal A\). It is the z-amplitude polynomial of X48's exact Laurent chart.

## The integral equations

Let \(B=(b,V,U)\) be the two-link coordinates of X45. Its unit 14-pivot system gives \(B=B_0+zB_1\) over a localization with denominators units at the point. For the complementary stage-9 rows and \(F_1,\dots,F_4\), write their resulting expressions as \(C_i+z C_i^{(1)}\). X48's exact Laurent computations show
\[
 C_i^{(1)}(0)=u_i P_5(0),\qquad
 u_{9,041}=-12,\quad u_{F_4}=24h+240s,\quad u_i=0\text{ otherwise}.
\]
Thus \(D_i=(C_i^{(1)}-u_i P_5)/g\) belongs to the same integral localization. In fact the denominator of the 14-pivot solution at \(g=0\) is a Laurent unit, and exact substitution at \(g=0\) makes the numerator of this divided slope zero. This is divisibility by \(g\) before reducing at 65521. The pivot \((9,041)\) then shows that \(P=zP_5=(C_{9,041}+Z D_{9,041})/12\) is integral. Write this last function as \(\widehat P\).

For the fifth row put \(\beta=2240\cdot3600hs\). Its expression after the 14-pivot solve is \(C_H+z C_H^{(1)}-\beta T/30\) where \(gT=UP_5\). Multiplication by \(t\) shows \(K=tT\in O\) and
\[
 K=(30/\beta)(t C_H+C_H^{(1)}),\qquad ZK=(t B_{0,U}+B_{1,U})P.
\]
This gives the following regular necessary equations, with \(g=tZ\) substituted throughout:
\[
\begin{gathered}
 EC9=0,\quad Z=\mathcal A,\quad P_5=t\widehat P,\quad
 C_i+Z D_i+u_i\widehat P=0\quad(i\ne(9,041)),\\
 Z(t C_H+C_H^{(1)})-(\beta/30)(t B_{0,U}+B_{1,U})\widehat P=0 .
\end{gathered}
\]
Every denominator is a unit when \(\bar h\bar s\ne0\), \(t,Z\in\mathfrak m\). The same regularity applies at \(t=0\), with \(Z\) arbitrary integral. The computations use the exact coefficients \(C_i|_0,[g]C_i^{(1)}, u_i,P_5|_0,[g]P_5\) and \(C_H^{(1)}|_0\) from X48's `i104_sigma.py`. In particular \(D_i|_0=[g]C_i^{(1)}-u_i[g]P_5\). The constant slope of the \(U\) coordinate is \(B_{1,U}|_0=-\kappa_6|_0/30\). These coefficients suffice for the entire \(t=0\) system in `a_face.py`.

## Residue tests

In A1, \(\bar Z\ne0\) implies \(\overline{C_H^{(1)}}=0\) by the last equation and \(\bar\kappa_6=0\). In A2, \(\bar Z=0\) gives the bounded constant equations with the two \(u\)-rows combined. In both cases \(\overline{P_5}=0\). The EC9 rows, the amplitude equation and the appropriate residual rows give the two finite systems of `a_residue.py`. Its exact footprints cache is the output of X48's `i104_sigma.py` (hash 7a32c1b6dc6e86ef8b1bd4c4183bee9d5a0241d435da728b647eb86e1a36577c). The script verifies the \(u_i P_5\) identities over Q and removes \(P\) by its constant pivot.

- **A1** is closed at CLAIM grade by an exact plane unit at 65521 (`a1_plane.txt`). This includes both \(W_2\) branches. A separate Singular solve at \((3,7)\) gives a unit.
- **A2** has an exact nonunit plane basis (`a2_plane.txt`). Its two open subsets \(\bar W_2\ne0\) and \(\bar P\ne0\) each give an exact plane unit (`a2_w2.txt`, `a2_product.txt`). The additional \(\bar P=0\) test uses the constant \((9,041)\) row as its nonzero target. Thus all A2 residues satisfy \(\bar P=\bar P_5=\bar W_2=\bar\kappa_6=0\).
- With \(\bar P=0\), put \(z=0\) in the bounded residue equations of X48 and solve the 14-pivot block by \(B_0|_0\). All complementary rows now vanish. The fifth row fixes \(\bar T\), and the residue link holds since \(\bar P_5=0\). This projects to a point in the residue cover of fact d5eeb896. The core is therefore on F or on the two vertical graphs \(4h^2+1=0,\ d=1/8,3/8\). The supporting projections tested directly in `a2_vertical_projection.txt` and `a2_vertical.txt` are nonunits. The coverage here uses X48's full bounded residue cover.

## Transverse tests on the three graphs

For each of the three graphs in the cover, project the exact \(g=0\) graph to the pole equations with \(Z=0\), free \((e_{3,1},e_{4,2})\) and fixed \((h,s,t)\). On the vertical graphs \(h\) is the exact root of \(4h^2+1=0\) lifting the selected residue and is omitted from the horizontal variables. Such a root exists in the complete valuation ring by Hensel (Stacks Tag 04GM and Tag 04GF), since \(8h\) is a unit. The free graph variables of X48 may be chosen to give the specified \(z=1/t\) for \(t\ne0\), together with \(e_{3,1},e_{4,2}\). On F this uses the unit \(4/(3h^4)\) for \(e_{6,4}\) in \(e_{4,2}\). On the vertical graphs the corresponding three affine coordinate changes have unit determinants, from the exact graph formulae of X48 (`i105_vertical_q_1_p5.txt` and `i105_vertical_q_3_p5.txt`). The derived regular equations therefore vanish at the given graph coordinates for all \(t\), including \(t=0\).

For a unit normal minor the divided differences with the exact graph reduce to the Jacobian. For the order-two test, choose a normal coordinate \(j\) on which an exact tangent \(v\) has a unit entry. A valued point near the graph and at the same horizontal parameters has normal displacement \(\delta\). If the Jacobian has rank one less than the number of normals then the other columns have a unit left inverse, since \(v_j\) is a unit. Write \(\delta=\lambda v+w\) with \(w_j=0\). The linear equations give \(v(w)\ge 2\min_i v(\delta_i)\), so a nonzero \(\delta\) has \(v(\lambda)=\min_i v(\delta_i)>0\). Divide the Taylor equations by \(\lambda^2\). The residue of the quadratic coefficient along \(\bar v\) must lie in the image of the residue Jacobian. This is X48's order-two comparison in the integral pole coordinates. In particular it remains valid for arbitrarily large \(v(g)/v(p)\).

On F use normals \((c,d,e_{4,4},Z)\) and let \(R\) be X48's exact rank divisor in the horizontal coordinates. It is affine in \(e_{4,2}\). At \(t\ne0\) the exact bounded tangent \((n^*,R)\) induces
\[
v=(t n_c^*,t n_d^*,t n_{4,4}^*,R),\qquad z=1/t .
\]
One can hold \(e_{4,2}\) fixed by adding a tangent along \(e_{6,4}\) to the bounded F graph. The three displayed low normals are constant along that horizontal direction. Their three tangent numerators have degree at most one in \(z\), which `a_f2.py` checks over Q. Thus \(v\) is integral and its face takes their coefficients of \(z\). It satisfies the exact first-order equations for every \(t\) by the rational change of variables and the X48 identity. The script separately verifies this identity at \(t=0\) in all 18 nonzero rows there.

- **F with \(\bar R\ne0\)** is closed at 65521, CLAIM. With \(Z\) as parameter calculate \(Q=[\lambda^2]S(F+\lambda\bar v)\) at \(t=0\) and append it to the three normal columns other than \(Z\). If any four-minor is a unit this both verifies normal rank three and obstructs second-order compatibility. The all-plane ideal from the 14 distinct rows gives an exact unit (`a_f2_full.txt`). The run with the first ten rows gave a nonunit on the plane. Singular confirmed the ten-row line unit on \((h,s)=(3+5x,7+11x)\). In the plane test, factors of \(R\) and \(h,s\) are divided from minors only in the guarded chart.
- **Vertical \(d=1/8\)** is closed at CLAIM grade. The derivative includes the \(h\)-column and all five normal columns have full rank on both vertical graphs mod 65521 (`a_vertical1.txt`).
- **Vertical \(d=3/8\)** is closed at CLAIM grade. The exact \(h\)-tangent of X48 has \(g\)-component zero. Substituting the three free vertical coordinates to give \((e_{3,1},e_{4,2},z)\) yields degree zero in \(z\) for the three low tangent entries (`a_v3.py`). Correcting for fixed \(e_{3,1},e_{4,2},z\) leaves those normal entries unchanged because the low normal coordinates of the graph are constant in the three free jet directions. Its \(h\)-component is one, its \(Z\)-component zero. The exact graph and tangent identities check over \(\mathbf Q[H]/(4H^2+1)\) on the pole face. Both augmented normal-minor systems are exact units mod 65521 (`a_v3.txt`).



## F on the rank divisor

Let \(v=(n_c(t),n_d(t),n_r(t),R)\) denote the exact integral tangent of the pole chart, and write \(n_c,n_d,n_r\) for its three low entries at \(t=0\). The normal Jacobian is \(C=[J\mid S_Z]\), and \(Q\) is the quadratic column along \(\bar v\).

On \(\bar R=0\) and at least one \(\bar n_j\ne0\), omit normal column \(j\) and apply the order-two comparison above. A necessary condition is that all four-minors of \([C\mid Q]\) vanish. In this residue chart the minors using \(S_Z,Q\) and two relative columns suffice to obtain a small projection. `a_rank.py` computes a 366-minor projection on \(\bar R=0\). Its exact basis has dimension two. Inverting each of \(n_c,n_d,n_r\) separately gives a finite algebra of length 150 in each case. `a_rank_algebra.py` verifies all source normal forms in the parametrizations. Their degrees are 150 and all 150 points are distinct, in orbits of degrees \(2,6,6,10,63,63\). Re-evaluating the complete matrix in each residue field has ranks \(3,4\) for the three unomitted normal columns and their quadratic augmentation, at every point of all three algebras. Thus every projected point in these opens is eliminated. The residue pencil on the remaining graph uses a different argument.

## The pole tangent-zero graph

The entries at \(t=0\) satisfy exact identities over Q:
\[
\begin{aligned}
 A_1&=17h^3s+24h^2s^2+5hs+3s^2-3he_{3,1},\\
 D&=32h^3(h^2+1)+3s(16h^2+1),\\
 n_d&=3h^4 A_1,\qquad n_c|_{A_1=0}=-3h^3sD/4,\\
 D&\mid n_r|_{A_1=0},\qquad D\mid R|_{A_1=0}.
\end{aligned}
\]
The quotients are \(p\)-integral and \(h,s\) are units. See `a_rank_locus.txt`, including the exact quotient of \(R\). Hence the all-zero tangent locus \(K_\infty\) is exactly \(A_1=D=0\), with \(e_{4,2}\) free. On this graph \(h^2+1,16h^2+1\) are units. Solve \(D=0\) for \(s\) and \(A_1=0\) for \(e_{3,1}\); the residue base is parametrized by \(h,e_{4,2}\) with those two guards and \(h\).

### Exact linear cancellation on the pole chart

Omit \(P_5-t\widehat P\) and the scaled fifth/link row for this test. In the retained normal matrix at the exact graph the three relative columns \(J\) are independent of \(t\), since at \(Z=0\) the only \(g\)-dependence reads \(g=0\). The fourth column \(S_Z\) may depend on \(t\), and the exact identity \(C v=0\) holds for all \(t\). On a two-row and two-column pivot open, for each other row \(i\) form
\[
 L_i=\det J_{\{\text{pivot rows},i\}}/R .
\]
`a_k_plane.py` checks each division over Q for all three chosen pivot pairs, and the results reduce at 65521. With consistent signs, the vector of four signed three-minors of the three-row matrix \(C\) equals \(L_i v\), by Cramer's rule over the fraction field before specialization. Thus after removing the two pivot columns the entire linear part of row \(i\) is a common two-variable form times \(L_i/\Delta\), up to a common sign, where \(\Delta\) is the two-column pivot. This includes the pivots using \(Z\). It holds at the actual horizontal parameters, so any \(t\)- or base-coordinate drift is included.

The modular rank tests always find some \(L_i\) a unit on each selected pivot chart. Subtracting this row with integral multipliers kills the remaining linear part exactly. For a hypothetical valued point, the two pivot equations express the two corresponding normal increments to first order in the two remaining increments. If the latter both vanish the unit pivot and the smallness of all normal increments force \(Z=0\). Otherwise divide by their smaller scale. The reduction is a nonzero binary direction in the kernel of \(C\). Dividing the linearly cancelled equations by the square of that scale gives the quadratic pencil. `a_k_plane.py` uses the adjugate of \(\Delta\) to compute its two kernel directions and removes the pivot columns and the \(L\) column from the quadratic equations. Unit row rescalings account for the denominators of the \(s\) substitution.

### Coverage and finite tests

The three pivots below cover \(K_\infty\) at 65521 by an exact unit of their common vanishing ideal (`a_k_cover.txt`). Use each on the zero locus of the preceding pivots.

| Pivot rows | Normal columns | Result |
|---|---|---|
| \((7,201),(8,130)\) | \(c,d\) | Quotient-column unit and binary projection unit (`a_k_project.txt`). |
| \((7,201),(9,023)\) | \(e_{4,4},Z\) | Both units with the first pivot zero (`a_k_wall1.txt`). |
| \((7,201),EC9_1\) | \(e_{4,4},Z\) | Both units with the first two pivots zero (`a_k_wall2.txt`). |

The binary projection imposes pairwise homogeneous Sylvester resultants and selected three-minors of the coefficient rows \((q_{11},q_{12},q_{22})\). Both are necessary for a common projective direction, including a direction at infinity. The units therefore exclude every binary direction. The first direct two-variable-direction presentation returned an infinity unit and a SIGSEGV in its finite-direction run at 1.79 GB. The resultant projection supersedes that unfinished finite solve. The rank-only test has a length-four relative-rank-drop algebra but the augmented two-minor ideal is a unit (`a_k_rank.txt`). This explains why the cover needs pivots with \(Z\).

Together these tests exclude A over a place above 65521, at CLAIM grade through the finite assertions. The argument uses exact identities and Taylor comparisons over the valuation ring.

The cited Stacks statements begin as follows.

- Tag 04GM, “Let $(R, \mathfrak m, \kappa)$ be a complete local ring, see”
- Tag 04GF, “Let $(R, \mathfrak m, \kappa)$ be a local ring.”

Singular confirms the W2 and P exclusions at (3,7), the vertical tests at s=7 on one root, and the binary projection and pivot-cover units at h=22686. The slice log is `slice_unit.txt`.

## Reproduction

Run each command through `swarm/sw run X51`. The selected runs and their input hashes are recorded in the corresponding text files.

- `swarm/X51/a_residue.py A1 all` and `A2 all`, `A2 w2`, `A2 P`. Use `--at 3 7 --singular` for the slice controls.
- `swarm/X51/a_f2.py --exact` and `--limit 14 --guard-weight 1`. For the ten-row cross-check use `--line --singular`.
- `swarm/X51/a_vertical.py 1` and `swarm/X51/a_v3.py`.
- `swarm/X51/a_rank.py --limit 12` generates the basis input used by `swarm/X51/a_rank_algebra.py 0`, `1`, `2`. The basis file SHA-256 is f68d14c105d760a3197807c31323518a09ba7270001affe9fc7bd8fc18df47f8. `a_rank_locus.py` verifies the exact tangent-zero identities.
- `swarm/X51/a_k_plane.py --cover` and `--project`, then `--project --pivot 0 4 2 3 --previous 0 1 0 1` and `--project --pivot 0 12 2 3 --previous 0 1 0 1 --previous 0 4 2 3`. The offsets refer to the face rows, with the two stated rows omitted, and the normal order above. The log prints their actual labels.

