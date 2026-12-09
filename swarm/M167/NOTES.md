STATUS 00:03 | now: CompPoly, chunked D, ring cliff | since last: ring 10^3 unfinished after 20 min (4.9 GB); CompPoly kernel at 10^2: 12 s/3.7 GB (500x my checker), its 10^3 data elaboration hits heartbeats; cluster request kernel_big registered. NOTE for orchestrator: commit f9e2f08 (sw ask) took 37.5 MB of regenerable .lean files from pilot/gen_out; moved to scratch/M167/gen_out and deleted in this sync -- squash before merge if size matters | next: Dchunk3, v2 ladder rerun, ring at 553 terms, result.md

# M167 notes

Start 2026-12-08 23:11, limit 03:11. Pilot files: `pilot/` (generator `gen.py`, cores `core_src.lean`
(structural recursion; used by `kernel` and `native` files) and `core_rec2.lean` (List.rec + direct Nat/Int ops;
`kernelrec` files; `core_rec.lean` = v1 of it, 25% slower)). Generated files in `scratch/M167/gen_out/` (not in git; regenerable:
`swarm/sw run M167 swarm/M167/pilot/gen.py ladder w5 w50 A234 dladder dchunk jets m152 ring comppoly`).
Runner: `pilot/run.sh <file> [timeout] [memGB]`, `pilot/batch.sh t m names...`; logs `pilot/logs/`; summary
`python3 swarm/M167/pilot/table.py`.

## Done (all internally checked; each pass has a control that the checker rejects)

- Libraries: CompPoly (Verified-zkEVM, HEAD 5f57cef, toolchain v4.36.0, same Mathlib rev fc4f59e5) builds:
  MvPolyEquiv + Operations (20 files) in 36 s, 1.3 GB (project in ~/Code/lean/M167_libs, outside the repo).
  WuProver/MonomialOrderedPolynomial: pins v4.29.0-rc8, requires WuProver/groebner (same pin) and `import Mathlib`
  (7 GB): not built (port needed; over budget).
- Raw literals (`nat_lit`, `Int.ofNat`/`Int.negSucc`): typeclass inference 11.4 s -> 2 ms at 2.6k terms.
  `Elab.async false` for sequential timing.
- Results so far: see `python3 swarm/M167/pilot/table.py`. Kernel cost ~0.27-0.5 ms and ~35-50 KB per term
  product; memory is the binding limit (6 GB ~ 1.2e5 products). native_decide < 1 s everywhere; its cost is the
  compilation of the data (LCNF+IR ~2 s at 2e4 terms).
- native_decide shows in #print axioms as `<thm>._native.native_decide.ax_1` (not Lean.ofReduceBool).
- Kernel route: axioms [propext] only with core_rec2 (core_src: propext, Classical.choice, Quot.sound via BEq Int).

## Dead ends

- `decide +kernel` on the brecOn (structural) core: works, 25-40% slower and more memory than List.rec version.
- OfNat numerals in data: elaboration dominated by typeclass inference.

## Next

- ring at 10^3 (A1L3_ring) running; CompPoly CP_A1L2/L3; Dchunk3_kernelrec; rerun A1L2/3/4_kernelrec (v2 core);
  cluster request kernel_big (cluster/README.md) -> sw ask.
