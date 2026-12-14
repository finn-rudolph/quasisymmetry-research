# M191 result · a smaller certificate for the angular determinant

**No GAP.** Everything below is proved in Lean with no `sorry` and only `propext`, `Quot.sound` and
`Classical.choice`. All six kernels accept it, via `lake comparator --paranoid` and replay from preserved exports.
The cost depends on the representation. Stating the first factor of `a_21` over X155's primitive variables and
expanding it is killed at the 4 GB cap. The factored proof checks the same statement with 43 ms of elaboration and
2 ms of kernel time.

Code: `lean-pressure/QS/Lib/AngularDet{Defs,Krylov,Second,Order}.lean` and
`lean-pressure/QS/Tests/AngularDet{Direct,Factored,Negative}.lean`, as of commit `5fd23d5`. Lean v4.36.0,
Mathlib v4.36.0, lean4export 3.1.0, nanoda 0.4.17. Benchmarks in `bench/`, replay in `replay/`, sympy checks in
`gen/`. `swarm/sw lean-pressure M191 check.sh` gives PASS.

## 1. The identity and its role

X155 [determinant.md §2](../X155/determinant.md#2-leading-terms-in-a-formal-parameter) gives the top coefficient
`a_21` of the angular polynomial, up to sign, as the product of two `4 × 4` determinants. Companion 34
`ZeroPairingJoin` [776ed0e6] needs `a_21` to have finite flux order at each join point (REVIEW §§3–4). That feeds
the uniform high-mode estimate (11). The **first factor** is
`det [L_f M_f^3; L_f M_f^4; L_f M_f^5; L_f M_f^6]`, where `M_f` is the fast block of (17) in columns `(y,d,u,e)`
and `L_f` is the row (18). X155 §3 proves that it has a nonzero Taylor coefficient. The argument goes through the
cyclicity of real rows (the eigenvalues of `M_f^2`) and division by a common power. Here a reduction in the
mathematics first replaces that argument by a **closed form**:

* `det [L M^(s+i)]_{i<4} = B Q(x,z)^2 (-B Δ)^s` for every row `L = (0,x,z,0)`, with `Q = J x^2 - β B z^2` and
  `Δ = β J - a^2 B`. The proof uses `det_mul` for the shift and the alternation of `(d,u)` and `(y,e)` rows: the
  Krylov matrix is two `2 × 2` blocks.
* For the row (18): `Q(L_f) = 16 Δ B (β B f^2 Ŝ^2 - J m^2)`. The cross terms cancel, so the **first factor
  equals `-256 B_0^6 Δ^5 (β B_0 f^2 Ŝ^2 - J m^2)^2`**.

| Lean declaration | Content | Role |
|---|---|---|
| `firstFactor_eq`, `det_shiftedKrylov_fastBlock` | closed form for any `(d,u)` row and shift | required identity |
| `det_shiftedKrylov_ne_zero` | `B < 0 < βJ`, `(x,z) ≠ 0` ⇒ nonzero (cyclicity, all shifts) | required: §3 "cyclic" |
| `firstFactor_firstRow`, `krylovQuad_firstRow` | closed form at (18) | identity, stronger than §3 |
| `firstFactor_firstRow_eq_zero_iff` | zero ⇔ `Ŝ = m = 0` (given `f ≠ 0`, `B < 0 < βJ`) | stronger than "L_f = 0 iff m = Ŝ = 0" |
| `firstFactor_firstRow_homog`, `firstFactor_order` | in `ℝ⟦ξ⟧`: common factor `ξ^n` ⇒ exactly `ξ^(4n)` × a unit | required: "order 4a" (REVIEW §3) |
| `secondFactor_cancel` | (19) `a_s - p_u = -F_*(b_s + A m)` | second factor, cancellation in (20) |
| `det_observability_secondLeading` | leading system of (20): `det = 3Ġ^2 - 2GG̈` for any derivation | second factor (21), leading algebra |

The hypotheses are those of the source. Since `η = L^2/ρ^2 ≥ 0` ([continuation.md:64](../X155/continuation.md#L64)),
`B_0 = -ρ^{-2} < 0`, `f = c(1+η) ≠ 0` and `βJ = β^2(1+η) > 0` hold exactly on X155's patch `β ≠ 0`.

**Not formalized** (these are the dependencies of the theorem's use on unformalized steps): the closed system
(12)–(16), the formal degree count of §2 that makes `a_21` the product of the two factors, the identification of
flux Taylor series with `ℝ⟦ξ⟧`, the `O(ξ)` perturbation argument from the leading system to (21), the geometry
lemma and the analytic parts. No Lean statement depends on an unproved assumption.

**Numerical example, separate from the proof.** `gen/crosscheck_det.py` recomputes X155's own `fast` from
`check_det.py` at its six exact jets: four ordinary cases, the shear case at flux order 1 and the ratio case. The
closed form agrees exactly in all six, and every value is negative, as the sign analysis predicts.
`gen/first_factor.py` and `gen/sizes.py` check the closed forms in sympy.

## 2. Two ways to certify the same identity

The same Lean statement at three representations: R1 has `β a B J x z` as atoms (12 expanded terms). R2 has
`β a B J f Ŝ m` with the row (18) (18 terms, degree 33). R3 inlines X155 §1: `β = k - η zz`, `a = Aχ`,
`J = β(1+η)`, `f = c(1+η)` (1,041 terms, degree 49, coefficients up to 25 bits). The direct route unfolds
`M^3…M^6`, the row products and the Laplace expansion, then calls one `ring`. The shared route computes the rows by
the two row lemmas, so it never forms `M^j`, then calls one `ring`. The factored route instantiates the library.

Setup: single runs, warm Mathlib, cores 8–11, a 4 GB cgroup. Timings are from
`swarm/sw lean-pressure M191 lake lean <file> -- -Dprofiler=true`. Wall time and peak RSS come from `/usr/bin/time`
around `swarm/sw`; they include about 0.5–0.9 s of Lake start-up and give the largest process's RSS. Profiler times
are cumulative over threads.

| Route · representation | simp | ring | kernel | wall | peak RSS |
|---|---:|---:|---:|---:|---:|
| direct R1 | 825 ms | 96 ms | 153 ms | 2.89 s | 1.07 GB |
| direct R2 | 948 ms | 158 ms | 410 ms | 3.57 s | 1.11 GB |
| direct L1 (`a = Aχ`) | 919 ms | 174 ms | 199 ms | 3.16 s | 1.12 GB |
| direct L2 (+`J = β(1+η)`, 81 terms) | 933 ms | 593 ms | 699 ms | 4.80 s | 1.31 GB |
| direct L3 (+`f = c(1+η)`, 117 terms) | 932 ms | 1.06 s | 1.11 s | 6.73 s | 1.48 GB |
| direct R3 | 952 ms | — | — | killed at 21.2 s | > 4 GB |
| shared R3 | — | — | — | killed at 21.6 s | > 4 GB |
| direct R3 closed by `grind` (maxRecDepth 20000) | 1.01 s | — | — | killed at 30.2 s | > 4 GB |
| `ring` on the R3 right side alone | — | 5.65 s | 9.72 s | 47.3 s | 3.24 GB |
| **factored R1 + R3** (term instantiation) | — | — | 1.9 ms | 1.52 s | 1.02 GB |
| R3 by the R2 expansion and instantiation | 948 ms | 158 ms | 410 ms | 3.57 s | 1.11 GB |

The ring-only run also spent 9.84 s sharing common subexpressions and 10.2 s processing pre-definitions. The
"killed" rows are censored at the 4 GB cap: they are unfinished runs, not results.

**Diagnosis.** At R3, `simp` costs the same as at R1, and the Laplace expansion has only 5,156 monomials before
cancellation (`gen/ladder.py`). The cost lies in the proof term `ring` builds for the expanded **right side**
`Δ^5 W^2` over primitive atoms: 47 s and 3.24 GB for that side alone. Along the ladder L1→L3 the result grows
6.5×, `ring` 6.1× and the kernel 5.6×, roughly in proportion. Peak memory and the post-processing grow too (sharing
9.8 s and pre-definitions 10.2 s on the R3 right side), and the 8.9× step from L3 to R3 crosses the 4 GB cap.
`grind`'s ring solver does no better. Two cheap fixes remove the cost:

1. **Representation:** prove at aggregated atoms, then instantiate (`atoms_then_R3`). This uses no new mathematics.
2. **Factoring:** `det_mul` plus `2 × 2` blocks. Nothing is expanded, so the cost is independent of the
   representation.

Rows computed once as shared intermediates do **not** help, because the final normalisation dominates. The plan's
"never expand a factored right side" is the operative rule.

## 3. Module, audit and replay costs

| Measurement | Result |
|---|---|
| Clean build of the five modules, serial (`bench/modules.sh`) | Defs 2.8 s (first module, cold pages), Krylov 1.6 s, Negative 1.6 s, Factored 0.63 s, Direct 2.2 s; total 11.2 s wall, 10.4 s user, 1.18 GB |
| No-change rebuild | 0.93 s, 0.88 GB |
| Comment edit in the library | only the library rebuilds (1.6 s); Lake's early cutoff leaves the dependents |
| Warm imports of the library | 390–540 ms (once 4.2 s cold) |
| Library profile (`AngularDetKrylov`) | simp 1.98 s, ring 0.19 s, kernel 0.19 s (cumulative) |
| `check.sh` (whole project) | PASS, 6–22 s, at most 3.25 GB peak (the axiom audit) |
| Data generation | none. The pilot has no generated Lean data. The sympy checks take 0.1–4.8 s. |

**Independent replay.**

* I ran `lake comparator --paranoid` with challenge `replay/AngularDetChallenge.lean` (statements only, `sorry`,
  imports `QS.Lib.AngularDetDefs`) and `replay/comparator.json`. It runs all six kernels.
* 3 theorems, solution `QS.Lib.AngularDetKrylov`: 34.8 s wall, 2.27 GB peak (in the exporter).
* 4 theorems including `firstFactor_order`, solution `QS.Lib.AngularDetOrder`: 52.2 s, 2.26 GB.
* **Negative test:** the comparator rejects a wrong-sign challenge ("statement do not match").
* `replay/export.sh` regenerates both export inputs and replays them with `--challenge-from-export` and
  `--solution-from-export`. Two regenerations of the 3-theorem set were **byte-identical**.
* Preserved in `lean-pressure/scratch/`, which is not in git because of its size:

| Export set | challenge.export | solution.export | Replay from exports |
|---|---|---|---|
| `M191_replay`, 3 theorems | 25,803,968 B, sha256 `b2c42112…a3f8e7` | 37,075,497 B, sha256 `3663c52b…38babe` | 27.0 s, 0.20 GB |
| `M191_replay_v2`, 4 theorems | 45,016,468 B, sha256 `c7f8340f…3660f6` | 57,088,397 B, sha256 `e0858fba…57bcae` | 42.5 s, 0.27 GB |

`replay/kernels.py` measures each kernel on a solution export, through `swarm/sw run` with `--jobs=1`:

| Kernel | baseline: `det_mul` closure (7,609 decl., 33 MB) | first factor (8,039 decl., 37 MB) | + `firstFactor_order` (11,681 decl., 57 MB) | second factor (7,782 decl., 35 MB) |
|---|---|---|---|---|
| Lean paranoid | 3.38 s, 78 MB | 3.78 s, 93 MB | 6.80 s, 124 MB | 3.57 s, 87 MB |
| lean4lean | 3.62 s, 81 MB | 3.97 s, 95 MB | 7.54 s, 125 MB | 3.76 s, 89 MB |
| nanoda | 0.65 s, 54 MB | 0.75 s, 53 MB | 1.35 s, 86 MB | 0.71 s, 57 MB |
| con-leche | 5.06 s, 66 MB | 8.04 s, 98 MB | 12.37 s, 119 MB | 5.04 s, 72 MB |
| con-ron | 5.91 s, 122 MB | 9.91 s, 191 MB | 13.68 s, 246 MB | 5.80 s, 144 MB |
| Lean default | 2.97 s, 154 MB | 3.16 s, 166 MB | 5.91 s, 197 MB | 3.00 s, 164 MB |

The pilot's own replay cost is small. It adds about 430 declarations to the Mathlib closure: +0.2–0.4 s on the
Lean kernels and +3–4 s on con-*. Stating one result over `ℝ⟦ξ⟧` nearly doubles the time of the Lean kernels and
nanoda, and adds 40–55% for con-*, because of the real-number closure. `lint_literals.py` finds 57 Nat literals in the export, the largest `2^32`, with no
low-64-bit collisions. The packed-integer test of the brief does not apply: no packed integers occur.

**For ORCH: isolated replay of this pilot.**

* Declarations: `QS.AngularDet.firstFactor_firstRow`, `det_shiftedKrylov_ne_zero`,
  `firstFactor_firstRow_eq_zero_iff`, `firstFactor_order`.
* Imports: challenge `QS.Lib.AngularDetDefs`, with `Mathlib.LinearAlgebra.Matrix.Determinant.Basic` and
  `.Notation` public, plus `Mathlib.Algebra.Order.Ring.Defs`, `Mathlib.RingTheory.PowerSeries.Basic` and
  `Mathlib.Basic.Real.Basic`. Solution `QS.Lib.AngularDetOrder`.
* Budget: 1 core, **4 GB, 10 min** for the whole comparator. The measured run took 52 s with a 2.3 GB peak.
* No cluster is needed.
* My sandbox forbids nested user namespaces, so the `bwrap` sandbox of `lake comparator` could not start here:
  "No permissions to create a new namespace". I ran with `--inadvisably-no-sandbox` on our own code. For the
  trustworthy sandboxed run outside this sandbox, from the checkout root at this lane's final commit:

  ```sh
  cp swarm/M191/replay/AngularDetChallenge.lean lean-pressure/QS/Tests/AngularDetChallenge.lean
  SW_MEM_GB=4 swarm/sw lean-pressure ORCH lake comparator --config="$PWD/swarm/M191/replay/comparator.json" --paranoid
  rm lean-pressure/QS/Tests/AngularDetChallenge.lean
  ```

**Two observations for the (N) replay.**

1. Under `swarm/sw run`, which uses `ulimit -v` in this sandbox, con-leche and con-ron **fail to start their
   workers** at the default worker count. con-leche reports "failed to create thread" (exit -6); con-ron reports
   "cannot spawn a check worker", os error 11 (exit 3). With `--jobs=1` they pass. Each worker reserves 1 GiB of
   address space, which is a resource failure, not a rejection. A silent con-* or nanoda failure in a capped job
   should be read with this in mind.
2. To replay the two named (N) declarations in isolation, use the same per-declaration recipe:
   `lake env leanexport QS.Lib.ConstantCurvatureRaw -- QS.TStar.FixedCurvature.mixed_raw_mem`, and the public
   consumer of the private `packed_supp` in `QS.Proofs.NineRowsGenericFibrePacked`. Then run
   `replay/kernels.py <export>` (`M191_JOBS=1`), one kernel per process under its own cap, so that a kill names
   its kernel. I did not run this on (N), which is read-only for this lane.

## 4. Where the route departs from the source

* §3: an explicit closed form and sign-definiteness replace the cyclicity argument and the division by a common
  power. The first factor is `≤ 0`, and it is zero only if `Ŝ = m = 0`.
* (19) holds for **arbitrary** `C_d, V_u, m, p_u`. It needs only `J c = β f`, `H c = χ`, `Δ ≠ 0` and `J ≠ 0`;
  the definitions in (13)–(14) are not needed.
* (21): the leading observability determinant `3Ġ^2 - 2GG̈` holds for any derivation over any commutative ring.

There are no frozen statements in scope and no proposed changes to frozen statements. I added no public statement
and changed no target. The new files are `QS/Lib/` and `QS/Tests/` modules, which need no register row.

## 5. Follow-up experiments

1. **Uncensored direct R3**, to find the real cost beyond 4 GB. Copy `bench/M191_direct_R3.lean` to
   `lean-pressure/scratch/` and run
   `SW_MEM_GB=12 SW_TIMEOUT=3600 swarm/sw lean-pressure <ID> lake lean scratch/M191_direct_R3.lean -- -Dprofiler=true`
   at `5fd23d5`. This is optional; it gives the slope of the blow-up.
2. **Broader rule for the pressure rows (M190).** For identities in primitive geometric variables, state the
   identity at aggregated atoms, as the X155 §1 abbreviations are used, prove it there, and instantiate. Compare
   factors and never normalise a product of powers of composite expressions. Here that is the difference between
   3.6 s at 1.1 GB and a run killed at 4 GB. Test it on one real `Q_m` row against the direct `ring`.
3. **Medium exact block.** The plan's item 2 asks for one. Replay one of `check_det.py`'s exact `8 × 8`
   determinants at a single jet in Lean, with flux and meridional truncation, against the two-factor formula.
   The closed forms here would serve as the cheap side of that comparison.
