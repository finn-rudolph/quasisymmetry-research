# X35 scope and chart-cover audit

Evidence: a written conditional implication using the previously accepted X28/X30
formal reductions and exclusions. This file does not assert a new rational
unit-ideal certificate for `generic_h.ms`. The two modular unit-ideal reports do
not supply that missing premise.

## Exact statement available once the generic certificate is proved

Let the finite formal near-axis P5 hierarchy be expanded in an axis-amplitude
parameter epsilon about the normalized unit circular base

    B0 = g = kappa0 = 1,  psi = r^2/2,  sigma0 = 0.

Impose stellarator symmetry, real eta and nu with eta*nu != 0, and the
phi-independent particular beta branch through radial degree 3, with the
flux-function beta means fixed by the Boozer gauge. Suppose the first curvature
and torsion variations are

    (kappa1(phi), tau1(phi)) = (a, b) cos(2 phi),  (a,b) != (0,0).

Assume that the seven polynomials of `swarm/X30/runs/generic_h.ms`, including its
specified saturation, generate the unit ideal over Q. Then no such first
variation has a quadratic extension in epsilon satisfying P5. Scalar-profile
variations and arbitrary second-order axis corrections remain allowed.

This is a finite formal obstruction at second order in the **axis amplitude**,
not a statement that second radial order is obstructed. P5 includes the radial
compatibility through physical fourth order. It neither constructs a spatial
field nor proves general nonexistence of quasisymmetric equilibria.

## Proof of the conditional implication

If a=0, b!=0, X30's all-eta pure-torsion theorem excludes the variation
(`theorem.md:82-107`, `scope_torsion_global_theorem.md`; accepted in
`swarm/ORCH/referee_round3.md:1256`).

Suppose a!=0. Rescale epsilon by the nonzero real amplitude a, so the first
curvature coefficient becomes 1 and the torsion coefficient becomes z=b/a.
Use the invertible normalized variables

    x = nu^2 > 0,  y = eta^4 > 0,  w = eta^2*z/nu,
    D1 = 2*y-1-w,  D2 = 2*y-2-w,  D3 = y-1-w,
    Z = x*(y-1)*(3*y-2*w)-y,
    E = y-1-3*w.

There is no sign restriction on normalized pressure or on z. The two signs of
eta are gauge equivalent, but |eta| is a physical elongation parameter and
cannot be normalized to 1 (X30 `scope_audit.md:47-74`).

If D1=0 or D2=0, the complete X30 divisor exclusions apply with the sole guard
xy!=0. No internal pressure/profile pivot is discarded (X30 `theorem.md:176-198`
and `222-237`; `scope_chart_cover.md:35-47`). If D3=0, its generic line
xy(y-1)(y-3)!=0 is excluded by the high-profile-pivot certificate. At y=3 the
separate high-profile rank-drop proof applies; at y=1 the eta=+/-1 theorem
applies (also D2=0 there). Thus the entire real D3 divisor is excluded
(X30 `theorem.md:157-168`, `200-220`).

Otherwise xyD1D2D3!=0. If Z=0 the exact Z-divisor theorem excludes the point
(X30 `theorem.md:255-278`). If Z!=0, the audited generic-h reduction gives a
solution of its source equations, with a real saturation coordinate

    sat = 1 / (x*y*D1*D2*D3*Z).

The reduction is reversible on precisely this guard. Its geometry substitution
is h=T-w*K2, and the eliminated geometry pivot is 96*D1*Z. Its pressure leading
coefficient 48*y^6*E*D3^2 is **not** inverted by the original generic-h export
(X30 `audit_generic.md:64-101`, `generic_h_export.py:24-68`). Consequently the
assumed unit-ideal certificate contradicts this solution, including all E=0
points that meet the original guard. These cases exhaust every nonzero real
pair (a,b), proving the implication.

If X35 instead certifies the pressure-reduced chart, the certificate will
have the additional guard E!=0. The already accepted exact E=0 exclusions,
including the internal pressure degree-drop L=0, fill that complement
(X30 `theorem.md:281-326`). Likewise, a certificate with added guard y-1!=0
must explicitly invoke the eta=+/-1 theorem to fill y=1. Neither new guard
may be silently treated as part of the original `generic_h.ms` hypothesis.

## Valid finite-Fourier-support extension

The same conditional theorem excludes a stellarator-symmetric first variation
with finite Fourier support |m|<=2 and nonzero mode-2 curvature/torsion pair,
under the same beta hypothesis and gauges. At the toroidal-mode-zero base,
the linearized hierarchy preserves Fourier mode. The quadratic mode-4 forcing
receives contributions only from the pair of first modes (2,2); lower modes
cannot change it. Hence its equations are exactly the pure-mode-2 equations,
with the mode-4 second-order correction unrestricted. See the complete
Fourier-grading proof in X30 `scope_audit.md:194-231` and the torsion extension
in `theorem.md:100-102`.

This extension does not exclude a first variation with simultaneous modes
2 and 3 at general eta, since its top mode is then 3. X34 separately certified
pure modes 3 and 4 at eta=+/-1 (`referee_round3.md:1426-1436`); those results do
not remove the all-eta mixed-mode problem.

## Resonance and other limits

- A sufficient hypothesis forcing the stated beta branch through radial
  degree 3 is m*nu not in Z for m=1,2,3. At these resonances the theorem may
  still be stated on the particular branch, but it excludes no additional
  homogeneous beta coefficients by itself. Radial degree-4 resonance is not
  needed for this P5 obstruction, because the retained C5 equations use beta
  only through degree 3 (X30 `scope_audit.md:24-29`).
- For a **complete** formal radial family with nonconstant transform, or a
  complete formal two-parameter family whose transform varies with either
  parameter, the integral-domain Fourier identity
  (k+m*iota)*h_mk=0 forces the particular beta branch. A constant irrational
  transform does too. This does not justify deleting apparent resonant data
  from a standalone finite truncation; the obstruction to such data may lie
  beyond the truncation (X30 `resume_modes_scope.md:3-63`).
- For smooth families, a nonconstant profile alone is insufficient to invoke
  that automatic branch statement: rational plateaus are possible. The
  corresponding no-open-rational-plateau condition is explicit in
  `resume_modes_scope.md:65-70`.
- eta=0, nu=0, sigma0!=0, an asymmetric circular base, arbitrary infinite
  first Fourier support, and constant-rational-profile resonant beta
  alternatives are not covered. The formal hierarchy also presumes a regular
  axis with nonvanishing curvature and the stated Boozer normalization.
- The final combined theorem is an **all-real** statement. Several component
  algebraic charts are empty over C, but X28's eta=-1, z=0 proof uses the real
  nonvanishing factor 10*nu^2+1; one must not promote the entire assembled
  theorem to an all-complex statement without rechecking that boundary
  (X30 `scope_audit.md:16-22`).
- Closure of every prospective deformed axis, omitted quadratic means,
  convergence, compact nested tori, and absence of Euclidean symmetry are
  not established by a compatible finite coefficient tuple. Their omission
  is harmless for an exclusion: additional equations cannot repair an
  inconsistent retained sector (X30 `scope_chart_cover.md:3-16`,
  `scope_audit.md:31-45`).

## Current evidence distinction

The cluster reports unit ideals modulo 32003 and 65521 for the safely reduced
original generic-h source, and modulo 32003 for its pressure-reduced form
(`swarm/ORCH/referee_round3.md:1469-1478`). This is exact finite-field evidence,
not a characteristic-zero certificate. Even an ideal such as (32003*65521*t-1)
is proper over Q while becoming the unit ideal at both listed primes. A
rational membership identity, or a degree-preserving elimination argument,
is essential to discharge the conditional premise above.

After this scope review, X35 independently replayed the source-to-polynomial
and pressure-module audits in `source_audit/` (21.444 seconds, exit 0). The replay
checks all 17 normalized recurrence coefficients, 11 first-order rows, six
quadratic rows, generic-h geometry elimination, five pressure pseudoreductions,
all 15 module identities, both expanded solver inputs, and exact guard equality.
`source_audit/runs/source_module_audit.json` records the source hashes and exact
coverage. This verifies finite algebraic equivalences and necessary conditions;
the characteristic-zero unit-ideal premise still requires its own certificate.
