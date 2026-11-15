# X28 working memory

Status: FINISHED, 2026-11-15, 19:54 UTC. Exact formal axis reductions and restricted nearly-circular exclusions proved and independently audited. Generic zero classification and universal nonexistence remain open. All computations ended. Final summary: `result.md`; main statements: `theorem.md`.

## Scope and evidence

- Work only in this directory. Python only via `swarm/sw run X28`; one heavy process at a time, memory <=4 GB. Parent alone syncs.
- M10's factorisation of the fourth-order obstruction through `(etabar,iota0,p'(0))` is a numerical local derivative observation, not a proved global factorisation. Referee requires connected fibres for a global inference. Its four-versus-three count is not a zero exclusion.
- X8's vacuum terminal compatibility and completion are proved formal statements; the nominal third-order function count is already -1. Neither count nor positive local numerical residual excludes all axes.
- Formal coefficients are not an all-orders field and do not pass the search acceptance tests.

## Current round

1. Subagent `nearly_circular` investigates an exact M10 reduction; owns `circular_*` files.
2. Subagent `third_order` derives explicit Frenet-frame vacuum lower-order elimination and periodic solvability; owns `vacuum_*` files.
3. Parent derives the pressure terminal identity / lower-order magnetic differential equations and audits the reductions.

Read: `swarm/P2/nae.py`, `swarm/P2/near_axis.md`, `swarm/M3/quadratic_form.md`, `swarm/M10/result.md`, `swarm/X8/{result,terminal_reduction,function_count,method}.md`, `swarm/M13/result.md`, reference near-axis section (lines129-305), referee M3/M10/M13/X8 sections. More targeted source reads next.

Next: explicit MHS terminal compatibility, pressure beta solvability including resonances; exact symbolic verification, then integrate a theorem file and assess whether any promising structural exclusion remains.

## Round 1 results (19:18 UTC)

- **LEMMA:** `vacuum_reduction.md` eliminates x2 and x3 by a finite Frenet polynomial recurrence. The sole remaining binormal function at each level is fixed algebraically when nu!=0. The physical second-order condition is one scalar differential expression Q2; third order adds two Q3 expressions. This is necessary and sufficient for smooth formal P4 completion with prescribed QS strengths, on a regular closed axis with eta!=0, curvature>0 and nu!=0. No symmetry assumption, no convergence or universal inconsistency claim.
- **LEMMA:** the shear coefficient in one Q3 condition has a strictly positive denominator, yielding explicit j(phi), which must be constant. Weighted Fredholm integrals are written; forcing sign remains unknown.
- **LEMMA:** `pressure_terminal.md` proves the full MHS terminal identity and completion, solves beta through degree3 on the specified nonresonant/particular branch, and gives the pressure version of the eliminated Q2/Q3 recurrence. Resonant homogeneous beta modes explicitly retained as outside that special branch.
- **LEMMA:** the vacuum sigma integral implies planar axes have nu=0 and smooth bounded nearly-circular families have nu=O(eps^2). Proof in `vacuum_reduction.md` Sec6.
- Independent algebra review: `audit_reduction.md`; exact kernel checks n2..8 and determinant signs: `runs/audit_kernel.txt`. Exact pressure source checks all passed: `runs/pressure_checks.txt`.
- M10 interpolation attempt: exact similarity normalization of a saved numerical seed reaches residual2.8e-14; prescribing nearby rational first data produces a huge tangent step (18.4 for a0.00167 parameter change). This failed conditioning experiment proves neither obstruction nor factorisation. Agent assessing whether the new eliminated recurrence makes a symbolic circle computation practical.

Next round: finish a reusable exact recurrence/control; try the smaller circle reduction before honestly deciding whether M10's zero set remains out of reach. Keep the new proofs distinct from numerical M10 claims.

## Round 2 results

- **LEMMA:** `higher_order_reduction.md` extends the recurrence to every n>=2 and displays fourth-order conditions explicitly: two untouched polynomial coefficients vanish and one scalar first-order differential expression vanishes. All lower shape functions are eliminated when eta*nu*kappa!=0. Pressure beta is eliminated at all formal orders on the QS particular branch, forced under nonresonance. Independent audit passed.
- **LEMMA:** `vacuum_reduction.md` Sec8 proves the exact quadratic vacuum transform coefficient for nearly circular closed axes, with a shooting IFT establishing the nearby periodic first-order branch. For rho=A cos(n theta), zeta=Z sin(n theta), it is -eta^2 A Z n(n^2-1)(2n^2-1)/(1+sigma0^2+(eta R)^4). This is NOT the fourth-order obstruction. Exact algebra and an independent proof agree.
- Exact end-to-end P4 controls passed: nonclosed vacuum helix and closed pressure circle. Both have Euclidean symmetry; neither is a candidate. `runs/vacuum_constant_control.txt`, `runs/pressure_control.txt`.
- `theorem.md` now collects proved statements and explicit limitations.
- New exact M10 reduction is promising: `circular_reduced.py` uses the small Frenet recurrence with exact rational Fourier/epsilon algebra. At eta=-1, nu=1/4, P=1/8 it reduces the SS mode-n=2 bifurcation to a degree8 polynomial in the first-order torsion/curvature ratio, with four real roots. This is still under audit, not yet a published theorem. Next: exceptional denominators, fibre dependence, and exact mode-2n quadratic obstruction modulo that polynomial.
- Caution: epsilon² zero-Fourier corrections are intentionally omitted by this tool; they cannot affect the epsilon² mode2n obstruction at an axisymmetric base. Its outputs are not full epsilon² solutions.

## Round 3: exact nearly-circular exclusion

- **LEMMA:** fixed regular slice (g,kappa0,eta,nu,P,sigma0)=(1,1,-1,1/4,1/8,0), stellarator symmetry, pure first mode n=2 with nonzero curvature amplitude: all four real P5 first-variation branches are obstructed at epsilon². `circular_theorem.md` contains the full proof and rational branch formulas. The branch polynomial has degree8 and is irreducible modulo107; an augmented3minor is nonzero in its degree8 residue field. Every exceptional denominator was checked separately.
- Independent exact audit: `audit_circular_certificate.py` / `runs/audit_circular_certificate.txt` verifies all17 signed base/linear coefficients over Q modulo F, denominator guards, all18 augmented matrix entries, both minors, Rabin irreducibility, and Sturm real-root count4. The local IFT/factorisation consequence is receiving one final pivot check.
- No universal zero classification yet. `circular_parametric.py` now generates exact rational-function equations at eta=-1 with symbolic nu,P, through epsilon degree1; degree2 is running under a300-second cap. It saves small per-order JSON checkpoints. A newly exposed exceptional divisor z=nu is possible only when P=2; that stratum is being examined before concluding.
- The parametric epsilon² expansion and rational elimination have completed. Current next job is the parent's bounded exact-Q Singular test described below; poll it and do not finish while it runs.

## Round 4: symbolic eta=-1 slice

- **LEMMA:** local three-parameter branch factorisation/open exclusion is now certified by full11x11 Jacobian; its exact determinant on F=0 is -F'(z)/(5000(4z-1)^2). `audit_circular.md` and `runs/audit_circular_certificate.txt`.
- **LEMMA:** entire exceptional stratum eta=-1,P=2,z=nu!=0 is quadratically obstructed on the specified beta branch. Two augmented-minor resultants have coprime nonzero-nu factors; an explicit finite-field Bezout certificate proves coprimeness over Q. `circular_exceptional.md`, corresponding scripts/logs. A separate independent sample audit also passed.
- **TOOL/exact symbolic reduction:** `circular_parametric.py`, `_eliminate.py`, and `_obstruction.py` produce explicit rational lower data and four obstruction components for eta=-1 with symbolic nu,P,z. All expressions exported as JSON. Generic divisors are nu*z*(z-nu); the extra chosen two-row pivot is avoided in the subsequent full-minor export.
- **Next bounded computation:** all20 augmented3minors normalized by x=nu^2,w=z/nu,t2=nu*T2. Exact-Q ideal in `(sat,x,P,w)` is in `runs/circular_parametric_normalized.sing`, saturation ONLY sat*x*w*(w-1)-1. Parent will run Singular with cores6-11, memory4GB, timeout180s, output `runs/circular_parametric_normalized_Q.txt`. Finite-prime evidence alone will not be promoted to Q exclusion.
- Independent agent is separately classifying z=0; its first necessary relation gives P=-(nu^6-14nu^4-10nu^2+6)/(2nu^4+14nu^2-3), and the remaining real first-order system is nonsingular away from nu=0. Quadratic test pending.

## Round 4 completion, 19:43 UTC

- **LEMMA:** z=0 is now excluded for every real nu!=0 on the same beta branch. Two exact quadratic augmented-minor numerators (degrees14 and15 in nu²) are coprime; all possible real denominators handled. Complete proof `audit_z0.md`; independent check `circular_z0_independent_check.py`.
- `theorem.md` now records the local3parameter factorisation and both exceptional-stratum exclusions. `circular_parametric.md` gives the generic eta=-1 rational branch and four obstruction components, exported in compact JSON.
- Independent normalization audit passed: all18 matrix entries, all20 minors, and characteristic-zero Singular export agree exactly; saturation uses only x*w*(w-1), with no hidden second-order pivot condition. `circular_normalization_audit.md` and successful run log.
- **Negative computational result:** exact-Q Singular `std` on the generic saturated ideal timed out at180s with no output, exit124. No ideal/zero-set conclusion. `runs/circular_parametric_normalized_Q_status.txt`.
- Next bounded variant: pseudo-reduce every minor by the cubic branch polynomial as a polynomial in pressure P. Its leading coefficient is a nonzero constant times w³, invertible on the existing guard. This keeps an equivalent ideal while reducing P-degree to at most2. third_order agent has the heavy slot for this preprocessing; parent will then try `slimgb` on the smaller exact-Q input. No other jobs running.

19:45 UTC update: pressure pseudo-remainders completed in30s. All20 minors have P-degree<=2 and use no divisor beyond9*w^3. Parent now runs exact-Q `slimgb` on `runs/circular_parametric_reduced_pressure.sing`, memory4GB, cores6-11, timeout180s; output `runs/circular_parametric_reduced_pressure_Q.txt`. All agent jobs are ended. Independent audit of the remainder equivalence is requested; no generic zero-set claim yet.

19:48 UTC update: this second exact-Q solve also timed out (exit124, empty output). The pressure reduction received an independent sparse pseudo-division audit, including all20 outputs and exact Singular input.

Final bounded generic variant: the first normalized matrix row has A0+w*B0=48(w-1), globally invertible under the existing guard. Setting T2=w*k2+h eliminates k2 without a new divisor; the remaining five equations are linear in h. `circular_parametric.md` proves the equivalence. Input `runs/circular_parametric_linear_reduced.sing` is only17KB, with sole saturation sat*x*w*(w-1)-1. Parent will run exact-Q slimgb on it with300s timeout,4GB and cores6-11, output `runs/circular_parametric_linear_Q.txt`; also cap output below2MB. No agent processes remain running. If this bounded final solve is undecided, report the generic zero set honestly as open and finish the lane with its proved reductions/exclusions.

19:51 UTC: final one-auxiliary exact-Q solve remains running with no output; timeout has not elapsed. All three subagents completed and explicitly confirmed no remaining processes. Proof/audit files and `REPRODUCE.md` are saved. Parent checked the global-pivot export and its algebra. Clarification preserved in theorem/parametric files: all20 augmented minors are only necessary at coefficient rank<2; the one-auxiliary system is an exact affine-consistency formulation and includes that locus correctly. No nonempty/empty generic-zero conclusion is made.

## Final status, 19:54 UTC

- The third and final bounded exact-Q computation timed out at300s, exit124, empty output. Together with the180s `std` and180s pressure-reduced `slimgb` attempts, this leaves the generic eta=-1 zero set undecided. Status files record exact commands, limits and outcomes. No generic finite-prime emptiness inference was used.
- Added exact frame-holonomy and displacement closing conditions to `vacuum_reduction.md` for curvature/torsion-based searches. Periodic curvature and torsion alone do not close an axis.
- All parent and subagent processes have ended. Largest saved file is below0.5MB; all writes were within X28, apart from the authorized wrapper's own sync/run operations.
- `result.md` distinguishes the proved recurrence, exact local/fixed-slice and exceptional-stratum exclusions, explicit algebraic exports, unsuccessful numerical interpolation, and unresolved global questions.
- Stopping at a precise algebraic/analytic impasse: no sign-definite global compatibility or new promising closure argument was found, and the three exact generic elimination formulations did not finish. Future work can start directly from the17KB one-auxiliary exact system instead of repeating the large Fourier tower.
