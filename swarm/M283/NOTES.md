STATUS 08:05 | now: planning the Lean proof of QS.FillingBand (B1) | since last: read brief, rules, sources | next: scratch checks of Mathlib names, then lemmas

## Plan (M274 REVIEW items 4, 6, 7)

File `lean-pressure/QS/Proofs/FillingBand.lean`, imports only Defs + JointBoozerChange/Frame.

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
