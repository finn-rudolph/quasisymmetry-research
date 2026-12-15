STATUS 13:25 | now: vertical and moving controls for 13 | since last: read brief, sources, frozen recurrence and X231 | next: isolate the moving arc solves at degrees 2 and 3

Use `QS.RankOneDiskWitness.vertical` for the physical input. Its `UnitControl`
provides `HasRows.rows` and the constant frame. The moving witness needs
an independent calculation with `q = 1`, `Λ = 0` and
`H = (1 + u)^2 (v - s u)^2 / 2`. The coefficient rules in
`QS.Lib.RankRowsJet3` apply to either orientation. Keep the
degree-three solves separate from the open proof of 13.

Worktree branch X247, only lean-pressure/ and swarm/X247/. Targeted
Lake builds with SW_MEM_GB=5 and print axioms per the pressure guide.
