# X28 final result

Finished 2026-11-15, 19:54 UTC. **No FOUND, no universal nonexistence theorem, and no exact nonsymmetric equilibrium. All computations have ended.** This lane establishes explicit formal compatibility equations and exact restricted exclusions. The generic algebraic zero problem and the global closed-axis problem remain open.

## 1. Explicit third- and fourth-order axis conditions — LEMMA

For a smooth regular closed magnetic axis with nonvanishing curvature, B0=1, G0=g>0, nonzero first QS strength eta and nonzero leading helical transform nu, all second- and third-order geometric functions can be eliminated explicitly after solving the periodic sigma Riccati equation. The construction uses finite homogeneous-polynomial operations in a Frenet frame, with no stellarator-symmetry assumption.

At general level n>=2, the remaining terminal polynomial with its one free binormal coefficient set to zero is

    R_(n+1)^*=sum_(k=0)^(n-1)c_k(phi)u^(n-1-k)v^k.

Writing a=eta/kappa and d=1/a, the final shape coefficient and compatibility are exactly

    f_n=(n+1)c1/[n(n-1)nu d],
    c2=...=c_(n-1)=0,
    (n-1)nu c0+c1'+2(a'/a+nu sigma)c1=0.

Thus second order gives one scalar differential condition on the axis, third order adds two, and fourth order adds three. These are explicit necessary and sufficient finite formal completion tests with the stated nonzero denominators, rather than an independence or dimension-count argument. They do not imply convergence to a field.

The pressure extension is proved. Its exact terminal identity is

    N C_N^M=K_N-N[IS]_N+partial_theta[beta S]_(N-2),
    S=(G+iota I)/B^2.

Force balance eliminates beta on its phi-independent particular branch, forced in the absence of periodic homogeneous magnetic differential modes. All resonance qualifications, pressure-source coefficients through third order, and general recurrence are stated explicitly. The terminal identity itself does not discard resonant beta data.

Proofs: `vacuum_reduction.md`, `pressure_terminal.md`, `higher_order_reduction.md`. Independent proof/audit: `audit_reduction.md`. The first-order sigma integral and weighted Fredholm conditions are explicit, but no definite sign of their remaining forcing was established. The exact frame-holonomy and displacement conditions for axis closure are also recorded.

## 2. Nearly circular vacuum transform — LEMMA

Planar vacuum axes force nu=0 in this first-order QS system. Smooth bounded nearly-circular vacuum families have nu=O(epsilon^2), rigorously confirming the singular circular limit.

For a closed axis

    gamma_epsilon(theta)=(R+epsilon rho(theta))e_R
                                  +epsilon zeta(theta)e_z,

fixed eta!=0 and initial sigma0, a shooting implicit-function theorem gives the nearby periodic first-order sigma branch, with

    nu_epsilon=-epsilon^2 eta^2
      /[pi(1+sigma0^2+(eta R)^4)]
      *integral rho(zeta'+3zeta'''+2zeta''''')dtheta
      +O(epsilon^3).

For rho=A cos(n theta), zeta=Z sin(n theta), the quadratic coefficient is

    -eta^2 A Z n(n^2-1)(2n^2-1)/(1+sigma0^2+(eta R)^4).

This is an exact first-order-transform formula, **not** M10's fourth-order obstruction. It is indefinite and can vanish for nontrivial perturbations. Proof and independent algebra checks: `vacuum_reduction.md` Sections6,8; `vacuum_near_circle.py`; `audit_reduction.md`.

## 3. Exact nearly-circular exclusion and local factorisation — LEMMA

For the stellarator-symmetric n=2 problem about a unit circle, at

    eta=-1, nu=1/4, P=p_psi(0)=1/8, sigma0=0,

normalize the nonzero first curvature variation to cos(2phi). The P5 base/first-variation equations have four real algebraic branches, all described exactly by an irreducible degree-eight polynomial in the first torsion ratio z. **Every branch is obstructed at second order in epsilon**, even allowing arbitrary second-order axis corrections and the otherwise free higher scalar profiles.

This is proved by rational branch elimination, explicit exceptional-denominator checks, and a nonzero augmented minor in the irreducible degree-eight field. The finite-field certificate proves nonvanishing over Q and at every conjugate root; it is not a numerical residual test. All branch identities and matrix entries were independently reassembled.

The full eleven-variable first-order Jacobian equals -F'(z)/(5000(4z-1)^2) on these branches. Hence each branch is locally analytic in (eta,nu,P), its reduced obstruction factors through these three parameters, and the nonzero obstruction persists in a neighborhood. This supplies a proved **local branchwise** factorisation in part of M10's locus. Four real branches lie above the same parameter value, so no globally single-valued residual formula has been proved.

Proof: `circular_theorem.md`. Independent audit: `audit_circular.md`, `audit_circular_certificate.py`, and `runs/audit_circular_certificate.txt`. Hypotheses include stellarator symmetry and a pure first axis mode with nonzero curvature amplitude. Other first harmonics can change the quadratic products and are not covered.

## 4. Both exceptional divisors on eta=-1 — LEMMA

For eta=-1, unit circular base, the same pure n=2 variation, and every real nu!=0, the two divisors omitted by the generic rational elimination are both excluded at second order in epsilon:

- z=nu, where first-order solvability forces P=2;
- z=0.

These statements use the phi-independent particular beta branch through degree3. It is forced if m nu is not an integer for m=1,2,3. Additional homogeneous beta data at the remaining resonances are outside the claims.

The first exclusion uses a cubic branch equation and two augmented-minor resultants with coprime nonzero-nu factors. The second uses exact rational first-order elimination and two coprime augmented-minor numerators, of degrees14 and15 in nu^2. Each proof handles its real denominators and has a compact exact coprimeness certificate, independently checked.

Proofs: `circular_exceptional.md`, `audit_z0.md`. Independent checks: `audit_exceptional_symbolic.py`, `audit_circular_exceptional.py`, `circular_z0_independent_check.py`, and their logs.

## 5. Generic eta=-1 problem — exact algebraic reduction; zero set OPEN

On nu*z*(z-nu)!=0, all lower scalar data are explicit rational functions of (nu,P,z), subject to one degree-eight polynomial F(nu,P,z). The six quadratic equations are affine in the two second-order axis coefficients. Four rational quotient conditions are exported, with their pivot conditions stated.

The substitution x=nu^2,w=z/nu gives a small polynomial problem. The full augmented-minor equations have no extra pivot saturation; they are necessary, and are sufficient where the two geometry columns have rank2. To include the rank-deficient cases exactly, the global first-row identity A0+w B0=48(w-1) eliminates one geometry coefficient. The remaining **five equations linear in one auxiliary h**, plus the branch polynomial and sat*x*w*(w-1)-1, are exactly equivalent to quadratic consistency. The final characteristic-zero Singular input is about17KB:

    runs/circular_parametric_linear_reduced.sing

The full rational expressions and polynomial certificates are tracked JSON, not only ignored pickle caches. Proof and data map: `circular_parametric.md`. Independent normalization and pseudo-remainder audits: `circular_normalization_audit.md`, `circular_pressure_reduction_audit.md`.

Three exact-Q attempts did not finish:

| Formulation | Solver | Limit | Outcome |
|---|---|---:|---|
| All20 necessary minors, saturated | Singular std |180s|Timeout, no basis output|
| Pressure-degree<=2 pseudo-remainders | Singular slimgb |180s|Timeout, no basis output|
| Exact five-equation, one-auxiliary formulation | Singular slimgb |300s|Timeout, no basis output|

All were pinned to cores6-11 with a4GB memory cap. Status files in `runs/*_Q_status.txt` preserve outcomes. **These failures prove neither existence nor nonexistence of generic real or complex zeros.** No finite-prime generic emptiness result was substituted for a rational proof.

## Validation, unsuccessful routes, and remaining work

Exact polynomial controls verify every retained P4 equation independently: a nonclosed helical vacuum control and a closed circular pressure control. Both have Euclidean symmetry and are finite formal controls, not candidates. Universal kernel identities, pressure sources and the near-circle variation also pass exact symbolic audits. See `REPRODUCE.md` and the corresponding `runs/*.txt` outputs.

The initial attempt to move M10's numerical seed to rational first data failed through severe conditioning; its residuals and derivative probes are not proof evidence. It was superseded by the exact Frenet reduction. The raw orthogonal-projection norm of M10's obstruction is not identified with the new algebraic quotient coordinates.

Still open: the generic eta=-1 real zero set; factorisation and zeros for arbitrary eta, other modes and asymmetric bases; additional resonant beta branches; the singular nu=0 or eta=0 limits; a sign or global closure argument excluding every genuinely3D closed axis; exact higher-order axes outside the tested strata; and convergence to a field meeting all four search acceptance tests.

The lane stops at this explicit algebraic/analytic impasse. No further promising global identity was found, and the three bounded exact formulations remained unresolved. Future work can begin with the small one-auxiliary system or the explicit closed-axis differential conditions, without rebuilding the large Fourier tower. Main statement index: `theorem.md`; full chronological memory: `NOTES.md`. All runs ended before this result was written.
