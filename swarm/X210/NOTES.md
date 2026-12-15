STATUS 23:00 | now: earlier-mode suppression and terminal rows | since last: signed modes, Taylor Riccati, finite state, generic jet bound and rate reduction checked | next: late clock from C43/C54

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

Checked through e29afc9, all modules free of proof holes.
* Modes uses the full signed clock powers and conjugation. It also handles the
  all-absent alternative, which does not prescribe any reduced speed.
* State and Finite give claims 6 and 7 from claim 5 alone in the stated setting.
  No active pair is required in these implications.
* Jets uses rank of Mathlib's algebraic matroid and separability at the first
  dependent derivative. Rates obtains claims 3 and 4 from claim 2 and the
  nonzero-norm rate projection. The zero series case follows from reality.
  Algebraicity of A,W suffices because the relative algebraic closure of the
  state is then closed under differentiation.
* Next use Taylor closure of the recurrence for late modes and isolate the
  hard projection arguments in X152. The main proof file is still the stub.
  No INBOX.md. The sync wrapper runs after named Git commits against a scratch
  copy of the verified clean index, as in X179.
