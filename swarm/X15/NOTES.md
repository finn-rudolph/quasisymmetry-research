# X15 working memory

Status: active, round 2 (2026-11-15). Candidate local rigidity proof under audit. Read protocol,
SEARCH_INSTRUCTIONS, mission, vacuum_U_background, M16 result/seeds/calibration,
M18 theorem, X12 result and relevant referee/report passages in the prescribed
order. All writes stay in X15; parent alone performs swarm/sw sync.

Objective: decide local branches from symmetric vacuum witness jets on U,
distinguishing actual low-order nonsymmetry from unconstrained high-order
finite-jet tails. System: harmonic chi, div u=0, [u,grad chi]=0, u.grad chi=1.

Plan/current work:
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
No new lemma or obstruction is claimed yet.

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
