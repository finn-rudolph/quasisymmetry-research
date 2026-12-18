# X261 · Statement 13 · PAUSED for ORCH

**Cluster pin** `0e7898934ae3b1ee88036e697912473774115f67` on the combined
`3187573` tree. Only [fixed.py](../../lean-pressure/gen/transverse/fixed.py)
and [TransverseInvPole.lean](../../lean-pressure/QS/Data/TransverseInvPole.lean)
changed in the package. The new SHA-256 for ORCH to register is

```text
2cb528444abbfc2b63e8a845ad6d7e3288b31a3eaf2f86ca07c3dcdd74a591ac  QS/Data/TransverseInvPole.lean
```

## Cluster rerun

Use a private copy of the matching cache from job `33362312` and let Lake
check freshness. From the pinned `lean-pressure/` directory, with `out`
the absolute job output directory, run

```bash
lake build QS.Data.TransverseInvPole
bash ../swarm/X261/cluster/targets.sh "$out"
```

The [driver](cluster/targets.sh) runs the following cached build and the
six local axiom queries plus the top dependency comparison.

```bash
lake build QS.Proofs.TransverseEndFastGlobal QS.Data.TransverseEndForceElimination \
  QS.Proofs.TransverseInvTests QS.Proofs.TransverseKernelRigidity \
  QS.Tests.RankOneInterfaces QS.Tests.RankSliceInterfaces QS.Tests.OneCircleWitness
```

For the direct probes use the same cache and pin. The earlier standalone
job `33301253` timed out and the dependent job `33333295` was cancelled.

```bash
lake build QS.Data.TransverseInvN
mkdir -p scratch
cat >scratch/X261Pole.lean <<'LEAN'
module
import QS.Data.TransverseInvPole
import QS.Data.TransverseInvN
#print axioms QS.RankTransverse.V.map_poleMd
#print axioms QS.RankTransverse.V.map_poleN
#print axioms QS.RankTransverse.V.Flow.val_R43
#print axioms QS.RankTransverse.V.Flow.identity_N
LEAN
lake lean scratch/X261Pole.lean
```

## What changed

ORCH [reported](INBOX.md) deterministic timeouts at lines 409 and 694
of the original pole module in job `33362312`. Lean exhausted 30 million
heartbeats when resolving pending metavariables in `poleMd` and `poleN`.
The unknown names in the maps followed those failures. Both definitions
and both maps now have a local 350 million heartbeat allowance, the same
finite upper bound used for whole degree-four solves. The cluster must
still establish that it suffices.

The two cleared rows have 942 and 816 monomials. They are needed for
[`AtPole.der_M` and `AtPole.val_N`](../../lean-pressure/QS/Data/TransverseInvScaledRows.lean),
which [the constant-curvature proof](../../lean-pressure/QS/Proofs/TransverseInvConstant.lean)
uses to obtain vanishing. Each polynomial and its map remain whole, in
the original five-row group.

## Targeted reproduction

From the checkout root, this regenerates only the pole group and compares
the complete file with the checked-in source.

```bash
SW_THREADS=1 swarm/sw run X261 -c '
import hashlib, os, sys, tempfile
from pathlib import Path
sys.path.insert(0,"lean-pressure/gen")
import transverse as t
sys.path.insert(0,str(t.SOURCES))
with tempfile.TemporaryDirectory() as tmp:
    os.environ["TRANSVERSE_OUT"]=tmp
    import fixed
    fixed.build_poles()
    t.groups={"InvPole":t.groups["InvPole"]}
    parts={p.stem[10:]:p.read_text() for p in Path(tmp).glob("Transverse*.lean")}
    (name,text),=t.render(parts)
assert name=="Data/TransverseInvPole.lean"
assert text.encode()==(t.QS/name).read_bytes()
print(hashlib.sha256(text.encode()).hexdigest(),name)'
```

The scratch regeneration matched. A byte comparison with `3187573`
allowed exactly the four scoped heartbeat changes and passed. The
forbidden-construct scan of this file passed. No local Lean build ran.
The original 290 modules, frozen files, X263 work, project register,
main JOBS and vacuum project remain untouched.

**Proof status.** No new GAP, `sorry` or change to a frozen statement.
The replacement checks are pending. The five inherited open steps of
`TransverseKernelRigidity.proof` remain `Fast.Projective.curves`
(classification), `Path.no_other` (smaller directions), `Path.iso_limit`
(isotropic limit), `Path.fast_center` (passage to the fast point) and
`Path.fast_grading` (positive grading with a surviving angular coordinate).
See [the first report](result_1.md) for the comparison and the deferred
cleanup. Keep the verified originals until the new checks pass.
