# X17: exceptional symmetric vacuum data on U

Evidence: LEMMA, explicit analytic construction and written proof. The
nonlinear extension question is separate and is not answered by this lemma.

## 1. The exceptional set is nonempty

Use zeta=x+i y and w0=1+i. Define the analytic function w(zeta)=H+i P
near zero by

    zeta = integral_(w0)^w exp(-(t^2-w0^2)/2) dt.

The derivative of the right side is 1 at w0, so the complex inverse
function theorem gives a unique holomorphic germ. Write

    q=w'=exp((w^2-w0^2)/2),   q'=w q^2.

Take chi=z+H and K=partial_z, so B=(Re q,-Im q,1). These solve the
normalized vacuum witness system E and are real analytic. Define the
real vector field v and potential variation f by

    v_x+i v_y = -i conjugate(w)/(2q),
    v_z=P,                  f=-z P/2.

Then (f,v) solves the FULL linearization of E, with nonzero strain at
the base point. This holds as analytic germs and hence to every order.

Proof. Write V=v_x+i v_y. The two complex derivatives are

    partial_zeta V = i |w|^2/2,
    partial_bar(zeta) V = -i conjugate(q)/(2q).

Thus the planar divergence 2 Re(partial_zeta V) is zero, and div v=0.
The planar strain is trace free and is encoded by

    S_xx+i S_xy = partial_bar(zeta) V.

The planar components of B are encoded by conjugate(q), whereas
grad P is encoded by i conjugate(q). Therefore the planar components
of S_v B are

    (-i conjugate(q)/(2q)) q + (i conjugate(q))/2 = 0.

The vertical component is grad P dot grad H /2=0. Hence S_v B=0.
Moreover B.v=Re(q V)+P=P/2, and Kf=-P/2=-B.v. Finally f is harmonic
because P is a planar harmonic function independent of z. X15 LM1,
or direct linearization of E, proves the assertion.

The background belongs to U. In fact

    F=1+|q|^2,     G=2H |q|^4.

At zero q=1, w=1+i, and

    B=(1,0,1), dF=(2,-2,0), dG=(10,-8,0),
    G=2, W=det(grad F,grad G,B)=4.

At zero the strain is

    S_v = [[0,-1/2,0],[-1/2,0,1/2],[0,1/2,0]],

so it is nonzero. All coefficients are rational: the ODE system
w'=q, q'=w q^2 starts at Gaussian-rational data, and Taylor recursion
uses only rational operations.

For every L>=6, the truncated (f,v) is in ker J_L. It is not tangent
to X15's exact tail manifold N_L, because every member of N_L has
zero base strain, and its tangent does too. X15 proves dim N_L=3L+14.
Thus

    dim ker J_L >= 3L+15,
    rank J_L < n_L-(3L+14)

for every L>=6 at this symmetric germ. Consequently Exc cap U is
NONEMPTY. This is an all-order statement, not a modular inference or
a highest-degree tail effect. QED.

## 2. Exact finite ranks and the first nonlinear obstruction

**Theorem 2.** At the background of Section 1, the exact rational ranks
of J_L for L=9,10 are 552,735, with nullities 42,45. The specified
analytic infinitesimal deformation (f,v) cannot be the first derivative
of any twice parameter-differentiable solution family of E through that
background: its second-order equations are already inconsistent at
spatial stage 9.

**Proof with reproducible exact-arithmetic certificates.** The geometric
argument in Section 1 bounds the ranks above by n_L-(3L+15), which is
552 at L9 and 735 at L10. `gaussian_certificate.py` constructs the
rational seed and mode by the displayed ODE recurrence, independently
assembles E_L using X12's factorial formula, and finds nonzero minors
of these sizes modulo both primes 32003 and 32009. No denominator
vanishes at either prime. A nonzero modular minor of a rational matrix
is a nonzero rational minor; the upper bound therefore proves equality
over Q and over R. The exact row/column indices, determinant residues
and assembly hashes are saved in `runs/gaussian_certificates.json`.

Writing x=(chi,u), E is the sum of a constant, a linear term and a
bilinear term. If x(t)=x0+t x1+t^2 x2+o(t^2), its order-two equation is

    J_L(x0) x2 + Q_L(x1)=0,

where Q has bracket components [v,grad f], dot component v.grad f,
and zero divergence components. The same independent assembly produces
Q_L exactly and certifies a nonzero minor of size553 (respectively736)
in the augmented matrix [J_L,Q_L] at L9 (respectively L10). Since the
unaugmented ranks are exactly552 and735, respectively, Q_L is outside
the real column space of J_L. The order-two equation is inconsistent.
Stage9 alone proves the assertion. All spatial unknowns of x2 at this
stage are allowed; no ansatz is imposed on the correction. QED.

The convention x2=x''(0)/2 accounts for the ordinary second derivative.
The obstruction concerns the SPECIFIED first derivative (f,v). Adding a
first-order variation tangent to symmetry changes the quadratic forcing.
Therefore this theorem alone is not nonlinear rigidity near the seed.

## 3. Nonlinear rigidity at the exceptional inverse-Gaussian seed

**Theorem 3.** Let s be the stage-10 jet of the symmetric analytic
inverse-Gaussian field in Section 1. There is an ambient neighborhood
V of s such that

    Z_10 intersect V = N_10 intersect V,

where N_10 is the exact 44-dimensional manifold of stage-10 solutions
whose stage-8 projection is symmetric. Thus every nearby stage-10
solution has zero base strain. Every sufficiently regular actual
solution germ of E with stage-10 jet in V is Euclidean-symmetric.
The same conclusion holds for formal germs. This seed fails every
(R_L), so it is a genuine exceptional case beyond X15's rank theorem.

**Proof.** The detailed independent proofs of the geometric ingredients
are `translation.md` Proposition 4, `tail30.md`, and `structural.md`
Theorem S5. Their application is made explicit here.

The ambient dimension is n=780. X15 constructs N_10 as an embedded
analytic manifold of zeros of dimension d=44. Theorem 2 above proves
rank J_10=735=n-d-1. Thus ker J_10=T_s N_10 plus the one extra mode e
from Section 1. Let H=D^2 E_10(s). Exact rational row reduction in
`mixed_rational.py` proves

    rank[J_10,H(e,T_s N_10)]=749,
    rank[J_10,H(e,T_s N_10),H(e,e)]=750.                (19)

All entries are rational and both row reductions use FLINT fmpq_mat;
there is no tolerance or prime-field upper-rank inference. The script
independently assembles the equations, constructs T_s N_10 as the
44-dimensional kernel of J_10 together with the base xy-strain
functional, and computes the two ranks. The scalar factor between
H(e,e) and the quadratic forcing of Section 2 does not change rank.
Outputs: `runs/mixed_rational.json` and `.txt`. The modular independent
assembly in `gaussian_certificate.py` agrees at two primes.

The needed exceptional family is not inferred from a dimension count.
`translation.md` constructs an embedded ten-dimensional family of
symmetric germs carrying an extra nonzero-strain linearized mode.
Its parameters are the three components of the translation generator
and seven harmonic-profile parameters. Its projection to stage1 is
a submersion onto the five-dimensional normalized (B0,u0) data. Hence
the extra mode may be normalized to have zero level1 by subtracting a
tangent to that family, while keeping its nonzero base strain.

For each such symmetric germ choose, at level9, the five-dimensional
kernel of M18's transfer restricted to its stream and A parts. The
stream image is all P_6(x,y), and both these parts have transfer in
P_6 for every valid second jet, including nonzero strain. Add the
corresponding exact level10 correction and an arbitrary element of
the 15-dimensional level10 symbol kernel. This gives an embedded
family D inside N_10 of dimension10+5+15=30.

It is crucial that D retains an extra linearized mode at EVERY point.
The normalized mode has level1 zero, so its interaction with these
tails is only the level10 pairing between its level2 and the level9
tail. Its genuine obstruction is the derivative of the transfer and
still belongs to P_6. An extra level9 stream correction absorbs it;
a level10 symbol right inverse cancels the remaining residual. The
15 highest-level tails do not interact at all. The corrections leave
the base strain nonzero. `tail30.md` supplies the full exact argument,
including why the other two transfer-kernel directions are excluded.

For completeness, the nonlinear step is as follows. Select735 equation
rows with independent derivatives. Their zero set M is an analytic
45-manifold. N_10 is an embedded hypersurface in M, so choose coordinates
(s',a) with N_10={a=0}. Every remaining equation is divisible by a:

    E_j restricted to M = a h_j(s',a).

At the base, h=0. Modulo im J_10, Dh consists of the mixed Hessian and
half the pure Hessian in (19), hence has rank750-735=15. Changing the
normal mode by a tangent to N_10 does not change this rank, because
H(TN,TN) lies in im J_10. At each point of D, an extra kernel vector
with nonzero strain is transverse to N_10, so h=0 there.

Choose15 independent components of h. Their common zero set is a
30-manifold containing the embedded30-manifold D. The inclusion is
locally open by the inverse-function theorem, so after shrinking,
every h-zero lies in D, and therefore in {a=0}. An E-zero with a!=0
would be an h-zero, a contradiction. Thus Z_10=N_10 locally. This
argument also excludes branches with arbitrarily high contact to N_10;
the pure quadratic obstruction by itself would not do so.

For actual fields, the translated stage10 jets remain in V for nearby
spatial points by continuity. Base strain vanishes at all those points,
so u is Killing on the neighborhood. For formal fields, the same local
coordinates give a=sum c_j h_j because a vanishes on the smooth h-zero
set D. Therefore a^2=sum c_j E_j on M. Substituting the formally
translated solution jets gives a^2=0, hence a=0 in the formal power
series integral domain. All strain coordinates vanish on N_10, so the
formal strain vanishes. This proves the formal assertion as well. QED.

## 4. Scope and the remaining question

Exc cap U is nonempty, with an explicit ten-dimensional translation
family of all-order exceptions. Nevertheless nonlinear local rigidity
holds at the inverse-Gaussian seed and its ambient neighborhood by
Theorem 3. Thus all-order failure of X15's sufficient rank condition
does not imply a nonlinear branch.

The full exceptional set is not classified here. The explicit family
classifies only translation-INVARIANT v in V(B). The further results
below identify an additional rotational component and classify all modes
at two specified backgrounds. General profiles and screw backgrounds
still require analysis. Theorem 3 is local near its specified seed, not
a theorem at every exceptional symmetric point of U. No nonsymmetric
field germ or toroidal solution is claimed.

## 5. Further proved results, with complete proof locations

- `family_extension.md`: the same divided-equation theorem applies
  throughout the ten-parameter exceptional translation chart whenever
  the two exact rank tests are735 and750. Thirty-one rational U seeds
  satisfy them, with saved nonzero-minor certificates and analytic upper
  bounds. The family is not exhausted by this finite scan.
- `spectral_limits.md`: if W!=0 and the tracefree restriction of
  Hess chi to B-perpendicular is nonzero, V(B) is finite type of order9,
  has dimension at most36, is determined by the witness eight-jet, and
  every formal mode converges for analytic background data. All real
  translation backgrounds on U satisfy the transverse-Hessian condition.
  This justifies a finite spectral analysis including generalized modes.
- `rotation_invariant.md` and `rotation_spectrum.md`: the symmetric
  field chi=phi+asinh(z/R) on R>0,z!=0 has three independent analytic
  non-Killing modes and fails every R_L. Its full V(B) is exactly the
  six Killing fields plus those three modes. The Gaussian background's
  full V(B) similarly has dimension7. The finite-type proof and exact
  stage11 ranks951 and953, respectively, make these complete formal and
  analytic classifications, without an unproved Fourier completeness
  assumption.
- `rotation_nonlinear.md`: at the rotational seed, exact Q stage10
  elimination proves six independent normal quadratic obstructions
  modulo every symmetric mixed correction. Thus no nonzero transverse
  first variation has a second-order extension. The analogous stage11
  calculation agrees. Higher-contact branches at this rotational seed
  remain open; this quadratic result is not full nonlinear rigidity.
