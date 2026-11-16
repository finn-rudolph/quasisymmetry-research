# X35 exact-Q generic all-eta certificate jobs

These are pending computations, not a Q certificate. Run from a clean checkout
of branch `swarm`; the orchestrator supplies the cluster allocation. No network
connection or cluster job was launched by X35.

## Priority

Use the **toric** input, not the older high-degree input, for the next lift.
The two saturated Q algebras are isomorphic (`../toric_equivalence.md`;
independent exact verifier `../toric_audit.py`). Local msolve at32003 returned
the unit ideal in131.55s under4GB, versus34min/24GB for the original on the
cluster. This does not guarantee a cheap rational lift, but is concrete reason
to prefer the new input. Its equation degrees are12,11,11,15,17,18.

First exact job (serial Singular; suggest64GB, three hours, normal partition
if available):

```
python swarm/X35/cluster/cert_bezout.py \
  swarm/X35/cluster/cert_toric_generic.ms \
  --prefix swarm/X35/cluster/cert_toric_generic_degree \
  --method liftstd --order degree --seconds 10800 \
  > swarm/X35/runs/cluster_toric_Q_driver.txt 2>&1
```

If the full saturated lift is impractical, the five-variable guard-power
variant avoids the saturation variable during solving. Start with `k=2`:

```
python swarm/X35/cluster/cert_bezout.py \
  swarm/X35/cluster/cert_toric_generic.ms \
  --prefix swarm/X35/cluster/cert_toric_generic_guard2 \
  --method liftstd --order degree --guard-power 2 --seconds 10800 \
  > swarm/X35/runs/cluster_toric_guard2_driver.txt 2>&1
```

Jobs for powers1,2,4,8 are exported; do not interpret failure for a chosen
power as nonunit. A literal identity for any power proves the original
saturated ideal unit. Full details, proof of the conversion, alternative
inputs, and exact independent replay are in [cert_README.md](cert_README.md).

## Success, failure, and artifacts

Success requires `EXACT_Q_UNIT_IDEAL_PASS`, a complete chunked certificate
manifest, and exact FLINT multiplication against the hash-bound original
input. A second standard-library Fraction implementation is supplied.
Small unit/nonunit/modular/guard-power controls have passed. Every file is
below2MB. Solver coefficient text is fully expanded; modular coefficients
are explicitly reduced before export.

Timeout, memory failure, or incomplete output is no decision. A modular unit
ideal, even at two primes, remains a CLAIM. A rational certificate for the
toric input plus its proved inverse map settles X30's **original generic-h
ideal**, without adding an E or y-1 guard. The finite formal all-eta theorem
would then follow from the chart cover in `../scope_audit.md`; no field
construction or universal nonexistence theorem follows.

## Optional rank-two module route

`rank2_module.py` avoids both H and the pressure quotient: it uses seven
module generators in rank two over Q[P,W,X,Y]. Its sufficient membership
criterion and explicit conversion to a saturated Bezout identity are proved
in `../rank2_method.md`. A local modular standard-basis probe timed out90s;
this route is an alternative, not a demonstrated speedup over the toric ideal.

```
python swarm/X35/rank2_module.py --prime 0 --seconds 10800 --power 8 --lift \
  --prefix swarm/X35/runs/cluster_rank2_Q \
  > swarm/X35/runs/cluster_rank2_Q_driver.txt 2>&1
python swarm/X35/rank2_audit.py swarm/X35/runs/cluster_rank2_Q \
  > swarm/X35/runs/cluster_rank2_Q_audit.txt 2>&1
```

Success requires the independent audit's `Q_unit_ideal_certified=true`;
failure or a nonzero remainder supplies no ideal decision, since the
criterion is sufficient only. The prescribed guard is exactly G, not G*E.
The simpler exporter caps each individual multiplier file at1.9MB; if that
cap truncates a large identity, use the chunked ideal-lift route above or
extend the module writer before rerunning. Never accept incomplete output.
