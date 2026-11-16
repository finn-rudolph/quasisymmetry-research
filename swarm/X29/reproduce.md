# X29 reproduction and evidence boundaries

Run from the repository root, sequentially. Every Python invocation uses
`swarm/sw run X29`; all generated files stay in X29. Never run two heavy
commands concurrently. Maximum memory is4GB. Logs use.txt, not.log.
The exporter disables native core dumps. No installation/network is used.

## Exact identities and the nonempty zero-strain slice

```sh
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/degenerate_audit.py > swarm/X29/runs/degenerate_audit.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/s0_point.py > swarm/X29/runs/s0_1_point_audit.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/raw_assembly_audit.py > swarm/X29/runs/raw_assembly_audit.txt 2>&1
```

`degenerate_analysis.md` proves analytic Killing continuations of all
permitted real zero-strain second jets. `s0_point_theorem.md` proves
the exact rational point and local full-jet dimension19 on
(a,h,k,r,t)=(1,1,1,1,-1), using original rational rows and explicit
nonzero modular minors. The reduced finite-field cores are locally
smooth of dimension7 at that point. This is not their global dimension.

## Whole nonzero-strain parameter line, exact finite-field exclusions

```sh
SW_TIMEOUT=600 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/parametric_model.py --stage 11 --pars 0,1,1,2,1 --free s --localize s --relations omega=2-s --prime 0 --span --stop-terms 3000000 --tag a0_s_Q > swarm/X29/runs/a0_s_Q_build.txt 2>&1
SW_TIMEOUT=60 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/compact_model.py swarm/X29/runs/a0_s_Q_L11.json --tag a0_s_Q_L11_compact > swarm/X29/runs/a0_s_Q_L11_compact_driver.txt 2>&1
SW_TIMEOUT=360 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/solve_slice.py swarm/X29/runs/a0_s_Q_L11_compact.json --prime 32003 --seconds 300 --tool msolve > swarm/X29/runs/a0_s_Q_L11_compact_p32003_driver.txt 2>&1
SW_TIMEOUT=360 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/solve_slice.py swarm/X29/runs/a0_s_Q_L11_compact.json --prime 32009 --seconds 300 --tool msolve > swarm/X29/runs/a0_s_Q_L11_compact_p32009_driver.txt 2>&1
```

Physical parameters are a=0,h=k=1,r=2,t=2s-2, with s!=0 and W=-4.
Both prime calculations return[1]. These results concern the algebraic
closures of those finite fields. A rational input file does not make
msolve's `-g` output a characteristic-zero certificate.

## Slice sweeps

`sweep.py` records the first four fixed slices and both primes in
`runs/sweep1.json`. `sweep_q.py` builds each rational model once,
explicitly reduces its coefficients, and solves at both primes. Its
six random cases come from `random.Random(29)` and exclude a*h*k*s=0.
All coefficients, model statistics, return codes and solver inputs
are retained. Existing summary records are skipped on a repeated run.

```sh
SW_TIMEOUT=2400 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/sweep_q.py --cases random1,random2,random3,random4,random5,random6 --tag random_sweep --model-seconds 180 --solve-seconds 150 > swarm/X29/runs/random_sweep.txt 2>&1
```

A one-shot `runs/queued_serial_audit.json`, when present, is consumed at
the next `inv_model.py` main entry before any model allocation. This
allows an explicitly saved audit to run serially inside a long sweep.
Its separate status is saved as `queued_serial_audit.done.json`; the
model's total walltime then includes the audit, while level timings do
not. With no queue file the exporter performs only the requested model.

## Rational-certificate attempts and matrix route

The original and alternate fixed-a0 L10 rational `lift` attempts timed
out180s. `modular_bezout.py` verifies each modular lift independently;
`continue_modular_certificate.py` extends the prime list. This route accepts
only a literal verified Q identity. The recorded86-prime/2514-bit attempt
did not recover one. `crt_diagnostic.py` and `support_census.py` explain
why modular agreement is not promoted to a Q exclusion.

`fixed_support_rank.py` tests a different sufficient condition. Its
matrix has columns m*f_i in a fixed monomial row space. Full row rank
over one finite field proves full row rank over Q, hence proves that1
belongs to the rational ideal. A deficient rank alone proves neither
consistency nor inconsistency over Q. Read the actual run status and
written proof before citing any conclusion from this route.

The successful alternative is a complete **exact rational left-kernel
certificate**. The saved matrix rank is2614, with151 normalized rational
left relations. Every relation is verified against every column and the
constant right-hand side. The same run independently rechecks the nonzero
2614-square modular minor. These checks prove rational consistency and
thus the unit ideal without storing huge primal Bezout multipliers.
Fourteen large primes (419bits) sufficed to reconstruct the dual basis;
the subsequent Q products, rather than reconstruction alone, prove it.
See `rational_exclusion.md` and `dual_certificate.md` for the full proof.

```sh
SW_TIMEOUT=60 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/dual_certificate.py swarm/X29/runs/a0_alt_fixed_support_p32003.json --tag a0_alt_dual --verify-only > swarm/X29/runs/a0_alt_dual_verify.txt 2>&1
```

To recreate the exact-Q five-variable source model, specialize the saved
line model with the reversible compactor:

```sh
SW_TIMEOUT=60 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/compact_model.py swarm/X29/runs/a0_s_Q_L10.json --specialize s=3/2 --tag a0_alt_Q_L10 > swarm/X29/runs/a0_alt_Q_L10_compact_driver.txt 2>&1
```

This fixed slice is (a,h,k,r,t)=(0,1,1,2,1), W=-4. The Q certificate
does not apply to other fibers of the parameter line.

## Historical incomplete two-parameter model

The broad chart a=0,k=1,r=2,h=2+w,t=2s-2, s*w!=0 includes the umbilic
h=0 case. Its exact-Q build saved a complete L10 model, then aborted on
a FLINT allocation failure under4GB while buildingL11. No L11 artifact
or exclusion follows from that historical Q run. The restarted F32003
build below subsequently completed the full L11 model.
`polynomial_units.py` implements the explicit
complement h=w+2!=0; its inverse algebra and all308 original L7 rows
were independently checked. Higher-stage results, if obtained, must be
read from their own run records, not inferred from the L7 audit.

All finite-jet statements remain distinct from analytic-field existence
and from the repository's nonsymmetric nested-torus target.

## Historical bounded parameter and umbilic probes

The generic line a=h=k=1,r=t=s, s*W!=0 overF32003 was built with
`parametric_model.py --free s --localize s --pars 1,1,1,1,1`.
It reachedL10 but timed out600s while constructingL11. Its source,
localization and pivot metadata are reviewed in `parametric_scope_review.md`.
No stage-eleven solvability result follows from this incomplete run.

The umbilic slice (1,0,1,1,1) splits into W=-2 and W+2!=0 insideW!=0.
`compact_model.py --specialize rankW=-2` applies a true fiber to each
saved modularL11 model; both compact ideals give[1] in about1.9seconds.
The complementary chart uses the explicitly declared polynomial unit
`rankW+2`. All308 originalL7 rows were audited overQ modulo its retained
compatibility equation by `h0_unit_check.py`.

`final_probes.py` runs the remaining experiments serially and records
each command, exit code and elapsed time in `runs/final_probes.json`.
Individual solver status and answer files determine the actual result;
a zero wrapper exit code alone does not assert a unit ideal. Its model
builds are bounded600s and solvers150/180s. The Q(s) experiment tests
only the generic fiber and saves any certificate denominator exceptions.
That historical batch was interrupted. The restarted experiments below
replace its unfinished probes; a partial batch log is not a result.

## Restart reductions and bounded runs

The independently audited preprojection/context/checkpoint implementation
is `restart_compact.py`. Current finished generic-line export is
`runs/restart_generic_s_L11.json`, with every referenced equation chunk.
It retains a=h=k=1,r=t=s,sW!=0 over F32003. Its msolve run crashed
natively (rc-11), so the completed model is not an exclusion result.

    SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_audit.py > swarm/X29/runs/restart_audit.txt 2>&1
    SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_compact.py --stage 11 --pars 1,1,1,1,1 --free s --localize s --prime 32003 --checkpoint-from 9 --tag restart_generic_s > swarm/X29/runs/restart_generic_s_build.txt 2>&1

Broad a=0 plane (h=2+w,r=2,k=1,t=2s-2), preserving h=0 at w=-2:

    SW_TIMEOUT=1200 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_compact.py --stage 11 --pars 0,1,1,2,1 --free s,w --localize s,w --relations 'h=2+w;omega=2-s' --prime 32003 --checkpoint-from 9 --tag restart_a0_sw > swarm/X29/runs/restart_a0_sw_build.txt 2>&1

Each final conclusion must be read from the run status, not the presence
of this command. Exact nonfinal L9/L10 checkpoints can be resumed with
`--resume PATH --tag NEWTAG`, and `restart_genuine.py` offers a smaller
NECESSARY-ONLY final compatibility system. All commands remain serial.

`restart_cert_generic.py` removes known inverse variables for the saved
a0_s line over Q(s), with exact Laurent pullback checks. The bounded
Q(s) slimgb call timed out180s. `restart_cert_line_plan.md` describes the
whole-line rational certificate route; its first modular lift timed out60s
without an identity. Neither result implies mathematical nonexistence.

Cluster inputs, checksums, expected outputs, and clean-checkout commands
are in `cluster/README.md`. They preserve local memory/runner rules and
make no network connection or scheduler submission. All polynomial
coefficients are reduced explicitly before modular msolve parsing.

The finished broad model is `runs/restart_a0_sw_L11.json`. The exact
coordinate-graph removal in `restart_rank_compact.py` and scalar-span
replacement in `restart_span.py` produce the recommended 71-equation,
19-variable `runs/restart_a0_sw_span.json`. The generic-s span model has
37 equations in 10 variables. Their derivations introduce no new guards;
proofs and audit records are in the matching Markdown and run files.

The smaller exact-Q umbilic model fixes the true **third-jet fiber W=-2**
before expansion, with physical second jet (1,0,1,1,1):

```sh
SW_TIMEOUT=600 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_cert_h0.py --stage 11 --prime 0 --tag restart_cert_h0_Wm2_Q > swarm/X29/runs/restart_cert_h0_Wm2_Q_build.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_h0_chain_audit.py > swarm/X29/runs/restart_h0_chain_audit.txt 2>&1
```

Its L10 model is a complete stage within that L11 run. Both explicitly
reduced finite-field solver inputs give [1]; `restart_h0_fiber.md`
documents this claim and its limited scope. Q and modular Singular
certificate lifts timed out without an identity. The separate bounded
linear-algebra route, including artificial controls, resource gates,
and degree-support interpretation, is documented in
`restart_macaulay.md`. Read the saved outcome before inferring anything
from the availability of those commands.

Final umbilic reduction and saved-data diagnostics (all serial):

```sh
SW_TIMEOUT=20 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_h0_redundancy.py --tag restart_h0_redundant_reduced > swarm/X29/runs/restart_h0_redundant_reduced_verify.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_cert_support.py swarm/X29/runs/restart_h0_reduced_liftstd.json --tag restart_cert_h0_reduced_support > swarm/X29/runs/restart_cert_h0_reduced_support.txt 2>&1
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_h0_crt_progress.py > swarm/X29/runs/restart_h0_crt_progress.txt 2>&1
```

The final modular lift/CRT run used the same tag and generator ordering
throughout, reusing saved verified identities when present:

```sh
SW_TIMEOUT=270 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/modular_bezout.py swarm/X29/runs/restart_h0_redundant_reduced.json --tag restart_h0_reduced_liftstd --primes 32003,1000000007,1000000009 --per-prime-seconds 120 --total-seconds 250 --method liftstd > swarm/X29/runs/restart_h0_reduced_liftstd_crt_driver.txt 2>&1
```

The saved outcome verifies all three modular identities but no Q
identity. The support census is partial and rejects dense allocation.
All runs ended before `result.md` was finalized.
