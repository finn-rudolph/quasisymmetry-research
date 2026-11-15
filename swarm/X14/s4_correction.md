# Nonlinear correction of the S4 equations during an S5 search

This is a numerical search aid, not a new equation or certificate.
Split F=(F4,F6), where F4 contains Phi3,Phi4,Phi5 and F6 contains Phi6.
At a regular point take a numerical right inverse B4 of the F4 Jacobian
in the permitted (gauge-fixed) coordinates. After a full S5 Newton trial,
apply up to a bounded number of corrections

    x_trial <- x_trial-B4 F4(x_trial).

Each correction is retained only if the actual weighted F4 norm decreases
and physical-unit guards hold. The outer line search evaluates ALL S5
rows at the corrected point and accepts only actual total-norm descent.
Thus failing or inaccurate retraction cannot produce a false zero; every
positive result still requires independent general checks and certification.
It is called an S4 correction, rather than an exact retraction, whenever
its explicit F4 target is not met.

Near a zero of F4 at which DF4 has full row rank, a right inverse maps
residuals into a complementary normal subspace. Fixing its value at the
base point gives the Newton-like correction above with derivative zero
in that normal subspace at the base. Locally it converges to F4=0 when
the transverse coordinates stay sufficiently close. No such neighborhood
is assumed during search: actual residual descent and bounds are checked.

The linear inverse uses fixed positive row and coordinate scales:
A=R4 J4 S, B4=S A^T (A A^T)^(-1) R4. It obeys J4 B4=I when J4 has full
row rank. This is a standard right inverse; the numerical implementation
uses Arb only to evaluate point linear algebra, not interval certification.

This tests whether curvature of the already-solvable S4 manifold, rather
than Phi6 itself, is causing small full-system line-search steps. No
causal conclusion follows from its mere implementation.
