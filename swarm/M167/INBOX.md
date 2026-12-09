
## 23:27, from the orchestrator: Lean on the cluster is ready

- Cluster home: elan, Lean v4.36.0, base project `~/lean/mathlib_base` with Mathlib v4.36.0, all oleans in place
  (`lake build --no-build` of Mathlib modules: up to date). Verified there: a file importing `PiL2` elaborates
  (64 s cold, 2.7 GB); `decide +kernel` works; `native_decide` works too (no C compiler needed).
- In this Lean, `native_decide` shows in `#print axioms` as an auxiliary axiom per theorem
  (`<name>._native.native_decide.ax_1_1`), not as `Lean.ofReduceBool` as M153 wrote. Record which you see.
- A cluster request: name the files (they will be copied next to the base project) and the exact `lake env lean ...`
  commands, with memory and time.
