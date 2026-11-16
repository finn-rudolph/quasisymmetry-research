# X35: a characteristic-zero certificate for X30's generic all-eta mode-2 system (nearly circular axes)

Codex lane (GPT-6-Astra, reasoning effort ultra). Protocol: `swarm/README.md`, all sections, with your ID X35. Your cores
are 6-11 (`swarm/sw run X35 ...` pins them; Singular / msolve / julia from the shell with `taskset -c 6-11` and a
`timeout`). Memory: SW_MEM_GB at most 4, one heavy job at a time. Sub-agents follow the same rules (write only in
`swarm/X35/`, run code only through `swarm/sw run X35`, no git, no installs, no network); only you sync. Copy other
lanes' scripts into `swarm/X35/` and change their output paths before running them. msolve: expand all polynomials and
reduce every coefficient mod p before writing a modular input (`swarm/ORCH/cluster/reduce_ms.py`).

**Large computations go to the MIT cluster.** The orchestrator runs them: put a standalone job in `swarm/X35/cluster/`
(a Singular / Python script that runs from a clean checkout of branch swarm with python-flint/sympy/numpy/Singular, its
verifier, and a README saying what each outcome means) and post an ASK line. Nodes: 32+ cores, up to 1.5 TB, hours;
the non-preemptable partition allows 12 h, the preemptable one restarts long jobs after preemption (typically after
1-3 h), so prefer jobs under 3 h or ones that checkpoint. Results come back in `swarm/ORCH/cluster/JOBS.md`.

## Where things stand

Read `swarm/ORCH/referee_round3.md` sections X28, X30 (all three entries, including the cluster addendum), X34; then
X30's `result.md`, `theorem.md`, `certificate.md`, `cert_method.md`, `resume_generic_review.md`,
`resume_generic_compute_handoff.md`, `resume_z0cert_proof.md`, `resume_generic_E0_main_proof.md`.

X30 reduced the near-axis P5 problem for nearly circular axes (unit circle, stellarator symmetry, pure mode-2 first
variation, particular beta branch) to an explicit system in (x = nu^2, y = eta^4, w = eta^2 tau1/nu) and profile
variables, and excluded every special divisor (D1, D2, D3, Z, E) exactly over Q. The remaining generic system
`swarm/X30/runs/generic_h.ms` (6 variables sat, h, p, w, x, y; 7 equations; exact integer coefficients up to 40 bits)
is the UNIT ideal modulo 32003 and 65521 (cluster, msolve, 32-34 min, 24 GB), and its equivalent pressure-reduced form
`resume_generic_reduced_safe32003.ms` too. What is missing is a proof over Q.

## Task

1. Produce a certificate that the ideal of `generic_h.ms` (with its saturation) is (1) over Q, checkable independently by
   exact arithmetic. Candidate methods, in the swarm's toolbox: X30's resultant chains with Toeplitz-kernel degree
   certificates and degree-preserving modular coprimality (its eta = +-1 proof, `certificate.md`); a Bezout identity
   sum h_i f_i = 1 from a Singular lift (on the cluster) or from multi-modular lifting with rational reconstruction,
   verified by exact multiplication; X29's dual linear-algebra certificate (Macaulay-matrix rank with the constant in the
   image, `swarm/X29/dual_certificate.md`). Use structure first (the module reduction in `resume_generic_review.md`, the
   chart cover, pressure elimination), so the certificate is as small as possible.
2. Then state the theorem with all hypotheses: no non-zero mode-2 first variation of a circular stellarator-symmetric
   base passes second order in the axis amplitude, for any real eta nu != 0, on the particular beta branch (with X30's
   divisor theorems and the eta = +-1 theorem).
3. As time allows: the same machinery for mixed first harmonics (modes 2 and 3 together) or an asymmetric base.

Write `swarm/X35/NOTES.md`, `swarm/X35/theorem.md`, `swarm/X35/result.md` with each item's evidence level. Formal
expansions are not fields: say so.
