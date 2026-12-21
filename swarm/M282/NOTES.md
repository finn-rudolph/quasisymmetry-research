STATUS 20:37 | now: ENDED except result.md: the Write of swarm/M282/result.md was denied (not retried, rules/LANE.md); its content is in my final message | since last: merged origin/swarm (a479b60, JOBS.md conflict only); local builds and axioms OK; B5 fully proved | next: ORCH writes result.md or allows the Write

# M282 notes (45 assembly, B6, union; B5)

## Done (all in `lean-pressure/`, branch M282)

- `QS/Proofs/RigidityAssembly.lean` (new): `QS.Rigidity_of : AngularRigidity → FillingBand → InnerVariation →
  InnerFilling → IsodynamicContinuation → QuasisymmetricMarking → Rigidity`. Pattern of X316's fit.lean, with the
  steps as named lemmas (`Rigidity_band_eq`, `Rigidity_start`, `Rigidity_cover`, `Rigidity_union`) and B6 as
  `ProfileForceFree.of_charts`. Imports statements and `ProfileForceFreeAssembly` only. Axioms: the three standard.
- `QS/Proofs/ProfileForceFreeAssembly.lean`: new `of_charts` (equilibrium on U, regular label on U \ Γ, one joint
  chart per level, rotation about a unit axis), the old body; `of_rotation` now its corollary. Std axioms.
- `QS/Proofs/Rigidity.lean`: `QS.Rigidity.proof := Rigidity_of QS.AngularRigidity.proof QS.FillingBand.proof …`.
  Imports 41's proof: **cluster build only** (request `build`, `swarm/M282/cluster/README.md`). A local stand-in
  with 41 as a hypothesis (`lean-pressure/scratch/M282_final.lean`, not in git) compiles; axioms std + sorryAx
  (from the B1–B4 stubs).
- B5: `QS/Proofs/QuasisymmetricMarking.lean`: `QS.QuasisymmetricMarking_of : FillingBand → QuasisymmetricMarking`
  (std axioms) and `QS.QuasisymmetricMarking.proof := QuasisymmetricMarking_of QS.FillingBand.proof` (sorryAx from
  B1's stub only).
- 42 refactor (`QS/Proofs/PreferredHelicity.lean`, `QS/Proofs/PreferredAtlas.lean`): the per-leaf lemmas take
  `PreferredSetting U Γ B p s I` (U open, B ≠ 0 on U, magnetic axis, `IsRegularLabel (U \ Γ) …`,
  `HasJointAtlas (U \ Γ) …`) instead of `IsAngularFilling`; `PreferredSetting.of_angular` for 42. New
  `PreferredChart_main` (chart only, no phase), `PreferredInt_det`, `PreferredChart_marked`,
  `PreferredChart_exists`; `PreferredAtlas.move_of` (atlas + label) with `move` as corollary; `atlas` public.
  `QS.PreferredHelicity.proof` still std axioms; its statement and the witness are unchanged.

## Checks (local, 4 GB, cached Lake)
- Built: PreferredAtlas, PreferredHelicity, ProfileForceFreeAssembly, RigidityAssembly, QuasisymmetricMarking,
  QuasisymmetricMarking_witness (and its stale witness deps), the B1–B4 stubs. Not built locally (import 41's stale
  local olean): ForceFreeProfile, PressureRigidity, Rigidity → cluster.
- `swarm/M274/partial_check.py`: steps 1–2 PASS (360 rows, 149 frozen, 0 forbidden hits).
- `bash swarm/M282/cluster/build.sh --small` passed (the cluster driver's local part).

## Pitfalls met
- A `Bash` call with a `timeout`/`SW_TIMEOUT=` prefix was denied; the plain documented form
  `swarm/sw lean-pressure M282 lake build …` works.
- An early command hung on a stray `cat >` without input (my error); its background task was killed later; the
  rebuild and axiom print were redone.

## Session 2 (20:26-20:37): outcome
- Cluster M282/build, job 33835181: PASSED at c6a979c (the orchestrator; log rounds/R25/cluster_out/M282_build/build_33835181.txt).
- Merged origin/swarm into M282 (a479b60): one conflict, rounds/R25/JOBS.md, resolved by origin/swarm's version
  (it has the REQ, SUB and OUT rows). No conflict in this lane's Lean files.
- Local cached builds after the merge, all OK: PreferredHelicity, ProfileForceFreeAssembly, RigidityAssembly,
  QuasisymmetricMarking, QuasisymmetricMarking_witness, FillingBand (B1), InnerVariation (B2), InnerFilling (B3).
  Not built: Rigidity, ForceFreeProfile, PressureRigidity (import 41), IsodynamicContinuation (B4, 544-module closure).
- Axioms, all [propext, Classical.choice, Quot.sound]: Rigidity_of, of_charts, of_rotation, QuasisymmetricMarking_of,
  QuasisymmetricMarking.proof (B5 now fully proved), QuasisymmetricMarking_witness.proof, PreferredHelicity.proof,
  FillingBand.proof, InnerVariation.proof, InnerFilling.proof.
- Source scan of QS.Proofs.Rigidity's import closure: the only `:= sorry` left is QS.FiniteOrderFrontier.proof (B4.4;
  M318/X323 proved it, not merged).
- The Write of a fresh result.md was denied in this session; not retried.

## Session 1 notes (superseded where session 2 says otherwise)
- Waiting for **M282/build** (`swarm/M282/cluster/README.md`): stage `git archive c6a979c lean-pressure` as
  `../in/ORCH-M282-c6a979c91354583f151735a9d809247683884605.tar`, run `bash swarm/M282/cluster/build.sh`.
  Its REQ row was written by `swarm/sw ask` into this worktree's `rounds/R25/JOBS.md` (commit 120debd on branch
  M282), not into the main checkout's, so the orchestrator's watcher did not report it.
- **Pass** (`M282 build c6a979c… passed.`): replace `CLUSTER_PENDING` in `result.md` by the outcome (times from
  `logs/times.txt`, the axiom lines), sync, end.
- **Exit 3** (build error): fix the module named in the log tail; if Lean files change, re-pin `rev` in
  `cluster/build.sh` and the README, rehearse with `--small`, re-request.
- **Exit 1** (`FAIL <name>`): compare `logs/axioms.txt` with the expected sets in the README.
- Nothing else is open in this lane: no `sorry` of its own, no GAP.
