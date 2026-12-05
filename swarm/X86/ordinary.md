# The ordinary finite-forcing rates

Assume \(K_0=0,\ o=\omega_F\ne4,\ (r+1)(h+1)(rh-1)(3rh-r-h-1)(4rh+r+h)\ne0\). Here \(r=16U-1,\ h=16V-1\) are full rates in the physical chart; the two \(W\) rows solve for \(n,z\). On an actual solution \(c,d\) have independent residues, and the two residue rates are complex scalars by X84's finite-fibre argument, including the exceptional profile minor. [Earlier angular classification](../X84/intermediate.md)

Four normalized expressions on the \(W\) graph have a position-independent constant coefficient \(f(r,h)\):

\[
 H_{30}/A^2,\quad D_eH_{30}/A^3,\quad
 c(H_{41}+H_{42})/A^3,\quad d(H_{41}-H_{42})/A^3 .
\]

All lower coefficients vanish before specialization of the rates. The position cancellations in the two last expressions hold in the full field, for unrestricted rates and all profiles; the constant coefficient is a rational function of the rates and the prescribed profile scalars only. [Full row check](ordinary_scalars_review.txt) [Raw generator calculation](scalar_angular.py)

Write one such expression as \(f+A g+O(A^2)\). Let \(E=tD\) be the physical derivation, and \(z_1(r,h)\) the first coefficient of \(z\) on the \(W\) graph, displayed in [the finite-forcing charts](finite.md). Then
\[
 E r/A\longrightarrow R_1=16(z_1(r,h)-2U),\qquad
 E h/A\longrightarrow S_1=16(z_1(h,r)-2V).
\]
The \(-2U,-2V\) shifts come from differentiation of the physical speed \(t\). Because \(Ec=U,\ Ed=V,\ EA=O(A^2)\), differentiating an actual equation and dividing by \(A\) imposes the scalar condition
\[
 R_1 f_r+S_1 f_h+(U\partial_c+V\partial_d)g=0
\]
at the residue rates. This retains arbitrary higher corrections to both rates. For the last three normalized rows it tests the full next transverse order. At the fixed residue rates the identity holds at the independent positions; its highest homogeneous position degree therefore vanishes separately. That degree involves just \(o,\eta,\chi\) by the spatial calculation in [the finite-forcing charts](finite.md).

The computation builds the homogeneous physical \(W\) graph at \(c=2,d=3\) over the rational field in \(r,h,o,\eta,\chi\). Each coefficient carries its derivative along \((U,V)\) in the position variables, with rates and profiles held fixed. The \(r,h\) differentials of \(f\) are taken before imposing any angular constraints. [Dual-number calculation](ordinary_transport.py)

The last two angular numerators are affine linear in \(o,\chi\). Their two-column determinant, after removing the ordinary guards, is the irreducible profile-minor factor \(\Phi\) of X84. On its complement solve for \(o,\chi\) by Cramer's rule and for \(\eta\) in the first radial numerator. On \(\Phi=0\) the two augmented Cramer numerators must vanish as well. Over \(\mathbb Q\), the resulting rate-plane scheme away from the ordinary guards has length \(30\), with multiplicities. This intermediate computation leaves the profile variables free at those rates. [Exact computation of the rate ideal](ordinary_minor.txt)
