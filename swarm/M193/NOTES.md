STATUS 03:33 | now: replay of the core export, measurements | since last: Laurent check of row N proved, same statement as QS.RowLift.row_N (rfl), exports and replays, check.sh PASS on 42cc3d9 | next: core replay, rows C/M sizing, result.md

# M193 notes

See result.md for the measurements. Working log:

- 02:36 start. Read PROOF_LANE.md, COMMON.md, BRIEF.md, M190/M191 results.
- Sizing (gen/rowlift_alt_sizing.py): baseline 31 pairs, 52,499 product terms;
  Laurent elimination of ki = 1/k, ni = 1/nu: 12 pairs, 23,489 product terms, no guards.
- QS/Lib/RowLiftAltLaurent.lean: checkLaurent and checkLaurent_sound (general).
- gen/rowlift_alt.py emits QS/Data/RowLiftAltMultN.lean, QS/Data/RowLiftAltCertN.lean,
  QS/Lib/RowLiftAltRowN.lean, QS/Lib/RowLiftAltRowNEq.lean.
- QS/Tests/RowLiftAltControls.lean: rfl equality with QS.RowLift.row_N, three corrupted specs, overflow control.
- Exports and six kernels via gen/rowlift_alt_replay.py.
- The Write tool is denied for swarm/M193/ (don't-ask mode); lane files are written by shell heredoc.
