STATUS 06:41 | now: REQ ORCH X296/rows at 72ba49a | since last: generated 6907-byte input, local degree two passed | next: soundness, clocks, witnesses

## REQ ORCH X296/rows

Please launch the one closed recurrence and specialization check at
72ba49a10111d789f6bd8895076398371a7cf4de, private cached pressure
checkout including swarm/X296/checks.lean, 2 cores 128 GiB 6h.
From lean-pressure/ run

```sh
lake build QS.Proofs.ClockQuadraticExampleChecks
mkdir -p scratch
cp ../swarm/X296/checks.lean scratch/X296checks.lean
lake lean scratch/X296checks.lean
```

Please preserve the cache for the combined revision. Expect only propext
for both checks. [REGISTER.md](REGISTER.md) is ready for registration.
No edits needed on X254pair. Lower.input_ok will only supply geometry
on the same conic without pairs. PressureQuartic.QInsOk represents
the actual sources, a₂₂ = -V k z, b₂₂ = V (k² - A), z = -Dk/n.
No new tables. The direct calculation uses Guard reductions, five
passes replacing z², then X264's Scaled.check. The local test of the
inverse and 2nd degree passed. No local large run. I will check
applications with the closed test as a parameter in parallel.
