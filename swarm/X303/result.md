# X303 · Companion 27, independent exponential example

**Proved** the second existential of [IndependentClockDimension_witness](../../lean-pressure/QS/Statements/IndependentClockDimension_witness.lean) in [QS.IndependentExample.witness](../../lean-pressure/QS/Proofs/IndependentExample.lean). It has no new or inherited open dependencies. No GAP, no proposed statement changes and no frozen files edited.

**Assembly for ORCH.** X297 was still reserved and the first existential unavailable on both X303 and swarm at handoff. The combined proof remains the existing stub. Once the first lemma is available, import `QS.Proofs.IndependentExample` and the X297 module in `QS.Proofs.IndependentClockDimension_witness` and use `⟨first, QS.IndependentExample.witness⟩`. I checked this term against the frozen target with the first existential as a hypothesis.

## Argument

Take the English example with \(k=e^l\), \(\sigma=l\), \(g=1\), \(n=-1\) and all remaining profile coefficients zero. Solving Riccati gives \(2\tau=k^{-2}+k^2l^2\), analytic on the real line. The proof checks the signed equations for \((\cos(ml),-\sin(ml))\) and unit squared amplitude uniformly in the slot, following the negative-speed oscillator calculation in [19's witness](../../lean-pressure/QS/Proofs/PressureRows_witness.lean) at d137f36. The denominator of the reduced speed is one. The pair clock equals the arclength clock since \(|n|=1/g=1\). In particular \(D\xi=i\xi\) while \(x=-n\sigma=l\). The witness requires Riccati alone among the row equations.

[QS.IndependentExample.transcendental](../../lean-pressure/QS/Lib/IndependentExample.lean) proves both field assertions for **any** Laurent series satisfying \(Dx=1\), \(Dk=k\), \(D\xi=i\xi\) and \(k,\xi\ne0\). It implements the English linear independence argument entirely in the formal Laurent field. Each \(k^a\xi^b\) has eigenvalue \(a+ib\). Applying \(D-(a+ib)\) to a polynomial multiple lowers the degree in \(x\). Thus the terms of a relation over \(\mathbb C[x]\) belong to independent generalized eigenspaces and vanish separately. Since \(Dx=1\), \(x\) is transcendental over the algebraically closed constants. Combining these facts gives joint algebraic independence and both required transcendences over intermediate fields. This works at every real center. No generated data were needed.

## Verification

Internally checked at `2d2edc9f371c77bfcfa9af725957e9af4a4a42f1`. Both commands exited 0 with the shared lock and one thread.

```sh
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X303 lake build QS.Lib.IndependentExample QS.Proofs.IndependentExample QS.Tests.IndependentClockInterfaces
LEAN_NUM_THREADS=1 SW_MEM_GB=5 flock -x swarm/.state/pressure-slot-audit.lock swarm/sw lean-pressure X303 lake lean scratch/X303Audit.lean
```

The scratch module imported the two new modules and ran `#print axioms` on `QS.IndependentExample.transcendental`, `QS.IndependentExample.witness` and the conditional assembly above. Each reported only `propext`, `Classical.choice` and `Quot.sound`. Per the pressure guide the combined audit belongs to ORCH.

The sandbox mounted the worktree Git index read-only for `swarm/sw sync X303`, and the request to run the helper outside the sandbox failed. I committed the named files directly with the approved Git command and ran the sync helper to update lane state.
