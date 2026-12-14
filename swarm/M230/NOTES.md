STATUS 15:26 | now: committing the current identity modules, then full check.sh | since last: exact field identity on U (laplacian_accel_field, 7225a2f); new ZeroMomentTraceCurl and ZeroMomentTraceCurrent: <beta, Delta B> exact on U and its derivative on the core, -d(V lambda)(v) - 3k<N,v>V lambda, all sorry-free | next: check.sh on the final commit, result.md

# M230 notes

## Result so far
`QS.ZeroMoment.trace_core` is proved: `trace_core := trace_identity H hη hlam l`
(`lean-pressure/QS/Proofs/ZeroMomentTrace.lean`). `#print axioms` gives only the three
standard axioms. GAP: none.

## Route (departs from X156's T, f = log|B| computation): work with B itself
- beta = D_B B = DB.B = grad(F/2 + p) exactly (force balance), so D beta is self-adjoint on U
  (`fieldAccel_eq_gradient`, `inner_fderiv_fieldAccel_symm`, ZeroMomentTraceField).
- zeta = <beta, B> = BF/2 is cubic (06), so D^2 zeta(x0) = 0 at every core point x0
  (`Setting.fderiv_fderiv_accel_field`, ZeroMomentTraceCore).
- Sum over the Frenet frame u in {T,N,L} of D^2 zeta(x0)(u,u) = 0 gives
  A + B + C = 0 with A = d(tr DB^2)(B) (third-order symmetry + tr D beta = tr DB^2 from div B = 0),
  B = d(sum_u |DB u|^2)(B) + 2 sum_u <DB DB u, DB u>, C = <beta, Delta B> = -V lambda
  (`fderiv_trace_param`).
- On the core: tr(DB^2) + |DB|^2 = 4E + 3w, sum <DB DB u, DB u> = -3wx, w' = 2wx, so 4E' = V lambda
  (`trace_identity`).

## Modules (all new, prefix ZeroMomentTrace)
- ZeroMomentTraceCalculus: traceCLM, curlCLM, frame forms, second-order product rule for <a,b>,
  third-order symmetry lemma. General.
- ZeroMomentTraceField: identities on U for beta = D_B B. General (no core).
- ZeroMomentTraceCore: the core-point lemmas and the summed identity.
- ZeroMomentTrace: values along the curve and the final theorem.
- ZeroMomentTraceCurl: curl_congr/add/smul, frame invariance of sum_u M(u,u), curl curl = -Laplacian
  for divergence-free fields. General.
- ZeroMomentTraceCurrent: B x beta = |B|^3 V; exact on U
  <beta, Delta B> = -|B|^3 V lambda - lambda^2 <beta,B> - lambda <beta,G> - <beta, curl G> with
  G = F^-1 B x grad p (`inner_fieldAccel_laplacianFrame`); on the core <beta,Delta B> + |B|^3 V lambda
  is flat to first order (`Setting.flat_accel_laplacianFrame`), so
  d<beta,Delta B>(v) = -d(V lambda)(v) - 3k<N,v> V lambda (`fderiv_inner_accel_laplacianFrame_param`).
  For the moment lanes (X156 (4)).

## Running commands
- build: `$TMPDIR/lb.sh QS.Proofs.ZeroMomentTrace` (wrapper of `swarm/sw lean-pressure M230 lake build`)
- check: `SW_CORES=8-11 SW_MEM_GB=4 SW_TIMEOUT=3600 swarm/sw lean-pressure M230 check.sh`
