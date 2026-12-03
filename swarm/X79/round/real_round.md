# Real nonzero angular exponent and pure shear at a round axis

Use R=1+x, y=z, normalized flux W=∫dψ/I with Hess W=d Id, d≠0,
and normalized unit-Hessian flux w=W/d. For a real angular eigenvalue
λ≠0, the Killing action has no eigenvalue λ. Thus the angular
representative can be chosen as exp(λφ)(A e_R+Bv e_φ+Z e_z).
Assume A_x(0)=0 and normalize A_y(0)+Z_x(0)=1 using the nonzero
shear. Put s=1+λ²>1, e=d/λ, E=e²>0. By the axis relations in
`../modes/nonzero_modes.md`, the axis terms are

    A₀=Bv₀=0,              Z₀=1/(2s),
    A₁=(s−1)y/(2s),        Z₁=(s+1)x/(2s).

In particular the mode has nonzero axis value. Both signs of d and λ
are allowed. The original major radius is restored by length rescaling.

Write q=w_x,r=w_y, g=d²=(s−1)e², t=s−1, with T,U,N as in
`tilted_jordan.md`. The GS equation and the derivatives giving the
mode are

    Δw = q/R−S(w)(1+g(q²+r²))−V(w)(R²−1−g(q²+r²)),
    A_x=s A/R−t e T+g R N_x,   A_y=t Z/R−t e U+g R N_y,
    Z_y=−A_x−g N.

These follow upon eliminating Bv via λBv=RgN−A. Compatibility of the
derivatives of A, after substitution, is the equation

    0=T_y−U_x+s U/R−te N_y+(Z_x/R−(s+1)Z/R²)/e.                (1)

At flux degree m, the first derivatives determine the mode's homogeneous
terms of degree m−1, up to a new h x^(m−1) in Z and assuming lower
compatibility. They only use the flux through m−1. In degree m−2 of
(1), the new w_m contributes 2∂xy w_m, and h contributes

    (m−1)[x^(m−2)/e+(m−2)x^(m−3)y]h.

Consequently, integrating (1) in x and y determines all mixed terms in
w_m up to h times H_m=−x^(m−1)y/(2e)−(m−1)x^(m−2)y²/4. Two remaining
pure powers x^m,y^m eliminate the two exterior GS rows. The new unknown
profile enters GS as w₂^k or 2xw₂^k for m=2k+2 or m=2k+3, respectively,
where w₂=(x²+y²)/2. Its row with y-exponent one vanishes. In that row
ΔH_m has coefficient −(m−1)(m−2)/(2e), nonzero for every allowed
spectral value. Therefore this row fixes h for m≥4. The y-exponent-two
coefficient of the new profile column is a positive rational number for
m≥5 and fixes the profile. Thus there are precisely three freely named
lower scalars in the necessary recursion — h₂=[x²]Z and V₀ at m=3, S₁
at m=4 — besides s and e. There are no resonances at subsequent orders.
Other interior GS rows must vanish. Through m=6,7,8,9 they give
1,2,3,4 equations.

The only denominators are rational constants and powers of s,e. Under
e→−e, reflection y→−y carries w to w(x,−y), A to −A(x,−y), and Z to
Z(x,−y). It preserves h₂,V₀,S₁. Thus each y-row j has parity (−1)^j in
e; removal of common e and s factors leaves equations over Q[h₂,V₀,S₁,s,E].
The generator `real_round.py` checks this on every monomial. It also
reconstructs the original cylindrical strain equations and every GS defect
in exact rational arithmetic at a separate witness, without using (1)
for that check. See `real_round_q9.txt`.

**A uniform obstruction at flux degree six.** Dividing the first row
by its common s−1 factor, the coefficient of h₂² V₀ S₁⁰ is −2/3.
Thus every allowed (s,E) restricts the remaining three lower data by a
nontrivial characteristic-zero equation. The row is linear in S₁;
its S₁ coefficient after the indicated division is

    −[64h₂E+18V₀E+56(s−1)E²−(8s+20)E+1]/12.

These are exact polynomial identities, reproduced by
`real_algebra.py --n 6 --inspect` and recorded in `real_first.txt`.
