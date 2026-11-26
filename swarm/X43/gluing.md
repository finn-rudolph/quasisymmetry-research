Last updated 2026-11-26 18:48 by X43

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
