# X20: pressure exceptions to near-symmetry rigidity

Evidence: written local analytic/formal proofs and exact arithmetic, with
the type of arithmetic stated separately below. The setting is the full
M19 one-system, retaining both free profiles C(p),D(p), and X18's hypotheses

    dp(0)!=0, C(0)!=0, G(0)!=0, dF(0) wedge dG(0)!=0,
    F=|B|^2, G=B(F).

No nonsymmetric nonlinear equilibrium or compact nested torus is asserted.
In particular the axisymmetric example below has hyperboloidal pressure
surfaces. Finite jets are not fields.

## 1. The MHS strain reduction and exact lifting theorem

**Theorem 1 (analytic and formal).** At a symmetric MHS equilibrium with
nonvanishing Killing generator K and C!=0, normalize the pressure witness
by

    a_p/a=(C_p-D)/C, k=u/a(p), dpsi/dp=1/a(p).

Then k=K after fixing its constant normalization, and every solution of

    div v=0, (sym grad v)B=0                         (V)

is the normalized-witness variation of a solution of the FULL linearized
MHS one-system. The profiles P(psi)=p and I(psi)=B.K may be held fixed.
The quotient of full linearized germs by symmetric tangents is V(B)
modulo the Euclidean Killing algebra. For a nonzero Lie_K eigenvalue
lambda the lift is explicitly

    delta psi=-v(psi)/lambda, delta B=-[v,B]/lambda.

**Proof.** Complete proof in `strain_reduction.md`, Theorem 1 and
Corollary 2. The normalization gives S_k B=0. The identity
curl[v,B]=[v,curl B] holds on (V), by Lie differentiation of B's one-form
and the volume form. Integrating K(delta psi)=-v(psi), the linearized
cross/dot equations determine delta B. Their remaining curl residual
is cK, with Kc=0. A scalar elliptic linearized quotient Grad-Shafranov
equation removes c; analytic Cauchy-Kowalevski or formal recursion provides
its local solution. No Fourier completeness or periodicity assumption
is used. The proof includes every divergence and commutator equation.

The vacuum harmonic-contraction identity acquires current terms for
MHS. Therefore this theorem does not claim the vacuum finite-type bound
of order nine. A conditional exact two-scalar reduction, with its extra
determinant hypothesis stated, is also given in `strain_reduction.md`.

## 2. The exceptional set contains axisymmetric pressure equilibria

**Theorem 2.** On a patch R>0,z<0,t=sqrt(4z^2-2R^2)>0, let

    B_R=2z/(Rt), B_phi=1/R, B_z=1/t,
    p=3/2-3/(2t^2), C(p)=6(1-2p/3)^(3/2), D(p)=0.

This is an exact analytic axisymmetric solution of the one-system.
At the Cartesian base (2,0,-3/2), it satisfies all of X18's hypotheses.
It admits an analytic nonsymmetric linearized mode with nonzero base
normalized strain. Consequently X18's sufficient rank criterion fails
at EVERY stage L>=6 at this equilibrium.

**Proof.** Put K=partial_phi and psi=t/2. Direct differentiation gives

    div B=0, curl B=-(6/t^3)K,
    B cross K=grad psi, B.K=1, dp=(6/t^3)dpsi.

These are the full symmetric normalized equations, hence the original
one-system. In particular J.B=-6/t^3!=0: the excluded zero-parallel-current
class is not being pursued. At the specified base,

    B=(-3/2,1/2,1), dp=(-12,0,-18), C=6,
    G=3/4, grad F cross grad G=(0,-40,0).

Let q_R=-4z/(Rt),q_z=4/t,q(base)=0; the one-form is closed and analytic.
The vector

    v=R e_R+R q e_phi-2z e_z

has divergence zero and strain

    S_v=[[1,-2z/t,0],[-2z/t,1,2R/t],[0,2R/t,-2]],

which annihilates B. It is non-Killing because its RR entry is 1.
Theorem 1 supplies the full analytic linearized mode. X18's embedded
family N_L already contributes dimension 5L+13 to the kernel; all its
tangents have zero normalized base strain. This mode is independent,
so dim ker J_L>=5L+14 at every stage. The complete calculations and
an independent audit are in `pressure_exception.md` and Section 6 of
`strain_reduction.md`. QED.

Euclidean motions of the center/axis and field amplitude give an
embedded six-parameter family of these exceptions. This is a subset of
the exceptional set, not its classification.

**Theorem 3 (invariant spectrum, exact over Q(h)).** For this B, every
rotation-invariant member of V(B) is a constant linear combination of
the axial translation, axial rotation and the mode in Theorem 2.

**Proof.** Section 8 of `pressure_exception.md` reduces the equations
to two explicit second-order scalar operators on f=v_R/R. Their
prolongations through order five form a 20-by-20 matrix. Exact rational-
function elimination gives f_R=f_z=0. Its supporting 19-by-19 minor,
after R=1,z=h, is

    14495514624 h^33(2h^2-1)^3(4h^2+1)^3
      (144h^4-128h^2+31),

nonzero everywhere in the real domain h^2>1/2. Integrating the
remaining first derivatives gives precisely the three fields. The
specified matrix, full echelon form, proof and exact reproducer
`invariant_pressure_modes.py --symbolic` are retained. This theorem
does not impose a universal spectrum on non-invariant modes. QED.

## 3. Exact translation exceptions with nonzero pressure

**Theorem 4.** Let w=H+iT near x+iy=0 be the analytic inverse of

    x+iy=integral_(1+i)^w exp(-(tau^2-(1+i)^2)/2) d tau,
    qh=dw/d(x+iy), s=1-T, I=1+mu s.

For every real mu!=0,-1/5, the fields

    B=(Re qh,-Im qh,I), p=(1-I^2)/2,
    C(p)=mu(2p-1), D(p)=mu

are exact symmetric pressure equilibria satisfying X18's hypotheses at
zero. They carry an analytic all-order nonsymmetric linearized mode,
and every X18 rank criterion fails there.

**Proof.** The full proof is `translation_pressure.md`. The normalized
generator is K=partial_z. The invariant strain solution

    v_x+i v_y=-i conjugate(w)/(2qh),
    v_z=1-log(1+mu s)/mu

satisfies div v=0,S_vB=0 by complex differentiation and I v_z'=-1.
Its base strain is [[0,-1/2,0],[-1/2,0,1/2],[0,1/2,0]]. Theorem 1
lifts it; an independent explicit lift via a scalar Poisson equation
is provided in that file. The exact guards are

    grad p=(0,mu,0), C=-mu, G=2,
    grad F cross grad G=(0,0,4+20mu).

Independence from T N_L and all-order failure follow as in Theorem 2.
The explicit construction tends to X17's Gaussian vacuum mode as mu
tends to zero, although the pressure normalization is singular at that
limit. QED.

`translation_mode.py` generates this analytic tangent with rational Taylor
recursions and checks every linear equation, independently by dual-number
differentiation and the Cartesian Jacobian, at L9-11 and two primes.

## 4. Exact rational finite-stage ranks

**Theorem 5.** At the rational base of Theorem 2 and at mu=1 in Theorem 4,
the ranks over Q are

| L | variables | rank J_L | kernel dimension | dim N_L |
|---|---:|---:|---:|---:|
|9|731|672|59|58|
|10|964|900|64|63|
|11|1242|1173|69|68|

**Proof.** Theorems 2 and 4 plus X18 give the characteristic-zero upper
bounds n_L-(5L+14). The script `exceptional_seeds.py` constructs exact
rational Taylor coefficients and verifies all background equations.
It supplies nonzero minors of precisely those sizes at both primes
32003 and 32009; the seed denominators are units at both primes.
A nonzero modular minor of the rational Jacobian is a rational lower
bound, proving equality. Row/column indices, determinant residues and
matrix hashes are saved in `runs/exceptional_ranks.json`. The analytic
upper bound, not a second sampled prime, is what proves equality.
An independent dual-number directional derivative agrees at each seed.
No floating-point rank decision is used. QED.

## 5. Pressure continuation of the older vacuum rotation example

Keeping spherical pressure surfaces psi=f(sqrt(R^2+z^2)) with f'!=0
forces P'=0 in axisymmetric GS: Delta_*psi=f'', so varying R at fixed
spherical radius in f''+II'+R^2P'=0 proves the assertion. This excludes
only fixed spherical geometry.

Allowing the surfaces to deform gives the exact continuation

    psi=-sqrt(R^2+z^2)-lambda R^4/8, I=1, P'=lambda,
    B_R=-z/(R rho), B_phi=1/R, B_z=1/rho+lambda R^2/2.

At (R,z)=(3/5,4/5) and lambda=+/-1,+/-2,+/-1/2,+/-4,
the exact Q rank at L9 is673, the regular X18 value. Proof: the
analytic GS identities give exact backgrounds; X18 supplies the matching
upper bound, and saved nonzero minors at32003/32009 supply the lower
bound (`pressure_scan.py`, `runs/pressure_scan.json`). Thus these eight
pressure equilibria have ambient neighborhoods of nonlinear rigidity.
This finite list neither excludes exceptions at other parameters nor
decides arbitrary pressure continuations of the vacuum exception.

## 6. Every transverse first variation is obstructed at order two

**Theorem 6 (exact over Q).** At either rational seed of Theorem 5,
no twice parameter-differentiable solution family of the full MHS
one-system can have a first derivative transverse to the symmetric
low-jet family N_10. Arbitrary symmetric first-order corrections are
allowed in this assertion.

**Proof.** Let E be the polynomially cleared stage10 equations
F E1,E2,E3,F Q; F0!=0 makes these equivalent to the original equations.
Let J=DE,H=D^2E, and choose e in ker J outside T N_10. Exact rational
row reductions give

    rank J=900,
    rank[J,H(e,T N_10)]=916,
    rank[J,H(e,T N_10),H(e,e)]=917.                 (6.1)

Thus H(e,e) is outside the span of J and every mixed term. Any first
variation is a e+t, with t in T N_10. Since N_10 consists of actual
zeros, H(t,t) lies in im J. If a!=0, projecting the second-order
equation modulo im J+H(e,T N_10) leaves a^2[H(e,e)]!=0, an
inconsistency. This proves the statement.

`q_arithmetic.py` and `q_mixed.py` independently assemble exact rational
Jacobians and mixed Hessians using FLINT rational arithmetic and direct
row reduction. Files `runs/q_mixed_translation_L10.json` and the rotation
counterpart retain ranks and audits; `q_obstruction.md` supplies the
complete computational proof and reproductions. Rational arrays are
checked against the independent modular second-order AD in `quadratic.py`
at both primes. No modular upper-rank inference enters (6.1). QED.

This theorem alone does NOT exclude a branch with purely symmetric
first derivative and a later nonsymmetric term. The corank-one division
argument needs an embedded persistent singular family of matching
dimension. The proved families and bounded higher-stage tests do not
close that gap; their exact final scope is `nonlinear_status.md`.

## 7. Full mode classifications at the two pressure seeds

**Theorem 7.** At both rational seeds in Theorem 5, every analytic or
formal member of V(B) is a Euclidean Killing field plus a constant
multiple of the displayed exceptional mode. The space has dimension
seven; its elements are determined by their first jet, and every formal
element converges. No invariance assumption on the mode is required.

**Proof.** Complete proof in `full_spectrum.md`. The stage9 rank equality
persists at nearby spatial centers: its nonzero minor is open, while
the translated analytic mode and N9 give the matching upper bound.
Thus each stage9 kernel is exactly T N9 plus that one mode. Projecting
to the low normalized-witness jet gives, for an arbitrary v in V(B),

    S_v=alpha(x) S_*,  partial_j S_v=alpha(x) partial_j S_*.

The same alpha appears because both are projections of a single jet
decomposition. A nonzero component of S_* recovers alpha analytically;
differentiating the first equality and using the second proves it is
constant. The remainder is Killing. Analytic minor identities can also
be evaluated on formally translated jets, proving the formal statement.
Normalization under pressure recentering multiplies both strain and its
derivative by one nonzero spatially constant factor and adds a Killing
variation, so the comparison is legitimate. QED.

For rotation the complete complex Lie_K spectrum is 0 with multiplicity
3 and +/-i with multiplicity2 each, all semisimple. For translation it
has only eigenvalue0, two Jordan blocks of size2 and three of size1.
These describe witness variations; their lifts need not be periodic in
the Killing coordinate. This resolves finite determination and the full
spectrum at these examples, without asserting a uniform finite-type
theorem or classification at every symmetric pressure equilibrium.

## 8. Final evidence audit and remaining questions

`final_audit.py` replayed all28 saved nonzero rank minors, including
their matrix hashes and exact seed guards; all passed. Both independent
exact-Q second-order calculations audited EVERY Jacobian, normalized
strain and Hessian column against modular AD at both primes. Every
Python source compiles, every JSON artifact parses, and each file is
below2MB. The modular helper's reduced integer coefficient sums remain
below2^53 and its integer products below2^63 at the largest stage16;
the use of an exact-representable floating accumulator in an imported
convolution helper does not make these numerical rank decisions.

The all-order exceptional set is nonempty even for axisymmetry and
nonzero pressure; the full linearized spectra at the two exhibited seeds
and their transverse quadratic obstruction are settled. The full
exceptional-profile classification, uniform MHS finite type, nonlinear
higher-contact rigidity at these seeds, and the global nested-torus
problem remain open. No FOUND is claimed.
