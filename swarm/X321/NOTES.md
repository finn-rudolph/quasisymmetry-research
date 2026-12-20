STATUS 15:35 | now: shared statements at 83cad28, G S.1–3 S.6 O.3 proved | since last: components, weighted sigma, regular meridian | next: S.4–5 S.7, R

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

15:35, ecd7b77 proves S.1–2 and S.6. S.1 uses variation of transverse jets of log F,
local rational lines on the punctured sides (01), and continuation using a single
nonconstant jet. S.2 uses a bounded primitive on the line for each of two shear
orders. Boundedness against a constant derivative handles all pitches alike. S.6
iterates an azimuthal Poincaré estimate at every order, with the marked angle
derivative in the complementary direction. Lean checked Components, Observations,
and #print axioms of components, weighted_sigma and phase_mode gives only propext,
Classical.choice and Quot.sound. e69d7e3 proves regularity of the reference frame
throughout an open neighbourhood of the closed collar and the exact meridional
velocity. E is constant on flux rays. 5fae820 bounds derivatives on closed periodic
strips with compact parameters. Next S.4 residual, S.5 and S.7, then R and the
high-mode argument. No GAP. M321 can use all of G through S.3 and S.6 now.
