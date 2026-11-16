# Post-export coefficient-span reduction

`restart_span.py` searches for exact affine pivots hidden by redundant
generators in a completed exported ideal. It neither prolongs a jet nor
adds a geometric assumption. No external solver is called. The source
model, coefficient field, physical map and explicit guards retain their
meaning. Necessary-only sources remain necessary-only.

For current equations f_1,...,f_m, let A be their coefficient matrix in
the union of their monomial supports. Compute the exact reduced matrix

    R = T [A | I_m].

The script verifies that the square matrix T is invertible and checks
every polynomial identity `R_i,left = sum_j T_ij*f_j` exactly, including
the zero left rows. Thus the nonzero rows are a basis of the same scalar
span and generate exactly the same ideal over the stated field.

When a transformed row has the form `c*x+q=0`, with c a nonzero scalar
and q independent of x, and x is not protected, this relation is already
in the original ideal. The graph substitution `x=-q/c` therefore gives
an isomorphism from its solution scheme to that of the substituted
equations in the remaining coordinates. The script applies this pivot
to the **original sparse equations**, not to the entire possibly much
denser RREF basis. All original coordinate reconstructions are updated.
Only a nonzero scalar is inverted. Low parameters, rank coordinates and
every variable in declared inverse relations are protected.

If no affine pivot appears, the script uses the new row basis only when
its `(total terms, number of equations)` pair is lexicographically
smaller. Otherwise it keeps the sparse originals and reports that RREF
did not help. A verified nonzero constant row immediately gives the
unit ideal. These are exact algebraic transformations, not sampled
approximations or numerical rank tests.

Absent variables are omitted from the solver ring only after recording
their status and reconstruction. Unconstrained absent coordinates are
free factors; they cannot change emptiness. Every protected low parameter
remains an output coordinate. No full finite-jet dimension is asserted.

## Memory and evidence gates

The default monomial-union cap is 200,000, the augmented matrix cap is
20,000,000 entries, and a planning estimate must not exceed 1,536 MiB.
The estimate includes two native dense matrices, Python construction
lists, coefficient dictionaries and monomial tuples. It is a conservative
allocation heuristic rather than a formal upper bound; especially over Q,
coefficient growth is unpredictable. The mandatory `swarm/sw` memory
limit remains the actual resource boundary. A gate stop exports the
unchanged or already equivalently reduced system and is inconclusive.

All transformation matrices, determinants, exact-identity flags, selected
pivot rows, right-hand sides and reconstructions are saved. Exported
polynomial equations and large metadata are chunked below 2 MB using
X29's existing artifact writer. An RREF that becomes denser does not
silently replace the sparse source equations.

No run was performed by the implementing helper. Root must first run
the tiny artificial fixture in its serial compute slot:

```sh
SW_TIMEOUT=20 SW_MEM_GB=1 swarm/sw run X29 swarm/X29/restart_span.py swarm/X29/restart_span_smoke.json --tag restart_span_smoke > swarm/X29/runs/restart_span_smoke.txt 2>&1
```

The fixture must yield the graph `x=s,y=-s^2` and constraints
`s^4-s=0, s*iv_s=1`, with s protected. It has no research significance.
Then the completed generic model can be inspected, with no rebuild:

```sh
SW_TIMEOUT=300 SW_MEM_GB=4 swarm/sw run X29 swarm/X29/restart_span.py swarm/X29/runs/restart_generic_s_L11.json --tag restart_span_generic_s > swarm/X29/runs/restart_span_generic_s.txt 2>&1
```

A completed simplification is useful only insofar as it reduces the
subsequent solver problem. By itself it is not a decision of the ideal.
