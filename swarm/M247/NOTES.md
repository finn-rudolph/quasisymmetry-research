STATUS 17:35 | now: reading sources, planning QS/Proofs/CoreVariation* | since last: start | next: write the setting structure and identities (2)–(4)

# M247 notes

Target: the shared variation identities X154/continuation (2)–(7) for a fixed rotation
`R = rotationField o e` (any o, e), in new modules `lean-pressure/QS/Proofs/CoreVariation*.lean`.
Consumers 37, 38, 39 stay unchanged.

Plan
1. `CoreVariation.lean`: definitions (H, a, U, V, u, d), a local setting structure on an open W
   (smoothness, div B = div K = 0, force balance, [K,B] = 0, KF = Kp = KA = 0, DA = 0, A ≠ 0),
   pointwise identities (2), (3), Da = -u/A, DB B = ∇H.
2. `CoreVariationLaplace.lean`: (4) Δu + 2 tr(M ∇V) = 0.
3. `CoreVariationCore.lean`: the setting from IsAngularFilling + HasCoreData on an open W ⊇ Γ.
4. (5)–(7): O_j remainder identities; named lemmas if not proved.
