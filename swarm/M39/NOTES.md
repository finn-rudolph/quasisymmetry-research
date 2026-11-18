Last updated 2026-11-18 14:42 by M39 (Claude Fable 5.2)

# M39 notes: the shared library `qslib`

Status: started 14:31. Reading done; msolve 0.11 parser probed by hand (findings below); package not yet written.

## Plan (order of the brief)

1. `qslib/msolve.py` (strict grammar: parser shared by writer, linter; runner; answer parser) + tests.
2. `qslib/exact.py` (rational parsing, mod p, rational reconstruction, sympy <-> flint) + tests.
3. `qslib/cluster/gen_solve.sh` + local test.
4. `qslib/acceptance.py` (port of `src/qsdiag.py`, pointwise Killing defect) + tests.
5. `qslib/README.md`.
6. Item 5 (engines) only after the above; engines are run from COPIES inside `swarm/M39/` (a run of
   `swarm/M31/slices.py` from its own directory was denied: it writes into `swarm/M31/runs`).

## msolve 0.11.0 parser facts found by hand (14:33-14:40, `scratch/ms.sh`; each becomes a test)

Silent misreadings (rc 0) beyond `rules/LANE.md`:
- like terms are not combined: `x+x-2` is read as `x-2`, `2*x+3*x-5` as `3*x-5` (the later term wins);
- a variable repeated in a term: `x*x-4` and `x^2*x-8` are read with exponent 1;
- a zero coefficient not first: `y-1+0*x` is read as `y-1+x` (first: rc 1, no output; char 0: spins);
- `2x-4` (no `*`) gives `[1]`; `1.5*x` and `1e3*x` are read as `x`; `x--1` as `x-1`; `2*-x` wrong; `x^-1` wrong;
- a blank or comment line before the variable line gives `[1]`;
- exponents are 16-bit: `x^65536` is read as `x^0`;
- characteristic not prime (65520): runs and prints a "basis";
- char 0: `x/2-1` gives `[-1]`; `2/3*x-1` and `x-1/2` are read correctly (rationals allowed in char 0 only as
  leading coefficient of a term).
Not silent: leading `+` segfaults (rc 139); coefficient = 0 mod p gives rc 1, no output; duplicate variable rc 1.
Read correctly (tested): spaces and tabs between tokens, implicit coefficient 1, negative coefficients with
|c| < 2^31, c in [p, 2^31) not first or first, non-first c in [2^31, 2^63), variable names that contain one another
(`x`, `x1`, `x10`; `s`, `sat`; `v`, `k3v0`), `x^1`, `x^0`, terms of 4000 characters, several polynomials per line,
a polynomial split over lines, trailing comma, CRLF, no final newline.
Confirmed from LANE.md: coefficient not first; fraction in char p; undeclared variable; `**`; parentheses; empty
list (rc 0, no output); first-written coefficient >= 2^31 truncated to 32 bits; >= 2^63 saturates anywhere.
Environment: under `ulimit -v` 3 GiB without OMP_NUM_THREADS rc 139 and an EMPTY output file; under 2 GiB it spins
(no output file); with OMP_NUM_THREADS=1 fine.
Output formats recorded for -g 1, -g 2, solve mode, -P 1/2, -e k in char p and char 0 (char 0 `-e k -g 2` prints only
the elimination ideal; char p prints the whole basis in the block order).

## Dead ends

- Running another lane's engine from its own directory (writes there): not allowed; use copies.

## Next steps

Write `qslib/msolve.py` and its tests; run the linter over the 473 tracked `.ms` files (476 on disk; the 3 in
`swarm/M37/runs` are untracked).
