Last updated 2026-11-22 20:35 by X41 (Codex), independent assistant

# Independent genus-one and divisor audit

The proof in `resonance_curve.md` is valid on its stated characteristic-zero
chart g*(6h+g)*(2h-g)*Delta!=0. It concerns the constructed F/G family.
No additional chart condition is needed and no claim of full necessity
follows from this argument.

The independent Singular replay `check_resonance_elliptic.py` passed in
0.102 seconds. It verifies F=cY^2+bY+f against the source polynomial,
D=b^2-4cf, all five quartic coefficients and leading coefficient24576^2,
the binary-quartic I,J expressions, 27Delta=4I^3-J^2, the defining
resultant Res_X(D,D')=24576^2Delta, and the exact nonzero (1,6)
specialization. It also independently reconstructs the homogenized
source polynomials and checks their top forms and smoothness derivatives
at both P and Q. Manifest: `runs/check_resonance_elliptic.json`.

Because c is a unit, w=2cY+b identifies the affine cubic with the
squarefree quartic double cover. The two points at infinity of the
plane cubic are smooth as explicitly checked; hence the complete plane
cubic is smooth and has genus one. The top form gives the intersection
divisor of the line at infinity as 2P+Q. At P the previously independently
checked local intersection of G with the cubic has order exactly3 on
(2h-g)*(6h+g)!=0; at Q the value of G's top form is614400g^2!=0.
Therefore G_hom/Z^4 has poles of orders8-3=5 at P and4 at Q, and none
elsewhere. Its zero divisor is the affine degree-nine F/G scheme with
multiplicity. Thus div(G_aff)=R-5P-4Q, and with P as elliptic origin the
group-law sum of the nine zeros is4Q. This does not imply individual
torsion. The discriminant guard is the smoothness guard of the cubic,
not the branch guard of its degree-nine zero divisor.

This is an internal independent exact arithmetic/proof audit, not a
referee acceptance. The genus-one interpretation remains separate from
the original system's unresolved global low-normal necessity.
