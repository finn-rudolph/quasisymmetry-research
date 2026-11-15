# Independent audit of the elliptic-axis invariant-mode lemma

Auditor: X25 global-corollary subagent. Evidence: independent hand
verification of `toroidal_analysis.md`, Section1, and the mode formulas
it uses from `pressure_modes.md`. No code or numerical rank was used.

**Verdict: accepted as stated.** The conclusion is about actual analytic
invariant modes extending to the elliptic circular axis, or formal
meridional germs there. It does not assert extension of off-axis modes.

For v=A e_R+R eta e_phi+Z e_z, direct cylindrical differentiation gives
the diagonal strain entries A_R,A/R,Z_z and off-diagonal entries
R eta_R/2, (A_z+Z_R)/2, R eta_z/2. Multiplication by
R B=(r,I,-q), with q=psi_R,r=psi_z, gives exactly the four equations
in (1), including the factor R^2 in the toroidal equation.

At q=r=0 and I R!=0 they force A0=0 and grad eta0=0. After subtracting
the two invariant Killing fields, normalize Z0=eta0=0. If a nonzero
meridional term has least degree m, then the middle equations give
grad eta=O(m), and the toroidal equation improves A=O(m+1). Thus the
leading divergence equation forces Z_m=alpha x^m, alpha!=0.

The degree-m terms in eta_R and eta_z are respectively

    alpha m x^(m-1)(a x+b y)/(I0 R0),
    -alpha m x^(m-1)(b x+d y)/(I0 R0).

Their cross derivatives give
(m+1)b x^(m-1)+(m-1)d x^(m-2)y=0 for m>=2, and 2b=0 for m=1.
Definiteness implies d!=0, excluding m>=2. Hence every possible
normalized nonzero mode has m=1, requires b=0, and is uniquely
determined by alpha=partial_R Z at the axis. Subtracting two modes
with the same alpha produces either zero meridional part (and then
constant eta=0) or forbidden degree m>=2. This proves dimension at
most3, and exactly the2 invariant Killing fields if b!=0.

The coefficient b is the physical cylindrical mixed derivative
psi_Rz. It cannot be set to zero by an arbitrary coordinate rotation
while preserving the cylindrical differential equations. The stated
geometric restriction is therefore real, not a coordinate choice.

I also checked the Fourier Killing generators and the n=0 tangent
mode proof in `pressure_modes.md`. The identity used there is
2 S_B B=grad(F+p), following from MHS and div B=0. The product-rule
strain expression has the stated coefficients. Contracting with K
and B gives B(beta)=0 and alpha G=0, respectively. The global
periodic zero-mode conclusion correctly uses the EXTRA requirement
that delta psi be single-valued; it is not a consequence of local
membership in V(B) alone.

Neither theorem proves the absence of nonzero angular modes or a
general pressure finite-type result. Those limitations are explicit
in the source files and remain essential.

## Added audit: all c>0 in the stated compact Solov'ev shape family

Section3 / Theorem2 of `toroidal_analysis.md` is **accepted**. In addition
to the hand proof audit, I independently assembled its116-by108 matrix
using sparse monomial shifts and explicitly expanded coefficients,
without importing or executing the generating `invariant_axis.py`.
The reproducer is `audit_invariant_axis.py`, with outputs
`runs/invariant_axis_independent_audit.{json,txt}`. Its short wrapper run
completed successfully; no process remains active.

For R=1+x the independently used background derivatives were

    q=8x+12x^2+4x^3+2c y^2+2c x y^2,
    r=2c y+4c x y+2c x^2 y.

These are exactly psi_R,psi_z for
psi=(R^2-1)^2+cR^2z^2. The four differential equations were assembled
directly from the already-audited cylindrical strain equations, retaining
all monomial rows of degree<=6 and unknowns through degree7. There
are4*28+4=116 rows and3*36=108 columns. The final four rows impose
A0=eta0=Z0=0 and Z_x0=1; the right-hand side is only its last unit
entry. Every axis-regular non-Killing formal or analytic invariant mode
for c>0 can be reduced to this normalization by Theorem1, because the
axis Hessian diag(8,2c) is definite and its leading shear is nonzero.

For the first saved vector l(c), the independent replay checked ALL108
columns of l^T M=0 as exact rational polynomial identities, and checked

    l^T b=32c^2 f(c),
    f(c)=7040c^3-35248c^2+32229c-9472.

For the second saved vector m(c), the replay checked ALL108 columns of
m^T M modulo f and checked m^T b=1 modulo f. The irreducibility of f
over Q was independently rechecked by exact polynomial arithmetic.
I did not recompute the reported number-field ranks99 and100; those
ranks are unnecessary once these explicit identities are verified.

The logical implication covers the entire c>0 interval, including
every zero of f: if f(c)!=0 the first identity obstructs a normalized
solution; if f(c)=0 the second gives0=1. The second certificate has
coefficients in Q[c], with rational constant denominators only. Thus
evaluation at any root is legitimate; there is no hidden division by
a potentially vanishing c-dependent pivot. No real-root isolation is
needed. The polynomial certificate is even inconsistent for every
complex c!=0, although the real definite-axis normalization theorem is
only being invoked for c>0.

The proof therefore excludes all axis-regular invariant non-Killing
V(B) modes in this shape family, not just generic c. It still leaves
nonzero angular frequencies and possibly singular off-axis local germs
outside the theorem. Constant nonzero B scaling preserves V(B), and
Euclidean transport preserves both defining equations and Killingness,
so the stated transport/scaling invariance is also valid.
