# How the pressure theorem fits together

The [44 planned statements](../rounds/R24/formalization/companions.md) follow
three questions. Why is the axis a circle? Why does a rotation then preserve
the field near the axis? Why does that same rotation persist throughout the
solid torus? The diagram shows how the arguments fit together mathematically.
A box can be proved under hypotheses established later by another box.

```mermaid
flowchart TD
  charts["01–02 · Joint Boozer angles and a circle action"]
  defect["03 · Transport and the symmetry defect"]
  core["04–07 · Extend the action and split by Hessian rank"]
  circle["08 · Closed curve with constant Frenet data"]
  zero["09–11 · Rank zero<br/>Periodic moments"]
  one["12–16 · Rank one<br/>Transverse and binormal kernels"]
  disk["17–19 · Rank two<br/>Disk coordinates and pressure equations"]
  particular["20–23 · Particular solutions"]
  clock["24–26 · Curvature and phase on a curve"]
  independent["27–28 · Independent curvature and phase"]
  p6["29–30 · Sixth-level rigidity and circularity"]
  time["31 · Analyticity in magnetic time"]
  join["32–35 · Propagation on regular tori"]
  formal["36 · Rotation to all Taylor orders"]
  actual["37–40 · Rotation on an open tube"]
  all["41 · One spatial rotation preserves the field and every torus"]
  hel["42 · Preferred helicity"]
  ff["43 · Force-free current profile"]
  result["44 · Full theorem"]

  charts --> defect & core
  defect --> core & join & formal
  core --> zero & one & disk
  circle --> zero & one & p6
  disk --> p6
  particular & clock & independent --> p6
  time --> join
  formal --> actual
  join --> actual
  zero & one & p6 --> all
  actual & join --> all
  all --> hel & ff & result
  hel & ff --> result
```

**Where the branches meet.** The proof of local rotation assumes a circular
axis. Any of the three rank arguments can supply it. The continuation theorem
works on regular tori, so its proof can proceed before the circularity arguments
finish. In particular the proof of continuation cannot invoke the final theorem.

**Where the build can split.** The algebraic arguments in 20–28 can use the
equations as hypotheses. Item 19 must derive those equations for physical
fields. This separates the geometric derivation from the large polynomial
computations. The final application must account for both.

**What to audit.** The [register](STATEMENTS.md) tracks the files and reviews.
An import can provide only a definition. To check logical independence, follow
the constants in the proof terms from `QS.PressureRigidity.proof`, including
auxiliary lemmas. Inspect its transitive axiom list and compare the statement
with the frozen challenge.

## Checking that certificates can be replaced

Run `python3 lean-pressure/interfaces.py --files` from the checkout root.
Add the path to a different worktree's `lean-pressure` directory to inspect
a pending statement review. For each planned statement on disk the audit
follows direct and indirect project imports and fingerprints every input file
including the statement itself. It flags imports of generated data, proofs
or tests. Inspect the listed definitions for any checker-specific assumptions.

A new certificate for the same mathematical claim should leave the fingerprint
unchanged. A change to an imported definition, even a comment, changes its
fingerprint and deserves inspection. The tool reads source files. The register,
review and Lean checker remain the evidence for faithfulness and proof status.
