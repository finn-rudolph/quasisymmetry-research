STATUS 08:10 | now: DONE, QS.FillingBand PROVED (standard axioms only), result.md written | since last: whole proof in lean-pressure/QS/Proofs/FillingBand.lean, no sorry, no GAP | next: none (orchestrator: combined check.sh)

## State

- `lean-pressure/QS/Proofs/FillingBand.lean` proves `QS.FillingBand.proof` with no `sorry`.
  `#print axioms`: `propext`, `Classical.choice`, `Quot.sound` (also for the witness proof and the two
  exported lemmas). Builds from the cache in about 8 s; nothing imports it yet.
- Exported for other lanes (pressure-free, only `FrameHyp`):
  `QS.JointBoozer.contDiff_of_isJointChart`, `QS.JointBoozer.inner_curl_gradient_of_isJointChart`.
- Checks done: targeted `lake build QS.Proofs.FillingBand QS.Proofs.FillingBand_witness`,
  `#print axioms` (scratch/M283.lean), forbidden-construct filter of `check.py` on the file (no hits),
  sha256 of the frozen statement and its five definition files against `STATEMENTS.md` (all match).
  No package-wide `check.sh` (52 stale heavy targets; the orchestrator's combined check).

## Plan that was carried out (M274 REVIEW, items 4, 6, 7)

1. `IsEquilibrium U B p`: fields of `IsMagnetohydrostatic` + `nonzero`.
2. V open: Γ = range of a periodic continuous γ is compact.
3. `FrameHyp V B s` from the filling.
4. Chart bootstrap: `fderiv X u = fst.smulRight (W₁ (X u)) + snd.smulRight (W₂ (X u))` with the smooth
   frame fields `W_i = frameField B s b_i c_i` (`chart_fderiv`); induction with `contDiff_succ_iff_fderiv`.
5. Current tangency: chart through x, X is C², `B(X)·X_θ`, `B(X)·X_φ` constant, symmetric second
   derivative ⇒ `curl B · (X_θ × X_φ) = 0`; `X_θ × X_φ = det/|B|² ∇s`.
6. Leafwise pressure: `∇p = curl B × B` is normal; `p ∘ X` has zero derivative.
7. J = Ioo 0 (sSup J): open (submersion), ord-connected via the label extended by 0 on Γ, continuous on
   the connected U.

## Practical notes for a fresh agent

- Keep the shell's working directory at the worktree root: after a `cd` elsewhere, Edit/Write and
  `swarm/sw` calls were refused by the permission mode.
