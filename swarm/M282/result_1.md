# M282 · result: the assembly of QS.Rigidity (45) and the bridge B5

No GAP. No frozen file changed. No new `sorry` and no named open lemma in this lane.

## Per statement

| Statement | Status | Where |
|---|---|---|
| `QS.Rigidity` (45) | **proved from 41 and B1–B5**: `QS.Rigidity_of` (std axioms). `QS.Rigidity.proof` applies it to the six proof terms. It inherits `sorryAx` from the open stubs of B1, B2, B3, B4 only (41 and B5's own part are proved). | `lean-pressure/QS/Proofs/RigidityAssembly.lean`, `QS/Proofs/Rigidity.lean` |
| B6 (internal, conclusion 6) | **proved**: `QS.ProfileForceFree.of_charts` (std axioms) | `QS/Proofs/ProfileForceFreeAssembly.lean` |
| `QS.QuasisymmetricMarking` (B5) | **proved from B1**: `QS.QuasisymmetricMarking_of : FillingBand → QuasisymmetricMarking` (std axioms). `QS.QuasisymmetricMarking.proof` inherits `sorryAx` from B1's stub only. | `QS/Proofs/QuasisymmetricMarking.lean` |

The only obligations left for 45 are the frozen bridges B1 (M283), B2 (M284), B3 (M285) and B4 (after L1), each
used as stated through its `X.proof`. They are inherited, not new.

## Checks (revision `c6a979c`, branch M282)

Local, cores 12–13, 4 GB, cached Lake (`swarm/sw lean-pressure M282 lake build …`):
- built: `QS.Proofs.PreferredAtlas`, `PreferredHelicity`, `ProfileForceFreeAssembly`, `RigidityAssembly`,
  `QuasisymmetricMarking`, `QuasisymmetricMarking_witness` (with its stale witness dependencies), the stubs of B1–B4;
- `#print axioms`: `QS.Rigidity_of`, `QS.QuasisymmetricMarking_of`, `QS.ProfileForceFree.of_charts`,
  `QS.ProfileForceFree.of_rotation`, `QS.PreferredHelicity.proof`, `QS.QuasisymmetricMarking_witness.proof`:
  `[propext, Classical.choice, Quot.sound]`; `QS.QuasisymmetricMarking.proof`: the same and `sorryAx`;
- the final module's body with 41 as a hypothesis (scratch stand-in): compiles, std axioms and `sorryAx`;
- `swarm/M274/partial_check.py` (steps 1–2 of `check.py` on the whole package): PASS, 360 rows, 149 frozen,
  0 forbidden-construct hits;
- `bash swarm/M282/cluster/build.sh --small`: passed.

Not built locally: `QS.Proofs.Rigidity`, `QS.Proofs.ForceFreeProfile`, `QS.Proofs.PressureRigidity` (they import
41's proof, whose local olean is stale). Cluster request **build** (`swarm/M282/cluster/README.md`): their cached
Lake build from `run-33707756-0` at `c6a979c` and the axiom audit, including 41–44. CLUSTER_PENDING

## Route and departures from the source

- **Assembly** (plan §1, steps 1–8): as X316's fit.lean, with each step a named lemma. `Rigidity_start`: 41's
  rotation of the inner solid `W` preserves `W \ Γ = {x ∈ V | s x ∈ D}` and its leaves. `Rigidity_union`: `U = W ∪ V`
  and the rotations of `W` (41) and `V` (B4) give conclusion 2 with B4's leaves. The same `(o, e, r)` from 41 feeds
  B4, B5 and B6.
- **B6**: `of_rotation`'s argument reads only the equilibrium on `U`, the regular label on `U \ Γ`, one joint chart
  per level and the rotation. I moved it to `of_charts` with exactly these hypotheses; `of_rotation` (43) is now its
  corollary. Same proof, no new mathematics.
- **B5**: the per-leaf argument of 42 reads only a `PreferredSetting`: `U` open, `B ≠ 0` on `U`, a magnetic axis, a
  regular label on `U \ Γ` and the joint atlas of 01 there. I refactored 42's proof onto it
  (`PreferredSetting.of_angular` for 42). For a quasisymmetric filling B1 gives the regular band and the joint
  charts on all of `J`, and 01 (`JointBoozerAtlas.proof`) the atlas. Then:
  - varying leaf: the quasisymmetric data form a primitive representation (a constant profile would make `|B|`
    constant), and 42's parts 1 and 2 apply verbatim;
  - constant leaf: **no phase is needed.** `PreferredChart_main` lifts the rotation orbit through any joint chart
    to `(P, Q)` with core winding `P k₁ + Q k₂ = 0` and azimuth `P n₁ + Q n₂ = 1`; with the coprime core pair from
    the transported meridian this makes the winding matrix unimodular (`PreferredInt_det`), so an integral change
    of angles gives a preferred joint chart (`PreferredChart_exists`). The strength is then the constant function
    of the first angle. In 42 the phase was used only for `M P = N Q`, i.e. for the helicity, not for the marking.
  This follows M274 REVIEW items 5 and 8 (meridian transported along the atlas, no surface meets the rotation
  line, unimodular change of basis); the atlas is that of 01 over all of `J`, as plan B5 proposes.

## Changes outside the new files (proof files only, none frozen)

- `PreferredAtlas.lean`: `move_of` (atlas + label, any band) with `move` as corollary; `atlas` made public.
- `PreferredHelicity.lean`: `IsAngularFilling` → `PreferredSetting` in the per-leaf lemmas; `PreferredRep_main`
  split into `PreferredChart_main` (no phase) and the phase step; `PreferredLeaf_exists` takes the representation
  as an argument; new `PreferredInt_det`, `PreferredChart_marked`, `PreferredChart_exists`; the lemmas B5 uses are
  public. The statement of 42 and its proof term's axioms are unchanged.
- `ProfileForceFreeAssembly.lean`: `of_charts`, with `of_rotation` derived.
These make 42's module, 43 and 44 rebuild (cheap; 43 and 44 on the cluster with the request above).

## Proposed changes to frozen statements

None needed.

## Noticed

- **B5 hypothesis not used:** the first clause of `IsRotationSymmetry` (`T_v(U) = U`) is not read by B5; only the
  field equivariance on `U` and the preservation of each leaf are. The solid torus, force balance and the
  smoothness of the profile enter B5 only through B1.
- **42 is stronger than stated:** every joint chart of a leaf of an angular filling (or of any `PreferredSetting`
  with a rotation preserving the field and the leaves) becomes preferred by an integral change of angles; the
  primitive phase is needed only for the helicity `±(1,0)`. `PreferredChart_exists` is the reusable lemma.
- `of_charts` (B6) and `PreferredSetting` serve any later statement on regular bands that are not angular fillings.
- Workflow: a `Bash` call with a `timeout`/`SW_TIMEOUT=` prefix was denied in this session; the plain documented
  form `swarm/sw lean-pressure <ID> lake build …` worked.
