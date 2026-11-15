# Recovering the full Jacobian from a finite-order differential operator

For a generic axis point the variation of F(s)=d_s Phi_n(s), with respect to one input function f, has the form

    DF[delta f] = sum_{d=0}^R A_d(s) d_s^d(delta f),

where R<=2N+1 is a safe bound for a tower through X_N. This follows from the derivative-order induction in `affine_extension.md`. All denominators must remain units. Constants in the input have independent ordinary derivatives.

Probe the Taylor monomials 1,s,...,s^R. Writing Y_j=DF[s^j], the coefficients A_d are recovered by the triangular identities

    A_0=Y_0,
    A_j = (Y_j - sum_{d<j} j!/(j-d)! * s^(j-d) A_d) / j!.

This is an identity of formal series: it follows immediately by differentiating each monomial. Once the A_d are known, every Taylor-Jacobian column follows from

    DF[s^k] = sum_{d<=min(R,k)} k!/(k-d)! * s^(k-d) A_d.

The implementation differentiates the Phi coefficients by multiplying coefficient k by k, performs this recovery for F, then divides coefficient k-1 by k to recover the original Phi residual Jacobian. Thus no omitted constant Phi coefficient is needed. In characteristic p the formula requires p>max(R,K), as in every run here. The falling-factorial integer is reduced modulo p **before** conversion to the exact float64 integer carrier, to avoid large-integer rounding.

`operator_jacobian.py` implements these identities. `check_operator.py` compares every entry against the independent full forward-AD Jacobian at two primes, for general K=14,75, planar-control K=75, and planar Phi6 K=40. All comparisons are exact. The general K75 runtime falls from about50s to6s; the planar control is about2.6s. This method has not been extended to curvature zeros, where division by s and extraction of point values require a Laurent/differential-evaluation operator.

The implementation also uses sharper per-input bounds, verified entrywise in `check_operator_reduced.txt`: for a tower X_N, orders of F=Phi' with respect to sig,kap,tau,q are at most2N+1,2N,2N-1,2N. For f_n and g_n they are at most2(N-n)+2 and2(N-n)+3. Indeed f_n enters X_n undifferentiated, g_n enters its normal component with one derivative, and each subsequent radial step introduces at most two s derivatives. The original A/isig/beta formulas give the four axis-data bounds. These are safe global bounds; some equation/input pairs have lower order. When constants are fixed, their probe directions are omitted. No Jacobian columns being used in the solve are omitted.
