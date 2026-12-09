STATUS 16:51 | now: done; committing | since last: all reruns finished: 23/23 PASS (as before up to timings), M152 controls 84/84 and the same under M155 84/84 (new exploit FAILs at the guard), controls_m155 67/67 | next: hand back

# M172 notes (start 16:40, limit 17:40)

## Done
- Guard (X93's proposal, adopted after checking it): in `pivot`, `need(m == 1 or no hypothesis contains x)`, in
  `swarm/M152/check.py` and `swarm/M155/check.py` (4 lines each, identical). Why it is sound and enough: see result.md.
- Negative control `pivot_unit_changes_pinned_hypothesis` in `swarm/M152/controls.py` and its copy
  `swarm/M155/controls_m152_copy.py` (the M152 exploits run against M155's checker). It is X93's demo as a full
  certificate built from `dreg_a5f03b8f_first.json`: keep [], define x by y*x - 1, split x / ix - y, pivot with unit y.
- `pivot_control.py` -> `pivot_control.txt`: the control PASSes with both checkers of b36e5c5 (a real exploit) and
  FAILs at the guard with both fixed checkers. `pivot_demo_after.txt`: X93's demo is now rejected by both.
- FORMAT lines: M152 `FORMAT.md` (pivot row; control count 35 + rule probe; control bullet), M155 `FORMAT_M155.md` §4.

## Running
- `swarm/M172/run_all.sh {m152_certs, m152_controls, m155_m152_controls, m155_certs_controls}` writes the lanes'
  transcripts in place: M152 `check_all.txt`, `controls.txt`; M155 `work/check_all_m155.txt`,
  `work/controls_m155_final.txt`, `work/controls_m152_final.txt`.

## Reruns (finished 16:49)
- 11 + 12 certificates PASS, transcripts identical to b36e5c5's up to timings; M152 controls 84/84 (83 + the new
  exploit), M152 controls under M155's checker 84/84, controls_m155 67/67. Details: result.md.
- Not edited: the counts in M152/M155 `result.md` and `NOTES.md` (83, 35 exploits) are those lanes' historical
  records; the FORMAT files carry the current counts.
