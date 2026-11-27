Last updated 2026-11-27 02:25 by X43

# A corner trace test

Let S be a local Noetherian integral chart over Z_(p), q a point above p in its double corner, O=S/p, I its row ideal, and write I0 for its reduction. Use T and U for the two boundary coordinates. Define

    K = I0 + (TU)
    B = (K:T) = (I0:T)+(U)
    C = ((I0+(U)):T^infinity)
    B0 = (I0+(TU,T^2)):T = B+(T).

Always B is contained in C. The check is C+(T) = B0 in O_q. Only the inclusion C ⊂ B0 requires verification. Under this check, B=C locally. Indeed, for c in C write c=b+Tx with b in B. Then Tx is in C and x is in C by saturation. Thus C/B=T(C/B) at q and Nakayama applies. This works whether the corner trace is a multiple point, a curve or a reduced isolated point.

It follows that K=(I0+T) intersect C. For x=i+Ta in the intersection, Ta lies in C; hence a belongs to C=B and Ta lies in K. Now assume that p acts injectively on (S/(I+T))_q and also on (S/(I+U)) localized at every pullback of an associated prime of O_q/C. The latter primes do not contain T. Put E=((I+U):p^infinity)_q. Its reduction lies in C. To see this, localize at each associated prime of O_q/C. There T is a unit, C=(I0+U), and the mixed-characteristic hypothesis makes every element of E vanish modulo I+U in that localization. A nonzero cyclic submodule of O_q/C would survive at an associated prime, proving the inclusion. The quotient by (I+T)_q intersect E embeds in a sum of two p-torsion-free quotients. That intersection contains (I+TU)_q and reduces into K. M83's Lemma N now gives equality and p-regularity of S_q/(I+TU). This replaces (B1) and (B2) of M86's Proposition K with an equality of ideals in the trace T=0. It does not require a simple point.

For the remaining modular half under the same trace equality, TU in I0_q iff TU in (I0+T²)_q. For the reverse direction write TU=i+T²a. Then U-Ta lies in I0:T, so Ta lies in C=B and a is in C. Write a=e+Uc with e in I0:T. Then U(1-Tc) is in I0:T, yielding the claim at the corner. Equivalently, at all points of the bad set V(B0), ((I0+T²):TU)+B0 is the unit ideal. Outside that set T already belongs to I0 locally in the corner. This is valid with the scheme structure of B0, at double factors as well.

## Obtaining C+(T) without a product basis

On U=0, T nonzero, the three corner charts of M83 are finite unit-root covers of open subcharts of Bs at n=0. The T-degrees of (a2,a3,sig,m) are minus (2,4,2,1). Use the ideal of the full Bs boundary on the guarded base. Its weighted homogenization in T, saturated by T, specializes at T=0 to the ideal of weighted initial forms of all its elements. This follows by grouping each polynomial according to its weight and dehomogenizing a homogeneous member of the saturated ideal at T=1. Recover that ideal by homogenizing a standard basis in an order refining the weight (weights zero on the parameters). On the u, v, r charts dehomogenize at the leading e-coordinate a2=1, a3=1, sig=1 respectively. These chart presentations are root covers: in the homogenized ring after inverting the selected coordinate, adjoining its weight-th root is finite free, and rescaling each coordinate by that root identifies the extension with the chart times an invertible variable. Thus both saturation and specialization in T transfer faithfully. The missing constant factors of a common guard are units after localization. Consequently these dehomogenized initial forms generate C modulo T (including U=0). Testing each times T against the prior basis of I0+(T²,TU) gives precisely the trace criterion.

For the line, an associated prime of O/C below q that does not dominate the t-line would have t algebraic in its residue field. If the Bs fibre there is finite, its inverse image in the finite root cover with T nonzero is zero dimensional. It consists of closed points even in the whole chart (all coordinates algebraic over F_p); none can specialize to the corner q. Thus at these q the only needed p-regularity on U=0 comes from M85's generic Bs basis. A plane version must address components over curves as well.

## Checked line classes

On g=6 the 33-element full weighted block basis gives the three dehomogenized traces. For each factor f^e of the M83 contraction D, multiply every proposed trace generator by T and D/f^e and reduce in I0+(T²,TU), using M83's full native basis. The complementary product is invertible over f, so zero remainders imply the desired local inclusion throughout that class, including its nilpotents. At 6, 27/5 (multiplicity two), 19300 and both roots of t²+56723t+64151 all three tests pass. At 3 both charts requiring the test pass as well. The affine e-fibres have lengths 19 at these roots and 18 at 3. For utP and rtP the modular product membership follows from their D=1 line certificates. For vtP the shortened K1 test above uses an exact 252-element basis of I0+(T²), followed by the localized colon test in Singular. It passes at every factor. The tests and hashes are in evidence_line.txt.

For t²+32747t+32790 each of the three charts has 14 nonzero trace remainders after multiplying by its complementary product. The e-fibre there has affine length 20. This leaves the strict-trace argument inconclusive in precisely this class. Combining the passing cases with the existing T-boundary certificates off their roots closes cut, cvt and crt at every other guarded residue of the line at this prime (CLAIM). Product gluing checks on a line do not transfer to the plane by the order-one joint grading.

## Order-two alternative

The line calculations above leave the homogeneous quadratic outside the strict trace test. The later order-two argument in corners2.md closes the full quadratic corner graph on the plane, including at its intersections with the cubic. It uses a modular T² certificate and a characteristic-zero lift of the first-order corner graph. In particular cut, cvt and crt are now closed at all guarded residues of g=6. The syzygy calculation also makes the reduced K1 check available throughout the guarded plane.
