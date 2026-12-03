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

## Characteristic-zero generic spectral and strength obstruction

**Claim with an exact finite proof.** The pairs (s,E) supporting this
sector are contained in a proper algebraic subset of the plane, with
all lower profile and mode data free. In particular (s,E)=(2,4)
admits no solution for any h₂,V₀,S₁; direct characteristic-zero
Gröbner elimination gives the unit ideal on that slice as an independent
check. Thus the example corresponds to |λ|=1 and |d|=2. The polynomial
obstruction transfers to (λ²,d²) by the invertible rational coordinate
change E=d²/λ² on λ≠0.

To see the generic statement, assign (h₂,V₀,S₁) the weights (1,1,2).
In the universal ring Q[s,E], take all monomial multiples of the ten
primitive necessary equations (through m=9) with weighted degree at
most eight. The 93 rows have 92 distinct monomial columns including the
constant. The matrix M has rank 87 at (2,4) when reduced modulo 40009;
appending the coefficient row of the constant polynomial does not
change this rank there. To bound the augmented rank universally,
restrict to the 14 high monomials listed in `real_fibre.txt`. On those
columns only 20 rows of M are nonzero. The constant row vanishes on them.
Exact fraction-free Bareiss elimination over Q[s,E] verifies rank 9 on
that 20-by-14 block. Thus 14−9=5 independent column relations persist
generically and all augmented ranks are at most (92−14)+9=87.
The witness guarantees a nonzero rational polynomial 87-square minor.
Where this minor is nonzero, the full augmented and unaugmented ranks
coincide, so 1 is a linear combination of necessary equations times
monomials. There can be no simultaneous root, even over the algebraic
closure and without using the pressure guard. This calculation treats
the low coordinates uniformly; one empty affine fibre alone would not
prove the generic conclusion.

Reproduce with `swarm/sw run X79 swarm/X79/round/real_fibre.py`.
The direct Q slice is recorded in `real_slice_q.txt`. The nine-second
full Singular smoke at 40009 did not complete, `real_full_p.txt`.
No cluster request was made for this sector.

## At most three spectral squares at fixed strength

**Characteristic-zero bound.** On the round physical Hessian d²=4,
at most three nonzero complex spectral squares x=λ² away from x=−1
can support this real pure-shear chart. In particular all possible
nonzero real λ belong to at most three pairs of opposite signs, uniformly
over every higher equilibrium jet and mode coefficient. The calculation
does not decide whether any of the three candidates is realized.

Substitute s=1+x and E=4/x in the matrix M above. Each entry is a
rational Laurent polynomial in x. At x=1 choose 87 independent columns.
In those columns select square minors by maximum/minimum support matching
and three deterministic row permutations. For all maximal minors the
matching support interval is [−53,113]. Multiply each determinant by x^53
and interpolate at 167 nonzero consecutive elements of F_40009. Four
nonzero minors have actual modular Laurent supports [−47,95], [−48,80],
[−50,85], [−51,85]. Their common modular factors, with multiplicities, are

    x² (x+13626) (x²+23640x+6531).

Both endpoints needed for the characteristic-zero conclusion have
independent certificates. For the first minor the lower support bound
−47 is attained modulo the prime. For the second minor, the upper
matching bound exceeds its observed degree 80 by 17. Set y=1/x,
and use optimal matching dual row and column weights to express its
determinant as a Laurent monomial times det C(y), with C polynomial at
y=0. The matrix for multiplication by C modulo y³ is the 3-by-3 block
lower-triangular Toeplitz matrix of C₀,C₁,C₂. Its nullity is 17 over Q
in exact rational arithmetic, matching the modular value. Over the
formal DVR the nullity is the sum of the smaller of 3 and each Smith
order of C, hence at most the order of det C. This proves the missing
17 orders at infinity. The degree of the chosen minor is therefore
preserved on reduction at 40009.

Every candidate lies in the zero set of all four minors. Remove the
irrelevant Laurent power of x from their primitive rational gcd. The
upper degree certificate ensures that gcd retains its degree modulo the
prime. Divisibility into the lower-endpoint minor with its known power
of x removed ensures its constant is also preserved as nonzero.
Therefore its reduction divides the displayed cubic away from zero,
and its rational degree is at most three. The two displayed modular
factors should not be read as rational spectral values.

Reproduce from the repository root with
`swarm/sw run X79 swarm/X79/round/real_line.py --kind g --value 4 --exact --endpoint-max 3`.
The complete output is in `real_line_g.txt`. The verification
`real_line_residue.txt` shows that the full degree-eight Macaulay matrix
drops rank in both remaining residue fields. A degree-nine check and a
final degree-ten flux/weight check also drop rank on the linear residue;
see `real_residue_d9.txt` and `real_residue_final.txt`. These are
failures of the tested maximal-rank certificate, with no implication
that an analytic candidate exists. Real all-λ exclusion on every
round strength remains open.
