STATUS 14:58 | now: shared statements at 83cad28, G proved at 00d277b | since last: G, S.3 + exact phase, O.3 | next: S.1–2 and rows

# X321 · B4.5 high modes

The three shared files FlatFrontierLevel, FlatFrontierComponents and FlatFrontierObservations
are at 83cad28, built with swarm/sw lean-pressure X321 lake build QS.Proofs.FlatFrontierObservations.
M321 can merge this commit. I adapted M320's drafts for G, S. S.3 and S.4 take continuity on V.
O.1 supplies the reduced rows, O.2 states the consequence (20) for selected points, O.3 the
exact triangular matrix. Statements compile with named obligations. No problem found yet.
The lane runs to 19:31 EST. See swarm/X321/BRIEF.md for the assignment and sources.

G is proved, 00d277b. The marking, locally invertible as a joint family, lets one
project to any nearby level at fixed marked angles instead of flowing along X.
I use a single orbit Gronwall in norm, C interpolation, and the generalized tube lemma
at the join, followed by ZeroJoinLeaves. No differentiated Gronwall estimates needed.
Checked QS.Proofs.FlatFrontierObservations and printed axioms of
QS.FlatFrontierLevel.exists_levelMap (propext, Classical.choice, Quot.sound).
b5e263d proves the complement, global smooth lift and support (S.3), the exact
phase (first half S.4) and O.3 including two derivatives. Remaining at this
checkpoint are components, phase_source, uniform, weighted_sigma, H_on_active,
the two observation row lemmas and the high-mode argument. No GAP seen.
