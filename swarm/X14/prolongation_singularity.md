# Every planar S5 K26 zero projects to a singular K25 zero

## Theorem (finite jets, exact)

Let K>=14. Take a reflection-planar generic-point S5 zero at Taylor
degree K+1, with sigma0=1 and sigma1*kappa0*j1!=0. Let x be its
projection to degree K. Then

    rank DF_K(x) <= 4K-7.

In particular, a K26 zero can project only to a K25 zero with rank at
most93, whereas F25 has94 rows. Consequently NO full-row-rank K25 zero
admits a K26 extension, with any choice of the additional Taylor data.
Every K30 zero with these units therefore projects into this singular
K25 locus. This excludes the entire regular K25 solution stratum,
not just a numerical neighborhood. It does not exclude the singular
stratum and is not a general planar nonexistence theorem.

## Re-centering with normalization

For an actual local map X(r,s,z), choose a small base-point shift a and
put S=sigma(a), S>0 near the normalized base point. Define

    X_new(r,s,z)=S^-1 X_old(S^2 r,s+a,z),
    lambda_new(r)=lambda_old(S^2 r),
    p_new(r)=S^-2 p_old(S^2 r).

In Cartesian terms B_new(x)=S^-1 B_old(Sx),
p_new(x)=S^-2 p_old(Sx), up to a translation of origin. The MHD equations
are homogeneous under this field-amplitude/spatial scaling: curl scales
by1, the Lorentz force byS^-1, and the pressure gradient byS^-1.
The closed-line coordinate equations and weak QS are preserved too.
The first harmonic c1 remains -sin(z), and sigma_new(0)=1.

The input transformations are

    sigma_new(s)=sigma(s+a)/S,
    kappa_new(s)=S kappa(s+a),
    g_n,new(s)=S^(2n-1)g_n(s+a),
    c_n,new=S^(2n-2)c_n,
    j_n,new=S^(2n-1)j_n,
    lambda_n,new=S^(2n)lambda_n,
    P_n,new=S^(2n)P_n.

Here P_n is the r^n coefficient of p'(r). The planar tau,q,f_n remain
zero. In the general formulas tau scales like kappa, q_ellipse like
S*q_ellipse(s+a), and f_n like g_n. In particular,

    d/da j1_new at a=0 = sigma1*j1 != 0.

Each term of Phi_n contains one X_m and one s derivative of X_(n-m),
so both factors together scale as S^(2n-2). Hence

    Phi_n,new(s,z)=S^(2n-2) Phi_n,old(s+a,z).

For the coefficient residuals F_(n,h,k)=[s^k]Phi_(n,h), k>=1, the
infinitesimal identity is

    DF_(n,h,k)[v]
      = (2n-2)*sigma1*F_(n,h,k)+(k+1)*F_(n,h,k+1).       (1)

This identity is algebraic in finite Taylor coefficients. The vector v
uses one additional Taylor coefficient of each input function. For example

    v_sigma,k=(k+1)sigma_(k+1)-sigma1*sigma_k,
    v_kappa,k=(k+1)kappa_(k+1)+sigma1*kappa_k,
    v_gn,k=(k+1)gn_(k+1)+(2n-1)sigma1*gn_k.

Constant directions are obtained by differentiating their displayed
powers of S. In particular v_sigma,0=0, so v lies in the input space
with sigma0 fixed. The normalization is not an arbitrary nonlinear
change of field-line time; it is the stated physical scaling and shift.

## Why one extra degree suffices

The retained Phi3/4/5/6 degrees increase by exactly one when K increases
to K+1. Therefore every F_(n,h,k+1) on the right of(1), for a retained
K row, is a retained K+1 equation. Both terms vanish at a K+1 zero,
so v is in ker DF_K at its projection. Finite substitution and formal
differentiation prove(1) without assuming convergence of an infinite
series or existence of an actual field. This is precisely why the
statement requires a K+1 extension: the last coefficients on the right
are not equations of F_K alone.

## Rank conclusion

`solution_rank_bound.md` proves that F_K has4K+18 input coordinates,
eighteen identically inactive coordinates, and six independent kernel
directions at every zero from the five local gauges and physical
similarity. All six leave j1 unchanged. The new vector v has
v_j1=sigma1*j1!=0, and j1 is an active coordinate. Consequently its
active projection is independent of the previous six. The active
kernel has dimension at least seven, giving rank<=4K-7.
For K25, this is93<94 rows. A full-row-rank K25 zero is thus excluded
from ALL K26 extensions, not merely from a fixed tail window.

## Consequences and limits

The degree25 count after six normalizations is square (94 variables,
94 rows). Any genuinely prolongable solution lies in its singular
locus; finding generic isolated regular K25 zeros cannot resolve the
K30 existence problem. One must analyze singular K25 zeros, possible
rank drops of the S4 subsystem, and their higher compatibility.
The theorem does not prove that the singular locus is empty, real, or
prolongable. It also gives no global periodic/toroidal realization.

`check_axis_shift.py` verifies(1) for EVERY retained row at K14,K16,K25,K30,
over two primes, using independently built K and K+1 towers and direct
one-direction AD. It also checks consistency of projection and the
nonzero j1 direction at each sample. These are implementation checks
of the written coefficient identity, not a sampled inference about
ranks at zeros.
