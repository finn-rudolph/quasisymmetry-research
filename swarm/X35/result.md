# X35 result: exact reduction and certificate handoff; Q exclusion unresolved

**Partial result. No characteristic-zero certificate for `generic_h.ms` was
obtained. The requested all-eta mode-2 theorem remains conditional.**
All local computations have ended. No field, FOUND candidate, or universal
quasisymmetry nonexistence result is claimed.

This lane stops at an honest local computational impasse. Several exact
formulations were prepared and tested within the six-core/4GB allocation;
the promising remaining step is a larger proof-producing computation, which
the mission assigns to the orchestrator's cluster. A concrete ASK and
standalone package were synced. No cluster launch was made by X35, and no
X35 cluster result had been received at completion.

## Established and observed

| Item | Evidence level | Files |
|---|---|---|
| Original generic-h saturated algebra is isomorphic over Q to a lower-degree toric model, with no new guard | **LEMMA**, complete proof and independent exact identities | `toric_equivalence.md`, `toric_audit.py`, `toric_audit.json` |
| Six nonsaturation degrees drop from17,16,16,21,23,24 to12,11,11,15,17,18 | Exact coefficient calculation, covered by the same audit | `toric_generic_Q.ms`, `toric_export.py` |
| Toric ideal is unit modulo32003 in131.55s within4GB | **CLAIM**, exact finite-field solver result with safely reduced/input-audited coefficients; not Q evidence | `runs/toric_msolve_p32003.{status.json,answer.txt,txt,coefficient_audit.json}` |
| Full upstream raw-to-generic and pressure-module chain replays exactly | Independent exact symbolic validation; no new exclusion | `source_audit/README.md`, `source_audit/runs/source_module_audit.json` |
| Guard-power and rank-two module identities would imply a full original-input Q Bezout identity | **LEMMA**, sufficient criteria with written proofs; target membership not established | `theorem.md`, `rank2_method.md` |
| Exact-Q ideal/module certificate pipelines, input hashes, independent verifiers | **TOOL**, positive/negative/modular/restart controls pass | `cluster/cert_bezout.py`, `rank2_module.py`, `rank2_audit.py` |
| Fully scoped all-eta mode-2 obstruction from a future Q unit certificate | **Conditional theorem**, missing premise explicitly identified | `theorem.md`, `scope_audit.md` |

The reversible change is

```
X=1/x, Y=y, W=w, H=h/x, P=p*y^2/x^2, t=s*x^3.
```

The new guard is

```
G=X*Y*(2*Y-1-W)*(2*Y-2-W)*(Y-1-W)
  *((Y-1)*(3*Y-2*W)-X*Y).
```

It inverts only existing units x,y. The complete saturation equation also
maps exactly, so a Q certificate for the new ideal settles the old ideal,
including E=0 and y=1; no additional chart complement is silently discarded.

The original cluster modular run took34min/24GB, while the new local run
took132s under4GB. These are observed runs on different allocations, not a
controlled hardware benchmark. The substantial degree and resource reduction
is the main practical advance of this lane.

## Local attempts that did not decide the target

| Attempt | Bound/outcome | Evidence consequence |
|---|---|---|
| Original15-by6 quotient-module standard basis at32003 |60s timeout | No basis or membership conclusion |
| Toric pullback of that module |60s bounded probe; subsequent status serialization error, fixed | No basis; no algebraic conclusion |
| Exact-Q degree-sorted toric `liftstd` |180s timeout | No certificate |
| Four-parameter rank-two module standard basis at32003 |90s timeout | No basis; criterion is sufficient only |
| Exact-Q direct lift of G² in the six nonsaturation rows |120s timeout | No certificate; other powers undecided |

Logs/status files have prefixes `runs/module_p32003`,
`runs/module_toric_p32003`, `runs/toric_Q_lift`, `runs/rank2_mod32003`,
and `runs/toric_guard2_Q_direct`. The toric-module serialization traceback
is retained and accurately labeled; no successful run was inferred from it.

Other structural probes were negative: direct elimination of h makes
1734--5585-term pressure rows, fresh quotient reduction keeps its large
supports, and tested further Laurent/divisor transformations do not lower
degrees. A simple W shift removes some terms but does not improve degrees.
Details and exact data: `structure_review.md`. These are bounded search
results, not impossibility theorems for other coordinate choices.

## The remaining theorem and its scope

Assuming a Q unit certificate for the generic-h ideal, X30's already proved
pure-torsion and D1/D2/D3/Z chart exclusions give: at the normalized unit
circular base B0=g=kappa0=1, psi=r²/2, sigma0=0, with stellarator symmetry,
real eta*nu!=0, and the phi-independent particular beta branch through radial
degree3, every nonzero mode-2 first curvature/torsion pair is obstructed at
second order in axis amplitude in the finite formal P5 hierarchy. Arbitrary
second-order axis corrections and the retained scalar-profile variations
are allowed. Full conditional proof and precise source references are in
`theorem.md` and `scope_audit.md`.

At resonances the particular-branch restriction remains essential; it is
forced when m*nu is not an integer for m=1,2,3. Extra resonant homogeneous
beta data, asymmetric bases, eta=0 or nu=0, and arbitrary mixed or infinite
Fourier support remain outside this statement. Compatible formal expansions
would not by themselves define convergent fields or compact nested tori.

Unit ideals at two primes do not prove the missing Q premise. For example,
the proper rational ideal `(32003*65521*z-1)` becomes unit at both primes.
No modular or timeout result has been promoted to a rational theorem here.

## Ready next step and verification

The prioritized handoff is `cluster/README.md`: exact-Q lift on the toric
input, then the five-variable guard-power alternative. Inputs, exported
Singular jobs, SHA256 manifests and chunked multiplier output are included.
Success requires exact external multiplication yielding1, with a saved
certificate manifest. Both python-flint and standard-library Fraction
verifiers are provided. The optional rank-two formulation has its own
independent exact auditor and explicit source-to-Bezout proof.

Independent review found and fixed Singular's append-by-default output
behavior; all certificate jobs now overwrite fragments explicitly. Repeated
same-prefix controls pass. Modular replay validates primality, and solver
and verification timings are recorded separately. Module syntax/output
issues were likewise fixed before its end-to-end synthetic control.

**All Q identities from smoke tests concern synthetic inputs only.** In
particular `runs/rank2_control.audit.json` has a true Q flag for its synthetic
control; it is not a generic-h certificate. Target source hashes distinguish
these unambiguously. `runs/final_inventory.json` checks the final input copies,
job hashes, status files, script syntax and per-file2MB limit.

Task3 (mixed modes or asymmetric bases) was not started: the primary rational
certificate remains unresolved, and a separate branch would dilute this
certificate lane. All further proof claims await the explicit missing
identity or another exact characteristic-zero elimination argument.
