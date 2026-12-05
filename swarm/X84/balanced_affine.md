# The balanced affine forced tie is excluded

Take the affine branch at the generic position divisor with (p=3/2, m=1, o=\omega_F\ne4). The earlier classification gives two nonzero affine rates. Pass to the tame extension with (q^2=t), take (E=q^3D), and put
\[
 X=t x,\qquad U=q^3Dc,\qquad V=\frac{(o-4)X^2}{16U},\qquad
 n=q^3Dd-V,\qquad z=q^6D^2c .
\]
Here (c,d,U,V,X) are units, and (q,n,z) have strictly positive valuation. The definition of (V) uses the nonzero rate product on the affine branch. It keeps the profile constraint exact even before reduction.

Let (s=c+d, h=h_F+2\beta q^2(c-d)-\beta^2q^4, b=q^3s-qX). The physical derivative gives
\[
 Eq=qb,\quad EX=-3qX^2+2q^3sX+q^5h,\quad EU=z+3bU,\quad
 EV=V(2EX/X-EU/U),\quad Ec=U,\quad Ed=V+n .
\]
The scaled ordinary jets (J_j=q^{3j}D^j f) obey (J_{j+1}=EJ_j-3jbJ_j). In each complete Frenet row, give a monomial (t^i x^a) with total jet order (j) the power (2i-2a-3j) of (q), and divide the row by its smallest power. The normalized (C_3,W_{11}) solve in this order for (En,Ez), with pivots (8c,32d) respectively. The solver substitutes both field components back and checks both equations, as well as (E(4+16UV/X^2)=0). The ring is truncated modulo ((q,n,z)^4), which the resulting field preserves. No expansion of the unit coordinates in a uniformizer is needed.

In the columns (n,z), the normalized (W_{30},W_{31}) have determinant
\[
 -49152\,c^{-3}d^{-2}U^4V^3
\]
at the origin of this three-generator ideal. It is a unit. The first two rows thus give (n,z=O(q)) by taking a smallest valuation. Recursively remove their coefficients of degrees one, two and three using the same matrix. The actual normals agree with the resulting functions of the actual units modulo (q^4). Indeed at each step the coefficient error times the unit matrix is bounded by the next power, and every remaining Taylor error has higher order. This argument allows arbitrary fractional powers in the original valuation ring.

The effective coefficient of (q^2) in (H_{30}) is
\[
 -\frac8{27}X\big[175UVX+72UV\omega_G+
                 18X^2\omega_G+9X^2\ell_{FG}\big].
\]
It retains the two contributions of the same order in the previous report. Two more rows settle even their cancellation. Each has zero coefficients through degree two as an identity in the units. Their order-three coefficients are
\[
 [q^3]H_{41}=-\frac{805}{18}UVX^3(U/c-V/d),\qquad
 [q^3]H_{42}=-\frac{805}{18}UVX^3(U/c+V/d).
\]
Their sum forces (U/c=0) in the residue field, contradicting the unit hypotheses. No condition on a higher profile enters. This calculation excludes the balanced affine branch at every complex profile with (o\ne4), and, together with the earlier restriction to (p=3/2), removes the affine alternative from the forced tie.

**Evidence.** Exact, internally checked. The same chart calculation reads the two raw generators separately, X78's ordinary (s,y) rows and the referee's independent ordinary (c,d) rows. Their complete outputs agree. This continuation's deduction has not been refereed. Reproduce with `swarm/sw run X84 swarm/X84/tie_balance.py lane 3` and the same command with `review 3`. [Checker](tie_balance.py), [lane output](tie_balance_lane.txt), [referee-engine output](tie_balance_review.txt), [earlier reduction](tie.md).
