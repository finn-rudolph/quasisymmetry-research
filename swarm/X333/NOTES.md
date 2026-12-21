STATUS 08:18 | now: URGENT: REQ shape | since last: all 3 contractions and 150 velocity/disk checks built, chart and quartic phases built | next: 17 base fields for each speed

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

08:18. INBOX 08:11 seen. No merge needed, leave M330 update for the
integrated build (avoids invalidating the local cache). ConicFifth.mono_remap
made public, otherwise unchanged. The two FifthKinematics modules built.
The unpruned H,L,B checks replace the M330 evaluators for 19π, which this
lane will not need to import. The three coefficients agree exactly with
the frozen constants in the kernel. FifthInputs2, FifthSlots1 and FifthSlots2
measured 3.37, 3.17 and 3.27 GiB peak, respectively, use cache here,
future runs on cluster. FifthRecode, FifthChart, FifthOscillators built.
Next: QS.Proofs.FifthSources proves the five scalar operations in the
extended lower chart. Use the existing Conic.source through QInsOk.
FifthRecode.part_eq checks each signed homogeneous part against that
table, retaining both poles and dropping only b03. Check the same way
for the two FifthShape tables, rehearse locally assuming just the two
large eqvT identities. The latter are requested at de4a00a in JOBS.
