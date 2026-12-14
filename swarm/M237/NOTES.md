STATUS 16:10 | now: second route (union of 35's band symmetry with the axis) | since last: 41 assembled (AngularAssembly.lean), implication axiom-clean, check.sh PASS, commit 1090d12 | next: axis-union lemma, interface test, result.md

# M237 notes

Route (41 = `QS.AngularRigidity`):
1. `fill.isRegularBand` (M235, PropagateCore) and `fill.angular` give the inputs of 02 on `U \ Γ`.
2. 05 on that action gives `HasCoreData` (orientation ε).
3. 06 on the core data gives `HasPrimitiveSignature Γ K Ψ d σ`, `d ∈ {0,1,2}`.
4. 11 / 16 / 30 by `d` give `IsAxisCircle Γ o e κ⁻¹`.
5. 40 on the same core data gives `n = ±e`, `t₀ ∈ I`, the open tube `Γ ∪ {s < t₀}`, `K = R` on `Γ` and on leaves below `t₀`.
6. M235's `eqOn_and_symmetry_of_tube` (takes 35) gives `K = R` on `U` and `IsRotationSymmetry U Γ B s I o n`.
7. `IsAxisCircle.neg` (CoreRotationBasics) for `n = -e`.

Write tool is refused in this session; files are written with shell heredocs.
