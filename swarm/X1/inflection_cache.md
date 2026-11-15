# A fixed tail cache at a simple curvature zero

Assume the regularized S4 circuit and unit hypotheses of
`inflection_affine.md`. Put R_n=(1,6,9,14) for Phi2,...,Phi5. For K>=43,
the Jacobian columns for input-function coefficients of degrees j>=K-14,
restricted to every retained residual row, depend only on the input jets
through degree28 and all profile constants. Their nonzero entries can be
recovered from monomial probes s^15,...,s^29 at K43. Point-row entries are
zero. Thus a single exact cache suffices for successive affine extensions
from K42, whose updates begin at degree29 or higher.

## Proof

First extend the circuit induction to two perturbations with valuations
j,H>R. The mixed part, namely the change in the first variation of one
perturbation after adding the other to the background, has valuation at
least j+H-2R. Products use the separate first-variation bounds; unit
inverses use their geometric expansion. Differentiation and the linear
regularizer T lower valuation by at most1, whereas increasing R by1
weakens the mixed bound by2. All extraction of constants has zero mixed
part under these hypotheses. This proves the induction, including finite
background changes of valuationH (the inverse expansion is formal).

An output coefficient k=j+d of Phi_n therefore cannot change when H=29
and d<=14-R_n, since

    j+29-2R_n > j+14-R_n.

It follows that each tail Jacobian entry uses only background coefficients
through degree28. The coefficient is zero if d<-R_n by the first-variation
valuation bound. The retained degree k<=K-R_n and j>=K-14 imply
d<=14-R_n. Point equations have loss<=13 and their first variation is zero
for j>=29.

For a monomial perturbation s^j with j>14, every regularizer occurring in
the first variation acts simply by division by s: all intermediate first
variations have strictly positive valuation before constant extraction.
Their extracted constants are zero. Consequently the first variation is a
finite Laurent differential operator

    sum_{a=0}^{14} A_a(s) (d/ds)^a [s^j].

The Laurent coefficients depend on the background but not on j. Hence its
coefficient at degree j+d is

    p_d(j)=sum_{a=0}^{14} (j)_a [s^(d+a)] A_a(s),

a polynomial in j of degree at most14. Its fifteen values at j=15,...,29
determine it by finite differences:

    p_d(j)=sum_{a=0}^{14} binomial(j-15,a) Delta^a p_d(15).

All these entries are valid at K43: their smallest needed degree is
15-14=1 and their largest is29+14-R_n=43-R_n. Thus the K43 probes recover
every needed diagonal of the tail operator. The cache uses the same lower
background data throughout continuation. Affinity and consistency still
require the separate argument and checks in `inflection_affine.md`.

The proof also holds over the two finite fields used here: all involved
integer denominators are units, and their characteristic exceeds all
Taylor degrees. Numerical cached continuation remains numerical evidence
until independent residual verification and an existence certificate.

## Full Jacobian at a fixed background

The polynomial argument also recovers every full Jacobian column without
fixing a low-data cache across backgrounds. Compute columns of degrees0..29
and all profile constants by direct differentiation at the actual degreeK
background (omitting structurally fixed coordinates). For a missing column
j>=30, each required diagonal d=k-j satisfies d>=-R_n and
d<=K-R_n-30. All fifteen probe entries at degrees15+a+d are available:
their minimum is1 and maximum is29+d<=K-R_n-1. Thus the same polynomial
interpolation recovers the missing entry. All point-row entries in those
columns vanish. This proves `inflection_jacobian.py` for the full S4 map,
including its general nonplanar version; no lower equation must vanish.
It also justifies interval use, since every exact Jacobian in the input
box obeys the same fixed linear reconstruction, and interval operations
enclose that linear combination.

Exact implementation checks passed at both primes65537 and786433:
`check_inflection_cache.py` compares every tail entry at K43/60/75 after
arbitrary background changes above degree28 and verifies finite affinity;
`check_inflection_jacobian.py` compares every full entry at planarK34/75
and nonplanarK43. Logs are in `runs/` under the corresponding names.
`probe_inflection_operator_arb.py` also passed all105 value enclosures and
three dense derivative-direction enclosures at planarK34: reconstructed
100-digit Arb Jacobian versus independent180-digit direct Decimal AD.
