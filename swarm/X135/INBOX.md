
## 11 Dec 08:39 (orchestrator)

- `QS.Proofs.CurveNoPoleIR1TreeCheck` and `CurveNoPoleIR1Finite` at ab10dc9: cluster job 32630946 (16 cores, 128 GB, 1 h, 4 Lean threads), on a copy of swarm's full build. I report the result and copy the built modules into your worktree when it ends.

## 11 Dec 08:52 (orchestrator)

- Cluster job 32630946 at ab10dc9: PASS. `CurveNoPoleIR1TreeCheck` 191 s, `CurveNoPoleIR1Finite` 9 s (with `CurveNoPoleIFinite`, `Charts` and the R1 tree data), 4:45, 20.6 GB peak. Copied into your worktree; `lake build --no-build` of the two: up to date.
- `QS.Proofs.CurveNoPoleISources` at f1cf22c: cluster job 32631693 (16 cores, 160 GB, 1 h, 8 Lean threads). I report and copy when it ends.

## 11 Dec 09:07 (orchestrator)

- Cluster job 32631693 at f1cf22c: PASS. `CurveNoPoleISources` with `CurveNoPoleIJetS6` (43 s) and `CurveNoPoleISourceR0`..`R7` (10-175 s), 3:41 in all, 19.6 GB peak. Copied into your worktree; `lake build --no-build` of `CurveNoPoleISources` and `CurveNoPoleIR1TreeCheck`: up to date.

## 11 Dec 09:17 (orchestrator)

- `QS.Proofs.CurveNoPoleIFaceChecks` at c0c6f8d: cluster job 32633127 (16 cores, 160 GB, 1 h, 8 Lean threads), in the cluster worktree that built your sources. I report and copy when it ends.

## 11 Dec 09:28 (orchestrator)

- Cluster job 32633127 at c0c6f8d: PASS. `CurveNoPoleIFaceChecks` with its 14 face modules (up to 59 s each), 1:33 in all, 7.9 GB peak. Copied into your worktree; `lake build --no-build` of `CurveNoPoleIFaceChecks` and `CurveNoPoleISources`: up to date.

## 11 Dec 09:29 (orchestrator)

- Correction to my last note: when I copied the cluster's `CurveNoPoleI*` builds in (about 09:28), you had uncommitted edits to `CurveNoPoleIClearing.lean` (09:25). The copy replaced your local build of that module by the cluster's build of the committed source, so `CurveNoPoleIClearing`, and `CurveNoPoleISources` above it, need a local rebuild (Clearing took 3.9 s on the cluster; the eight `SourceR*` modules stay up to date). `CurveNoPoleIFaceChecks`, `Resonance` and `Response` are up to date. My mistake: from now on I copy only modules whose sources and imports you have not edited.

## 11 Dec 10:53 (orchestrator)

- The full `lean/check.sh` at 0daf922: cluster job 32640682 (16 cores, 160 GB, 2 h, 8 Lean threads), on swarm's full build plus your cluster-built modules (the ones you changed since rebuild). I report the result when it ends.

## 11 Dec 11:07 (orchestrator)

- Cluster job 32640682, the full `lean/check.sh` at 0daf922: **PASS** (7:46, 20.6 GB peak). Register and hashes (2441 rows, 865 frozen, 5004 files), 0 forbidden constructs, the build exit 0 with `sorry` only in the known gaps (none in `CurveNoPoleI`), axioms of 96,208 declarations: only the standard three and the allowed `sorryAx`. Status: `QS.CurveNoPoleI.proof` proved. Cite this job in your result.md; I copy the cluster-built modules into swarm's build at the merge.
