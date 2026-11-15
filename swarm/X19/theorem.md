# X19 proved statements: rotational exceptions and directional rigidity

All fields and potentials below are local unless a full-angle domain is
explicitly specified. The normalized system is

    Delta chi=0, div u=0, [u,grad chi]=0, u.grad chi=1.

Put B=grad chi, F=B.B, G=B(F), and
U={G!=0, dF wedge dG!=0}. Stage L and N_L have the exact X15 conventions:
N_L is the manifold of stage-L solutions with symmetric projection through
L-2, of dimension3L+14. Finite jets are not fields.

## 1. A new axisymmetric exceptional family

**Theorem 1 (analytic hand proof).** For nonzero real C, k with k²=1/11,

    chi=C[phi+k asinh(z/R)], K=C^(-1)partial_phi

is an analytic symmetric background on U for R>0,z!=0. It has an explicit
analytic non-Killing member of V(B)={div v=0,S_v B=0}, which lifts to a
full linearized witness solution and has nonzero base strain. Consequently
every X15 rank criterion R_L fails, L>=6. This family is inequivalent to
X17's k²=1 family: the invariant |B|²|K|² is12/11 versus2.

Full formulas, U verification, lifting and proof are in
`axis_profiles.md`, Theorem A. Independent hand audit:
`axis_profiles_audit.md`. `profiles_resonance.py` additionally verifies all
identities by exact symbolic arithmetic; output `runs/profiles_resonance.json`.
This is an exception in the LINEARIZED equations at symmetric fields, not
an exact nonlinear nonsymmetric equilibrium.

**Theorem 2 (analytic/formal invariant classification).** Within the real
family chi=C[phi+k asinh(z/R)], Ck!=0, rotation-invariant V(B) consists of
the two axial Killing fields, with exactly three extra modes at k²=1,
exactly one at k²=1/11, and none at any other k.

Complete proof in `axis_profiles.md`, Theorem B; independent audit in
`axis_profiles_audit.md`. The proof verifies the transverse-Hessian
finite-type hypothesis, justifies a finite generalized dilation spectrum,
classifies its eigenvectors and excludes Jordan chains. No unjustified
Fourier completeness assumption is used. It does not classify arbitrary
axisymmetric harmonic profiles or non-invariant modes at general k.

## 2. Blow-up theorem and genuine nonlinear exclusion in normal cones

**Theorem 3 (written analytic geometry).** Under the precise incidence
hypotheses of `blowup_geometry.md`, Theorem B1, an analytic zero manifold
N of codimension q in the selected-row zero manifold has no additional
zeros approaching a covered projective normal direction. This excludes
arbitrarily high contact, and includes formal one-parameter arcs in each
covered cone. If every real projective direction is covered, it implies
an entire ambient neighborhood of rigidity.

The full proof is in that file; `blowup_audit.md` independently checks the
normal coordinates, analytic division, incidence dimension and formal
arc statement. The universal-direction hypothesis must not be omitted.

**Theorem 4 (exact Q plus geometry, at X17's seed).** Let s_L be the jet of
chi=phi+asinh(z/R), K=partial_phi at (x,y,z)=(3/5,0,4/5). Let e1,e2 be
the Legendre modes with (Y,Y')=(1,0),(0,1) at c=4/5, and e3 the logarithmic
mode, with the conventions in X17's `rotation_seed.py`. At L11 there are
open projective normal cones around each of

    [1:0:0], [0:1:0], [1:1:0], [1:0:1], [0:1:1],
    [1:1:1], [2:-3:5]

such that no stage11 solution outside N11 approaches s11 in any of these
cones. This includes curves whose first transverse coefficient occurs
at arbitrarily high parameter degree.

Proof: `blowup_geometry.md`, Lemma B2 constructs an embedded27-dimensional
family D11 in N11 preserving three independent excess kernel directions.
Its projectivization has dimension29. Exact rational elimination in
`directional.py` gives rankJ11=951, dimN11=47 and directional mixed rank20
at each listed direction. The six pure normal quadratic monomials remain
independent modulo J and the union of mixed terms, so the pure quadratic
column adds one rank for every nonzero direction. Theorem B1 applies
because47+2-20=29. All exact quotient matrices and directional ranks are
saved in `runs/directional_L11.json`. The audited geometric proof makes
this a nonlinear conclusion, not merely a tangent dimension count.

The same argument at L12 uses D12 dimension28, dimN12=50 and mixed rank22
in those seven directions. Stage10 mixed rank16 is insufficient for the
same construction. The logarithmic direction [0:0:1] and the
zero-base-strain direction [2/3:40/9:1] have lower ranks and are not
covered by these assertions.

## 3. Exact triple-kernel stratum

**Theorem 5 (written geometry plus exact Q).** For L=10,11,12, near s_L,
the locus inside N_L where the Jacobian has all three excess normal
kernel directions is precisely the explicitly constructed D_L. Its
dimension is L+16. Here excess means modulo T N_L; all claims are local
near s_L and use the selected-row normal bundle of rank three.

Proof: Lemma B2 constructs D_L with three modes. The derivative of the
normal Jacobian matrix along N_L is the STACK of the three mixed maps,
whose exact ranks are18,20,22 (common kernels26,27,28) at L10,11,12.
These equal dimN_L-dimD_L. The implicit-function argument in Lemma B3
then identifies the whole triple-kernel locus. Independent audit:
`blowup_audit.md`; exact data: `runs/directional_L10.json`, `_L11.json`,
`_L12.json`. Stacked ranks differ from the union-image ranks16,23,31.

## 4. An explicitly stronger global hypothesis

`secular_rigidity.md` proves that on a full angular cylinder, with
single-valued fields and potentials of constant angular monodromy, all
linearized witness variations at the k=1 seed are Killing. It also proves
formal-parameter and jointly analytic-parameter family rigidity under
those assumptions. The proof uses angular averaging, which is unavailable
on an unrestricted local angular patch. This is a separate theorem and
does not close the local-germ question posed in the mission.

## 5. Open step

No full neighborhood Z_L=N_L, no unrestricted nonsymmetric branch, and no
global compact toroidal solution is asserted here. The remaining normal
directions and their higher-order interaction with symmetric drift require
additional arguments. Exact computation identifies the extra tangential
direction in the pure-log case as helical pitch; investigation continues.
