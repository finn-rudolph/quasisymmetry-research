# The ordinary finite-forcing rates

Assume \(K_0=0,\ o=\omega_F\ne4,\ (r+1)(h+1)(rh-1)(3rh-r-h-1)(4rh+r+h)\ne0\). Here \(r=16U-1,\ h=16V-1\) are full rates in the physical chart. The two \(W\) rows solve for \(n,z\). On an actual solution \(c,d\) have independent residues, and the two residue rates are complex scalars by X84's finite-fibre argument, including the exceptional profile minor. [Earlier angular classification](../X84/intermediate.md)

Four normalized expressions on the \(W\) graph have a position-independent constant coefficient \(f(r,h)\).

\[
 H_{30}/A^2,\quad D_eH_{30}/A^3,\quad
 c(H_{41}+H_{42})/A^3,\quad d(H_{41}-H_{42})/A^3 .
\]

All lower coefficients vanish before specialization of the rates. The position cancellations in the two last expressions hold in the full field, for unrestricted rates and all profiles. The constant coefficient is a rational function of the rates and the prescribed profile scalars only. [Full row check](ordinary_scalars_review.txt) [Raw generator calculation](scalar_angular.py)

Write one such expression as \(f+A g+O(A^2)\). Let \(E=tD\) be the physical derivation, and \(z_1(r,h)\) the first coefficient of \(z\) on the \(W\) graph, displayed in [the finite-forcing charts](finite.md). Then
\[
 E r/A\longrightarrow R_1=16(z_1(r,h)-2U),\qquad
 E h/A\longrightarrow S_1=16(z_1(h,r)-2V).
\]
The \(-2U,-2V\) shifts come from differentiation of the physical speed \(t\). Because \(Ec=U,\ Ed=V,\ EA=O(A^2)\), differentiating an actual equation and dividing by \(A\) imposes the scalar condition
\[
 R_1 f_r+S_1 f_h+(U\partial_c+V\partial_d)g=0
\]
at the residue rates. This retains arbitrary higher corrections to both rates. For the last three normalized rows it tests the full next transverse order. At the fixed residue rates the identity holds at the independent positions. Its highest homogeneous position degree therefore vanishes separately. That degree involves just \(o,\eta,\chi\) by the spatial calculation in [the finite-forcing charts](finite.md).

The computation builds the homogeneous physical \(W\) graph at \(c=2,d=3\) over the rational field in \(r,h,o,\eta,\chi\). Each coefficient carries its derivative along \((U,V)\) in the position variables, with rates and profiles held fixed. The \(r,h\) differentials of \(f\) are taken before imposing any angular constraints. [Dual-number calculation](ordinary_transport.py)

The last two angular numerators are affine linear in \(o,\chi\). Their two-column determinant, after removing the ordinary guards, gives X84's profile-minor factor \(\Phi\) of bidegree \((4,4)\). On its complement solve for \(o,\chi\) by Cramer's rule and for \(\eta\) in the first radial numerator. The coefficient of \(\eta\) has no extra zeros off the ordinary guards. On \(\Phi=0\) the two augmented Cramer numerators must vanish as well. Over \(\mathbb Q\), the resulting rate-plane scheme away from the ordinary guards has length \(30\). [Exact computation of the rate ideal](ordinary_minor.txt)

## Complement of the profile minor

Substitute the three rational profile values in the transported equations. Clear the denominators of the chosen chart. Only factors of its guard, including \(o-4\) in the rational parametrization, are removed. The cubic \(D_eH_{30}\) gives the bidegree-\((13,13)\) polynomial \(P(r,h)\) with 188 terms. Denote by \(C_0,C_+,C_-\) the fourth-order transports of the three cubic scalar rows, respectively. They have bidegrees \((13,13),(14,13),(13,14)\).

At an allowed rate pair, each of the three \(h\)-resultants \(\operatorname{Res}_h(P,C_i)\) must vanish. The squarefree part of their gcd in \(\mathbb Q[r]\) has degree \(35\), with three linear factors, one quadratic and one irreducible factor of degree \(30\). For each factor \(q\) work over \(\mathbb Q[\rho]/q\). For one linear factor the guard vanishes identically. For the other two linear factors and the quadratic, the common \(h\)-polynomial of the four equations has degrees \(2,4,4\), respectively. Every one of its roots is a guard zero, by exact polynomial gcd and division. [Projection and guarded gcds](ordinary_witness.txt) [Rate-plane construction](ordinary_reduce.py) [Field arithmetic](nf_poly.py)

For the degree-\(30\) factor the exact rate ideal on \(\Phi\) supplies an explicit \(\sigma(\rho)\) with vanishing guard. The first rate itself separates the 30 points. The script checks both the rate polynomial and the guard evaluation in the number field. Exactly \((h-\sigma)^2\) divides \(P(\rho,h)\). After removing it and making the remaining polynomial monic, its degree is \(11\). This monic polynomial and \(C_0(\rho,h)\) have nonzero resultant **in characteristic zero**. A compact certificate maps the finite list of its coefficients to \(\mathbb F_{65521}\) by \(\rho\mapsto53235\). The defining polynomial vanishes there, every coefficient denominator is a unit, and the degree-eleven polynomial stays monic. The resultant has residue \(1248\). Equivalently it is the determinant of multiplication by \(C_0\) in the free degree-eleven quotient, which commutes with this specialization. Hence its value over the number field is nonzero. This excludes all 30 conjugates on the complement of \(\Phi\). [Exact separating representation](minor_rur_r.txt) [Nonzero determinant check](nf_witness.py) [Second raw table](ordinary_witness_lane.txt)

## On the profile minor

Here use the original angular and transported equations, with all three profile scalars retained. Saturating the three rate equations \(\Phi=0\) and the two augmented Cramer conditions by the ordinary guards gives the preceding length-\(30\) rate scheme. Its reduced lexicographic basis has an irreducible degree-\(30\) polynomial for \(r\) and expresses \(h\) in that number field. The basis and the field computation both use characteristic zero. [Basis generator](minor_rur.py) [Second basis calculation](minor_rur_lane.txt)

In this field the three linear angular equations solve for \(\eta,\chi\) as affine functions of \(o\). The transport of the quadratic radial equation and the cubic \(D_eH_{30}\) leave a quadratic polynomial in \(o\). Its gcd with the fourth-order transport of \(D_eH_{30}\) is one in the same field. This exhausts the exceptional profile minor without making a choice of the remaining profiles. Together the two strata exclude the ordinary finite-forcing chart. [Exact profile gcds](minor_field_exact.txt) [Algorithm](minor_field.py) [Lane-table check](minor_field_lane.txt)
