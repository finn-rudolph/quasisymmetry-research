# Rank bound at every generic-axis planar S5 zero

## Lemma

Let K>=14. Consider the reflection-planar generic-point S5 finite residual
map F_K used by X1, with sigma0=1, and assume its required unit
sigma1*kappa0*j1 is nonzero. At EVERY zero of F_K,

    rank DF_K <= 4K-6.

There are 6K-56 residual rows. Thus for K>=26 the full residual map
cannot have a full-row-rank Jacobian at a zero. At K30 the bound is
114 for124 rows. This is a rank theorem AT ZEROS, not an inference
from off-solution modular samples, and it is not nonexistence.

## Proof: input and inactive-coefficient count

There are four free functions sigma,kappa,g2,g4, each with K+1
Taylor coefficients, with sigma0 fixed. The fifteen constants are
j1; c2_s2,P1,lambda2; c3_s1,c3_s3,j3;
c4_s2,c4_s4,P3,lambda4; c5_s1,c5_s3,c5_s5,j5.
The input dimension is therefore 4(K+1)-1+15=4K+18.

Eighteen input columns are identically unused:

* sigma_K;
* kappa_(K-1),kappa_K;
* g2_(K-2),g2_(K-1),g2_K;
* g4_(K-7),...,g4_K;
* the three c5 sine constants and j5.

The last four are absent by X1's proved planar odd-constant lemma.
For the first fourteen, the derivative orders of d_s Phi_n, n=3,4,5,6,
are bounded respectively by

    sigma: 2n-1; kappa: 2n-2; g2: 2n-3;
    g4: absent for n<5, and 2n-7 for n>=5.

To see these bounds, X1 has sigma order1 and kappa order0. The eliminated
construction of each further X_n adds at most two s derivatives: its
tangent equation uses derivatives of earlier X, its normal equation
adds one more, and the Jacobian equation uses the just-constructed X_n
without differentiating it. This gives X_n orders 2n-1 in sigma and
2n-2 in kappa. g2 first enters X2 with order1 (the mean force formula
is (sigma*g2'-sigma'*g2)/(2*sigma^2*kappa) plus lower data); it then
acquires at most two derivatives per radial order. Similarly g4 first
enters X4 with order1. Phi_n uses X_(n-1) with one derivative, and its
s derivative adds one further derivative. Products and inversions of
unit functions do not increase the maximum jet order of their factors.
These observations prove the displayed bounds by induction.

The retained Phi3/4/5/6 coefficients have degrees K-5,K-7,K-10,K-12.
A coefficient of Phi_n at degree k is 1/k times the degree-(k-1)
coefficient of d_s Phi_n. Combining those retained degrees and bounds
shows that sigma is used only through K-1, kappa through K-2, g2 through
K-3, and g4 through K-8. The stated eighteen columns are therefore
identically zero. At most 4K active coordinates remain.

## Proof: six independent zero-set directions

The following six smooth transformations preserve finite zeros:

1. the local order-two time phase (g2(0) changes);
2. the local order-two time dilation (lambda2 changes);
3. the local order-four time phase (g4(0) changes);
4. the local order-four time dilation (lambda4 changes);
5. r_old=r+a*r^3 (j3 changes by4a*j1);
6. X_new=q^-1 X_old(qr,qs,z) (sigma1 changes by(q-1)*sigma1).

The first four are proved in X1/order2_gauge.md and order4_affinity.md;
finite-truncation preservation is part of those proofs. The last two
are proved in this directory's radial_gauge.md and scale_normalization.md.
Their infinitesimal vectors at a zero lie in ker DF_K. They are independent
after projection to the active coordinates: only the sixth changes
sigma1; among the remaining five only the radial change can provide
an independent j3 change after the time directions are removed; the
four time directions are independently detected by g2(0),lambda2,
g4(0),lambda4. More explicitly, their successive normalization map is
triangular with diagonal factors sigma0,-1,sigma0,-1,4*j1,sigma1,
all nonzero. Extra changes of later coordinates do not affect this
independence. Thus the active kernel dimension is at least six.
It follows that rank DF_K<=4K-6.

Finally, the planar equations consist of one sine harmonic each for
Phi3,Phi4 and two each for Phi5,Phi6, yielding
(K-5)+(K-7)+2(K-10)+2(K-12)=6K-56 rows. For K>=26 this exceeds4K-6.

## Consequence for validation

The existing X1/X14 contraction routine requires selecting as many
independent coordinate columns as retained equations. The lemma proves
that this routine CANNOT certify all unmodified planar rows at K>=26.
A successful numerical K30 zero would require additional exact algebra:
proved dependent-row identities, an exact parametrized branch, or a
validated algebraic zero of the overdetermined compatibility system.
Discarding rows solely because a numerical Jacobian says they are
dependent is invalid. Failure of the square certificate is not a proof
that no zero exists.
