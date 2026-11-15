# X4 result: exact MHS branch; its extra drift directions encounter a cubic obstruction

**Lane complete. No FOUND. All runs have ended.** Task1 is answered by a complete
classification in the stated twisted M14 chart. Task2 is answered to explicit
finite-jet/deformation orders, with exact finite-field evidence and an independent
chart cross-check. No characteristic-zero deformation-rigidity theorem is claimed.

## 1. Exact family and classification — proved

Let r>0, choose a local angular branch phi, and take nonzero constants A,alpha,k.
With L=phi+k log r+ell,

    B = A e_phi + A alpha r L e_z,
    p = A^2 [alpha z-log r-alpha^2 r^2 L^2/2],
    u = -curl B, C=A^2 alpha k, D=0.

These are analytic local MHS equilibria with strong QS, non-Killing u,
J.B=-A^2 alpha k!=0, and |B| varying along B where L!=0. All equations hold
identically. `force_balance.md` Lemma E gives the proof; `check_explicit.py`
independently verifies the identities symbolically.

For M14's fixed strong-QS pair, the most general compatible nonzero amplitude is
beta=Phi(psi)/j. With pressure constant on the common u/n surfaces, force balance
requires G=k b. On the twisted, non-Killing branch with h>1,b!=0, flatness then
forces

    b=b0, G=k b0, h g'=a!=0, F'=a F^2, Phi=Phi0 constant.

Thus every member under these hypotheses is the explicit family above, up to
the coordinate constants and Euclidean motions. The local B-family has dimension8
(three intrinsic constants and a five-dimensional Euclidean orbit); pressure's
additive constant and constant scaling of an unnormalized u are separate freedoms.
This is Lemma R, with a complete written proof in `force_balance.md`.

The field is translation-invariant in z, angularly multivalued around a full
cylindrical annulus, and p_z=A^2 alpha!=0 excludes compact pressure surfaces.
It fails both the magnetic non-symmetry and toroidal acceptance conditions.

## 2. Exact regular chart seed — proved, independently checked by X5

`chart_seed.md` gives an explicit inverse map for (p,|B|^2,|grad p|^2).
At A=alpha=k=1, ell=-3/4, r=1,phi=z=0 its forward Jacobian is -975/256 and
u(|grad p|^2)=325/128. All chart equations vanish symbolically (`check_chart.py`).
Consequently regular chart jets exist at EVERY order. A non-Killing u in this
local chart does not by itself mean that B lacks a Euclidean symmetry.

X5 independently constructed the normalized M2 s-gauge chart, proved analyticity,
and checked stage12 at70 digits (about2e-70 residual); see
`swarm/X5/exact_seed.md` and `swarm/X5/result.md`. This gives the requested
cross-check with the M9/M15 chart and explains a coincidence locus escaping the
generic stage11 count. It does not settle M15's other branches.

## 3. Full MHS plus strong-QS deformations — CLAIM, exact finite-field evidence

The calculation permits a general amplitude and varying profiles. It imposes
M14 F1 on (n,u), then div B=0, u(beta)=0, curl((curl B) cross B)=0 and
u.((curl B) cross B)=0. Precise truncation orders are in `tangent.md`.

At the explicit rational base, projected low-jet dimensions stabilize at11 for
(u,n,beta) and10 for B. Exactly one direction breaks every Euclidean Killing
symmetry to first order. Counts agree at M10/M12 across multiple primes and persist
to M14 (u-degree15, n/amplitude-degree14). The other extra direction is an
infinitesimal screw deformation; the exact family accounts for nine directions.

All extra physical drift is described by lambda=A'(z), omega=ell'(z), modulo
axis/rotation gauges. The complete quadratic obstruction is rank2 in these two
variables and independent of every high-jet lift choice. Three-prime rational
reconstruction agrees with

    963926 lambda^2 - 4874415 lambda omega - 1598350 omega^2.

The rational formula is reconstruction, not a characteristic-zero certificate.
Its indefinite signature agrees with X5's independent real chart calculation.
Both quadratic-null mixtures have verified second-order lifts at the split primes
16777213 and4194301; one is also checked through level14.

**Both mixtures fail at cubic order in the exhaustive finite-field audit.** At M10,
for each root at each split prime, the audit includes all34 changes of the
second-order lift, all23 high first-order directions, and the k-family drift,
after quotienting eight exact equation symmetries. The high-lift dependence is
zero and the remaining k-polynomial compatibility ideal has gcd1. All four cases
agree. For one fixed first-order mixture, the cubic failure is also reproduced
at M14 with all38 changes of its second-order lift.

`cubic_audit.md` explains the exhaustive interpolation/degree argument and the
scope of quotienting equation symmetries. It distinguishes a gauge-fixed
finite-jet statement from assertions about arbitrary ungauged truncated jets.
X5 independently finds nonzero cubic obstructions at both real roots in chart
stages11/12 (float AD with controls). Thus the two formulations agree, but neither
computation alone establishes real local rigidity.

## 4. Evidence and reproduction files

- Proofs: `force_balance.md`, `chart_seed.md`.
- Formal method and limits: `tangent.md`, `cubic_audit.md`.
- Exact algebra: `mhs_tangent.py`, `second_order.py`, `higher_order.py`,
  `batch_obstruction.py`, `cubic_audit.py`, `finite_linalg.py`.
- Independent checks: `check_explicit.py`, `check_chart.py`, `check_tangent.py`,
  `check_formal.py`, `check_linalg.py`.
- Complete audit summary: `runs/summary.json`, `runs/summary.txt`.
- Detailed certificates: `runs/cubic_audit_M10_p<prime>_<root>.json/.npz`,
  with primes16777213/4194301 and roots cone0/cone1. Corresponding second-order
  jets, tangent kernels and logs are saved beside them.

All Python commands run through `swarm/sw run X4`. For example:

    swarm/sw run X4 swarm/X4/check_explicit.py
    swarm/sw run X4 swarm/X4/check_chart.py
    M8_PRIME=16777213 SW_TIMEOUT=3600 swarm/sw run X4 swarm/X4/mhs_tangent.py 10 5 > swarm/X4/runs/repro_tangent.txt 2>&1
    M8_PRIME=16777213 SW_TIMEOUT=3600 swarm/sw run X4 swarm/X4/second_order.py 10 5 cone0 > swarm/X4/runs/repro_second.txt 2>&1
    M8_PRIME=16777213 SW_TIMEOUT=3600 swarm/sw run X4 swarm/X4/cubic_audit.py 10 cone0 > swarm/X4/runs/repro_cubic.txt 2>&1

Repeat with cone1 and prime4194301. `repeat_cubic.sh` supplies the sequential
replication queue. The arithmetic uses python-flint made available by the
orchestrator during this lane; X4 installed no packages.

## 5. What remains open

- Convert the modular cubic obstruction into a characteristic-zero certificate,
  with justified specialization of the tangent and obstruction spaces.
- Prove local equality of the reduced solution germ with the known family, or
  find another branch not decided by this fixed-base formal audit.
- Study other parameter strata and configurations away from this family. No
  global nonexistence statement, real symmetry-breaking exact field, or nested
  toroidal equilibrium has been established.

Only X4 files were written directly. Git/bulletin operations used `swarm/sw`.
