# Audit of the optimized Laurent implementation

This audit used read-only source inspection and `jq`/`diff`; it launched no
Python or CAS job.

## Quotient arithmetic

The generic branch works in

```
K[other variables,ell,ivell]/(ell*ivell-1).
```

For the declared degree-reverse-lexicographic order, the leading monomial
of the monic polynomial `ell*ivell-1` is `ell*ivell`. A singleton containing
this monic polynomial is a Groebner basis: there are no nontrivial
S-polynomial pairs. Its unique remainder has no monomial divisible by
ell*ivell. In particular, the remainder of `ell^a*ivell^b` is obtained by
subtracting min(a,b) from both exponents. Therefore FLINT's
`poly % unit_relation` implements exactly the previous termwise Laurent
cancellation, over Q and over each coefficient field F_p.

Both optimized substitution routines leave ell and ivell fixed. A
substitution phi of the other generators consequently satisfies
`phi(ell*ivell-1)=ell*ivell-1` and descends to this quotient. Thus

```
normal_form(phi(normal_form(f))) = normal_form(phi(f)).
```

Exact FLINT composition followed by one remainder is mathematically
equivalent to normalizing after every Horner step. In the actual callers,
the substituted indices are either the original k3_6 coordinate or later
k-level affine unknowns, never either unit generator. `apply_group`
additionally checks that the replacement expressions contain no selected
unknown. Initial construction and context compression both call
`update_unit_indices`, rebuilding the unit relation in the current context.
No new inverse or guard is introduced by these optimizations.

The zero branch performs ordinary polynomial arithmetic, so its analogous
composition optimization is immediate.

## Exact artifact comparisons

The following command returned exit status zero and no differences:

```
diff -u \
  <(jq -S '{prime,stage,variables,all_variables,equations,equation_files,long_equations,ranktwo,branch,branch_scope}' swarm/X33/runs/localized_smoke8_L8.json) \
  <(jq -S '{prime,stage,variables,all_variables,equations,equation_files,long_equations,ranktwo,branch,branch_scope}' swarm/X33/runs/localized_fast8_L8.json)
```

These are the original 87-second stage-8 implementation and the first
15-second optimized implementation at p=32003. Their equations, guards,
active and full variable names, and branch scopes agree exactly as saved.

A second `diff` compared `localized_fast8_L8.json` with the stage-8
checkpoint `localized_full_p32003_L8.json` from the later full-generation
run, using the same fields except `all_variables`. It also returned zero
with no differences. Full variable lists were deliberately omitted only
in this comparison because a stage-10 generator preallocates future
kernel coordinates that a stage-8 generator does not need. The active
variables, equations, W guard, coefficient field, stage, and scope agree.

The latter checkpoint uses the updated FLINT remainder implementation.
The comparisons substantiate that the optimized arithmetic agrees with
the original explicit implementation through stage 8. They do not
independently certify every higher-stage model or decide any zero set.
