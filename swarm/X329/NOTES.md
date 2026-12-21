STATUS 09:38 | now: DONE 23F from 19π | since last: proof 33932245 passed with standard axioms on FullSpeedTest_of | next: ORCH integration with X333

X329, branch X329. BRIEF.md and pressure guide apply. Clock 07:07 to 12:07.
23F takes 19π as a parameter. Use Conic.orbit, Orbit.independent on 19π
and the given triple. Derive F,D,Hreg,L83 and use regular_tests_excluded.
Sources X324 NL1a and chain_check.txt, X328 interface. No mathematical gap.

80b662a corrects QS.Lib.ConicChart.tau. At full speed only, s.den - s.num
is zero. A literal zero term in the sparse input survived arithmetic and
made the finalCheck fail on Q2. Filtering zeros confirmed the row, and
omitting the zero term in tau made the original check pass. Other speeds
compute the same three terms as before. This shared file causes a rebuild
when integrated. Keep X328 and X330 on their existing revisions for their
own jobs. First-column test with the fix 3.83 s wall, 1473728 KiB peak.
The request uses the X328 driver at ba5dd32 with the names changed.

M330 needed now (CertStep, FullSpeedTest*). Please tell X330 I am
providing QS.Lib.ConicFifth with the reindexing into Conic.base and D3
uniqueness. Proposed API QS.Conic.fifthPoly p for any p using fewer than
22 slots (incl. raw tests), QS.Conic.eval_fifthPoly h (p := p) hb giving
eval (base ...) (fifthPoly p) = eval (Pressure.FifthValues.point ...) p
for hb : Products.below 22 p = true. Applications need eval_below for
M330's raw tests at pt1. Both B13 and B31 pivots appear dispensable in 23F.

Like X328/jets, the staged jets driver needs the 649ca1a correction
(check.log in scratch). Corrected in this branch after 80b662a.

4ee80d1 contains lean-pressure/QS/Lib/ConicFifth.lean as proposed. Scratch
version with the two relevant M330 definitions copied at 668cc93 passed.
Build after merge. Please tell X330 to take just this file for the common
interface, also useful in 29′ for Orbit.expansion_unique and Orbit.fifth_unique.
X329/jets submitted as 33926464.

M330 merged as bf476aa. The two lanes use the same ConicFifth.lean at
4ee80d1. For X330 and X328, also available at 69f47f8 if desired,
QS/Lib/ConicSlots.lean now has Arc.selected h (Or.inr rfl) hne hc giving
V = 0 ∨ d.profiles.j₂ = 0 for .half, and p5Rows h hp checks2 checks3 checks4
giving P5Rows d J A w U V pQ2 pQ3 pC32 pQ4 pC42 pC43 with the same six
fields as the private Rows in 26C. The latter is the generalization
of 26C's rows lemma. The gen/conic_pivots.py at 69f47f8 is X330's
c2bc71f with fifth_poly(data) extracted from its half_speed_pivots.fifth.

Fourteen solves suffice for 23F. No B13 or B31. Relevant terms drop
on U=B11=0. Use the actual 19π numerators and raw tests directly
via fifthPoly. Local scratch test as one file with just the jet
coefficients (no column checks) and all the pivot checks 10.31 s,
1744816 KiB peak, inputH_check and inputL_check use propext only.

572441c is the full 23F proof candidate. Conditional scratch run (Local.lean,
three kernel jet equalities as parameters, all nineteen other combinations)
passed, standard axioms on FullSpeedTest_of. Sole inherited sorryAx on
FullSpeedTest.proof is the call to ConicFifthSlots.proof (19π). Test driver
--small proof passed too. The full targeted builds and axiom checks remain.
X330 took the three shared files (ConicFifth, ConicSlots, conic_pivots.py)
unchanged at 3fb3df7. X328 can reuse p5Rows when convenient.

Jobs 33926464 (jets 80b662a) and 33926912 (proof 572441c, afterok jets).
Both generator commands replayed at 572441c exactly. check.read_register,
hashes (203 frozen, 2 X329), check.forbidden on 6 changed Lean modules,
and closure against X313.price.skip (0 of the 101 retired modules among
56 dependencies including root) passed. The only sorry in that closure
is ConicFifthSlots.proof. No local clean build. Pressure guide supersedes
the generic end check. This sandbox mounts index.lock read-only, hence
explicit git add/commit with approved git prefix then swarm/sw sync X329
(nothing new left to commit).

The last queue snapshot at 07:36 reported both jobs pending. The
orchestrator reported a cluster login outage. While waiting I added
swarm/X329/cluster/rehearse.sh. It keeps Q₂ and gives a reproducible
conditional check with only the degree-three and degree-four equalities
and 19π as premises. Output in cluster/rehearsal.txt. No changes to
the Lean tree since 572441c.

Two additional scratch checks during the login outage. The rehearsal
passed against the second M330 (b5c18c8) too. Separately, reusing X333's
fourth shape (de4a00a) in the P5 row check works in the conditional
proof. For a common optimization of 23F and 23H after X333 lands, replace
`(four .full)` by `FullShape.displacement` in checks4 only, import
QS.Data.FifthShapeFull, and generalize ConicSlots.p5Rows to take
`{Y : TTab} (hY : RepT (vars d A w U V) J B (Pressure.shape d 4) Y)`
after hp. Replace (four s) by Y and (four_ok h) by hY in that lemma.
Supply `(repT_eqv (env h).guards (four_ok h) FullShape.check)`.
Same with .half and HalfShape. This reuses the costly degree-four
advance in 19π and both columns jobs. It saves CPU in principle, wall
savings unknown, as jobs now parallel would be sequential. No change
to the queued builds. The variant still needs the two kernel checks
and X333's shape equality and is for benchmarking only.

Watcher event 08:34 reports the same 10 s failure across X328–332.
Waiting for the Slurm log from ORCH. If this is a shared infrastructure
failure please rerun both jobs with the original archives and drivers.
No Lean or script error inferred from the queue status alone.

ORCH diagnosed the shared scratch file limit in X333's inbox. X333's
thin_cache.py at 6ace16d also works for both X329 stages. Optionally
replace just the cp -a in a fresh output project by
`python3 "$thin" . "$cache" QS.Data.FullSpeedLowerJets` for jets,
`python3 "$thin" . "$cache" QS.Proofs.FullSpeedTest` for proof,
where thin is the absolute staged path. Local --dry with source and
donor both lean-pressure gives 40 modules, 624 files (jets), 56 modules,
848 files (proof). Same archives and standard cached Lake builds.

Main JOBS at 08:54 confirms `tar: … Disk quota exceeded`. ORCH has
freed scratch space and resubmitted 33932244 (jets) and 33932245
(proof) with the original archives and drivers, unchanged.

Jets passed. See 475d1c1:rounds/R25/cluster_out/X329_jets/jets_33932244.txt.
The FullSpeedLowerJets build at 80b662a took 329.57 s wall (300 s Lake
module), 287.49 user, 13.25 sys, 23571692 KiB peak. Separate direct
profile 317.41 s wall, 264.11 user, 31.78 sys, 23660236 KiB peak, 295 s
type checking. No individual check approached 15 minutes. Keep this
straightforward proof. No reason now to defer to the X333 shape tables.

Proof passed at 572441c. See 0572191:rounds/R25/cluster_out/X329_proof/proof_33932245.txt
and result.md. Only inherited 19π in the wrapper. Keep the ConicChart
zero fix and accept X333's public mono_remap in ConicFifth on merge.
No jobs outstanding.
