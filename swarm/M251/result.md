# M251 result: the zero-Hessian moment equations (companion 09)

**GAP: none.** `QS.ZeroMoment.first_moment` and `QS.ZeroMoment.second_moment` (`QS/Proofs/ZeroMomentPhysics.lean`)
are proved. With them, **`QS.ZeroHessianMoments.proof` (09) and `QS.ZeroHessianCircle.proof` (11) are proved**.
In the same check, both depend on `propext`, `Classical.choice`, `Quot.sound` only. No open lemma remains in their
dependency closure.

`swarm/sw lean-pressure M251 check.sh` (cores 4-5, 4096 MB scope) **passes**, exit 0, on commit `25d4fee`, the last
Lean commit (log: [check_25d4fee.txt](check_25d4fee.txt)):
- Hashes: 174 rows, 136 frozen, 694 project files.
- Forbidden constructs: 0 hits.
- Build: exit 0; 54 declarations use `sorry`, none in the zero-Hessian or moment chain.
- Axioms: 12605 declarations checked.
- Status table: `QS.ZeroHessianMoments.proof frozen proved` and `QS.ZeroHessianCircle.proof frozen proved`
  (their witnesses were already proved).

The comparator was not run; per the brief, the orchestrator runs it.

## Per statement

| Declaration | Status | Axioms (`#print axioms`, scratch file importing the final modules) |
|---|---|---|
| `QS.ZeroMoment.first_moment` | proved | `propext, Classical.choice, Quot.sound` |
| `QS.ZeroMoment.second_moment` | proved | `propext, Classical.choice, Quot.sound` |
| `QS.ZeroHessianMoments.proof` (09) | proved | `propext, Classical.choice, Quot.sound` |
| `QS.ZeroHessianCircle.proof` (11) | proved | `propext, Classical.choice, Quot.sound` |

No named `sorry` lemma was added. There are no further open dependencies for 09 or 11.

## What changed

- **New module `lean-pressure/QS/Proofs/MomentAssembly.lean`**, all public, all proved, in `QS.ZeroMoment`:
  - `Vlambda_param_eq_zero`: at constant energy (`hE`), `Vλ(η l) = 0`. M230's `trace_identity` gives `4E' = Vλ`,
    and `E' = 0`.
  - `first_moment_assembled`: the conclusion of `first_moment`, with its hypotheses minus `hm`.
  - `second_moment_assembled`: the conclusion of `second_moment`, with exactly its hypotheses.
- **`ZeroMomentPhysics.lean`**: the two proofs (one term each, calling the lemmas above), their docstrings, the
  module docstring, and one private import, `QS.Proofs.MomentAssembly`. The statements are unchanged (diff checked).
- No other file changed. No frozen module and no other lane's module was touched. `lean/` (vacuum) was not touched.

## The proof

At `η l`, take the frame `t = η'(l) = T`, `n = N` (so `t × n = L`), held fixed in space. The hypotheses are
`hη.norm_deriv H.unit l`, `Frenet3.norm_normal`, `Frenet3.inner_tangent_normal`. Write `Σ_u D²ζ(u, u) = lapAccel B t n`
and `Ω = omegaFrame B t n`. For `v = V` (first row) and `v = Z = W - mV` (second row):

1. Part (a), M242's `MomentForcing.quartic_forcing_V` / `quartic_forcing_Z`: `d(Σ_u D²ζ(u, u))(v) = -8w(…)`.
2. M243's `fderiv_lapAccel_param`: `d(Σ_u D²ζ(u, u))(v) = dΩ(v) - d(Vλ)(v) - 3Vλ k⟨N, v⟩`.
3. Part (b), M243's `transverse_first` / `transverse_second`: `dΩ(V) = -8S''`, `dΩ(Z) = -8𝒯'`.
4. `Vλ(η l) = 0` (`Vlambda_param_eq_zero`).

So `-8w(…) = -8S'' - V(Vλ)`, respectively `-8𝒯' - Z(Vλ)`, which is the conclusion after dividing by `-8`
(`linarith`). Frame order and signs are as in M242's `fderiv_traceRest_V/Z`. All three identities are used with
the same `t, n`, and Lean matched the `lapAccel` unfolding syntactically against the left side of the quartic forcing.

## Where the route departs from the plan (M242/M243)

There is an **import cycle**, which M243 noted.
- M242's `first_moment_of_traceRest` / `second_moment_of_traceRest` live in `MomentForcingTrace`.
- That module imports `ZeroMomentTransport` for `binormal_current` (`Vλ = 0` on `Γ`).
- `ZeroMomentTransport` imports `ZeroMomentPhysics`, for `trace_core`.
- So `ZeroMomentPhysics` cannot import `MomentForcingTrace`.

Instead of moving other lanes' modules, `MomentAssembly` re-does M242's three-line assembly upstream:
- It uses `lapAccel` with M243's `fderiv_lapAccel_param` (the same identity as M242's `fderiv_traceRest`; M243's
  `omegaFrame` is M242's `traceRest`).
- It takes `Vλ = 0` at `η l` from the rows' own hypothesis `hE` and `trace_identity`, not from `binormal_current`.

The transitive import closure of `MomentAssembly` was checked by a script: 64 modules, none of them
`ZeroMomentPhysics`, `ZeroMomentTransport` or `MomentForcingTrace`. The build confirms there is no cycle.

As a result, M242's `first_moment_of_traceRest`, `second_moment_of_traceRest` and `fderiv_traceRest_V/Z` (in
`MomentForcingTrace`) are proved but **not on the path** to 09/11. `MomentForcingTrace` is now downstream of the
statement it was built to prove. It can stay as a cross-check or be retired.

## Proposed changes to frozen statements

None.

## What I noticed

- **`first_moment` does not use `hm`** (`m' = 2y/w`). Its conclusion holds for any `m` with the quartic `hQ`.
  `first_moment_assembled` is stated without `hm`. The statement of `first_moment` keeps `hm` (not changed), so Lean
  warns that `hm` is unused at `ZeroMomentPhysics.lean:72`.
- **`Vλ = 0` along a parametrization is immediate at constant energy.** `4E' = Vλ` (`trace_identity`) gives
  `Vλ(η l) = 0` for every `l` once `hE` holds. Neither the periodicity argument nor `binormal_transport` of
  `binormal_current` is needed downstream of `hE`. In the first row the `Vλ` term drops anyway, since `⟨N, V⟩ = 0`;
  only the second row (`⟨N, Z⟩ = 1/k`) needs it.
- **Any orthonormal frame works.** All three ingredients take an arbitrary oriented orthonormal `(t, n, t × n)`.
- **Possible clean-up (not done, other lanes' files).** `ZeroMomentTransport` and `ZeroMomentSecondOrder` import
  `ZeroMomentPhysics` only for `trace_core` / `bracket_second_order`, which are one-line wrappers. If they imported
  `ZeroMomentTrace` / `ZeroMomentBracketFlat` directly, the cycle would disappear, and M242's `MomentForcingTrace`
  could feed `ZeroMomentPhysics` as first planned.
- **Build cost.** `ZeroMomentPhysics` now imports the `MomentTransverse*` and `MomentForcing` modules, so
  `ZeroMomentSecondOrder`, `ZeroMomentCurrents` and `ZeroMomentTransport` build after them. The full check fit in
  the 4 GB share without trouble.
- `swarm/.state/M251.cores` does not exist. I passed `SW_CORES=4-5 SW_MEM_GB=4` by hand. `sw` reported running
  inside a sandbox scope with a 4096 MB cap.
