# The exact h=0, W=-2 stage-ten fiber and its solver inputs

This note fixes the scope and the source-to-ideal chain. It does **not**
claim a characteristic-zero exclusion. The finite-prime computations
described below remain CLAIMs until a separate rational certificate is
verified.

## Exact geometric and finite-jet scope

Use the stellarator involution `(x,y,z)->(x,-y,-z)`, odd harmonic
potential chi, anti-invariant u, and vacuum witness equations

    Delta chi=0, div u=0, [u,grad chi]=0, u.grad chi=1.

The normalization is `B0=e_z`, `u0=(0,1,1)`. Fix the complete second-jet
parameters to

    (a,h,k,r,t)=(1,0,1,1,1).

Thus the Hessian and u derivative matrix at the origin are

    H = [[0,0,1],[0,0,0],[1,0,0]],
    U = [[0,1,1],[1,0,0],[-1,0,0]],

and the strain parameter is s=1. In addition impose **W=-2**, where
`W=e_z.(grad F cross grad G)`, `F=|B|^2`, `G=B.grad F`.
This is an additional third-jet constraint, not a consequence of the
fixed second jet and not the whole h=0 slice. It gives rank two
automatically. Equivalently at this normalized point `g=-1`, so
`grad F=(2,0,0)` and `grad G=(0,-1,1)`.

All other compatible invariant coefficients through level ten remain
free subject to the equations; no higher affine sampling slice is added.
This is a local finite-jet question. It supplies neither fields nor
nested tori.

## Exact exporter chain

`restart_cert_h0.py` uses the audited `ParametricModel` bilinear assembly,
harmonic completion and parity masks. It first solves the complete
level-three symbol. Before proceeding, it appends the true-fiber equation

    W+2 = -8*k3v0-2 = 0,

and eliminates its nonzero scalar pivot, giving `k3v0=-1/4`. W then
equals -2 identically. No W inverse variable or polynomial localization
is needed. No other W fiber is included.

At each subsequent level, exact rational augmented-symbol row reduction
solves the affine top block and retains its entire cokernel. Each extra
affine elimination divides only by a recorded nonzero rational constant.
Such a row operation and graph substitution preserve the entire selected
fiber; they do not discard a component. Exact coefficient-span reduction
also preserves its ideal. The stage-ten model is exported after a **full
level-ten symbol reconstruction**, not after a compatibility-only stop.

The recorded completed run reaches level eleven. Its level-ten prefix
has 28 recorded constant-affine pivots, seven active variables, 22
residual equations and 5,985 terms. The level-eleven continuation has 36
pivots in total and is the final compatibility-only step. The level-ten
export is therefore the appropriate smaller source ideal, not the
level-eleven equations with coefficients accidentally omitted.

The seven active variables are

    k3v1,k3v2,k3v3,k4v1,k4v2,k4v4,k5v4.

The exporter omits free coordinates absent from every residual. Their
presence cannot change emptiness; the seven-variable ideal alone does
not describe the dimension of the full finite-jet fiber.

## Concrete source/input audit

`restart_h0_chain_audit.py` is a light check that performs no model build,
Groebner basis or large linear algebra. It checks:

* the physical map, W fiber, empty extra-localization list, and exact
  stage-prefix agreement of every saved level 3 through 11 and the log;
* every one of the 36 recorded pivot coefficients is a nonzero rational,
  its displayed reciprocal multiplies to one, and both remain valid
  modulo 32003 and 32009; the first 28 belong to level ten;
* every recorded symbol denominator is invertible at those primes;
* all 5,985 source polynomial coefficients are independently reduced
  from Q, and the reconstructed canonical modular inputs are byte-for-byte
  equal to the actual saved `.ms` files, including variable order and all
  22 equations; saved input hashes and byte lengths agree;
* both saved solver invocations return zero and report the complete unit
  basis `[1]`, with no added slice or guard.

The script hashes the source models and assembly/exporter source files.
It does not independently replay every high-order eliminated equation;
the source-to-ideal argument uses the already proved exporter algorithm.
This limitation is explicit in its audit output.

The exact model is `runs/restart_cert_h0_Wm2_Q_L10.json`. The actual
solver inputs and status/answer files have stems
`runs/restart_cert_h0_Wm2_Q_L10_msolve_p32003_slice0_small` and the same
with prime 32009. Each returned a unit basis in approximately 0.3 seconds.
That is exact finite-characteristic evidence, not a proof over Q.
The bounded direct rational lift timed out after 90 seconds. The first
modular lift attempt and an alternative standard-basis lift each timed
out after 60 seconds without producing a verified identity. These are
algorithm/resource failures, not evidence for or against a Q solution.

The new light audit **passed** after root released the serial slot.
It verified all 36 pivot identities, both actual modular input files and
the complete source provenance described above. Saved outputs are
`runs/restart_h0_chain_audit.json` and `.txt`. Reproduce with:

```sh
SW_TIMEOUT=20 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_h0_chain_audit.py > swarm/X29/runs/restart_h0_chain_audit.txt 2>&1
```

A future rational Bezout or rank certificate must explicitly link its
input hash to this Q model before a characteristic-zero exclusion is
stated. Even such an exclusion would cover only this W=-2 fiber.
