# X331 · Assembly A

No mathematical GAP found. No new named obligations or changes to frozen statements.
The Lean tree is at `376b3746c56842fb919b695f9e259c12ff7f949d`. The outstanding
check is the cached cluster build with 23K and the live 30 wrapper.

## Results

- **E, proved** in [PressureP5Early](../../lean-pressure/QS/Proofs/PressureP5Early.lean),
  `QS.PressureP5Rigidity.particularThroughTwo`. A failure of particularity through
  two gives activity at every center by constancy of pair amplitude. At one
  center, 24 at r = 2 gives a nonzero derivative of positive order, ruling out
  constant curvature. At every center, 28 gives dependence and 25E gives the
  shifted zeros. Use only their values and apply 22's `patchFits` with b = 0,
  then `extend`. The signed frame rotates with the quadratic pair, so
  `Quartic.Spin.phases` gives both real wave coefficients. At type 1, 25F
  disposes of **both** cubics. This leaves 25E's high cubic conclusion unused.
- **29′, proof written with no holes, full import check pending** in
  [PressureP5Assembly](../../lean-pressure/QS/Proofs/PressureP5Assembly.lean),
  `QS.PressureP5Rigidity.of_companions`. The version with E supplied is
  `of_particularThroughTwo`. A first cubic gives a type 2 subarc by 26′.
  The classification 25C and exclusion 26C enter through the proof of 26′,
  so this interface takes 26′ directly. Restrict regularity, compatibility
  and P5 to that same subarc. For moving particular data use 22 on the whole
  interval with zero wave. Each use of 23F or 23H first obtains a representation
  from 19π and tests that very representation with Π. Only existence is needed
  from 19π here. In the fixed case, `Quartic.lower_P5` permits deleting degree
  four, then `Quartic.FixedK.rigidity` supplies 23K.
- **P6 ⇒ Π, proved** as [QS.Pressure.P6.pi](../../lean-pressure/QS/Proofs/PressureP6Pi.lean).
  `Conic.Orbit.independent` forces every expansion of a vanishing function
  to have both polynomials zero. This uses just the zero rows Q₅, C₅₂ and
  C₅₃. The subarc hypotheses in Π suffice with no ambient regularity,
  wave information or existence theorem.
- **30 from 29′, proved** as [QS.DefiniteCircle.of_companions](../../lean-pressure/QS/Proofs/DefiniteCircleAssembly.lean).
  Apply 29′ to the same pairs as 19 using `⟨h6.1, h6.pi⟩`. The geometry now
  lives in `DefiniteCircle.of_physical_rows`, which only needs rigidity on ℝ.
  To free the requested name and share the geometry, the
  [live wrapper](../../lean-pressure/QS/Proofs/DefiniteCircle.lean) calls that
  helper with the old `PressureP6Rigidity.proof` specialized to ℝ. Its
  dependency stays on 29 until R. The 29 wrapper and the existing 29′
  `.proof` stub were left alone. No companion proof in progress is imported.

## Checks and integration

[Local results](local.txt) include the replay commands. All five checked roots
of the local build use only `propext`, `Classical.choice` and `Quot.sound`.
The supplementary [interface check](check_local.sh) built the 29′ argument
with the exact type of 23K supplied as a parameter, including construction
of the real `FixedK` object. It also checked the old 30 adapter with its five
inputs as parameters. Both had only the standard axioms.

[Import check](check_imports.py) found no intersection with the 101 modules
of X313's cut or NL2b §5.3's three other exclusions. The new assemblies
import 163 and 41 project modules respectively. All 205 frozen hashes and
the forbidden-construct check on the six changed Lean files passed.
`QS.Lib.PressureSubarc` is X332's N10 file verbatim from `0836bd2`,
brought in by `5ffd79b`. The short private Taylor passage keeps E independent
of the old 26 Taylor module and its algebraic recovery imports.

The local `lake build --no-build QS.Proofs.QuarticRigidityConstant` reported
missing or stale inputs, including `QuarticRigidityJetQ2`. Per the brief there
was no local clean build. [X331/assembly](cluster/README.md) was requested in
[the worktree job log](../../rounds/R25/JOBS.md) at 07:49. The orchestrator
recorded an expired cluster login at `24b4cac`. No submission or running job
is visible at reporting time. This leaves the actual imported 23K assembly
and the unchanged choice of 29 in the live 30 wrapper to check on the verified
cache. The [driver](cluster/build.sh) builds both and prints their axioms.
The combined package audit belongs to ORCH under the pressure guide.
