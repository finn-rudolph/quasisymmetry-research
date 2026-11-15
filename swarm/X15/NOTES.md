# X15 working memory

Status: FINISHED (2026-11-15), mission outcome (c) with a finite-tail branch.
All runs and delegated subtasks have ended. See result.md for the handoff.

Main outcome: an exact nonlinear local rigidity theorem on an explicitly
rank-certified open subset of symmetric U jets, not all symmetric U data.
An exact-Q stage10 branch with magnetic asymmetry exists in the highest
degrees, has S_u(0)=0, and is excluded at stage11 by -20160*t. No germ or
toroidal solution was found. The exceptional symmetric determinantal set
remains open. No further promising bounded computation was identified.

Read protocol,
SEARCH_INSTRUCTIONS, mission, vacuum_U_background, M16 result/seeds/calibration,
M18 theorem, X12 result and relevant referee/report passages in the prescribed
order. All writes stay in X15; parent alone performs swarm/sw sync.

Objective: decide local branches from symmetric vacuum witness jets on U,
distinguishing actual low-order nonsymmetry from unconstrained high-order
finite-jet tails. System: harmonic chi, div u=0, [u,grad chi]=0, u.grad chi=1.

Work allocation (completed):
- Parent: exact finite-field linearized ranks at rational symmetric seeds;
  inspect projections to strain and lower jets before attempting nonlinear
  Lyapunov–Schmidt. Use rational certificates wherever feasible.
- Subagent symmetric_geometry: analytic symmetric family parametrization and
  finite-jet dimension (file symmetric_geometry.md).
- Subagent linear_modes: infinite-order linearization, Fourier modes, relation
  to the frame-symmetry equation div v=0, (sym grad v)B=0 (linear_modes.md).
- Only one heavy Python job at a time; all Python through swarm/sw run X15.

Evidence caveats: M16's symmetric rank 12–13 is numerical. Mod-p rank alone
does not prove a rational upper bound. Sym_9 (jets of symmetric germs) must
not be conflated with low-order symmetry: top-level kernel and transfer
kernel directions may give exact nonsymmetric finite jets without any germ.
The generic local theorem is now proved; universal exceptional-data rigidity
is not claimed.

## Round 1: exact ranks and a nonlinear manifold (not yet fully audited)

`ranks.py`, `runs/ranks_{generic,simple,affine}_32003.*` and
`runs/ranks_generic_32009.*`: exact prime-field ranks. All runs finished.
At the generic axisymmetric seed, simple chi=phi+z^2-R^2/2 at (R,z)=(1,1),
and affine translation seed chi=z+x+2y+(x^2-y^2)/2 at 0:
stage 9,10,11 tangent dimensions 41,44,47; projected stage <=L-2 dimensions
agree with symmetric jets (2d+6 for d>=2); base strain variation zero from
stage9. At stage8 the base strain has dimension2. G,W nonzero at all seeds.

Potential proof: Sym_{L-2} has dimension2L+2. Extend symmetrically to L;
add an arbitrary element of the levelL-1 transfer kernel (dim7 at a
symmetric U seed), correct levelL and add its symbol kernel (dimL+5).
Since products of two varied levels exceed stageL, this is an EXACT
submanifold of Z_L of dimension3L+14, with symmetric low projection.
At the sampled seeds this equals the modular nullity; a nonzero modular
minor + this characteristic-zero upper bound gives exact Q rank. IFT then
shows this family fills a neighborhood in Z_L. Independent proof audits
delegated to symmetric_geometry and tail_audit. No universal conclusion
on exceptional symmetric data yet.

Literal mission case(a) needs correction: pi9(Z10) near these seeds has
dimension29, whereas Sym9 has24; five highest-degree directions can break
literal finite-jet symmetry with zero low strain. This is not a germ or
the nonsymmetric branch sought by the swarm. Need state this explicitly.

## Round 2: proof and independent rank certificates complete

`theorem.md` proves: if rank J_L=n_L-(3L+14), all nearby stageL zeros have
symmetric projection through L-2. This gives smooth and formal germ rigidity
by shifting the base point. `symmetric_geometry.md` and `tail_geometry.md`
independently audit the exact affine family and IFT step. `certify_ranks.py`
uses independent factorial assembly; all18 certificates (three seeds,
stages9-11, two primes) passed and save explicit nonzero minor determinants
and row/column indices in `runs/rank_certificates.json`. The geometric upper
bound makes these exact Q ranks, not merely modular evidence. All root runs
finished. Theorem synced as LEMMA.

Stage10 D Phi6 has exact rank12, normal dimension17, kernel5 (highest tails).
Stage11 D Phi7 has rank13. Literal finite-jet exclusion is false universally;
its five tail directions are eliminated one stage later near certified
seeds. No nonzero-base-strain branch exists in these neighborhoods.

`linear_modes.md` supplies exact strain/mode PDE reductions. Remaining
near-symmetric problem is the explicit proper determinantal set Exc9 where
all553-minors vanish. Need not solve nonlinear reduction at regular seeds.

## Round 3: explicit tail, finite scan, final audit

`tail_example.py` and `tail_example.md` construct an exact rational affine
amplitude curve at stage10. All equation coefficients in amplitude vanish
exactly; independent sparse Cartesian differentiation agrees with the
factorial assembly. G=-2,W=-24,S0=0. The low Hessian forces any magnetic
Killing field to be the old translation, and a retained coefficient -9
breaks it when t!=0. Phi7[y^6z]=-20160*t excludes every stage11 extension
for t!=0, without a bound on new coefficients. Final updated script rerun
passed, including the magnetic-symmetry diagnostic.

`scan_symmetric.py`:64 rational quadratic-axisymmetric seeds, 60 on U,
all rank553 mod32003; four have G=0 and are outside U. This finite sample
finds no exceptional point; it cannot exclude the exceptional set.

`linear_modes.md` LM1-7: exact linearization into V(B), harmonic contraction,
all-frequency mode PDEs, invariant-mode uniqueness, and first-nonzero-strain
criterion. Bounded affine-family analytic attempt reduces V(x,-y,1) to two
explicit scalar third-order equations. Their full local classification is
unproved; Fourier-only checks would miss generalized/local modes. No large
symbolic elimination was launched, and no all-data rigidity is inferred.

`audit.py` passed:18 exact rank certificates, tail obstruction/magnetic
diagnostic, scan counts, valid JSON and file-size limits. Output
`runs/final_audit.json`. Final write/sync includes result.md. No active jobs.
