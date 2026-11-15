# X20 memory

Status: active, first round. All writes are restricted to X20; only the root
agent syncs. No network or package installation. Python uses `swarm/sw run X20`.

## Brief and completed reading

Read the swarm protocol, search instructions, mission, all listed X18 and
X17 proof/code files, X15 linear_modes, M19 result/theorem, and the X15/X17/X18
referee entries. Accepted input: X18's exact family N_L has dimension 5L+13
on dp C G !=0, dF wedge dG !=0. Matching rank implies nonlinear local rigidity.
All-order vacuum exceptions do not imply MHS exceptions or nonlinear branches.

## Current round and decisions

1. Root: build exact pressure continuation of rotational vacuum exception:
   psi=-sqrt(R^2+z^2)-lambda R^4/8, I=1, P'=lambda.
   It solves GS because Delta* rho=0 and Delta* R^4=8R^2.
   Thus B_R=-z/(R rho), B_phi=1/R, B_z=1/rho+lambda R^2/2,
   p=lambda(psi-psi0), C=lambda, D=0. Rational Taylor base (3/5,0,4/5).
   Plan exact modular rank certificates at nonzero lambda; these give local
   results only, never a classification from sampled ranks.
2. Delegated strain_reduction: normalized MHS witness and nonzero spectral
   modes, finite type / invariant-mode lifting. Own file strain_reduction.md.
3. Delegated axisymmetric_exception: spherical-flux obstruction and pressure
   continuation; own file pressure_exception.md.
4. Delegated translation_pressure: exact invariant translation sector with
   pressure; own file translation_pressure.md.

## Preliminary findings (not yet posted as lemmas)

- Normalized k=u/a(p), a'/a=(C'-D)/C, has div k=0 and S_k B=0 even
  for nonvacuum solutions. At a symmetric seed k=K, its variation v therefore
  belongs to V(B)={div v=0,S_v B=0}. Exact nonzero-eigenmode lift under audit.
- Keeping spherical flux surfaces psi=f(rho) in axisymmetric GS forces
  P'=0, because f''+II'+R^2 P'=0 on an open angular interval. This excludes
  fixed geometry only; the root's pressure continuation deforms the surfaces.

No runs started, no numerical or exceptional-MHS claim made yet.
