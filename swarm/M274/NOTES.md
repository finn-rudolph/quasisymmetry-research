STATUS 10:04 | now: looking for a filling with a torus of constant strength | since last: QS.Rigidity, its English text, the witness (proved) and scope lemmas built and committed at 0b3c675 | next: blind packet, result.md

## For a fresh agent

- Hypothesis reading chosen: on each torus, strength constant OR a primitive representation (the graph text and the
  review's scope; X186's proof builds the joint angles on constant tori itself). The paper wording (a periodic profile,
  possibly constant, in a joint chart on every torus) implies it.
- New definitions go into `lean-pressure/QS/Defs/QuasisymmetricFilling.lean`; the frozen `IsRegularLabel`,
  `IsPrimitiveRepresentation`, `IsAxisCircle`, `IsRotationSymmetry`, `HasPreferredHelicity`, `ForceFreeProfileOn`
  are reused. No companion statement is imported.
- Witnesses: the three examples of 41 and 43 (all tori vary). The graph has no filling with a torus of constant
  strength (0eb11dc3 has no axis; fc0f10e6 makes no existence claim).
