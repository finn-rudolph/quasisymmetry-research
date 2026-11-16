# X29/X27 certificate subtask for X34

Status: local pilot completed, no active runs. The sorted a0 modular
liftstd timed out (return124) after180.052 seconds under4GB, before any
multiplier was returned. This is an inconclusive computational result,
not an ideal-membership or existence decision. No new characteristic-zero
exclusion has been established.

Read the original accepted fixed-slice dual proof and the later failure
logs before choosing the new run. The remaining models have 7-8 variables
but degree 12-17 after elimination, so small variable count does not imply
a small certificate problem. The old h0 W=-2 lift had 23,126 multiplier
terms, too many for the existing dense dual solver under 4 GB.

The new pilot reorders source generators by ascending total degree and
term count before `liftstd`; the prior source lists are descending degree.
Every original generator is retained. This is a change to computation,
not to the ideal or geometric scope. Exact polynomial multiplication is
the only successful verification condition.

Files:

- `sorted_lift.py`: rational/model coefficient parsing, generator sorting,
  reduced finite-field input when requested, bounded source/multiplier
  chunks, exact-Q or finite-field Singular job export/run.
- `verify_lift.py`: independent Python-FLINT multiplication against every
  original model generator. It checks complete order permutations and
  hashes, and requires equality to 1 over the explicitly recorded field.
- `toy*.verified.json`: small Q and F32003 controls, both passed.
- `../cluster/X29_README.md`: nine Q jobs, their exact physical fibers,
  guards, resource suggestions, verifier and interpretation instructions.
- `../cluster/x29_jobs.py`, `x29_replay.py`: export and replay without
  oversized files, via checked source chunks and a memfd.
- `../cluster/x29_crt_continue.py`: optional 30-prime continuation of the
  old unsorted h0 W=-2 modular liftstd (up to 7,000 seconds), with final
  literal rational equality and independent repeat verification.

All completed toy runs are methodological checks only. The finite-field
pilot cannot establish Q nonexistence even if it succeeds. Stable modular
supports or coefficient reconstruction are also insufficient without the
rational identity. All physical conclusions remain restricted to the
listed finite-jet fibers; they are not global field/tori statements.
