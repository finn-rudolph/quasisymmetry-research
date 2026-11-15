# Independent audit of the pressure reductions

Evidence: **written analytic audit and exact symbolic checks**. The originally
posted Lemma 2 in `pressure_reduction.md` was incorrect. The pressure subagent
has acknowledged the error and is replacing it. Its claimed nonexistence of an
invariant axial screw first continuation must not be used.

## 1. The error and its consequence

Write r=(x,y), J=[[0,-1],[1,0]], Omega=Jr, h=grad H, g=grad s=-Jh,
a=v_perp, Q=|h|², I=1+s, and R=-log I. Then

    a=(-T h+H g)/(2Q), grad R=-g/I,
    Splan h=g/2, h.Ja=H/2, grad Q=4Q² Ja.

For K_epsilon=e_z+epsilon Omega, screw invariance gives

    partial_z(delta v_perp)=Ja-(Da)Omega,
    partial_z(delta v_z)=-Omega.grad R.

If delta R denotes delta(v.K), then delta v_z=delta R-a.Omega. The
K-component of the differentiated strain equation consequently reduces to

    h.grad(delta R)+H=0,

not to `h.grad(delta R)+h.r+H=0`. In deriving this identity the terms
containing r.h cancel, including the contribution from
partial_z(delta v_z). The original argument omitted that contribution.
Hence

    delta R=1/(2Q)+F(s),

with no `-|r|²/2` term. The old extra term gives a nonzero strain residual;
`pressure_reduction_audit.py` explicitly computes it as

    (-I x/2, -I y/2, -(h.r)/2).

Because the physical expansion point has x=y=0, this error vanishes at the
base value but not as a spatial germ.

## 2. A corrected explicit first continuation

Choose F=0. At z=0 an explicit correction is

    delta v_perp=R Omega,
    delta v_z=1/(2Q)-a.Omega.

Extend it by the screw-invariance derivatives displayed above. Its planar
strain derivative is

    delta Splan=-(Omega⊗g+g⊗Omega)/(2I),

its cross components are `delta S_z,perp=-Splan Omega`, and
`delta S_zz=-(r.h)/I`. The geometric magnetic-field correction at z=0 is

    delta B_perp=I Omega, delta B_z=-r.g.

Substitution gives

    div(delta v)=0,
    (delta S_v)B0+S_v0(delta B)=0

exactly. The symbolic reproducer verifies all three strain components and
the divergence using an arbitrary antisymmetric part of Da; therefore it
does not accidentally impose an extra planar-vorticity restriction.

The required pressure-profile correction has derivative

    delta P'(s)=-2I(s).

Indeed screw invariance and harmonicity of H imply at z=0
`curl(delta B)=(0,0,2I+r.g)`. Differentiating force balance then gives

    delta((curl B)×B)=(-2I g, -I r.h).

This equals the gradient of the screw-invariant pressure perturbation
with `delta P'=-2I`. For I=1+s, one may take
`delta P=1-I²`, up to the harmless pressure additive constant. The sign
is fixed by the convention K=e_z+epsilon(-y,x,0).

Thus the corrected result is POSITIVE first-order persistence of the
invariant Gaussian mode under axial screw drift. It remains only a first
pair; no exact mode-preserving screw family or nonlinear nonsymmetric
solution is asserted.

## 3. Other portions of the reduction

The original scalar Saint-Venant identity
`Re(partial_zeta² E)=Delta(trace S)/8` has the correct factor. With the
correct delta R, its geometric trace-free term becomes
`E_delta=-conjugate(q) zeta/(2I)+i tau conjugate(q)/(2q)`. The first term
cancels the trace contribution, leaving only H tau'=0. Therefore the
subsequent old elimination/contradiction no longer applies.

Lemma 1's high-pressure-coefficient calculation is a separate invariant
ansatz statement and is not invalidated by this error. Its displayed
homogeneous Poisson solutions and residual are elementary polynomial
identities, and the final independent-monomial argument is valid under its
stated restrictions. It must retain those restrictions; neither that lemma
nor its finite symbolic checks exclude non-invariant mode corrections.

Artifacts: `pressure_reduction_audit.py`, `pressure_reduction_audit.txt`.
All exact symbolic tests pass for the corrected formulas and discriminate
the original erroneous term.
