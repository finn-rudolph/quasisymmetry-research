# Round axis with a rotational angular Jordan source

Consider the λ=0 case with ∂φ v=α∂φ+β∂z and α≠0. Normalize α=1, the axis
radius to one, write W=d w where w has round unit Hessian, and put g=d²>0.
Let h be the normalized meridional shear Z_x at the axis. The shift in
inverse/axis.md gives β=0 at a round axis. Let j be the x² coefficient
in the shifted Z, v₀ the normalized V(0)=P'(0)/(I0 d), k the next x³
coefficient of Z and s the first derivative of the normalized sum profile.

**Low-order necessary equation.** The cubic flux coefficients solve a two-by-two
system with determinant proportional to h²+4. At fourth flux degree apply the
planar Laplacian to the twist closure: both newly free harmonic columns
disappear, as do the two columns from k and s at the round axis. The Cauchy
and strain expansion in round_low.py, output round_low.txt, gives exactly

    e² + C(1+2v₀)=0,      e=gh+2j,     C=g(h²+8)−2hj.

On this real locus C cannot be zero: then e=0 gives C=2g(h²+4)>0. Hence
the pressure slope v₀ itself is forced by (g,h,j), and if h=0 it is at most
−1/2. This concerns the entire actual profile class T on this mode stratum.

**All later degrees.** At every m≥5 the new Z coefficient and profile are
determined without any further parameter guard. In the Laplacian of closure
their columns are respectively a nonzero multiple of x^(m−5)y and
2(∂yy−∂xx+h∂xy) times −w₂^K or −2x w₂^K, K=floor((m−2)/2).
The latter has nonzero pure x^(m−4) coefficient: up to nonzero scale it is
2K−(m−2)(m−3), nonzero for m≥5. These two slots determine both additions.
The two harmonic flux data are then determined by the y-degrees zero and
one of closure. In the Re,Im basis of (x+i y)^m the determinant is a
nonzero constant times h²+4. All remaining slots are necessary obstructions.
Thus the entire branch reduces to at most five real numbers (g,h,j,k,s).
To preserve small polynomial degrees the generator retains v₀ as a sixth
variable and imposes the fourth-degree equation rather than eliminating it.
At flux degrees 4,6,7,8,9 there are respectively 1,1,2,3,4 residuals.
rotation_round.py computes their coefficients over Q or a finite field
localized only at h²+4 and verifies the fourth-degree formula.

    swarm/sw run X79 swarm/X79/inverse/round_low.py
    swarm/sw run X79 swarm/X79/inverse/rotation_round.py --n 9 --prime 40009

The alternative generator jordan.py uses a fresh rational row reduction at
each degree on a specified (ell,b,h) slice; it also handles non-round Hessians.
Its Q elimination on the slice (1,0,0) was stopped after 42 seconds and gives
no mathematical conclusion (jordan_q9.txt).

## A proper obstruction on (h,g) alone

Use the degree-four equation to substitute v₀=−(C+e²)/(2C), where C is nonzero on every real physical candidate. Clear denominators and remove common powers of C,g,h²+4. The ten remaining equations have degrees 2,2,2,3,3,3,3,3,3,3 in (k,s). Multiply each by all monomials keeping total degree ≤3 to form a 16×10 coefficient matrix; its columns include 1. A simultaneous affine solution requires all ten-column minors to vanish. This necessary condition keeps h,g,j as parameters and does not restrict k,s.

In `round_line.py` two normalized minors of this matrix have degree 46 in j at h=1,g=3 modulo 40009, with gcd 1. The following degree control makes this a characteristic-zero exclusion even when (h,g) vary generically. For either minor the entries give a maximum-matching upper bound 78 on its j-degree and a minimum-matching lower bound 28 on its C-divisibility. Both bounds are computed from the polynomials over Q[h,g,j] before specialization. Divide each minor by C²⁸, a legitimate factor since every determinant term is divisible. For the first minor (row indices 4,7,8,9,10,11,12,13,14,15 starting at zero), its four highest possible j coefficients vanish identically. To compute them, use assignment dual potentials aᵢ+bⱼ above the entry degrees, summing to 78 on every determinant term, and multiply each entry evaluated at j=1/y by y^(aᵢ+bⱼ). All entries are now regular in y. Compute the determinant of the scaled 10×10 matrix modulo y⁴ by the subset expansion over the ten columns, with coefficients in Q[h,g]. The result is zero. Dividing any row or column of this truncation by a common nonzero h,g-polynomial preserves whether the determinant vanishes in those first four slots. Hence the original minor degree is at most 74 and the divided degree at most 46 over Q(h,g). The computation at (1,3) modulo 40009 attains that bound.

In the localization where the leading coefficient of this divided minor is invertible, make it monic. Multiplication by the second divided minor on the rank-46 polynomial quotient has nonzero determinant at the modular witness, since the two specializations are coprime. Its determinant is therefore nonzero in Q(h,g). This proves the two divided minors coprime over Q(h,g)[j], so the allowed (h,g) lie in a proper algebraic subset regardless of j, all profile coefficients and k,s. Both endpoints are accounted for by the attained degree and the allowed C factor. The same argument over Q at (h,g)=(1,3) excludes every j there already through flux degree nine. This conclusion concerns the rotational Jordan sector only.

    swarm/sw run X79 swarm/X79/inverse/round_line.py --exact-endpoint

`round_line_exact.txt` records the exact symbolic leading test, attained degree and modular gcd. The simple untightened assignment bound in `round_line.txt` failed to control infinity. The smaller calculation `fibre_low.txt` is the corresponding exact generic obstruction on (h,g,j) with k,s free.

## Exact exclusion of h=0 at all strengths

For h=0 the degree-four necessary condition becomes 4g v₀+2g+j²=0. When j=0 this fixes v₀=−1/2; the remaining variables g,k,s satisfy ten explicit necessary equations. Their guarded Gröbner basis over Q is [1] (`rotation_zero_q.txt`). If j≠0 use t=j²/g and l=k/j. Each residual has definite parity in the exponents of j and k together. Divide by j to the parity bit and substitute j²=g t, k=j l, v₀=−(t+2)/4. The remaining four variables are g,t,l,s; the real region has g,t>0. Remove only factors g,t,t+2. The ten residuals are at most cubic in l,s. Form the 16×10 matrix of their multiples of total degree ≤3 in l,s. Column 1 occurs, so its maximal minors vanish on every solution. Compute three actual minors over Q[g,t] by fraction-free determinant elimination, again removing the permitted factors. Their (g,t)-bidegrees are (13,14),(14,15),(16,17). Resultants of pairs in t must vanish on every candidate. After removing g factors, the gcd of these actual resultants in Q[g] is 1 (`rotation_zero_elim_q.txt`). This excludes every nonzero j, every g>0, k and s. Together the two charts exclude rotational Jordan germs of zero meridional off-diagonal strain at a round axis for every strength and all profiles.

    swarm/sw run X79 swarm/X79/inverse/rotation_zero.py zero
    swarm/sw run X79 swarm/X79/inverse/rotation_zero_elim.py --count 6

The unreduced four-variable Q Gröbner route with a ten-second cap timed out; the determinant/resultant calculation supplies the characteristic-zero answer.

## The remaining h≠0 chart

Reflection gives each residual definite parity in the total power of h,j,k. Set t=h², J=j/h, K=k/h, divide only a common h parity factor, and replace h² by t. On this chart write b=t/(t+4)∈(0,1), μ=g/b>0, a=C/[2g(t+4)]≠0. Algebra then gives

    t=4b/(1−b),    g=μb,    J=μ(1−b/2−a),    v₀=−1/2−μ(1−a)²/a.

These fix the previously necessary degree-four equation identically. Every physical point with h≠0 is covered, and the two choices for the sign of h are related by reflection. The remaining guarded polynomials in (K,s,a,μ,b) have degrees 11,16,16,20,20,20,24,24,24,24. The ten-second full modular run did not finish; a three-parameter line gave the unit at all three guard weights. The full all-parameter jobs ROR1/2 test this only remaining real chart for round rotational Jordan modes. The h=0 cases above already have unconditional characteristic-zero exclusions.

`rotation_verify.py` independently checks the assembled residuals against the three original cylindrical contractions (and the original divergence and GS) at an exact rational datum. It reproduces all eleven projected rows, including their first nonzero incompatibility at flux degree six. The all-parameter h≠0 cluster solves ROR1/2 subsequently returned the unit ideal at both primes. These are a dual-prime CLAIM, with no characteristic-zero exclusion on the remaining special (h,g) locus.
