# Confirmed msolve finite-field large-integer input error

Evidence: an exact one-variable counterexample, reproduced against the
installed solver. This concerns the external input reader, not the
polynomial reduction or determinant identities independently checked
with FLINT and SymPy.

Let p=32003 and A=2^100+7=1267650600228229401496703205383.
Exact integer division gives A mod p=4856. Therefore the two inputs

    (x-A, x-4856) and (x-4856, x-4856)

define the identical proper ideal(x-4856) of F_32003[x]. In particular
x=4856 is a common zero, so neither ideal contains1.

The installed msolve, with option `-g 1`, reports leading ideal[1]
for the first text input and leading ideal[x] for the second. Both
processes end normally in less than0.04s. This is a decisive parser
or coefficient-import error: the first reported result is false for
the mathematically specified input. No unsupported guess about the
internal overflow implementation is needed.

The complete minimal replay is `resume_generic_parser_probe.py`,
which must run through `swarm/sw run X30`. Exact inputs, answer files
and logs have prefixes `runs/resume_generic_parser_large` and
`runs/resume_generic_parser_reduced`; the compact record is
`runs/resume_generic_parser_probe.json`. It includes the full integer,
its residue, the command outcomes and both solver answer texts.

## Local fix and independent emitted-text check

`solve_local.py` now reduces every rational coefficient modulo the
requested nonzero characteristic before emitting any external solver
input. It uses arbitrary-precision FLINT rational polynomials and
Python integers. A coefficient a/b is emitted as the integer

    (a mod p)*(b mod p)^(-1) mod p, in0,...,p-1,

after verifying b mod p!=0. This is exactly the coefficient homomorphism
to F_p. Zero coefficients are omitted. All emitted nonzero coefficients
are positive and strictly less than p.

A separate literal parser reconstructs the emitted sparse polynomial
dictionary using ordinary integer arithmetic and verifies equality
with the expected dictionary before any solver starts. The source
SHA256, original polynomial SHA256, emitted SHA256, per-row term counts,
maximum original coefficient bit lengths and successful literal check
are saved in `<prefix>.coefficient_audit.json`. The source file remains
unchanged. A zero polynomial remains a literal0. The rational mode
does not use a finite-field coefficient reduction.

The regression replay with the corrected wrapper, taking the original
large-coefficient input unchanged, produces the proper leading ideal[x].
Its prefix is `runs/resume_generic_parser_fixed`. The corrected input
and coefficient audit are preserved there.

`resume_generic_modular_export.py` provides the same safe operation as
a standalone exact input exporter, without launching a solver.

## Consequences for existing evidence

An old modular msolve report on unreduced large integer coefficients
must not be treated as a correct finite-field solve without replay or
an independent certificate. The source equations and their exact
algebraic reductions are unchanged. Written characteristic-zero proofs
whose identities and modular determinants were independently checked
without this reader are also unchanged.

For the new E0 module branch, both complementary charts were replayed
with the corrected wrapper at32003 and65521. They still report the unit
ideal. Their authoritative safe prefixes are

    resume_generic_E0minors_safe32003,
    resume_generic_E0minors_safe65521,
    resume_generic_E0lc0_safe32003,
    resume_generic_E0lc0_safe65521.

The earlier unreduced `_p32003` and `_p65521` runs are retained only as
obsolete solver outputs. No exact-Q E0 certificate has yet been
constructed. All diagnostic and safe-replay processes ended normally.
