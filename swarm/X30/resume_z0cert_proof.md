# Exact certificate for the Z=0 geometry-pivot chart

**LEMMA, exact characteristic-zero certificate, independently checked.**
`resume_z0cert_audit.py` passed in 43.46 seconds, printing
`EXACT_Q_Z0_CERTIFICATE_PASS` and writing
`runs/resume_z0cert_audit.json.gz` with `verified: true`.

## Statement and scope

The rational polynomial ideal `runs/scope_z0_system.ms` is the unit ideal.
Its sole saturation is

    sat*x*y*(y-1)*G1*G2*G3-1,
    G1=x*(y-1)*(y-2)+y,
    G2=x*(y-1)*(y-4)+y,
    G3=-x*(y-1)*(y+2)+y.

This excludes the entire Z=0 chart on the existing generic domain, where

    Z=x*(y-1)*(3*y-2*w)-y,
    x=nu^2, y=eta^4,
    D1=2*y-1-w, D2=2*y-2-w, D3=y-1-w,
    x*y*D1*D2*D3 != 0.

The exact chart equivalence, including the forced y!=1 and the rational
reconstruction of w, is proved in `scope_z0.md`. Formal circular-base,
stellarator-symmetry, pure mode-2 first-axis-variation and particular-beta
hypotheses remain those of `scope_chart_cover.md` and `scope_audit.md`.
This is a finite formal coefficient obstruction. It neither settles the
remaining generic Z!=0 chart nor proves nonexistence of all QS fields.

The proof works over the algebraic closure of Q, not merely for real y>0.
Every division is by a nonzero constant, a source guard, or a factor whose
zero set is separately shown to admit no source solution.

## Necessary bivariate equations, including row-zero degeneration

Write the first source equation as F(p,x,y)=0; it has pressure degree 3.
The other six unsaturated source equations are affine in two geometry
unknowns K2,T. For each triple of geometry rows, let Mijk be their augmented
3-by-3 determinant. A source solution makes every Mijk vanish, irrespective
of the rank of the two geometry columns.

For ijk=012,013,014,023,015,123, define Gijk(x,y) by taking Res_p(F,Mijk),
stripping only powers of the six declared guard factors and nonzero rational
content. The intermediate minor can be normalized by the same guard units
before taking its resultant. These are exact necessary equations without
a geometry pivot division. Their exact definitions, all removed factors and
the initial F,M are in `runs/cert_z0_minor_<ijk>.json.gz`.

The independent `resume_z0_source_audit.py` reconstructs all six minors by
signed products and both polynomial normalization identities. It computes
each pressure resultant by an independently assembled Sylvester matrix
and fraction-free Bareiss elimination. The complete certificate auditor
reruns this source audit.

The extra M123 is essential. At an explicit finite-field point all minors
containing row 0 vanish because row 0 is zero, while rows 1,2,3 have nonzero
augmented determinant. This refuted an earlier uncertified msolve unit-ideal
output for a weaker five-resultant system; see `resume_z0cert_witness.md`.
The current proof includes M123 and does not rely on any solver unit-ideal
output.

## An exact coordinate change removes large projection artifacts

Put a=x*(y-1)/y, an invertible change under the existing y(y-1) guard.
The original nontrivial guards become, up to nonzero factors,

    L1=1+a*(y-2), L2=1+a*(y-4), L3=1-a*(y+2).

For each polynomial G of x-degree m form

    Ghat(a,y)=(y-1)^m*G(y*a/(y-1),y).

Remove its exact y and y-1 factors, obtaining an integer polynomial Pijk.
There is no nonconstant coefficient inversion. The exact data are:

| ijk | m | removed y power | removed y-1 power | degrees (y,a) of Pijk |
|---|---:|---:|---:|---:|
|012|43|28|38|(53,43)|
|013|49|32|43|(62,49)|
|014|54|36|47|(66,54)|
|023|53|33|43|(67,53)|
|015|55|37|48|(67,55)|
|123|64|41|53|(80,64)|

All rational normalizing multipliers in this table equal 1. The full
polynomials are `runs/resume_z0cert_scaled_<ijk>.json.gz`. The independent
audit uses homogeneous polynomial Horner evaluation in x to verify each
transformation and restoring factor identity, a different algorithm from
the producer's expanded monomial sum.

Let Ri(y)=Res_a(P012,Pi), i=013,014,023,015,123. Every original source
solution makes all five Ri vanish. These integer polynomials are specified
exactly by their Sylvester matrices, without needing to store their large
integer coefficient lists.

For comparison to earlier modular files, if the two removed powers are
(kf,lf),(kg,lg), and the original x degrees are m,n, then exactly

    Res_x(Gf,Gg)
      = y^(n*kf+m*kg-m*n)*(y-1)^(n*lf+m*lg-m*n)*Res_a(Pf,Pg).

This follows from homogeneous scaling of each polynomial and the formula
Res_x(f(s*x),g(s*x))=s^(m*n)Res_x(f,g). It explains the large removed
projection powers; no modular multiplicity inference is used.

## One projection, exact degree and four exact valuations

For R013 the Sylvester matrix has size 92. The certificate proves

    degree R013 = 3413,
    ord_(y=0) R013 = 384,
    ord_(y=1) R013 = 125,
    ord_(y=3) R013 = 8,
    ord_(y=-2) R013 = 65.

Each equality consists of an exact rational upper/lower bound and a modular
determinant attaining that bound. The following are the exact bounds and
kernel refinements:

| Quantity | Exact weighted bound | Kernel dimension | Toeplitz order | Certified value |
|---|---:|---:|---:|---:|
|degree, at infinity|3423|10|5|3413|
|valuation at 0, after a→a+1/2|366|18|1|384|
|valuation at 1, after a→a+1/3|81|44|9|125|
|valuation at 3|0|8|4|8|
|valuation at -2|65|0|not needed|65|

The eliminated-variable translations preserve the resultant up to explicitly
recorded nonzero rational scalars after denominators are cleared. Their
identities are checked exactly by independent global polynomial Horner
substitutions. Thus the different local centers certify valuations of the
same R013. The centered y=0 and y=1 data are in the
`resume_z0cert_shift0_center1d2` and `resume_z0cert_shift1_center1d3` files;
the other prefixes are `resume_z0cert_shift0`, `resume_z0cert_shift3` and
`resume_z0cert_shiftm2`.

Here is the kernel argument. Choose integer row/column weights such that
every nonzero Sylvester entry has degree at most ui+vj. After reversing
the parameter and multiplying entries by these powers, the normalized
matrix A(t) has polynomial entries and

    det S(y)=y^D*det A(1/y), D=sum(ui)+sum(vj).

At a finite root, analogous weights for negative entry valuations give
det S(t)=t^L*det A(t). The audit checks the weight inequalities and matching
sums exactly. If the block Toeplitz matrix for multiplication by A modulo
t^(r+1) has k independent rational kernel vectors, then ord_t det A>=k.
To see this, diagonalize A over Q[[t]] by invertible operations to powers
t^alpha_j times units. The kernel dimension modulo t^(r+1) is
sum min(alpha_j,r+1), at most sum alpha_j=ord_t det A.

The saved kernel representation consists of short injective transitions.
Each transition satisfies its next coefficient constraint exactly and has
an identity row submatrix, proving independence. The independent audit
reconstructs the exact polynomial coefficient matrices, checks all these
products and identity submatrices, and propagates the residual constraints.
All proof-bearing transition matrices are `.json.gz`; ignored checkpoint
cache files are not used.

Consequently the integer polynomial

    H=R013/[y^384*(y-1)^125*(y-3)^8*(y+2)^65]

has degree 2831, and its degree is preserved modulo 32003.

## Modular coprimality, with the needed characteristic-zero justification

For all five Ri the audit independently assembles finite-field Sylvester
matrices and verifies the saved modular polynomial on a complete grid of
more points than a *raw* exact assignment degree bound. These are
deterministic polynomial identity checks. No observed modular degree is
used as the evaluation-grid bound. Only R013 needs a preserved Q degree.
The five grid sizes are 3424,3781,3731,3837,4553, totaling 19326 exact
modular determinant evaluations.

An explicit finite-field Bezout identity saved in
`runs/resume_z0cert_audit.json.gz` gives

    gcd_F32003(H,R014,R023,R015,R123)=1.

Only one degree-preserved polynomial is enough here. If these integer
polynomials had a nonconstant Q common factor, choose it primitive in Z[y].
Gauss's lemma makes it an integer divisor of H. Because H's leading
coefficient survives modulo 32003, the factor's leading coefficient and
degree survive too. Reducing all integer divisibilities then gives a
nonconstant common factor modulo 32003, contradicting the checked Bezout
identity. Hence their common gcd over Q is 1.

It remains to justify dividing by the two factors y-3,y+2 that are not
source guards. The following exact boundary calculations do this globally.

## The two additional projection boundaries admit no source solution

At y=3, exact rational Euclidean computation and a checked Bezout identity
give

    gcd_Q[a](P012,P013,P014,P023,P015,P123)=(a-1/5)^2.

Thus every possible source point has a=1/5. But L3=1-5*a then vanishes,
contradicting the original G3 guard. At y=-2 the same six specialized
polynomials have gcd 1, with an exact rational Bezout identity, and there
is no common a root at all. The independent audit reconstructs these
specializations and verifies the identities coefficient by coefficient.

Therefore at any putative source solution, y is different from 0,1,3,-2:
0 and 1 are source guards, and the other two values have just been excluded.
All five Ri vanish there, and division by the displayed nonzero factors
gives H=0 as well. This contradicts their Q coprimality. The source ideal
has no zero over the algebraic closure of Q, and hence is the unit ideal
by the weak Nullstellensatz. QED.

## Reproduction

    PYTHONDONTWRITEBYTECODE=1 SW_TIMEOUT=90 SW_MEM_GB=4 swarm/sw run X30 swarm/X30/resume_z0cert_audit.py

The audit reruns the independent six-minor source check, all exact
coordinate and center transformations, rational kernel certificates,
complete modular determinant grids, the modular Bezout identity and both
exact rational boundary identities. Formal hypotheses and the unresolved
generic Z!=0 domain must remain attached to the theorem.
