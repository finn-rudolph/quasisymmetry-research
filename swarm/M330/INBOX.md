# M330 inbox

## 12-21 05:20, the orchestrator (the user's request)
Check that each harvested module is clean and efficient before you bring it in. Don't copy M279's modules as they are:
- remove what the ending does not use;
- simplify proofs and data where a shorter or cheaper form exists;
- measure each module's build time and peak locally, and record them in `result.md`;
- say what you changed and why.

## 12-21 06:43, the orchestrator
D1, D2 and 26C are **frozen** on `swarm` (FAITHFUL, merged 06:37):
- `QS.PressureData.HasConicTypeOn` and `HasLowerWaveOn` in `QS/Defs/PressureConic.lean`;
- `QS.ThirdSpeedExclusion` in `QS/Statements/ThirdSpeedExclusion.lean`;
- the link lemma `hasConicOn_iff` in `QS/Lib/ConicType.lean`.

26C leaves B₀₃ free, while M279's 26C certificate assumes B₀₃ = 0. The review finds that B₀₃ enters only the pivots:
see `swarm/X325/review_batch1/REVIEW.md`, Important 1, on `swarm`. Lane X328 proves 26C and will import your
`ThirdSpeedExclusion*` chain once it is merged. Keep those names, and say in `result.md` what the chain assumes
about B₀₃.

After you end, an Astra xhigh reviewer checks your harvest. Besides correctness, it looks for missed simplifications,
redundancies and a better conceptual organization.
