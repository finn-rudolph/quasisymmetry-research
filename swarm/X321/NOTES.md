STATUS 18:19 | now: SOLVED, shared statements at bfe5600 | since last: R closed, flat_highModes and FlatFrontier.proof on standard axioms | next: independent review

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

15:58. X322 can merge 2e88f27 (ad71d53, 85188b4 with Velocity like X322,
and origin/swarm at 782ebd9). S.4–5 and S.7 checked, including the axioms
of H_on_active, uniform, phase_source and transfer (standard three). PhaseSource
uses ibp and a common global error from the pushforward defect DG B★ − B ∘ G.
The pitch profile is computed directly in the marked basis. S.7 differentiates
the strength mismatch and uses the exact tangent expression from the marked
phase on active levels. The G, S, O.3 statements remain the ones at 83cad28.
O.1 and O.2 open. No GAP. I plan to use two off-turn observations with
different phaseG and their transverse derivatives, eliminating σ''' instead
of using the reflected-arc phase values. X322's proposed comparison with
strictly increasing phaseG looks useful.

16:11. No GAP. Rules updated (about 1 h for a step, return to open
lemmas, start end checks around 19:11). d909859 checked Observations,
O.1 and O.2 follow from FrontierRows.exists_model, a named sorry in RowInput.
All symbols are smooth in t=1/λ, p=(r,1)/br on the closed unit disk × square.
Scale U rows by λ^dᵢ, V rows by μ^(i+2). The correction to row 6 after
solving for U factors t p₂ exactly. RowElim and RowApply keep the exact
coefficients of the seven errors. Future work on R needs the normalized
row transport leading to this model, and the pivot at t=ψ=0 from J1.

E2a route under test. Two points m₀,m₁ off the turns with G₀≠G₁ suffice.
Take the dephased eliminated observation and its transverse derivative
divided by μ at each point. On (σ,Xσ/μ,X²σ/μ²,X³σ/μ³) the four limiting
rows are [G₀,0,1,0], [0,G₀,0,1], [G₁+j²,-2j,1,0], [0,G₁+j²,-2j,1]
times (-Ĉ/br)^6 Q/c at their respective points. The determinant after
removing these factors is (G₁-G₀+j²)^2 + 4 j² G₀, hence nonzero. The
full determinant thus has order 0 or 24 at ψ=0. This needs only the
strict variation of normalized G from O.4. No reflected arcs. Use a
sequence contradicting any superlinear estimate, normalize by the
observed amplitude, use all derivative bounds of errors. Then the
determinant times the normalized σ has all derivatives smaller than a
positive power of F; σ has modulus 1 at the base with subpower
derivatives, forcing each determinant derivative to tend to zero.
N,br are subpower on such a sequence by C and S.6. For h use S.4
and the same trick with just one derivative. Interpolate afterward.

E1 possible shorter proof. Retain U, W and the transverse derivative
of their wedge Uψ W − U Wψ. Off turns the leading W column of the
observation matrix has a preimage O(H₅) independent of inverse loss
(the slow-vector calculation, two pivots). Thus U=o(sup|W|)+O(Λ E)
uniformly even up to O(1/Λ) arcs around the turns. On these small
arcs use just local O(1) propagation. The W transport now bounds |W|
below by a multiple of its maximum if the errors are negligible.
Differentiate the exact algebraic observations in ψ and subtract after
multiplying by W and Wψ respectively. The wedge costs only O(Λ) times
sup|W|² from the inverse, since Wψ cancels. Its transport after phase
removal is also O(Λ) with forcing O(Λ) sup|W|², by substituting the
wedge for Uψ and using the lower bound on |W|. At a critical point of
the periodic Im(Wψ/W) + n X S_{q₀}, differentiation of the W transport
gives n ∂ψ(a Ĉ_{q₀}) + O(Λ) = 0, a contradiction by J2 and S.5.
This could bypass the transverse propagation (7), the integral log
estimate, and the split on H in E1c. Requires derivatives of the row
errors (available from C and source interpolation). This is a plan
pending checks. The user deadline is 19:31 EST.

16:41. No GAP. a12a743 proves FrontierSeq.sources_gain from the normalized
row hypothesis without any sorry (checked by #print axioms). This proves
exactly the version of E2a needed here, with some gain >1 for every
transverse derivative of σ,h along any sequence of frequencies tending to
infinity and any meridians. The sequential test above works. The determinant
uses the simpler two-point proof even when one direction is vertical. The
identity for G is in FlatFrontierSeparation, value. The different values
follow from x₁<x₂ by strict decrease, no need to identify the turns. No
support, reflected-arc observation, fixed numerical exponent or all-meridian
differentiation of the exact phase is needed for this part. Also checked
6826987 HighSum: from exclusion of a big sequence in each of y,d,u on
the last level it restores any power of n by the square-root trick with
C (losing some gain) and proves HighModes with κ=0. I marked FlatFixedFlat.sig
exposed for this. Build both SourceGain and HighSum with
SW_MEM_GB=4 swarm/sw lean-pressure X321 lake build QS.Proofs.FlatFrontierSourceGain QS.Proofs.FlatFrontierHighSum.

Next E1: for U and W of rotation §3 use the earlier wedge plan with
Z=Wψ/W and Y=Uψ-Z U. Then Z'=-in (aω)ψ + (B Y+err)/W and
Y'= -in aω Y + M Y + err - (B Y+err)/W U. Here a is the meridional metric
scale, M and Mψ are O(Λ), B and Bψ are O(1), the errors include the
derivatives of the coefficients times U and W. To bound E·Z use C on Wψ,
W comparable to the maximum, which bounds the big component from below
up to a power of Λ. The critical point test for Im Z + n X S then only
needs Y=O(Λ) times max. Revisit R (the named exists_model) after E1 and
push for the complete statement before cutoff 19:31 EST.

17:20. No GAP. Merged X322 through 5fa1827 and extended Shell with the
pressure pivot from J1. b6649f0 builds QS.Proofs.FlatFrontier with high
modes now from two named obligations on R, FrontierRows.exists_model
(reduced rows with sources) and FrontierOrbit.exists_full (full rows).
Proved the shorter E1 above in FlatFrontierRotation, using a local interval
of size 1/Λ near the simple zeros of Ld itself, and the same two by two
identities evaluated for unit real directions at the join plus compactness
for the inverse. The inverse of the normalized system solves the slow
column uniformly because only the first two right hand sides are nonzero.
No logarithmic losses, no integration in ψ, and no exponent bookkeeping
besides some gain over 1. Printed axioms of FrontierOrbit.rotation, prepare,
R_bound, driven, all just the three standard axioms. Verified the full
root with SW_MEM_GB=4 swarm/sw lean-pressure X321 lake build QS.Proofs.FlatFrontier.
No change to the G, S, O statements.

R work at 9bb918b. Kernel is the homogeneous normalized row recurrence
with Boolean flag to keep/drop the slow column. K.A is the normalized
transport t M, t=λ⁻¹, K.b,K.p the W transport, K.C, K.H the constraint.
K.cancel = (K.C K.A)/t by R.5, taken as smooth on the disk. From the
leading terms at t=0 (Leading in KernelShape), KernelBlock and KernelPivot
give the needed E1b inputs and reduced pivot by evaluation at t=ψ=0.
Next add the inhomogeneous recurrence for (19), justify the error calculus
for the iterates, and work on evaluating R at the physical fields. Time
limit 19:31 EST with end checks from 19:11. INBOX read through 16:08.

17:58. No GAP. Merged origin/swarm at 2229503 including the fixed mode
solution. At 6757001 the two pending lemmas for R are proved from one
named primitive_rows in FlatFrontierPrimitive, and the error propagation
in both recurrences is proved. The input is the homogeneous system R,
inhomogeneous symbol I including the exact V transport, and the order
bounds for the initial equations only. At 3f79667 I have proved the
actual system R with all its required leading data. This uses the ring
of restrictions of smooth periodic functions on the closed strip,
Strip.C in FlatFrontierStripRing. It carries two derivations, which give
M310's Concrete using the metric bracket and K identities. I use M310's
A1–3, derive A4–5 with unexpanded coefficients, and use K8, L_d, L_u.
The scale changes for all the equations are proved. The V transport N is
proved and the mixed derivative estimates from Gain are in place, as is
S.7 times the unscaled slow coordinate. Built with
SW_MEM_GB=4 swarm/sw lean-pressure X321 lake build QS.Proofs.FlatFrontierScaleConstraint QS.Proofs.FlatFrontierLeading QS.Proofs.FlatFrontierTrackBundle QS.Proofs.FlatFrontierStripError.
Printed axioms of FrontierRows.Strip.regular, leading, fast_eq,
constraint_eq, slow_eq, and FrontierRows.transport_V, err_sources, err_HW,
forcing, valid. All just the three standard axioms. Next derive the
forcing estimates of (4) and the explicit symbols for (15)–(16), then
assemble primitive_rows. INBOX read through 17:24. Deadline 19:31 EST.

18:19. End. No GAP. 682d26b resolves both input systems from the four
strain estimates. 9d9cf68 proves those by projection on the closed strip,
and 8573f87 closes FrontierRows.primitive_rows with only the zeroth jet
needed for the central vanishing of H. This completes the high-mode proof
and the shared model. Merged origin/swarm at 22391ed after the 18:14 inbox
message about J2. The eight cached targets passed at bfe5600 (7819 jobs).
Of 51 axiom queries, 48 including QS.FlatFrontier.proof are on the standard
three, and the other three use the inherited QS.FiniteOrderFrontier.proof
outside this lane. See result.md and axioms.txt. No remaining X321 work.
