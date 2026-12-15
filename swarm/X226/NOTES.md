STATUS 11:41 | now: final incremental pressure check | since last: first full check passed, compact chart reduced to two polynomial identities | next: verify new module integration and report

Use the X226 pressure worktree and the wrapper from BRIEF. No mathematical GAP found.
The first Lean invocation is waiting for a pressure slot (build.log in lean-pressure/scratch).

For the algebraic-component case work in the relative algebraic closure A of
R(J,K) with E=D/(p-X), preserving A. If X is free, D of a polynomial of
degree n in X has degree at most n+1 with top coefficient (n-E) applied to
the previous one. Head formalizes this rule. The generator head.py reconstructs
Q,C,M from the X204 inputs. Run from the worktree root with

    PYTHONPATH="$PWD/swarm/X204:$PWD/swarm/X157" swarm/sw run X226 swarm/X226/head.py

Write G=p²+T², B=p ET-T Ep, S=(Ep)²+(ET)², P=(e-2)K/12.
The formal top coefficients give the system Principal in TransverseAlgProject.
For twice the Euler exponent, G has slots 0,1,4 (H,L,P), B has 4,7 (Y,Z)
and S has 1,6,7 (-3L/8,U,V). Separate the exponents 2,14,8 of
G S = (E G)²/4 + B² in that order. This kills L,Z and gives Y²+P²=0,
so S=0. This combines the mode method of X199/tilt and X199/finite
(the latter treats a boundary under the forced norm) with the V top M.
Use the real series only now. Both components are constant, so the
constant coefficient of Q has a unique term in r², impossible.
The Lean files are drafts until checked.

07:49 No mathematical GAP. Lean checked TransverseAlgHead and the generated
TransverseAlgRows against the existing rows. The other files in d7c4492
are drafts awaiting the next Lean slot. The shared slot has taken 12–16 min
per build so far. The worktree index is read-only inside the sandbox.
Use explicit git add and git commit on the named files before sw sync.

The joint-pole branch uses a simplification of X199/joint. With m=-ord p>1,
ord X=-1, j²=-1, T/p near -j, after I²=H and b11=0 set
a=4G/K and u=-j(d-3)K X²/(4p). X199's quadratic in the scaled rotation
becomes test a d u up to a unit. Precision m-1 in order suffices. The linear
coefficient is nonzero by moving a. Thus u cannot vanish in the residue
field. At a tie, the two-coordinate rate of X201 descends E to the residue.
There E a=-2(a+1), a E u=4u(a+d+u). Differentiating test and eliminating a
gives the product of (d+u)², (2d-1)² and a quartic in u with leading term
128u⁴. Each factor gives a short contradiction using E. This avoids the
separate slope table on the forced boundary. See AlgResultant and AlgDominant.
The estimate still required is Joint.Data, including the signed estimate
for C. Use X199/joint with the transverse Q and C. The two main geometric
arguments remain Path.fast_center and Path.fast_grading. Fast.first, second,
pair are the three graded coefficient comparisons of X157/fast. The signed
limit step is reduced via X199/signed at K infinity. No power rule on the
ambient orbit is permitted in this argument.

08:16 No GAP. ORCH message at 08:13 noted. Ordinary incremental builds only.
The cached module QS.Proofs.TransverseInvPath built at b24fbd3. At the
same time the provisional AlgBalance with uncommuted factors failed.
Fixed that and built AlgThin and AlgImage successfully. All statements
through joint_contact from the previous note are now Lean proofs, with
the seven named obligations Path.fast_center, Path.fast_grading,
Fast.first, Fast.second, Fast.pair, Path.signed_limits, Path.signed_sizes
remaining in the two dependency closures. See ROUTE.md for the math.
Generate AlgContact via the same PYTHONPATH and wrapper as head.py
with the script name contact.py instead. Both accept --check.

For signed_sizes it looks possible to use Q and C alone. Put y=p/X,
r=H/K, w=Dp/(pX), l=j S/(pK), b=(I²−j b₀)/K at the residue with
T/p near −j. Use the derivative D/X, written E inside the Equal namespace.
Then E r=2(1−y)r and E y=y(w−1). Q gives d−3+4(b−r)y=0.
If d≠3, w=2y−1 and E(ry)=0. If d=3, reality gives b₀=0 and
H=I². Then l=−2r−9/4, w=−2y+(1−12y)/(4r−1). In both cases the
residue of C divided by −j K p X² suffices. See row and Balance in
AlgBalance. Both residue contradictions are proved there. It remains
to deduce Balance from an actual pole. Thin has the order estimates.

08:31 No GAP. Saw ORCH messages through 08:20. The Path build now passes
at f897d8a with signed_sizes proved as planned. Six obligations remain,
five on norm and signed_limits on tilt. The next goal is the signed
table. The draft face.py uses a division by dot and area products on
ordinary degrees ≥m of row m. Each pair saves two orders and leaves
ordinary degree at most m. Put W=p if X is no larger, W=X otherwise,
x=X/W, y=p/W, s=lim T/p. Write uᵢ for Dⁱp/(pWⁱ), vᵢ for
Dⁱ(p+sT)p/(GWⁱ). In the initial polynomial, a dot product divided
by Wⁱ⁺ʲ gives G(uᵢvⱼ+uⱼvᵢ), an area gives sG(vᵢuⱼ-uᵢvⱼ).
At infinity rescale by L=1 or x so both x/L and y/L are bounded.
Normalize the four parameters G, dK, Ky/L and (I²+sj)y/L by the
largest of the first three. The last has zero limit. This covers
the escaping branch when G/K and y/L both vanish. Use
MixedArcReduceAlg.Units.algebraic to restrict to a curve after
the first residue when the tilt depends on p. Otherwise take X as
a second unit, hence x=0 and w algebraic via Q when A≠0. Check
the draft calculations by running face.py --laws under the same
wrapper as head.py.

09:17 No GAP. Saw ORCH messages through 08:44. The module TransverseInvPath
built at ad1b711 with Path.tilt_algebraic proved. See ROUTE for the signed
limits. Reproduce all signed face and infinity certificates by running

    PYTHONPATH="$PWD/swarm/X204:$PWD/swarm/X157" swarm/sw run X226 swarm/X226/at_infinity.py --check

No assumptions on the dimension or analytical continuation of the orbit.
The norm currently depends on Path.fast_center, Path.fast_grading, Fast.first,
Fast.second and Fast.pair. Five new fast files and the order-three generator
are drafts under test. Run early.py with the same settings as at_infinity.py.
AlgEmbedding will transfer just a differential embedding of the seven-coordinate
field to all rows via the six uncorrected equations. AlgWindow/Start/FastJets
handle finite products, Riccati and the arclength jet recurrence. AlgEarly
reads the four rows through order three. The idea is to cancel the logarithmic
shifts with Ends after each comparison, using L applied to Q₃ to get
2 L V₃ = X₁ L V₂ without a full solution. Then L N₃ = 32 X₁ L V₂ / 3.
M₃ gives flatness, C₃ the third log defect. X157/fast gives the higher rows.
An incremental build here waits for a slot, lately about 3–6 minutes.
The wrapper sync cannot write the sandboxed git index. Commit the named
files explicitly first, then use swarm/sw sync X226 and verify git status.

10:00 No GAP. ORCH instructions through 08:44. At 2417687 built
AlgEliminate, AlgMoments, AlgEmbedding and AlgEarly. The order-three
extraction took 636s here after simplifying before projection. The
remaining code is under test via the ordinary incremental build

    SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw lean-pressure X226 lake build QS.Proofs.TransverseAlgTableJets QS.Proofs.TransverseInvPath

Run from the worktree root. Then check TransverseAlgTableRows and
replace the temporary Rows.moment_input in AlgBranch by importing
AlgTableRows and using h.moments s. Regenerate the fast files via

    PYTHONPATH="$PWD/swarm/X157:$PWD/swarm/X226" swarm/sw run X226 swarm/X226/late.py
    PYTHONPATH="$PWD/swarm/X157:$PWD/swarm/X226" swarm/sw run X226 swarm/X226/table.py

The latter includes generate_high.py, using the X204 row conventions,
the solved jets of X157, and independent exact jet calculations in
fast_higher.py. All 14 substitutions and 6 residuals agree exactly, the
formal verification is ongoing. See ROUTE for the simpler determinant,
the projection argument, the dimension bound and specialization at
the axis endpoint. The remaining geometric obligations are now
principal_direction (X153 P including exceptional H,L cases),
fast_center (X153 S starting at the axis) and fast_grading (X153 F).
No need for a degree bound on the coefficient field. The fast_center
target includes the normalized angular curve, not merely its limit.


10:54 No GAP. INBOX through 08:44. At 050092d, the incremental build
of QS.Proofs.TransverseInvPath passes. The fast-branch calculation
including all remaining moment comparisons passed at b3149bc. Tilt
is proved with standard axioms only. Six open geometric targets in
TransverseInvPath feed Path.norm_algebraic. See ROUTE for their
roles and for the valuation argument replacing the generic angular
implicit function step. In particular, this step uses the V disk
rows directly, does not assume algebraicity, and is finished for
every nonstationary point at the initial place. Use checks.txt for
all generated code, including the rename of higher.py to
fast_higher.py to avoid a collision with a source dependency.
All eight --check commands succeeded. The scripts emit only proof
modules in the assigned namespace.


11:19 No GAP. INBOX through 08:44. Last Lean commit 8fc78a5. Incremental
build of QS.Proofs.TransverseInvPath passed. The scratch Axioms.lean
uses #print axioms after importing that module. For Path.tilt_algebraic,
Path.conic_limit, Fast.Projective.listed, Fast.surface and Fast.exclude
the list is propext, Classical.choice, Quot.sound. Path.norm_algebraic
still uses sorryAx. There are six named obligations, one in
TransverseAlgFamilies.lean and five in TransverseInvPath.lean. Use
ROUTE.md, especially its closing sections. Ten generator checks have
passed, with commands and hashes in checks.txt. The full check command
is running or queued, with output in lean-pressure/scratch/final-check.log.

    SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw lean-pressure X226 check.sh

11:41 No GAP. Read INBOX through 08:44. Full pressure check passed
on 8fc78a5. Then a standalone test of the new compact-chart proof
passed, and I integrated that proof as e9335b1. Full check running
again on that revision, using the preceding command. See ROUTE.md,
last section, and polar_rows.txt for the exact corrections. The script
there needs the same PYTHONPATH as head.py. Its check passed. Of the
six obligations, Path.compact has now been replaced by Path.polar_rows,
which should be proved from Correct alone. The other five are unchanged.
The sandbox makes the index read-only in sw sync. Commit explicitly
with the approved git commands before invoking sync and verify clean.
