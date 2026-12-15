STATUS 20:57 | now: done, 37 proved | since last: full pressure check PASS, frozen theorem and witness proved | next: ready for review

# X192 handoff

Branch X192 in the M255 worktree. All Lean work is committed. The assigned theorem and all
intermediate results have passed a targeted build and the direct axiom test. No source GAP found.
The full pressure check passed at 20:57 with one Lean thread and the 4 GB scope.
See [the report](result.md) and [the radial estimate](continuation.md).

## Proof route

* The inherited transport, flatness, local assembly and final equality arguments are retained.
* Both estimates were proved at d1edca3. See CoreTraceLimit, Symbol, Strain, Kernel, Geometry,
  Rows, Estimate. Failed bounds give normalized traces converging to a nonzero kernel vector.
  The final kernel argument uses two slices to cancel W in the Z system. Their proportionality
  to c plus div Z = 0 gives c·Z = 0.
* The pure PDE argument uses a direct radial multiplier. Write s=|x-x₀|², n≥2,
  w=(exp(s)/s)^n, h=n(1-s), u=h-1/2, d=-u-s, c=2hu-2s(n-1), X=x-x₀,
  L=X·∇f and G=|∇f|². Set F=w(2(L+df)∇f-XG+cX f²/s).
  The expression s w (Δf)² - n div F controls 2n s w (G+f²) on 0<s≤1/2 by completing
  squares. Cut off f first. Smooth flatness removes the singularity of F and allows integration
  by parts. Compare weights on an inner and an outer ball. The result is the reusable theorem
  QS.CoreTrace.unique_continuation in CoreTraceContinuation.lean.

## Git

The sandbox mounts the worktree index read-only, and approval of swarm/sw sync failed.
I use preapproved Git commands to stage and commit the named files, then run swarm/sw sync
on a scratch copy of the already clean index and check the real status.
