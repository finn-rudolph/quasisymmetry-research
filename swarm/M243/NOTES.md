STATUS 17:33 | now: done; result.md written | since last: check.sh PASS on c7b0053 (0 forbidden, 59 sorry declarations, none in MomentTransverse*, 11673 axioms checked); part (b) proved: transverse_first, transverse_second | next: none (integration of first_moment/second_moment with M242 is ORCH's; see the import note in result.md)

# M243 notes (part (b) of M230: transverse derivative of the trace identity)

## Route
- `Ω = d(tr(DB)² + |DB|²)(B) + 2Σ⟨DB DB u, DB u⟩` (`omegaFrame`), `Φ = tr(DB)² + |DB|²` (`sqFrame`),
  `Φ₃ = Σ⟨DB DB u, DB u⟩` (`cubeFrame`), `Σ_u D²ζ(u,u)` (`lapAccel`).
- On the core, commute the transverse derivative past `B` along `η`:
  `dΩ(v) = (dΦ(v))' - dΦ(v') + dΦ(DB v) + 2dΦ₃(v)` (`fderiv_omegaFrame_curve`).
  For `V = kL`: `V' = DB V`. For `W = N/k`: `DB W - W' = 2T - (2y/w)V`.
- `dΦ(v)`, `dΦ₃(v)` for `v = N, L` from the second-order frame of `B` (D²B on the core), whose
  components are in `MomentTransverseSecond` and `MomentTransverseNormal` (all proved; derived in `sym/frame2.py`).
- Rows: `dΦ(V) = -8S' - 6(wτ)'`, `dΦ₃(V) = 3(wτ)''`;
  `dΦ(W) + 2Φ + 8(G/w - Cy) = h`, `-2dΦ₃(W) - 12y(wτ)'/w = h'`,
  `h = 18w - 12λτ + 18τ² + 6x² - 6x' + 30E - 3λ²/2` (identities modulo E' = E'' = 0).

## Files
- `lean-pressure/QS/Proofs/MomentTransverseOmega.lean`: defs, calculus, link to M230.
- `.../MomentTransverseJets.lean`: curve jets (k, x, τ, w) and their derivatives.
- `.../MomentTransverseSecond.lean`: the mixed second-order frame D²B(T, ·).
- `.../MomentTransverseNormal.lean`: Dβ on the core, D²β symmetry, d(curl B) on Γ, D²B(N|L, N|L).
- `.../MomentTransverseSums.lean`: frame sums, values of dΦ, dΦ₃ in V and W.
- `.../MomentTransverseRows.lean`: the two evaluations.
- `swarm/M243/sym/`: sympy derivations and checks (`frame2.py`, `rows.py`, `rows_lean.py`, `sums.py`).
