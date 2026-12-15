# X226 · Statement 13

No mathematical GAP found. No frozen changes proposed. All checks internal.

**Path.tilt_algebraic** proved, with only the standard three axioms.
No prior power rule assumed on the orbit. The signed two-place argument
forces G=H−K/4, then a quadratic resultant replaces the joint slope
tests. The algebraic component case uses reality at the formal center.

**Path.norm_algebraic** proved except for six whole-body sorry lemmas.
See [ROUTE](ROUTE.md) for the proofs, departures and continuation.

* Path.polar_rows needs the corrected C and M weight reductions.
  Exact arithmetic passed in polar_rows.txt. The translation to Lean
  remains. Q and the formal scaled jets are handled in the new modules.
* Fast.Projective.curves needs the X153 homogeneous Hilbert cut bound
  and degree exhaustion. The stationary classification including N is done.
* Path.no_other needs the smaller-p vertical, isolated, conic and pure
  tilt lifting tests of P, H and L.
* Path.iso_limit needs the H1 germ argument at u=−1/2 and the test at u=1.
* Path.fast_center needs the invariant section and normalized curve
  through F from the specialized axis.
* Path.fast_grading needs the positive grading of the completed branch
  and the coefficient functional on the section.

Bounded exchange suffices for the surface bound before angular exclusion.
A change of pole avoids the stationary conic implicit function argument.
Fast.exclude uses M9 twice modulo the quadratic, eliminating N8.
Path.signed_sizes does not need the transcendence hypothesis on p.

Last full pressure check PASS at 8fc78a5, see verification.txt.
Latest Lean e9335b1 tested the compact proof standalone before integration.
Final audit pending per ORCH 11:55. Tool connection lost during queue
until 12:19. Referee please rerun incrementally from root with

    SW_MEM_GB=5 SW_TIMEOUT=3600 swarm/sw lean-pressure X226 check.sh

No clean build. Generator commands and hashes in checks.txt.

Stopped the queued final check with Ctrl-C at 12:20 per the ORCH handoff.
It exited 130 before acquiring the audit lock. Verified no process remains.
