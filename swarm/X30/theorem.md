# X30 theorem index

All statements concern finite formal near-axis P5 coefficients and their
axis-amplitude expansion. They neither construct a convergent field nor
prove universal quasisymmetric nonexistence. This file is updated as
certificates finish; an unfinished solver is not a theorem.

## Main theorem: every eta=+/-1 mode2 first variation is obstructed

**Proved over Q, independently audited.** Normalize B0=g=kappa0=1,
psi=r^2/2, sigma0=0 at a circular base, with eta=+/-1 and real nu!=0.
Impose stellarator symmetry and the phi-independent particular beta
branch through radial degree3. If the first curvature/torsion variation
is (a,b) cos(2phi), where the real pair (a,b) is nonzero, the formal P5
equations admit no second-order axis-amplitude extension. Arbitrary
second-order axis corrections and scalar-profile variations are allowed.
The beta branch is forced when m*nu is not an integer for m=1,2,3.
Additional homogeneous beta data at those resonances are outside the result.

For a!=0 normalize curvature amplitude to1. X28 reduces the generic
case z=b/a not in{0,nu} to seven polynomials with the sole saturation
x*w*(w-1), x=nu^2,w=z/nu. **That ideal is the unit ideal over Q.**
`certificate.md` gives a complete proof using exact first resultants,
small rational Toeplitz-kernel identities certifying the degrees of three
second resultants, and degree-preserving modular coprimality. The
independent `audit_resultant_certificate.py` recomputes the first
resultants by Sylvester/Bareiss, all bound/kernel identities, and 5,713
deterministic scalar determinant values certifying the modular second
resultants; its explicit modular Bezout identity is1. All checks pass
in `runs/audit_resultant_certificate.json` and `.txt`.

X28's written proofs `circular_exceptional.md` and `audit_z0.md` cover
z=nu and z=0 for real nu!=0 without the generic divisions. If a=0,
the independent torsion-only theorem below covers b!=0. Eta's sign is
gauge. These cases exhaust every nonzero real mode2 curvature/torsion
pair, proving the main theorem.

By the highest-mode lemma below, the same exclusion holds when the
first variation has finite Fourier support |m|<=2 and its mode2 pair
is nonzero. Infinite Fourier tails, higher top modes, asymmetric bases,
eta=0 or nu=0, and other |eta| are not excluded. This is a finite formal
obstruction; no universal field nonexistence or convergence claim follows.

## A. Pure torsion first variation, eta=+/-1

**Proved.** In the unit circular, stellarator-symmetric base with B0=1,
psi=r^2/2, sigma0=0, eta=+/-1 and real nu!=0, no nonzero pure mode2
torsion first variation with zero curvature first variation extends the
formal P5 equations to second order in amplitude on the phi-independent
particular beta branch through radial degree3. Arbitrary second-order
axis corrections and scalar-profile variations are allowed.

The beta branch is forced if m*nu is not an integer for m=1,2,3; additional
resonant homogeneous beta coefficients are outside the assertion.

Complete proof: `scope_torsion_theorem.md`. It solves every first-order
datum rationally, then displays two incompatible augmented minors of
degrees5 and6 in nu^2. An explicit degree-preserving mod101 Bezout identity
proves their characteristic-zero coprimality. `scope_torsion_audit.py`
independently verifies all first equations, all quadratic entries, the
two determinants and that identity. No floating-point evidence is used.

## B. Gauge, finite Fourier support, and moving resonances

**Proved elementary scope lemmas.** Eta's sign is removed by shifting
theta by pi. Its magnitude fixes physical first-section elongation at
the normalized circular axis, so this does not extend eta=1 to all eta.
At an axisymmetric base, a first variation of Fourier support |m|<=n
contributes to the quadratic mode2n only through its top mode n. Thus
a pure-mode exclusion extends to such finite-band variations if the
top curvature/torsion pair is nonzero and satisfies the same symmetry
and beta hypotheses. No statement about arbitrary infinite Fourier
tails is implied.

For a continuous parameter family whose nonresonant parameter values
are dense, periodic homogeneous beta coefficients vanish by continuity;
this can force the particular branch even at a resonant base value.
Families pinned to a resonance require separate analysis.

Complete proofs and qualifications: `scope_audit.md`.

## A2. Pure torsion first variation, every nonzero eta

**Proved over Q.** The pure-torsion theorem in Section A holds for every
real eta*nu!=0, with the same unit circular base, stellarator symmetry,
mode2, and particular-beta hypotheses. Arbitrary second-order geometry
and scalar-profile corrections remain allowed. In normalized variables
x=nu²,y=eta⁴ the retained necessary system has no complex zero with xy!=0.

Every first-order scalar datum is uniquely rational in x,y with no
additional denominator stratum. Four augmented minors of the six
quadratic equations give three exact rational resultants in y. After
removing their common boundary factor y^18*(y-1)^4, a degree-preserving
mod101 Bezout identity proves that their quotients are coprime over Q.
Thus a possible zero must have y=1; two specialized minors there are
also coprime by a separate degree-preserving identity. The complete
proof and exact coefficient records are `scope_torsion_global_theorem.md`
and `runs/scope_torsion_global_certificate.json`.

The finite Fourier-support extension applies when the top mode is2 and
its curvature coefficient is zero while its torsion coefficient is nonzero.
The nonzero-first-curvature charts for other eta remain separate questions.

The independent `audit_torsion_global.py` replay passes in0.472s: it
reconstructs all source substitutions, selected augmented minors, and
exact Sylvester/Bareiss resultants, and checks both Bezout certificates.
Full audit: `audit_torsion_global.md`.

## A3. Pure torsion first variation, modes3 and4, every nonzero eta

**Proved over Q, independently audited.** Section A2's pure-torsion
obstruction holds also for each leading mode n=3 and n=4, with the same
unit circular base, stellarator symmetry, eta*nu!=0 and particular-beta
hypotheses. The first curvature variation is zero and the first torsion
variation is a nonzero multiple of cos(n phi). Arbitrary second-order
geometry and profile corrections remain allowed. The highest-mode lemma
extends each exclusion to finite first Fourier support with that top
mode and pure-torsion top coefficient.

Complete proof: `resume_modes_torsion_theorem.md`. Each mode has a global
rational scalar reconstruction with only xy denominators; four augmented
minors and three exact rational resultants force y=1, which two coprime
specialized minors exclude. Degree-preserving Bezout identities modulo1009
certify both characteristic-zero conclusions. Independent source-to-Bareiss
audits pass for both modes. This does not exclude their nonzero-curvature
charts, asymmetric bases, or extra resonant beta data.

## C. Exact all-eta rescaling and linear exceptional sets

The invertible real rescaling for eta*nu!=0 uses

    y=eta^4>0, x=nu^2>0, w=eta^2*z/nu,
    P=eta^2*p, b2*=eta^2*c2*, b3*=eta^3*c3*, b4*=eta^4*c4*,
    iota2=eta^2*nu*J, I4=nu*K, P2=eta^4*Q, t2=nu*T/eta^2.

With U=eta*u,V=eta*v and binormal component Ytilde=eta^2*Y,
the scalar product is diag(1,1/y,1) and the coordinate Jacobian is
unchanged. The terminal residual at physical level n is transformed by
the nonzero coefficient factor eta^(-n-1). Complete derivation:
`audit_normalized.md` and `scope_audit.md`.

The first-variation system is exactly generated in `eta_generate.py`
and normalized in `scope_normalize_raw.py`. All eta=-1 coefficients
match X28 exactly (`eta_validate.py`), and the independent direct scaled
recurrence agrees symbolically through level4 (all17 first-variation and
all34 eta=-1 retained quadratic coefficients). No sampling of eta
is substituted for symbolic identities.

On x*y!=0, the order2 block in (c20,c2c) is invertible except w=2y-1;
the order3 block in (c31,c33,J,K) is invertible except w=2y-2. The five
maximal minors of the order4 block in (c40,c42,c44,Q) vanish together
exactly at (y,w)=(3,2). These are exact determinant identities in
`normalized_pivots.py`, with the full matrices and factorizations in
`runs/normalized_pivots.json`. This is a classification of these linear
block ranks, not a solution of the nonlinear compatibility equations.

## D. The new high-profile rank-drop case is excluded

**Proved.** On the same stellarator-symmetric, pure-mode2, particular-beta
branch, the case y=eta^4=3,w=eta^2*z/nu=2 admits no quadratic extension
for any real nu!=0. The order4 block has rank3; its two remaining
conditions give a degree12 polynomial in x=nu^2. Exactly two roots are
positive. The first three quadratic equations have an augmented minor
coprime to that branch polynomial, so both real branches are obstructed.
The free high-profile direction cannot enter those three lower equations.

Complete proof and exact certificate: `scope_rankdrop_theorem.md`,
`scope_rankdrop_quadratic.py`, and `runs/scope_rankdrop_quadratic.json`.

## Pending central questions

The all-eta quadratic system and its real zero set remain undecided.
Nonzero-curvature modes3/4, general higher modes, asymmetric bases, and
constant-rational-profile resonant beta alternatives remain open.

## E. The order2 exceptional divisor is excluded for every eta

**Proved over Q, independently audited.** On the same unit circular,
stellarator-symmetric, nonzero-curvature mode2, particular-beta branch,
the entire divisor w=2y-1 is obstructed at quadratic order for every
real eta*nu!=0. The exported eight-polynomial ideal is the unit ideal
over Q with its sole guard xy!=0; no additional parameter is excluded.

Four augmented minors and their exact pressure resultants give necessary
bivariate polynomials. Three subsequent Sylvester determinants have
degrees2061,2230,2174 proved by rational Toeplitz kernels, with the first
divisible by x^597. Degree-preserving modular gcd plus an exactly known
common factor forces x=8/3. At that value the first two bivariate
polynomials have gcd y, contradicting the original guard. The pressure
leading factor5y-2 is retained throughout, including its zero set.

Complete proof: `cert_exception1_proof.md`. The independent
`audit_exception1_certificate.py` replay passes in9.829s, including
source minors, exact first Sylvester/Bareiss resultants, all high/low
kernel identities,6,468 deterministic modular determinant evaluations,
and the exact boundary and Bezout checks. The certificate is
`runs/audit_exception1_certificate.json`, verified=true; the report is
`audit_exception1_certificate.md`.

## F. The additional high-profile pivot line is excluded

**Proved over Q, independently audited.** The chart w=y-1,
xy(y-1)(y-3)!=0 has no complex coefficient point under the same unit
circular, stellarator-symmetric, nonzero-curvature mode2, particular-beta
hypotheses. Pressure pseudo-division uses only its guarded leading
coefficient -32xy^5(y-1). Four augmented minors yield bivariate
eliminants. Three resultant degrees and one needed valuation are proved
by exact support bounds and rational Toeplitz kernels; a
degree-preserving modular Bezout identity proves their coprimality.

Complete proof: `scope_pivotchart_certificate.md`. The independent
`audit_pivotchart_certificate.py` replay passes in1.879s, checking every
source-row, minor and eliminant identity; all allowed factors; both full
kernel products;2,851 deterministic modular determinant values; and
the explicit Bezout identity. Its JSON records verified=true.

For real eta*nu!=0, the whole line w=y-1 is therefore excluded: y=1
belongs to the eta=+/-1 main theorem, and y=3 is Section D's rank-drop
case. Arbitrary second-order geometry and scalar-profile corrections
remain allowed. This still does not decide the remaining generic charts.

## G. The order3 exceptional divisor is excluded for every eta

**Proved over Q, independently audited.** The entire divisor w=2y-2
is obstructed on xy!=0 in the same circular, stellarator-symmetric,
pure-mode2, particular-beta model. No pressure or high-profile pivot
is excluded. The ideal `runs/scope_exception2_system.ms` is (1) over Q.

Complete proof: `resume_d2_proof.md`. Four augmented minors and one
additional geometry-pair resultant retain the profile-pivot zero set.
Only one univariate projection needs degree preservation to bound the
rational gcd by the modular gcd. Exact Toeplitz kernels certify that
projection; the common degree5 factor is known exactly, and its two
boundary alternatives force the prohibited y=0. The y=1 chart has its
own independent certificate. The independent `resume_d2_audit.py` passed
in14.37s, including9,328 deterministic Sylvester evaluations and all
source, kernel, Bezout and boundary identities.

## H. Complete families with nonconstant transform force the beta branch

**Proved.** For complete formal radial series with doubly periodic
angle coefficients, nonconstant iota(r) eliminates all nonconstant
periodic homogeneous beta data, even if iota(0) is rational. The same
holds for formal two-parameter families with iota depending on either
parameter, and for constant irrational transform. The proof takes the
Fourier coefficient of the homogeneous magnetic differential equation:
[k+m*iota]h_mk=0 in an integral domain. Only a constant rational profile
can support the extra resonant data. The mean is a flux gauge.

Complete proof and smooth/finite-truncation distinctions:
`resume_modes_scope.md`. This supplies the particular-beta hypothesis
when the finite obstruction is applied to such complete families. It
does not remove resonant freedoms from a standalone P5 truncation.

## I. The generic geometry-pivot zero set Z=0 is excluded

**Proved over Q, independently audited.** In the nonzero-curvature
mode2 chart with x*y*D1*D2*D3!=0, the entire set

    Z=x(y-1)(3y-2w)-y=0

has no quadratic coefficient extension. The equivalent source ideal
`runs/scope_z0_system.ms` is (1) over Q with exactly its original guard
x*y*(y-1)*G1*G2*G3. This is an all-complex algebraic exclusion under the
same circular, stellarator-symmetric, particular-beta P5 hypotheses.

Complete proof: `resume_z0cert_proof.md`. Six augmented minors (including
one omitting the possibly zero first row) give exact pressure resultants.
An invertible coordinate change and two affine centers reduce the required
determinant certificates to four small rational kernels. One projection
quotient has preserved degree2831; its modular Bezout identity with four
raw companions proves Q coprimality. Exact y=3 and y=-2 boundary identities
exclude the two factors that are not already source guards.

The complete independent `resume_z0cert_audit.py` passes in43.46s, checking
all source/transform/kernel identities,19,326 deterministic modular
Sylvester determinants and both rational boundary Bezout identities.
The earlier incorrect msolve modular unit reports are not proof inputs.
The remaining generic Z!=0 coefficient system is still undecided.

## J. The pressure-degree-drop subchart E=L=0 is excluded

**Proved over Q, independently audited.** Under the same finite formal P5,
stellarator-symmetric mode2 and particular-beta hypotheses, put
E=y-1-3w and specialize w=(y-1)/3. Within the original generic-h guard
g0=x*y*(y-1)*(5y-2)*[x*(y-1)*(7y+2)-3y]!=0, the entire locus L=0
has no quadratic extension. Here L is the explicitly written polynomial
in `resume_generic_E0_l0_proof.md`; it is the remaining factor of the
quadratic pressure leading coefficient. The retained ideal has no complex
zero. No pressure or geometry leading coefficient is silently inverted.

Two homogeneous linear-pressure resultants, followed by exact quadratic
norm resultants in x, force y=1/3. Degree-preserving reduction and an explicit
mod1009 Bezout identity prove the rational coprimality used in that step.
At y=1/3, the sole guarded root x=13446/4367 fixes a rational pressure at
which two affine geometry equations have a nonzero determinant.

Complete proof: `resume_generic_E0_l0_proof.md`. The independent audit
`resume_generic_E0_l0_audit.py` checks all source identities, reconstructs
the resultants by quadratic norms, verifies the Bezout identity and
re-evaluates the boundary with rational Fraction arithmetic; PASS0.147s.
The remaining E=0,L!=0 chart is not covered by this lemma.

## K. The entire pressure-leading divisor E=0 is excluded

**Proved over Q, independently audited.** Under the same circular,
stellarator-symmetric mode2 and particular-beta finite P5 hypotheses,
the entire E=y-1-3w=0 portion of the generic-h chart has no complex
coefficient solution with its original guard g0!=0. Section J covers
L=0; the new certificate covers L!=0 without any additional hypothesis.

Complete proof: `resume_generic_E0_main_proof.md`. Eight necessary4-by4
module minors include three omitting the first two rows. For one exact
Sylvester resultant, support bounds and two small rational kernels prove
divisibility by y^238*(y-1)^69*(3y-1)^3. Its quotient has degree1196,
preserved modulo32003, and is coprime to one companion projection by an
explicit modular Bezout identity. On the remaining y=1/3 boundary the
eight specialized minors have exact gcd x, which violates the original
guard. No scalar-profile or pressure rank loss is discarded.

Independent `resume_generic_E0_main_audit.py` passes in2.89s, rebuilding
the exact source/module identities, all eight signed determinants,
rational kernel transitions,4192 fixed-size Sylvester determinant
evaluations, the modular identity and a Fraction-checked rational
boundary identity. This combines with Section J to close E=0 entirely.
The generic E!=0 coefficient system remains undecided.
