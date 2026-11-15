# Independent audit of the invariant vacuum transfer proof

Auditor: X27 pressure helper, independent of the vacuum helper.
Read `invariant_algebra.md`, Sections 1--3, and checked the displayed
identities directly. No issue found under its stated hypotheses.

* Stage-two normal form: parity allows only H12,H13 and U12,U13,U21,U31.
  The bracket fixes U13=ah+k and dot fixes U31=-ah-k; r,t remain free.
* Gradient formula: `G_y=4hk+2 chi_yzz` and
  `G_z=4k^2+2 chi_zzz`. The stage-three consequence `u(G)=0` yields
  `G_z=-a G_y`. Hence the cross product and W are exactly as stated.
* The A-symbol vector satisfies the full top equations directly:
  `d_z u = a grad(f_y)`, `u_z=-a f_y`, and its divergence vanishes
  by the planar harmonic equation. Stream and B vectors also verify
  the displayed equations. Parity reduces each harmonic subspace to
  one real dimension and the stream to floor(n/2)+1 dimensions.
* Let `w=sqrt(1+a^2)x+i(y-az)`. For the B generator `Im w^n`,
  `d_z=-a d_v`, so
  `d_x d_y d_z Im w^n = a sqrt(1+a^2)n(n-1)(n-2) Im w^(n-3)`.
  Contracting the two xy strain entries and multiplying by four gives
  exactly the coefficient and sign in equation (5). For n>=4 its
  z derivative is nonzero if a*s!=0, including n=4. It is consequently
  independent of the planar stream image.
* The invariant first-transfer rank is floor(n/2), leaving three
  kernel directions. The claimed rank upper bound on k*s=0 follows
  by polynomial continuation of the vanishing larger minors with a
  fixed nonzero a. This does not justify a claim at a=0, and the proof
  correctly excludes it.
* Through stage11, the level11 symbol gives eight directions and the
  transfer-kernel at level10 gives at least three, so the two-level
  affine tail has dimension at least eleven. Compatibility is complete
  by the referenced accepted extension theorem. At a low background
  only the second jet enters this coupling. Products of its unsatisfied
  higher residuals with a variation beginning at level10 lie above the
  degree of the stage11 syzygy, so using a stage-two background suffices
  for this tail construction.

This audit does not certify the equation exporter or an elimination of
stage11. Those are separate computations. It establishes only the
written normal-form, symbol, transfer, and two-level-tail arguments.
