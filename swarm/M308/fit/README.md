# Fit test of X318's draft `QS.FiniteOrderFrontier_of`

`FiniteOrderFrontier_of_fit.lean.txt` proves X318's draft assembly
(B4.4a ∧ B4.4b ∧ B4.4c → B4.4, either known side), as written at X318 `cc66f2c`.
It was checked as `lean-pressure/scratch/M308fit.lean` with these files placed temporarily in the
worktree and never committed in `QS/`:

* X318 `cc66f2c`: `QS/Defs/IsodynamicJoin.lean`, `QS/Statements/FiniteOrderFrontier_of.lean`,
  `QS/Statements/IsodynamicZeroPairingJoin.lean`, `QS/Statements/IsodynamicNonzeroPairingJoin.lean`
* M304 `a5b7d86`: `QS/Proofs/FrontierBand.lean` (`leaf_sep`, `regularBand_sep`, `jointFamily_sep`,
  `isBandInterval_self`, `isBandInterval_trans`)
* M303 `d6ac9fb` (second run only): the seven B4.1 proof files

Results (`lake lean scratch/M308fit.lean`):

| Run | `QS.M308Fit.assemble` |
|---|---|
| M308 branch (B4.1 stubs) | `[propext, sorryAx, Classical.choice, Quot.sound]`, sorry only via `SymmetryOfMatch.proof`, `FamilyTranslation.proof`, `TranslationDefect.proof` |
| with M303's seven proof files | `[propext, Classical.choice, Quot.sound]` |

In the second run `FiniteOrderCommonLine.proof`, `CommonLine.above`, `TranslationAction.regularAngularAction`
are also `[propext, Classical.choice, Quot.sound]`.

The draft statements fit as they stand: the collar `E = (t₀ - δ, t₀ + δ)` from B4.4a is used as both the band
interval of the `IsoJoin` and as `D`. Every field of `Valid` is filled from B4.4a, the companion 35 / B4.1 lemmas
and the frozen `FrontierSetting`. The nonzero-pairing family is the given translation restricted to the collar, with the
action from `TranslationAction.regularAngularAction`. No change to the drafts is needed.
