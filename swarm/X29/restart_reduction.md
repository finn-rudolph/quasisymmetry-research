# Exact representation reductions for the restarted X29 computation

These changes do not establish solvability or exclusion. Their purpose is
to compute the same invariant finite-jet ideals with less intermediate
memory. They are separate scripts and leave the audited old exporters
unchanged.

## Projection before polynomial expansion

At level n write the original invariant equations as

    A_n z_n + b_n(X_<n) = 0.

The audited symbol routine returns the augmented reduced matrix
`[R | T]`, where `R=T*A_n`, and T is a product of invertible row
operations over exactly the existing coefficient ring (with only the
already declared symbol units inverted). Its first r rows contain the
pivots; its other rows annihilate A_n. The old routine first expands each
entry of b_n and then computes T*b_n. `restart_projected.py` instead
collects, for each transformed row i, the coefficient of each product
`X_c*X_u` and each linear term `X_c` in

    sum_j T_ij * (b_n)_j.

It then evaluates this precombined expression. Polynomial distributivity
gives exactly T*b_n. Sorting a product's two indices uses only commutativity.
All current-level X entries remain zero during this evaluation. Only
afterward does the code install the free current-level coordinates and
solve the pivot equations using the same R entries as the old routine.
At the last level the pivot rows are unnecessary: only the cokernel rows
are evaluated. The subsequent exact unit pivots, protected projection
coordinates, inverse equations and Laurent reductions are unchanged.
Consequently both methods produce the same reconstructed jets and
compatibility ideal, with no additional hypothesis. QED.

The exact Q comparison in `runs/restart_projected_Q_check_audit.json`
checks equality of every reconstructed coefficient and every residual
entry at every level 3 through 7 for `a=h=k=1, r=t=s, sW!=0`.

## Dynamically removing absent ring variables

The old ring preallocates symbol coordinates through the final stage,
including many future or already eliminated variables. In
`restart_compact.py`, an existing variable is removed from the polynomial
context only when (i) its exponent is zero in every reconstructed jet
coefficient X and every residual equation, (ii) it is not a protected low
coordinate or a coordinate of a declared inverse pair, and (iii) it does
not appear in the stored first-component parameter a. The conversion
asserts condition (i) for every polynomial before projecting its exponent
tuples. Hence this is the canonical identification of a polynomial
subring with the ring on its actual variables, not a specialization of
an occurring coordinate. No value is assigned to a dropped free variable.

At the next level the full set of that level's symbol coordinates is
adjoined afresh as algebraically independent variables. Every drop and
adjoining preserves the relative order in the original master list, so
the prior monomial order, coefficient-span reduction order and affine
pivot tie breaking agree. Indices for inverse pairs, protected variables,
kernel coordinates and the polynomial parameter a are remapped together.
Thus the recursive equations and their solution projection are identical.
Absent coordinates remain free only where the original exporter would
also omit them. This reduction does not claim a dimension formula.

## Checkpoint scope

Portable checkpoints retain all X coefficients, all residual equations,
the active ring names, protected and inverse-coordinate indices, symbol
coordinate metadata, all pivot records and the exact constructor inputs.
Long strings are split and compressed into files below 2 MB. Restoring
reassembles the fixed bilinear system and parses the exact polynomial
strings over the recorded field. It never reconstructs a high jet from
only its compatibility equations. A checkpoint can resume the next level
without rerunning lower-level symbolic substitution.

## Commands

Root owns the lane's sole heavy slot. Small equivalence check:

```sh
SW_TIMEOUT=30 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_compact.py --stage 7 --prime 0 --check --checkpoint-from 6 --tag restart_compact_Q_check > swarm/X29/runs/restart_compact_Q_check.txt 2>&1
```

The generic strain-line computation, keeping the original scope:

```sh
SW_TIMEOUT=1200 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_compact.py --stage 11 --pars 1,1,1,1,1 --free s --localize s --prime 32003 --tag restart_compact_s_p32003 > swarm/X29/runs/restart_compact_s_p32003_build.txt 2>&1
```

This means `a=h=k=1, r=t=s, sW!=0`. It makes no assertion about `s=0`
or other second jets. The coefficient characteristic is 32003, not zero.
