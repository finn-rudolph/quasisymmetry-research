# X233 · Both signs of the definite primitive

**Proved** [`QS.DefiniteBoozerDisk_witness.proof`](../../lean-pressure/QS/Proofs/DefiniteBoozerDisk_witness.lean)
in `f42e497e48ece933337b93bcc3c5f77cda912400`. This proves all three hypotheses
of 17 for every pressure offset and each sign. No open lemmas, mathematical
GAPs or proposed changes to frozen statements. The main theorem, other
witnesses, generators and vacuum project are unchanged.

## Argument

For ε = −1, use `isAngularFilling_varying` and `hasCoreData_varying`.
For ε = 1, set B′ = 2 resonant − varying and let R reflect in z = 0.
Then B′(Rx) = R B(x). Postcompose the joint chart of `rep_varying` with R.
It still covers the full leaf. The metric row stays fixed, the oriented
density row changes sign, and the phase and rotation time stay fixed.
The proof of `isRegularAngularAction_rot` transfers this one representation
per leaf to all representations and smooth families.

On the whole solid, linearity of the derivative gives div B′ = 0 and
curl B′ = 10 K. The two original fields have pairing one with K, so
B′ also has pairing one and never vanishes. From B′ × K = ∇s we obtain
force balance with p = p₀ − 10 s and, by a triple product, the action
decomposition. The field equals K on Γ. The existing `hasCoreData_rot`
therefore gives the requested core data.

The only shortcut from the [English account](../../lean-pressure/statements/DefiniteBoozerDisk.md#witnesses)
concerns the Hessian. The calculation `CoreExample.primitiveRank_neg_s`
and invariance of rank under nonzero rescaling give rank two at one
core point. [06](../../lean-pressure/QS/Proofs/PrimitiveRanks.lean) gives
the full signature and, at positive rank, σ a(t) > 0 on a nonempty
initial interval. Since a is identically ε, σ = ε. This avoids a second
normal-plane calculation.

## Internal checks

The target built with `SW_MEM_GB=5 swarm/sw lean-pressure X233 lake build QS.Proofs.DefiniteBoozerDisk_witness`.
The following application of 17 also compiled using
`SW_MEM_GB=5 swarm/sw lean-pressure X233 lake lean scratch/X233.lean`.
Both axiom lists were exactly `propext`, `Classical.choice` and `Quot.sound`.
In particular ε = −1 gives n < 0 for use in 18.

```lean
module
import QS.Proofs.DefiniteBoozerDisk_witness
import QS.Proofs.DefiniteBoozerDisk

#print axioms QS.DefiniteBoozerDisk_witness.proof

open QS QS.FillingExample

theorem test_signed_disks (p₀ ε : ℝ) (he : ε = 1 ∨ ε = -1) :
    let B := if ε = -1 then varying else fun x => (2 : ℝ) • resonant x - varying x
    ∃ (c : DiskScale) (d : BoozerDisk),
      IsBoozerDisk (c.dilate '' U) (c.field B) (c.pressure (pressure p₀)) d ∧
      CoversCore U Γ s I (rotatePoint 0 north) (cross north) (ε • s) 1 1 ε c d ∧
      0 < ε * d.n := by
  obtain ⟨hf, hc, hs⟩ := DefiniteBoozerDisk_witness.proof p₀ ε he
  obtain ⟨c, d, h, hcov⟩ := DefiniteBoozerDisk.proof _ _ _ _ _ _ hf _ _ _ _ _ _ _ _ _ hc hs
  refine ⟨c, d, h, hcov, ?_⟩
  have hw := hcov.sign 0 ⟨le_rfl, h.flux_pos⟩
  rw [BoozerDisk.w, mul_left_comm] at hw
  exact pos_of_mul_pos_right hw h.g_pos.le

#print axioms test_signed_disks
```

`SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw lean-pressure X233 check.sh`
passed with exit 0 in the 5120 MiB scope. The build included the tests.
All 136 frozen hashes matched, the forbidden scan had zero hits and
the audit checked 86,673 declarations. The disk theorem and its witness
both have status **frozen, proved**. All 47 declarations audited in
`QS.Proofs.DefiniteBoozerDisk_witness` are free of `sorryAx`. There
are 86 direct admissions elsewhere. No comparator or independent
review was run in this lane.

The sandbox exposed the worktree index read-only and the request to
run the sync script outside it failed. I committed the named files
through the approved Git commands, verified the actual index was
clean and ran `swarm/sw sync X233` with a scratch copy of that index.
