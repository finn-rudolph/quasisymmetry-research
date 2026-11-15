# X27 proved statements and the local stage-eleven certificate

No global exclusion of invariant vacuum stage eleven or pressure stage
twelve is claimed. The separate nonlinear components remain undecided.

## 1. Exact invariant vacuum structure

Use the vacuum witness system

    Delta chi=0, div u=0, [u,grad chi]=0, u.grad chi=1,

and M16 levels: chi_n and u_(n-1) have level n. The involution is
I(x,y,z)=(x,-y,-z), chi is odd, and u is anti-invariant.

After rotation about the fixed line and magnetic scaling, put B0=e_z,
u0=(0,a,1). The complete second jet is

    Hess chi=[[0,h,k],[h,0,0],[k,0,0]],
    Du=[[0,r,ah+k],[t,0,0],[-ah-k,0,0]].

Thus strain has only S12=S21=(r+t)/2, gradF=2k e_x, and at stage three
gradG=(0,g,-ag), W=2kg. Notice that rank two does not imply a!=0 on the
fixed line; at the magnetic axis a=0. No computation on a!=0 silently
covers that locus.

For a!=0, the invariant level-n symbol has dimension floor(n/2)+3.
For n>=4 its first transfer has rank floor(n/2) on a*k*(r+t)!=0,
and rank at most floor(n/2) on the entire second-jet family at fixed
a!=0. The invariant genuine stage-L conditions have dimension
j(j+1), j=floor((L-3)/2): twelve at stage ten and twenty at stage
eleven. These are exact symbol/cokernel dimensions, not an assertion
that the nonlinear conditions are independent.

**Proof.** `invariant_algebra.md`, Sections 1--3 and 5, gives complete
normal-form, kernel, transfer, and equivariant-cokernel proofs.
`invariant_algebra_audit.md` independently checks the formulas. In
particular the symbol splits into a planar even stream, one planar
odd harmonic component, and one u0-invariant odd harmonic component.
The first two transfer into planar odd polynomials; the last adds one
nonplanar polynomial exactly when the strain is nonzero. Taking the
invariant part of the complete compatibility theorem is exact by
averaging under the order-two involution. QED.

**Exact-Q generic stage-six chart.** On a*k*h*(r+t)*W!=0, normalize
k=1 by spatial/potential scaling and write r=s+omega,t=s-omega.
The entire resulting invariant stage-six variety is rational and
smooth of dimension twenty. This is an open chart, excluding the
listed degeneracy strata. `invariant_algebra.md`, Section 7, proves
the assertion by reversible symbol solves and monomial-pivot
substitutions in the localized ring. `inv_all_a_rational_check.py`
verifies every original equation identically over Q, with all twenty
coordinates free. Independent evaluations against M16 at two primes
also pass. This parametrizes finite jets only.

## 2. Local exclusion over M18's low sixth jet

**Validated numerical CLAIM (Arb interval certificate).** There is no
real invariant stage-eleven solution whose coefficients through level
six lie within raw infinity distance 1e-12 of the low-sixth projection
of `swarm/M18/runs/inv_s1_L10_mp60.json`. Every coefficient of levels
seven through eleven is unrestricted. In particular M18's certified
stage-ten point cannot be extended, even after changing all its
coefficients above level six.

This is a local exclusion of an open box in lower data. It is not an
exclusion of every stage-ten branch or a global lower bound.

**Proof of the certificate criterion.** For fixed levels through six,
stage eleven is affine in the 396 invariant coefficients of levels
seven through eleven. Indeed a bilinear equation pairing levels i,j
has level i+j-1, and 7+7-1>11. Write its high rows as A(z)y+b(z)=0.

Every hypothetical solution has a second jet of the form in Section 1.
The invariant level-eleven symbol gives eight kernel directions. The
invariant level-ten symbol also has dimension eight, and its transfer
into stage eleven has rank at most five, so at least three of its
directions have a level-eleven response. Completeness of the symbol
cokernel supplies that response; averaging makes it invariant. These
directions are independent of the eight pure level-eleven directions.
The construction uses only the second jet: level-ten perturbations
couple only to level two in the level-eleven equations, and the
divergence syzygy is automatic at that order. Consequently

    rank A(z)<=396-11=385

for any possible solution with a!=0. A background not satisfying its
low equations cannot be a solution and need not satisfy this rank
bound. The complete argument is independently audited in
`lowjet_audit.md`.

`lowjet_certificate.py` chooses 386 rows and 385 high columns, appends
the residual column, and evaluates that square augmented determinant
with Arb outward-rounded balls at 100 decimal digits. The actual
indices and the enclosures are saved in `runs/lowjet_certificate.json`.
Floating arithmetic selects indices only; the evaluated matrix is
rebuilt from exact rational equation coefficients. At radius 1e-12
its determinant lies near 1.8557e266 and excludes zero. The first-jet
guard B0 cross u0!=0 is also interval-separated from zero, guaranteeing
a!=0 throughout the box. Thus rank[A b]>=386, contradicting the
necessary rank bound. M18's accepted existence certificate places its
actual zero within radius1e-40 of this same center. QED.

## 3. Geometry of the degenerate alternatives

`degenerate_geometry.md` proves the following statements, with the
precise differentiability, witness, and flux hypotheses stated there.

* On a closed nonzero-field QS magnetic axis with a smooth nonvanishing
  witness u=hB and gradp=0, h and F are constant and curvature never
  vanishes. The key is the homogeneous ODE
  (B.grad)gradF=-h^(-1)(Du)^T gradF and gradF=2F curvature.
  At a stellarator symmetry-line crossing, F therefore has nonzero
  derivative along the line. The F-constant alternative is impossible.
* If the flux generated by B cross u has a nondegenerate definite
  transverse Hessian at the axis, dG is also nonzero there. Hence
  dF wedge dG!=0 at every symmetry-line crossing. This EXTRA Morse-axis
  assumption is not inferred merely from continuously nested tori.
* Under that extra assumption, a prospective global stage-eleven
  exclusion of nonzero strain would leave only zero strain on each
  symmetry line. Zero strain on a line has not been shown to propagate.
* A Killing vacuum witness near the entire closed axis is incompatible
  with the definite transverse flux Hessian. At a zero-strain axis
  point, definiteness instead requires nonzero local witness twist.

Thus the geometry narrows the open cases but does not complete the
requested stellarator nonexistence theorem.

## 4. Pressure: exact additional stratum

For M19's one-system, normalize B0=e_z, dp0=e_x, C0=c!=0. The complete
invariant second-jet normal form and normalized strain are proved in
`pressure_analysis.md`. Write beta=partial_x(p+F/2) and let t be the
sole independent component of normalized strain H. For stage L>=6,
with m=L-4, the exact real invariant first-transfer rank is

    beta!=0: floor((m+1)/2)+indicator(t!=0),
    beta=0: indicator(A12+A21!=0)+indicator(t!=0).

The genuine condition count is again j(j+1), j=floor((L-3)/2), and
the invariant symbol dimension is floor(n/2)+5. Full proofs use the
accepted X24 transfer identity and parity averaging; all invariant
symbol columns at n=5,6 were also checked symbolically with six free
low parameters.

The beta=0 locus is not removed by rank two or nonzero normalized
strain: `pressure_beta0_jet.py` constructs an exact rational invariant
stage-six solution with gradF=(-2,0,0), gradG=(0,4,4), and H12=-1.
All original rows vanish exactly. It is a finite jet, not a field or
a stage-twelve solution. This additional stratum must be retained in
any claimed exhaustive pressure elimination.

There is a useful geometric limit on this extra stratum. Under the
smooth nonvanishing-witness closed-axis assumptions of Lemma A in
`degenerate_geometry.md`, grad(p+F/2)=F0 curvature is nonzero on
the axis. At a stellarator line crossing it is parallel to the line,
and stays nonzero on a sufficiently small interval by continuity.
Thus beta=0 cannot occupy that whole near-axis interval in this
setting. This follows without the Morse-flux assumption. It does
not exclude isolated beta=0 points elsewhere or eliminate their
finite-jet components from an exhaustive algebraic classification.

## 5. Exact elimination models and limits

For the fixed vacuum second jet a=h=k=r=t=1 and W!=0,
`inv_model.py` gives a stage-eleven model consisting of 33 residual
polynomials in eight active variables, plus W*ivW-1. All symbol
solves and subsequent substitutions are exact, and all substituted
pivots are nonzero constants or explicitly localized monomials.
Thus no component of this selected slice is lost. This does not
cover arbitrary second jets.

At p=32003 and p=32009, msolve with exact sparse linear algebra
returns the unit leading ideal `[1]` (84 and91 seconds respectively).
**Evidence: CLAIM, exact computations over the two finite fields.**
The selected slice has no point over their algebraic closures.
A modular unit ideal alone is not a characteristic-zero certificate;
no conclusion over Q or R is inferred from this agreement.

The same fixed-slice stage-eleven model was exported over Q, with
51302 terms in the residual polynomials. Its bounded direct-Q
Singular computation is recorded in `runs/inv_loc_Q_solve.txt`:
it timed out after180 seconds without a decision. The rational
slice, and consequently its real points, remain undecided here.

The all-a generic computation on a*h*s*W!=0,k=1 stopped at its
explicit expansion cap after stage seven (726871 reconstruction
terms). The separate h=0 chart, with a*s*W!=0,k=1, reached a
stage-nine compatibility model: 22 residual equations in19 active
variables, degree at most18,127847 terms, plus three inverse
relations. These models have not been solved at the requested
higher stages. In particular h=0 is a separate unresolved component,
and complex a^2+1=0 transfer degeneracies have no real points but
must be tracked in complex elimination. Expression growth and
solver timeouts are not evidence of nonexistence.
