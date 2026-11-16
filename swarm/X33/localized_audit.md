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

## Context renaming and terminal storage

The later optimization replaces context conversion through Python term
dictionaries by a FLINT composition mapping every retained generator to
its identically named generator in the smaller context. The omitted
generators do not occur in any polynomial state by the explicit support
scan, so mapping them to zero changes no polynomial. Future kernel
generators and both Laurent unit generators are explicitly retained.
This is a polynomial-ring isomorphism on the used subring, and preserves
the Laurent relation. `optimization_check.py` verifies the concrete API
over Q and at both primes; the zero-branch stage8 checkpoint before and
after this change has identical equations, W, and variable lists.

For final stage10, when jet export is disabled, all residual coefficient
rows and compatibility equations are formed before releasing the stored
reconstruction vector. No subsequent operation reads it except to perform
unused substitutions or to count its terms. The c6/c7 profile gauges run
only at stages8/9. Exact equations, W, chart maps and substitution records
agreed in the before/after stage10 slice check. See `final_audit.md` for
the independent source review. A model with released reconstruction is
not an object from which to evaluate later residuals or resume stage11.
