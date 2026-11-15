# Regular screw-axis backgrounds

Prepared by the X17 screw subagent. Evidence below is a direct algebraic
proof; rank results, if later obtained, must be recorded separately.

## An exact rational seed family including the screw axis

Let c be real and nonzero, q real, and

    K=c(-y partial_x+x partial_y)q+c partial_z.

For m>=1, set w=x+i y, r2=x²+y² and

    A_m(r2)=sum_{j>=0} [(m²q²)^j m!/(4^j j!(m+j)!)] r2^j,
    P_m=w^m exp(-i m q z) A_m(r2).

Then Re P_m and Im P_m are harmonic and annihilated by K. Consequently

    chi=z/c+sum_m (a_m Re P_m+b_m Im P_m)

is an exact symmetric vacuum witness with u=K, for finite real mode sums.
The series converge everywhere; finite Taylor coefficients are rational
when c,q,a_m,b_m are rational. The finite sums are enough for arbitrary
prescribed finite-order screw-axis quotient jets (one sine and one cosine
coefficient per positive azimuthal order).

Proof: L=-y partial_x+x partial_y obeys L(w^m)=i m w^m. Thus
(q L+partial_z)P_m=0 and K chi=1. Further,
Delta_xy(w^m r2^j)=4j(m+j)w^m r2^(j-1), while
partial_zz exp(-imqz)=-m²q² exp(-imqz). The recurrence

    A[j+1]/A[j]=m²q²/[4(j+1)(m+j+1)]

therefore proves Delta P_m=0 term by term. The ratio test proves
convergence, permitting differentiation. K is Killing, so these two
identities imply div K=0 and [K,grad chi]=0. For completeness of finite
axis-regular quotient jets, a homogeneous polynomial on the xy-plane
is a sum of harmonic modes times powers of r2, and the elliptic equation
Delta_xy f+q² L² f=0 determines each higher radial coefficient by this
same recurrence. The only regular m=0 solution is a constant, omitted
from chi.

`swarm/X17/screw_axis.py` constructs the exact finite jet without
trigonometric or Bessel evaluation. `seed` verifies harmonic assembly
and every retained witness equation modulo its requested prime.

This family is a useful test of an overlooked geometric stratum: the
base point lies on the screw axis, where cylindrical coordinates are
singular, but the witness and Cartesian potential are analytic. It
makes no assertion of an exceptional rank loss or of nonsymmetric fields.
