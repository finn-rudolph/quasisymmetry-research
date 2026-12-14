STATUS 14:36 | now: done; result.md final | since last: tilt_constant proved (s constant once k, tau are; no rows); check.sh PASS at fb5fa8b | next: none (13 open only in movingInvariants, constantInvariants)
# M231 notes

## State

`QS.TransverseKernelRigidity.proof` (lean-pressure) is proved except for two named local `sorry` lemmas in
`QS/Proofs/RankTransverseOpen.lean`:

- `movingInvariants : MovingInvariants` — on an open arc with G > 0, DK ≠ 0, tilt law and the six rows,
  some subarc has r₀ = KX² + 1/K and Z₀ = KXp + T constant, or (DK)² = (K−r)²(αK+β).
  X157/transverse step 2, algebraic/poles/bounded/fast/linear.
- `constantInvariants : ConstantInvariants` — on an open arc with G > 0, Dk = 0, tilt law and rows, some
  subarc has T constant. X157/algebraic.md §Constant curvature.

Modules (all `lean-pressure/QS/Proofs/`):

| file | content |
|---|---|
| `RankTransverseLaw` | abstract periodic finish: `CubicLaw`, `LocalLaws`, `kder` (K-derivatives of (DK)²), `law_glue`, `gronwall_left/right`, `law_endpoints`, `exists_turning`, `deriv_eq_zero_of_laws`, `dense_alt` |
| `RankTransverseData` | smoothness of K, continuity/sign of G, `pD_T_of_G`, `zero_law` (G ≡ 0 arcs: (DK)² = 4CK − 4) |
| `RankTransverseSpec` | defs `MovingLaw`, `ConstantState` (weakest forms), `MovingInvariants`, `ConstantInvariants` (X157's forms) |
| `RankTransverseInvariant` | `deriv_X`, `deriv_K_eq`, `invariant_law` (bounded.md (3)), `movingLaw_of_invariants`, `constantState_of_invariants` |
| `RankTransverseTilt` | `gronwall_zero`, `tilt_constant` (periodic tilt constant once k, τ are), `tilt_of` |
| `RankTransverseMain` | `localLaws`, `torsion_deriv_zero`, `rigidity_of`, `rigidity_of_invariants` |
| `RankTransverseOpen` | the two named `sorry` lemmas |
| `TransverseKernelRigidity` | `proof := rigidity_of_invariants movingInvariants constantInvariants` |

## Checks

- `swarm/sw lean-pressure M231 check.sh` PASS (swarm/M231/check.txt). The first full run hit exit 137 on
  `PressureQuarticStagePvL`/`PuL` (another lane's modules) built in parallel; built alone they fit (23 s, 27 s).
- Replays (swarm/M231/replay/): X157/vcheck.py and X177/compare.py, outputs identical to the transcripts.

## For a fresh agent

Writing a new Python script into swarm/M231 was denied by the permission mode at 14:35; the export of the
rows in Data variables is described in result.md instead (use X157/disk.py kind V, bc=1, and vcheck's PULL).
