STATUS 21:19 | now: contact with physical jets | since last: proved both cleared crossings, mixed current and stationary contradiction | next: (R8) and orbit inputs
Worktree X196. Only lean-pressure/QS/Proofs/CoreZero*.lean and ZeroHessianRotation.lean.
See BRIEF.md. Workstation deadline 02:00 EST. No source GAP seen.
CoreZeroShell.near_of_shell uses 33 under positive pairing, order zero, and
the geometric auxiliary lemmas of CircleTubeGeometry, without 40.
dense_of_no_shell uses 32. Tested with SW_MEM_GB=4 swarm/sw lean-pressure X196 lake build QS.Proofs.CoreZeroShell.
Remaining route follows X168/orbit, amplitude, rotation §§1–3. In the last test try
the mixed contraction L,(N−iL) of the shear Hessian. It uses both NL and LL of
the affine-current Hessian. At support dΨ, dx, ds annihilate L, so the same
upper bound works for both, without bounding a profile derivative.

Commit 8c78dee builds QS.Proofs.CoreZeroContact (4 GB). No local sorry.
Theorem Trial.contact_false consumes a sequence of Trial.Law,
Trial.Principal and Trial.ErrorBounds (CoreZeroData), Trial.Contact and
Trial.TraceBounds (CoreZeroContact). It proves the contradiction including
the affine-current step (CoreZeroCurrent.current_hessian) from only these
sequence estimates and the frozen data. Remains to construct these objects.
Changes to X168/rotation §§2–3:
* Normalize the amplitude and remainder by the fixed scalar χ(x) per
  sample. Cross α²dχ=Ωχ+S before division. CoreZeroExterior derives a
  polynomial identity, CoreZeroSample differentiates it in L. The angular
  error uses only the indicated dS(u,K) derivatives, not ∇²G.
* Write y=(N−iL)α, z=Lα, m=D²α(L,N−iL), A=β(K), H=Ω(K),
  c=2H−Aα. Transverse crossing gives y+2iz=O(α). Angular crossings
  give cy=O(α s) and cm+Azy=O(s y). Here s is the derivative size.
* Contracting R8 in N−iL gives y=iμA_pair J_N+O(s) at support and
  m=iμA_pair (J_NL+iJ_LL)+O(|y|) after the transverse crossing.
  Critical-affine minors imply d m=O(s y) for d=Ψ_N, even with slope 0.
  Thus c=o(α), c=O(d), z=O(s), impossible. No isotropy test needed.
* CoreZeroShell covers all zero-speed intervals via 32,33, without 40.
Worktree Git index mounted read-only. Commit named files with the approved
Git commands, then run swarm/sw sync X196 on the clean lane.
