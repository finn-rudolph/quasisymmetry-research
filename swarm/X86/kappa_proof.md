# The four finite-forcing points with \(K_0\ne0\)

Work on the generic position prime of the intermediate affine pair at \(p=1\), with \(h_F\ne0\) and \(F_0\ne0\). The position residues \(c,d\) are algebraically independent over the complex constants. Set
\[
 r=16U-1,\quad h=16V-1,\quad F_b=(1-rh)/16,\quad
 n=F-F_b,\quad T=(4-o)A^2/(F_b+n),\quad z=t^2D^2c .
\]
Here \(o=\omega_F\), \(4-o\) and \(F_b\) are units, and \(A\ne0\) has positive valuation. Take \(\kappa=(2\ell_{FG}+o\omega_G)/(4-o)\ne0\). The calculations retain the full rates and positions until taking a residue. The underlying reduction uses \(C_3,W_{11}\) to solve the dependent acceleration and third jet. [First report and chart conventions](finite.md) [Referee's statement of the remaining cases](REVIEW_1.md#the-k0-question)

## A regular radial pivot

Write \(W=W_{30}, B=W_{31}, H=H_{30}\), and \(J=(3D_{\rm fr}H+B)/A\), with \(D_{\rm fr}\) the frozen-speed derivative. The numerator of \(J\) is divisible by \(A\) after the physical \(T\) substitution. Put \(D_2=4hr+h+r\). For each \(R\) in the following table, define \(P_R=R-a_RW-b_RB\).

| \(R\) | \(a_R\) | \(b_R\) |
|---|---|---|
| \(H\) | \(16(ch-dr)/(3D_2)\) | \(8(ch+dr)/(3D_2)\) |
| \(H_{41}\) | \(-(3ch+c+3dr+d)/(64cd)\) | \((5ch+3c-5dr-3d)/(128cd)\) |
| \(H_{42}\) | \((3ch+c-3dr-d)/(64cd)\) | \(-(5ch+3c+5dr+3d)/(128cd)\) |

At all nearby rates, the constant terms vanish. The entire linear part of \(P_H\) in \((n,z,A)\) is \(-4\kappa F_bA/3\). Both other projected rows have zero linear part. These identities follow by substitution in the unrestricted Taylor tables. In particular, the Laurent term \(-4K_0A^3/(3T)\) gives a unit \(A\)-pivot in \(P_H\). At all four points \(D_2\ne0\). Solving \(P_H=0\) expresses \(A\) in \((n,z)^2\). [Unrestricted two-engine coefficient check](kappa_compare.txt) [Projection formulas and arithmetic](kappa_chart.py)

Use
\[
 h_*(r)=\frac{1+r}{3r-1},\qquad \epsilon=h-h_*(r),\qquad
 g=3hr-h-r-1=(3r-1)\epsilon,\qquad q(r)=7r^2+4r+1 .
\]
The first factor is \(g=0\). Choose two further rows \(R,S\), specified below. A unit \(R_n\) solves \(R=0\) for \(n\) after the radial solve. Both \(n\) and \(A\) vanish at \(z=0\) for every nearby \((r,\epsilon)\). Thus \(n=O(z)\), \(A=O(z^2)\), and \(z\ne0\) on a solution with \(A\ne0\).

On this two-row graph the constant coefficient of \(S/z\) is
\[
 \left.(S/z)\right|_{z=0}=S_z-S_nR_z/R_n
 =\det(R,S\mathbin{|}n,z)/R_n.
\]
All derivatives in this formula are at \(n=z=A=0\). For each choice below the determinant is \(g\) times a unit at the specified residue. Hence \(S/z=0\) solves \(\epsilon=\epsilon(r,z)\), with \(\epsilon(r,0)=0\) identically. These are formal implicit solves with unit pivots. They can equivalently be performed to any needed finite order. The remaining coordinate \(r\) is free, including when \(r-r_0\) has lower valuation than \(z\).

On \(g=0\) the common first direction is \(N=n/z|_{z=0}=16c/(3r-1)-8d\). The static quadratic of \(P_H\) on \((n,z,A)=(N z,z,0)\) has coefficient
\[
 Q_H=\frac{64(r-1)^2}{3(3r-1)q(r)}.
\]
Since \(F_b=-(r-1)^2/[16(3r-1)]\) there, the radial equation fixes
\[
 A=a_2 z^2+O(z^3),\qquad a_2=-\frac{256}{\kappa q(r)}.
\]
The static quadratics of \(P_{H_{41}},P_{H_{42}}\) evaluated on \((N,1,0)\) are identically zero as rational functions of \(r,c,d\). This check takes place before the second displacements are inserted. Those static angular evaluations have only \(3r-1,c,d\) as possible denominators and so also vanish at \(r=-1,0\). The zero linear and quadratic identities imply that both projected rows are divisible by \(z^3\) on each of the three-row graphs. Their cubic coefficients can therefore be specialized at the residue of \(r\), for any higher rate corrections. [Exact first-factor evaluation](kappa_fibre_lane.txt) [Physical evaluation](kappa_fibre_physical.txt)

For clarity, the finite cubic calculation takes \(n=Nz+n_2z^2\), \(A=a_2z^2\), \(\epsilon=e_1z\) with \(r\) retained. If \(L=\sum L_{ija} n^iz^jA^a\) denotes either \(R\) or \(S\), the two equations for \(n_2,e_1\) are
\[
 L_n n_2+(N\partial_hL_n+\partial_hL_z)e_1
 =-L_Aa_2-\sum_{i+j=2}L_{ij0}N^i .
\]
For an angular projected row \(P\), its cubic is
\[
 \sum_{i+j=3}P_{ij0}N^i+
 a_2\sum_{i+j=1}P_{ij1}N^i+
 \sum_{i+j=2}\bigl(iP_{ij0}N^{i-1}n_2+
                         (\partial_hP_{ij0})N^i e_1\bigr).
\]
All coefficients in these two displays are at \(h=h_*(r)\). Higher unknown displacements drop out because the projected rows have zero linear part at every rate.

## The two zero-velocity points

Take \(R=J,S=H\). In unrestricted rates \(\det(H,J\mathbin{|}n,z)=(r-h)g/(768c^2d)\). The two \(J_n\) values and the two determinants of the displayed system for \((n_2,e_1)\) are units.

| \((r_0,h_0)\) | \(J_n\) | \(\det(n_2,e_1)\) | \(a_2\) | \(e_1\) |
|---|---|---|---|---|
| \((-1,0)\) | \(1/(16c^2)\) | \(-1/(192c^2d)\) | \(-64/\kappa\) | \(12(16d\kappa-1)/\kappa\) |
| \((0,-1)\) | \(-1/(32cd)\) | \(1/(768c^2d)\) | \(-256/\kappa\) | \(96(16c\kappa-1)/\kappa\) |

Substitution gives the following coefficients of \(z^3\).

| \((r_0,h_0)\) | \(P_{H_{41}}\) | \(P_{H_{42}}\) | Closing combination |
|---|---|---|---|
| \((-1,0)\) | \(6(c-2d)/(cd)\) | \(-2(3c+16d)/(cd)\) | sum \(=-44/c\) |
| \((0,-1)\) | \(48(2c-d)/(cd)\) | \(-16(16c+3d)/(cd)\) | difference \(=352/d\) |

On a solution both projected rows vanish. Each closing combination is a unit, excluding the point. This supplies the transverse layer after the solvable quadratic relation in the review. [Frozen computation](kappa_chart_lane.txt) [Physical computation](kappa_chart_physical.txt)

## The two roots of \(p(r)=2r^2+11r-3\)

Let \(\xi\) be either root. Take \(R=W,S=B\). On the first factor, after clearing \(1024c^3d^2(3r-1)^2\) from \(W_n\), the coefficient of \(c^2\) is \(-4r(r+1)(3r+1)\). It is nonzero at both roots. The independence of the positions therefore makes \(W_n\) a unit. The unrestricted determinant in \((n,z)\) is
\[
 \det(W,B\mathbin{|}n,z)=
 -\frac{(h+1)(r+1)D_2 g}{65536c^3d^2}.
\]
Its \(\epsilon\) derivative on the first factor, equivalently the determinant for \((n_2,e_1)\), is
\[
 -\frac{r(r+1)q(r)}{16384c^3d^2(3r-1)} .
\]
Its numerator and denominator are coprime to \(p\). Also \(D_2=q(r)/(3r-1)\) and \(F_b\) are units there. This constructs the weighted graph across the entire exceptional fibre with \(r\) free. In particular \(v(A)=2v(z)\). Reduction modulo \(p\) gives
\[
 \overline{g/z}=-\frac{768}{23}\bigl((22\xi+127)c+(3-2\xi)d\bigr)\ne0 ,
\]
where \(c,d\) on the right denote the position residues. Thus \(v(g)=v(z)\) as well.

The two projected cubics, computed in the rational \(r\) chart, have the common factor \(C=48(r-1)^2/[cd(3r-1)^2q(r)]\) and remaining factors \(2c+(3r-1)d\) and \(-2c+(3r-1)d\), respectively. Their difference is
\[
 \frac{192(r-1)^2}{d(3r-1)^2q(r)}.
\]
It is regular and nonzero at both roots of \(p\). This excludes both putative solutions through order \(z^3\), equivalently \(A^{3/2}\). [Weighted graph and exact guard tests](kappa_fibre.py) [Frozen transcript](kappa_fibre_lane.txt) [Physical transcript](kappa_fibre_physical.txt)

## Independent equation construction and the earlier screening

The second engine starts from the referee's raw Frenet equations. It solves \(C_3,W_{11}\) using the physical field \(E=tD\), generates the higher jets, and converts every raw Laurent monomial \(T^{-1}A^a\) to \(FA^{a-2}/(4-o)\). It uses the invertible profile coordinate \(\ell_{FG}=((4-o)\kappa-o\omega_G)/2\) only at coefficient evaluation. For a row of speed degree \(j\), the frozen derivative at physical speed is \(E R-2j[T(c+d)-A]R\), since \(E\log t=2[T(c+d)-A]\). The degrees for \(H,W,B,H_{41},H_{42}\) are \(4,5,5,6,6\). This gives the same convention for \(J\) and the divided angular rows in both engines. [Raw referee equations](../X84/review/eng.py) [Physical jet and Laurent construction](review/F/own_fin.py) [Physical coefficient conversion](kappa_physical.py)

With both rates, both positions and every relevant profile free, the exact tables agree for all 110 coefficients through degree two in eleven rows, including \(J,I,B_{\rm div}\), with \(B_{\rm div}=(D_{\rm fr}W_{31}-4H_{42})/A\). They also agree for all 100 coefficients through degree three in the five undivided rows \(W_{30},W_{31},H_{30},H_{41},H_{42}\). The two constructions share rational coefficient arithmetic and the finite graph evaluation. [Coefficientwise comparison](kappa_compare.py) [Exact output](kappa_compare.txt)

The physical engine also directly recomputes the deciding quantities from the review. On the ordinary chart the \(H,J\) coefficients of \(A\) are \(-4\kappa F_b/3,-4\kappa F_b\). On \(U=0\) and \(V=0\) the \(W\) coefficients are \(-\kappa F_b(3h+1)/(8d)\) and \(+\kappa F_b(3r+1)/(8c)\). On open \(D_2=0\), the \(J\) coefficient is \(-2\kappa F_b\) in both the \(W,H\) and \(B,H\) charts. Their position factors \(d(4r+1)-c\) and \(d(4r+1)+c\) cannot both vanish.

- At P1 and P2 the two rate-slope minor is \(\kappa^2/(6144cd)\). The full three-column minor of \(W_{30},W_{31},D_{\rm fr}W_{30}\) agrees with the review in both orientations. Its numerator has a nonzero term linear in the positions for every \(\kappa\ne0\).
- At P5 the \(z^2\) coefficient in the second projected quadratic is \(1/(8c^2)\), giving \(z=O(A)\). The monic gcd of the position coefficients of the resultant of the two quadratics in \(z/A\) is \(\kappa\).
- At P6 and P7, the roots of \(q\), take \(W,H\) in \((n,A)\) with clock \(z\). The common first displacement on the entire first factor gives \(A_1=0\). The normal determinant \(\Delta\) and the transverse slope of \(J/z\) are units. Hence \(\epsilon=O(z)\) with \(r\) free. The transverse slope of \(W_{31}/z\) vanishes at both roots, leaving its static quadratic. After multiplication by \(\Delta\) and clearing the certified denominator, the \(c^1d^0\) coefficient in the reduced numerator is \(2304\kappa(37r-87)/16807\). It is nonzero at both roots for every \(\kappa\ne0\). The transcript gives a position-coefficient witness for every denominator and pivot too. [Direct physical checks](kappa_screen.py) [Screening and point transcripts](kappa_screen_physical.txt)

The four new exclusions and these second-engine verifications are exact and internally checked. Their referee grade is pending.
