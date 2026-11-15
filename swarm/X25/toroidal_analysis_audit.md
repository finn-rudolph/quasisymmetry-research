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
