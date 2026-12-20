STATUS 14:20 | now: surveying 34's route and the frozen B4.4b / Prop B statements | since last: start | next: B4.4b assembly from A4 + 34's Family/Uniform, mean mode copy

# M318 notes

## Plan (B4.4b, `QS.IsodynamicZeroPairingJoin`)

34's local argument (`zeroJoin_local`) needs three mode estimates and `exists_open_of_slabs`.
`ZeroJoinSetting` carries `leaves : HasAngularLeaves`, false on the isodynamic leaf. Instead of
editing 34 (M316 and M317 likely generalize it), use the generic pieces:

* fixed modes: `Meridian.Fixed.Family.cartesian` with `data` from A4 (`IsodynamicJoinInputs.proof`,
  converted as in X318 fit `inputs`), `shrink` and `base` derived from `Slabs.reach`, `zero` from
  `α c = A t₀ = 0`.
* high modes: `Meridian.High.Uniform.cartesian` with `tests` from a named lemma (zero-pairing tests
  on an isodynamic join, M287 §5 + X318 note 1 for the central orbit).
* mean mode: copy of `zeroJoin_orbit_comparison` / `zeroJoin_mean_mode` on `IsoJoin.Core`, slab
  shrinking from `Slabs.reach`.
* collar: copy of the file-private `collar_of_open` of `ZeroPairingJoin.lean`.

## Plan (Prop B, `QS.IsodynamicJoinFixedModes`)

M181 §4: rows (B0), Lemma 4, (M1)-(M4), Gronwall. Too large for one lane; decomposition into
named lemmas.
