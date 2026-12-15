STATUS 22:44 | now: Taylor oscillator identities | since last: generic separability and nonconstant curvature from clock checked | next: Riccati and finite state

Working on companion 24 in lean-pressure only, branch X210. Source selection as in
X179 and its review. The center is formal, with no use of a smooth Riccati or
row equation off the center.

Checked modules in QS/Lib/ prefixed ActiveClockField
* Deriv gives a derivative rule on intermediate fields by polynomial induction.
  Coefficients and their derivatives need only lie in the larger field.
* Taylor transfers the individual operations at one center and proves the
  clock transcendental over ℂ. The nonconstant theorem uses this for claim 1
  once claim 2 is available.

Run with SW_MEM_GB=4 swarm/sw lean-pressure X210 lake build QS.Lib.ActiveClockFieldTaylor.
The worktree index is read-only within the sandbox, so named Git commits use
the preapproved Git command outside it. No gaps found in the mathematical source.
