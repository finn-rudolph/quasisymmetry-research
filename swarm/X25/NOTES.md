# X25 final memory

Status: **finished**. Read `result.md` for outcome and exact open scope;
`theorem.md` indexes all proofs. All computations and delegated tasks have
ended. No FOUND; no universal toroidal nonexistence claim. Writes only
X25, Python only `swarm/sw run X25`, git/bulletin only wrapper, no network
or package installation.

## Established

1. **Main new theorem:** for EVERY c>0, the exact compact-toroidal Solovev
   family psi=(R²−1)²+cR²z²,I=1,P'=−(8+2c) has only Killing6 globally
   single-valued analytic strain fields extending to its circular axis.
   All angular frequencies, no ansatz. Invariant axis theorem + exact
   degree7 polynomial/remainder certificates kill the one possible shear.
   Nonzero angular modes are axis-value determined; n=±1 Killing. Full
   unrestricted degree4 identities give resultants t⁴H18(t), t=−n²;
   H18(−n²) mod7=[2,6,4,4,4,4,6] excludes EVERY |n|≥2. Exact Q-polynomial
   proof and independent Sylvester/Bezout replay. `solovev_modes.md`,
   `toroidal_analysis.md`, `pressure_modes.md`, associated audits/scripts.
2. Formal parameter families with analytic spatial coefficients on a fixed
   common solid torus remain symmetric coefficientwise. Jointly analytic
   families remain axisymmetric, since compact pressure tori persist.
   This is not uniform finite-jet closeness for all c.
3. Concrete c=2 seed at(R,z)=(1,1/2): exact Q J9 rank673/nullity58;
   two-prime minors plus X18 real upper bound. G20,cross−560e_phi,dp≠0,C−12.
   Independent assembly agrees on all559215 matrix entries at each prime.
   Full finite-jet rigidity neighborhood, global axisymmetry for analytic
   toroidal perturbations; adjugate propagation excludes even local/formal
   V germs at ALL R>0 centers. `solovev_theorem.md`, `global_corollary.md`.
4. An open dense subset of psi=a(R²−R0²)²+cR²z², a,c,R0>0,I≠0 has a
   regular stage9 center. Actual compact nested tori proved, not inferred
   from jets.
5. General global corollary: regular finite-stage jet at one point gives
   one affine symmetry globally by analyticity; compact regular pressure
   surface in perturbed domain forces rotation. Correct jet topology and
   B-only sufficient orderL+1 stated. Pressure adjugate propagation proved.
6. General angular PDE criterion, periodic zero-mode lifting obstruction,
   nonzero-n axis-value determination (dimension≤2, n=±1 Killing), invariant
   elliptic-axis dimension≤3 and mixed-Hessian nonzero exclusion proved.

## Scope corrections and dead ends

- All finite rank criteria failing does NOT follow backward to an actual
  analytic MHS mode from the cited propagation theorem. Only the forward
  implication from an actual mode is proved.
- Integer Fourier modes classify global single-valued fields. Local germs
  may have nontrivial monodromy or fail to extend to the magnetic axis.
  Thus all-c GLOBAL Solovev result is distinct from c=2 LOCAL rigidity.
- No uniform general-pressure finite-type theorem was obtained.
- Early parity0/1 angular matrices restricted an ansatz that is not invariant
  under the full operator. Caught before any theorem; final certificates
  use parity=-1/all45 coefficients. Old outputs preserved as non-evidence.
- Slow expression-nullspace run was stopped; polynomial DomainMatrix
  replacement completed exact certificates. No conclusion from stopped run.
- Pure toroidal vacuum admits arbitrary invariant tori but has G=0;
  unqualified vacuum/no-tori wording requires its nontrivial-poloidal/U guard.

## Evidence and handoff

All math claims are written LEMMAs or exact Q/Q[c,lambda] identities, not
numerical CLAIMs. Independent audits rebuilt matrices, verified all saved
row identities, replayed ranks, and recomputed resultants as explicit
Sylvester determinants with gcd Bezout verification. Artifacts below2MB;
`final_audit.py` checks syntax, JSON and certificate summary consistency.

Open: unrestricted axisymmetric GS profiles with tori; local exceptional
Solovev germs at every parameter; local-to-global extension/monodromy;
all-rank-failure iff actual-mode; finite-jet neighborhood at every c;
far-from-symmetry QS existence. Further progress requires new structural
input or new profile elimination. Lane targets completed to the rigorously
stated scope; no pending computation or requested continuation.
