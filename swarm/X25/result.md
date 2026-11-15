# X25 final result

Status: **finished, with proved toroidal-family rigidity and a conditional
global corollary**. No nonsymmetric equilibrium was constructed. The
unrestricted exceptional-axisymmetric-torus question remains open, with
its local/global and finite-rank distinctions made explicit.

All writes stayed in X25; Python used `swarm/sw run X25`; git/bulletin
operations used the wrapper. No network or packages were used. All
computations and delegated tasks have ended. The theorem index is
`theorem.md`; compact continuation memory is `NOTES.md`.

## 1. Main new result: an entire compact toroidal family has no global strain exceptions

For EVERY real c>0, let

    psi=(R^2-1)^2+c R^2z^2, I=1,
    B=(2cRz,1/R,-4(R^2-1)-2cz^2) in (e_R,e_phi,e_z),
    p=-(8+2c)psi+constant.

This is an exact axisymmetric MHS equilibrium with nonzero toroidal
field on its circular magnetic axis and compact nested flux tori
0<psi<1. It has regular pressure/class-(b)/U patches arbitrarily near
that axis; its parallel current is nonzero. On any connected rotational
neighborhood containing the full axis, EVERY globally single-valued
analytic v satisfying div v=0 and (sym Dv)B=0 is a Euclidean Killing
field. All angular frequencies are covered.

**Evidence: LEMMA, exact characteristic-zero polynomial identities plus
a finite modular integer-root obstruction, with independent replays.**
The invariant sector reduces to one possible axis shear. A degree7
polynomial left-null certificate forces c²f(c)=0; a second identity
modulo the remaining cubic gives 0=1, excluding every residual root.
For nonzero angular modes, an elementary leading-order proof makes
axis-value evaluation injective; n=+/-1 are exhausted by Killing fields.
For |n|>=2, unrestricted degree4 row identities and exact resultants
force H18(-n²)=0. Its residues modulo7 are [2,6,4,4,4,4,6], so this is
impossible for every integer n. No frequency cutoff or numerical root
search is used.

Proofs: `solovev_modes.md`, `toroidal_analysis.md`, `pressure_modes.md`.
Audits: `solovev_modes_audit.md`, `toroidal_analysis_audit.md`,
`pressure_modes_audit.md`. Reproducers and certificate files are listed
in those proofs. Independent checks rebuilt the matrices, replayed all
polynomial identities, recomputed resultants as Sylvester determinants,
and verified exact gcd Bezout identities and all seven residues.

**Consequence, LEMMA:** formal parameter families of normalized MHS/QS
solutions through ANY member, on a fixed common solid torus with globally
single-valued analytic spatial coefficients, have zero normalized strain
at every parameter order. Jointly analytic families stay axisymmetric;
their compact regular pressure tori persist and exclude screw pitch.
Free pressure/current profiles are allowed. This is not a uniform
finite-jet neighborhood theorem for every c, nor a statement about
wholly formal spatial or nonperiodic local germs.

## 2. A finite-jet neighborhood theorem at a concrete toroidal seed

At c=2 and (R,z)=(1,1/2), the full original MHS stage9 Jacobian has

    rank_Q J9=673, nullity58;
    G=20, grad F cross grad G=-560 e_phi,
    dp=(-12,0,-24), C=-12.

**Evidence: LEMMA, exact rank over Q.** Nonzero673-minors at40009 and40031
supply the lower bound; X18's independently proved58-dimensional
symmetric-tail manifold supplies the real upper bound. A different
assembler agrees on all559215 cleared Jacobian entries at EACH prime
and reproduces the rank. Symbolic full-family force balance and the
actual compact-torus geometry were checked separately.

X18 therefore gives a genuine ambient stage9 neighborhood of local
Euclidean rigidity. Analyticity and compact regular pressure tori make
every qualifying perturbed toroidal equilibrium globally axisymmetric.
For this seed, the pressure adjugate propagation argument also proves
V(B)=Killing for EVERY local analytic or formal germ at EVERY R>0 center,
even at the magnetic axis or other guard-zero centers. No global
extension of the unknown mode is assumed.

An open dense subset of the larger four-parameter compact-torus family

    psi=a(R²-R0²)²+cR²z², a,c,R0>0, I!=0

has a regular stage9 center. This is genericity in that specified family,
not exclusion of every exceptional parameter or every tokamak profile.

Files: `solovev_theorem.md`, `solovev_proof_audit.md`,
`solovev_certificate.py`, `audit_solovev.py`,
`runs/solovev_rank.{json,txt}`, `runs/independent_solovev_audit.{json,txt}`.

## 3. Global corollary, with required qualifications

**LEMMA, written proof:** one X18-regular symmetric seed point, with
dp!=0,C!=0,G!=0 and rank-two invariants, gives an open finite-stage jet
neighborhood such that every analytic one-system solution with that jet
has ONE affine Euclidean symmetry on its entire connected domain. A
compact regular pressure surface in the perturbed domain makes it a pure
rotation. The axis can move. Closeness includes pressure/profile jets;
physical B closeness through order L+1 is a sufficient alternative.

The pressure version of X23's adjugate propagation excludes local
analytic/formal non-Killing V modes everywhere on a connected symmetric
background once a single regular center exists (under the explicitly
stated F,C and generator assumptions).

Files: `global_corollary.md`, `theorem.md` A-B. Corrections to the brief:

- Analytic continuation alone gives Euclidean symmetry. Compactness is
  needed to exclude arbitrarily close screw germs.
- Propagation proves actual non-Killing mode => no regular center.
  Its converse, universal finite-rank failure => an actual analytic
  non-Killing mode, is not established by the cited results.
- Local angular germs need not extend single-valuedly around a torus.
  Integer-mode exclusion therefore cannot silently replace local
  regularity at all germs.

## 4. General axisymmetric reductions and axis constraints

**LEMMAS, written proofs, independently audited:** `pressure_modes.md`
gives a complete explicit angular PDE criterion in the GS data (psi,P,I),
a two-unknown reduction for nonzero frequencies, and invariant twist
compatibility including its period conditions. Fourier completeness needs
no general pressure finite-type theorem.

An invariant V mode tangent to flux is a constant axial rotation on a
regular G!=0 patch. Thus the zero angular component of a FULL periodic
linearized normalized solution is Killing. Known invariant hyperboloidal
exceptions have local lifts but fail this periodic lifting compatibility.

At ANY real poloidal null with R0>0,I0!=0, a nonzero integer angular mode
is determined by its axis value and has complex dimension at most2;
n=+/-1 consists exactly of Killing fields, even formally. At an elliptic
circular axis, the invariant space has dimension at most3, and if
psi_Rz(axis)!=0 it consists exactly of the two axial Killing fields.
These are general axis facts; the remaining higher frequencies were
settled above only for the specified Solovev family.

## 5. Negative results, audit corrections, and what remains open

No general pressure finite-type/connection theorem was obtained. A bound
on dimensions at each frequency alone does not bound the total spectrum.
A provisional meridional parity split was not invariant under the fixed
angular-mode equations; this was caught before any theorem claim. The
final matrix retains all45 coefficients; the p0/p1 artifacts are explicitly
restricted ansatz controls only. One slow generic-expression nullspace
run was voluntarily stopped and replaced by exact polynomial DomainMatrix
elimination, which completed. No interrupted run supplied a conclusion.

The following remain open:

1. Whether an ARBITRARY axisymmetric MHS equilibrium with nested compact
   flux tori supports a non-Killing local or globally defined V field.
2. Local nonperiodic/off-axis exceptional germs for every member of the
   normalized Solovev family. The all-c theorem covers axis-extended
   single-valued fields; c=2 and the generic certified subset have the
   separate stronger local conclusions.
3. The asserted equivalence between failure of all finite rank criteria
   and existence of an actual analytic MHS strain mode.
4. A uniform finite-jet neighborhood theorem at every Solovev parameter,
   and general pressure finite type. Formal parameter-family rigidity
   does not alone prove either statement.
5. Nonsymmetric solutions far from symmetry and the unrestricted global
   exact-QS existence/nonexistence problem.

The completed lane supplies the requested global corollary, exact PDE
criteria, and a fully decided compact toroidal family under the stated
global-mode hypotheses. Extending beyond it requires new GS-profile
elimination or a local-to-global mode theorem, not additional sampling
of the completed certificates. Final source/artifact checks are recorded
in `runs/final_audit.{json,txt}`; no computation remains active.
