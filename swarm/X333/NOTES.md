STATUS 08:01 | now: URGENT: REQ shape | since last: X328 recurrence and X324 response tested, fourth-shape checks de4a00a | next: shared shape to sparse products

X333. Start 07:55 EST, stop by 12:55. No inbox yet. No GAP.
See BRIEF.md and rules/lean/PROOF_LANE.md with the pressure overrides. Use
`swarm/sw run X333` and `swarm/sw lean-pressure X333 lake build ...`.
At handoff the orchestrator follows swarm/ORCH/WORKING_MEM.md, the repository
rules, lean/README.md and lean-pressure/README.md, including the user decisions.
The Lean proofs and generated data live only in lean-pressure.

X329 at d5482ca supplied the common ConicChart (zero term fixed), ConicSlots
and ConicFifth, byte-for-byte, also used in 23F/H. X328's Conic.four_ok and
gen/conic_lower.py give the same unpivoted cumulative fourth shape and sources
as 23F/H. The requested kernel check uses eqvT for exactly that cumulative
table, reusable by X329/330 for the fourth-row checks. Both degree-two checks
passed together (7.07 s, 1538532 KiB peak, conic_shapes.py --small and lake lean
scratch/X333two.lean). Structural files through FifthResponse lake-built.
Plan the raw contractions with both poles and all upper inputs still present,
so M330's regular L,B evaluator tables are not needed. Keep CertProducts.
