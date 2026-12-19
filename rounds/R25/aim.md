# Round 25 — aim

> simplify the proof and formalization of the pressure theorem + formalize the extension of X186

The user, 19 December 2026. Agreed the same day:

- Aim at a conceptually simpler proof and a faster, lighter Lean build. Restructuring the proof
  and discarding code are allowed. The number of lines does not matter. Calculations stay in
  `QS/Data/` and applications in `QS/Proofs/`.
- Only the top theorem [`QS.PressureRigidity`](../../lean-pressure/statements/PressureRigidity.md)
  and its witness stay frozen. The 43 companion statements may be replaced.
- The extension of [X186](../../swarm/X186/result.md) (fact `fc0f10e6`: constant field strength
  allowed on regular tori) becomes a new theorem beside `QS.PressureRigidity`. Its proof need
  not go through `QS.PressureRigidity`.
- `QS.Rigidity` takes the shape of Theorem `thm:main` of the user's paper, stated rigorously: one notion of
  quasisymmetry on each flux surface, with no split by strength. It assumes that B is nowhere zero on U.
  Conclusions beyond the paper's are welcome where proved.
