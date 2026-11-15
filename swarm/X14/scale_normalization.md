# A local similarity normalization for sigma'(0)

For a generic planar closed-line map with sigma(0)=1 and normalized
c1=-sin(z), choose a positive constant q and define

    X_new(r,s,z)=q^-1 X_old(qr,qs,z),
    lambda_new(r)=lambda_old(qr), p_new(r)=p_old(qr).

In Cartesian space B_new(x)=B_old(qx), p_new(x)=p_old(qx), up to the
irrelevant choice of origin. Curl, divergence and pressure gradients
all acquire the same spatial derivative factor q, so force balance
and solenoidality are preserved. L2's weak-QS equations also follow
by direct composition. This is a physical similarity, not just a
relabelling of the same field.

The transformed axis and tower data are

    sigma_new(s)=sigma_old(qs),
    kappa_new(s)=q kappa_old(qs),
    g_n,new(s)=q^(n-1) g_n,old(qs),
    c_n,new=q^(n-1)c_n,old, j_n,new=q^(n-1)j_n,old,
    lambda_n,new=q^n lambda_n,old,
    P_n,new=q^(n+1) P_n,old,

where P_n denotes the r^n coefficient of p'(r). In the general tower
tau scales like kappa, q_ellipse like sigma, and f_n like g_n. Reflection
and all five coordinate gauges g2(0)=g4(0)=lambda2=lambda4=j3=0 are
preserved. In particular sigma0,j1,c1 stay fixed and sigma1 acquires q.
On the sigma1>0 stratum, q=1/sigma1 normalizes sigma1=1 with no loss of
local finite-jet existence. On the negative stratum use q=1/|sigma1|
and normalize to -1. Curvature and pressure stay nonzero; P1's sign
is unchanged. This says nothing about fixing a global 2pi time period.

For the residuals the covariance is especially simple:

    Phi_n,new(s,z)=q^(n-1) Phi_n,old(qs,z),
    [s^k]Phi_n,new=q^(n+k-1)[s^k]Phi_n,old.

This follows term by term: X_m scales as q^(m-1), its s derivative
as q^m, and its z derivative as q^(m-1). Every product in Phi_n has
factor q^(n-1). Coefficientwise covariance preserves every retained
finite equation; no unknown higher Taylor coefficient is needed.

Thus decreasing q can decrease weighted residuals without solving
compatibility. Fixing sigma1 after similarity normalization removes
that possible numerical direction. It cannot remove a genuine zero
with sigma1!=0. No numerical benefit is asserted until tested.
