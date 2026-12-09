STATUS 00:37 | now: CompPoly at 10^3 (raised heartbeats) running; chunked R7-jet file ready | since last: kernel_big back (R7jet kernel 84 s/14.9 GB, A2D-A4D 38-71 s/7-12 GB, natives pass; A1w50 hit kernel maxHeartbeats); kernel_big2 + ring_big asked; ring in prefix form passes at 2579 terms (infix statement is the cliff); result.md drafted | next: R7jetC under 6 GB, cluster results, finalize result.md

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

## Later findings (00:00-00:37)

- Cluster kernel_big: see result.md table. The kernel obeys maxHeartbeats (A1w50: (kernel) deterministic timeout
  at 200000 after 157 s). A2D-A4D: theorems checked, exit 1 from fld1 not noncomputable (fixed in gen.py).
- ring: infix statement elaboration (binop%) is the cliff (553-term statement with `sorry` > 10 min); prefix form
  (gen.py `ringp`): 553 terms ring 1.4 s, 2579 terms ring 6.7 s / 70 s wall / 3.5 GB.
- olean: A1L4 kernelrec 5.1 MB, native 65 MB (compiled data).
- Dchunk3: D(R1) in 3 chunks, peak 3.05 GB (memory freed between declarations).
- gen.py `jetsC`: R7 jets with every intermediate stored, D-steps chunked at 60k D products, assembly in 3
  stored partial sums (19 theorems, one file).

## Next

- ring at 10^3 (A1L3_ring) running; CompPoly CP_A1L2/L3; Dchunk3_kernelrec; rerun A1L2/3/4_kernelrec (v2 core);
  cluster request kernel_big (cluster/README.md) -> sw ask.
