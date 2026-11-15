# X15 working memory

Status: active, initial round (2026-11-15). No result yet. Read protocol,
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
