# M253 result

GAP: none found.

Stopped on the ORCH wrap-up request (INBOX, 19:41). Final commit: `f7df714`, plus the notes and
result commit after it.

Check status: `lake build QS.Lib.RankDiskPhysical` succeeds on `f7df714`. The only `sorry`
warnings are `RankDisk.jet_velocity`, `exists_gauged_disk` and `rows`. The last full
`check.sh` PASS was on `a8d265e`. Because of the stop request, `check.sh` was not run on
`f7df714`. Remaining obligation: run `swarm/sw lean-pressure M253 check.sh` on the final commit.
Nothing is left uncommitted.

## Statement 12, `QS.RankDisk.reconstructed`

Proved except for one named sorry lemma:
`reconstructed := reconstructed_of_links hd hdiag` (`QS/Lib/RankDiskReconstructLinks.lean`). It holds
in both kernel orientations (V and L), with the actual definition of the free coefficient
(`actualShape_free`) and the linear terms from M244 (`RankDiskFrameLinear`).

- **Open: `RankDisk.jet_velocity`** (`QS/Lib/RankDiskReconstructVelocity.lean`). The statement is
  `Close 5 (actualField d) (d.data.velocity (actualShape d))`: the jets of the components of `B/F`
  in `(N/k, kL, T)`, through degree four, are `velocity` of the actual shape.
  - What it needs: write the displacement `X(l, x, z - s x) - γ(l) = (n/k) N + k v L + w T`. Then
    `dX(Y)` with `Y = q ∂ₗ - H̃_z ∂ₓ + (H̃ₓ + q s' x) ∂_z` has the components of `velocity`. This
    uses Frenet–Serret (`RankDiskFrame`), the `l`-derivative of jets (`D`, which needs joint
    smoothness of `X`), `longitudinal ≡ q` (`longitudinal_close`) and `jet_potential` (proved).
  - How it is used: it is the only input for `jet_norm`, `jet_area`, `jet_tangent` and `jet_curl`.
    All four are proved from it (`norm_of_velocity`, `area_of_velocity`, `pairing_of_velocity`).
- Proved this lane:
  - Pivots and induction: `RankDiskReconstructStep`, `RankDiskReconstructInduction`.
  - Jet calculus: `RankDiskReconstructJet`, `RankDiskReconstructCalculus`,
    `RankDiskReconstructShear`, `RankDiskReconstructComp` (`jetPoly_comp`, the jets of `f ∘ h`).
  - `jet_potential`: the jets of `H ∘ unshear` equal `potential` through degree five.
  - The source links `jet_normalized` and `jet_force`.
  - `jet_multiplier_flat`: all jets of `ρ ∘ unshear` vanish. It follows from `bounds` with
    power one (`RankDiskReconstructFlat`).
  - The area and pairing identities in the moving variables.
- Unchanged named sorry lemmas: `exists_gauged_disk` and `rows`. `rows_of_links` derives `rows`
  from the same links.

## Route departures

- The pivots are algebraic, and the V orientation selects its trial column through curl column 1.
- The branch hypothesis is not used in `reconstructed`.
- `hdiag` (`jet H 1 1 = 0`) is needed, because `potential` has no `xy` term. It enters through
  `jet_potential`.

## Proposed frozen statement changes

None.

## Noticed

- These lemmas are reusable for `rows`: `curl_step`, `rows_of_links`, the jet calculus,
  `jet_shear`, `jetPoly_comp`, the `JetEq` bookkeeping and `multDeriv_flat`.
- Some lines over 100 characters remain in Induction, Links, Step and Pairing. They are cosmetic,
  and `check.sh` passed with similar lines.
