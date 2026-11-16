# M22 subtask status

All local runs ended; no process remains.

**Proved (computer-assisted exact Q lemma):** at the generic zero-strain
second jet `(1,1,1,1,-1)`, with all M22 stage-nine line conditions and the
additional cubic condition `k3v0=13/4` (`W=-30`), the quadratic part of u
vanishes. Complete proof: `theorem.md`. Independent exact algebra and
original-model reconstruction: `verify_reduction.py --source`. Literal
46-term polynomial Bezout identity: `h_zero_h*.txt.gz`, independently
multiplied by `lift.py --verify-only`. Applies over every char0 extension
field, not only R.

**Proved reduction, no exclusion:** the full nonzero-alpha component of
this fixed second-jet fiber admits two polynomial coordinate pivots
whose coefficients have constant Bezout identities. After dividing by
the nonzero alpha coordinate and splitting `4*k3v0-13`, the complementary
case has a necessary ideal of ten equations in four variables. The
extra split is exhaustive, and every division/pivot is retained and
verified in `verify_reduction.py`. Finite-jet vanishing and full-field
symmetry are distinct.

**Negative computations:** direct four-variable Q Singular lift timed
out at 110 s; three-variable lift over Q(k3v0) timed out at 60 s. No
mathematical inference comes from either timeout. The coefficient-field
route would need its exact denominator polynomial and separate handling
of its roots. No generic-u exclusion is currently proved.

**Cluster alternatives:** `cluster/m22_fourvar.sing` and
`cluster/m22_parameter.sing`, with `cluster/m22_README.md`; these are
smaller alternative algorithms, not duplicates of the preexisting
20-hour raw M22 Singular lift (job 29267109). Source and certificate
verifiers are ready. Any requested cluster run is left to the
orchestrator; no network or cluster operation was performed here.

**Dead diagnostic:** a small helper initially named `inspect.py` shadowed
Python's standard `inspect` module and caused a flint import crash;
renaming it `coefficients.py` fixed it. This was unrelated to algebra.

Next useful step: complete one of the exact reduced lifts on a larger
allocation, or obtain a sparse modular transformation certificate for
the reduced ideal. Blind repetition of the local raw lift is not
promising. All files written by this subtask are under `swarm/X34/`.
