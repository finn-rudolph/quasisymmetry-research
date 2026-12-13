STATUS 22:52 | now: deriving periodic identities for the real pressure hierarchy | since last: read brief and prior reductions | next: combine Riccati with a periodic Frenet frame and reduce constant T
# X151 research log

Start 2026-12-12 22:52 EST. Use the earlier brief deadline, 03:51 EST on the 13th.
All computations use `SW_MEM_GB=2 swarm/sw run X151` on cores 12-15. No runs yet.
No inbox on initial check. The branch and status were inspected read-only before reading the lane rules.
I use only the swarm wrapper for repository operations going forward.

The object is the formal finite test in [BRIEF](BRIEF.md), not a convergent tube.
Read X28 H0-H6, X85 and X87 orbit matrices and X31 controls.
Here and below P=k'/k-nu sigma and T=tau-I2+nu/k^2 denote the quadrupole,
distinct from the unit tangent. An immediate target is S6 §7.2's T constant with P free.
I will also test which geometric moments add information beyond a short-period
screw-displacement bound. The strategy is to identify invariant structure before
committing to a computational elimination.
