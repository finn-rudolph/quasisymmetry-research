# Reproduce the pressure axiom audit

Start at the repository root, with the pinned pressure cache, unmodified
sources and the shared workstation locks set up as for the proof lanes.
Each command must finish successfully before the next one. The ordinary
check acquires its own lock. Take that same lock inside the Lean slot for
the separate full export. The planted tests use tiny temporary modules.

```sh
set -e
d=lean-pressure/scratch/X235
mkdir -p "$d"
export SW_MEM_GB=5 SW_TIMEOUT=3600
test -f swarm/.state/pressure-check.lock
measure() {
  local name=$1
  shift
  /usr/bin/time -f 'wall=%e user=%U sys=%S maxrssKiB=%M majflt=%F inputs=%I exit=%x' \
    -o "$d/$name.time" swarm/sw "$@" >"$d/$name.log" 2>&1
}
measure check lean-pressure X235 check.sh
measure controls lean-pressure X235 lake env python3 -Bu ../swarm/X235/controls.py
measure export lean-pressure X235 lake env flock --exclusive ../swarm/.state/pressure-check.lock \
  python3 -Bu ../swarm/X235/run.py
measure compare run X235 swarm/X235/compare.py
cat "$d/compare.log"
```

## What is being checked

All Lean source references below are to the installed 4.36.0
`src/lean/Lean/`. The code operates on compiled kernel declarations.
It trusts the pinned toolchain, expression traversal and imports. It does
not replay the kernel, reconstruct proofs from source or check the
mathematical meaning of the target.

* [run.py](run.py) derives the two sets of 44 names from the statement
  files, rechecks the frozen digests and appends two Ring controls. It
  enumerates the module imports from sources in the ordinary order.
  [compare.py](compare.py) checks this order against the generated
  ordinary script, and the root set against both the `.proof` inventory
  and the ordinary PROOF rows. A root must be a unique theorem whose
  type equals the constant for its unique statement definition.
* [Export.lean](Export.lean) uses `importModules` with the same implicit
  Init imports, Lean and explicit non-test project modules as the ordinary
  non-module script (`Elab/Import.lean` 29–40, 150–160). Private level
  requests private bodies throughout. We require data and `importAll`
  at every import. Extension initialization is off. All lookups are in
  `env.checked.get`. No axiom lists are read. The separate Python step
  hashes the resolved olean parts in import order and checks their mtimes
  against the ordinary script generation time. This is a check on the
  current files, not a historical hash captured during the ordinary run.
* `Environment.lean` 2614–2728 accepts overlapping theorems with matching
  type, universe parameters and mutual list. Values can differ. The first
  module stays in the ownership map, while the last such theorem supplies
  the value. We index every position in every private module's
  `constNames`, in parallel with `constants`. A reached duplicate must
  satisfy these checks including owner and selected entry. We also walk
  **all** alternative bodies. A name is keyed by Lean structural identity,
  including numeric components and private prefixes. Each graph label
  records its display spelling and full sequence of string or numeric
  components. Comparison with ordinary printed names requires unambiguous
  displays in the export. No user-facing name simplification is applied.
  IR-only auxiliary names have no declaration entry to walk.
* `Util/FoldConsts.lean` 22–60 supplies `Expr.getUsedConstants`. This
  descends through applications, binders and their domains, let types,
  values and bodies, metadata bodies and projections, including the
  projection's type name. Occurrences in each expression are deduplicated.
  We count syntactic dependencies, including unused subterms. Axioms
  contribute their own name as well as dependencies of their types.

## Four cumulative edge sets

| Mode | Direct dependencies added |
|---|---|
| lean | Exactly the cases of `Util/CollectAxioms.lean` 52–65. Every type except primitive quotients. Definition, theorem and opaque values. Inductive to every constructor. |
| expanded | Quotient type and Eq, inductive to all mutual inductives, constructor to parent, recursor to its inductives, rule constructors and constants of the rule right-hand sides. |
| groups | Other members listed in `all` for definitions, theorems and opaques. |
| occurrences | All of the preceding edges for every imported alternative of the same name as well as the chosen entry. |

The middle two rows cover extra declaration fields in `Declaration.lean`
97–148, 239–415. A mutual inductive is one kernel declaration. Mutually
recursive definitions can refer to common elaborated workers. Their
`all` field is source metadata, so accidental membership alone should not
be interpreted as a proof reference. `Replay.lean` 105–133 also shows
the handling of inductive groups and Eq for quotient initialization.
The last mode is a conservative union that can mix choices from different
environments. A path only in this union calls for investigation.

## Closure and failure checks

An assigned integer ID puts a name in the queue exactly once. Processing
that ID emits the direct sets of its selected declaration and all its
alternatives and enqueues every new endpoint. Thus induction on path length
gives coverage at exhaustion. Each added name has a path from a target in
the largest relation. Missing names, missing owners and unsupported
ambiguities abort the export. The parser requires consecutive complete
records, a final count and in-range endpoints. A stopped run or malformed
graph gives no verdict.

[graph.py](graph.py) recomputes reachability for each relation. Collapse
strongly connected components with iterative Tarjan. Each member of a
component reaches all the others. Union axiom and direct `sorryAx` caller
bits over the component and all its outgoing components, sinks first.
In the opposite order propagate root bits for each vertex's membership
in the closures. This handles self-loops, diamonds and arbitrary cycles.
The base relation also gets a separate fresh DFS from each target, checked
vertex by vertex against these memberships and against both sets of
findings. Each root digest hashes one byte per ID in ID order, one for
visited and zero otherwise. The graph digest fixes the ID assignment.

The ordinary collector instead looks up imported summaries, and writes
a temporary empty array on recursion before caching each answer. At export,
one state is shared over names without a component fixed point
(`Util/CollectAxioms.lean` 36–77, 128–156). A nested visit can save a
strict subset when it encounters the temporary array. The ordinary PROOF
walk separately restricts descent to QS module owners and skips missing
lookups ([checker](../../lean/check.py#L330)). Its printed verdict depends
on the resulting named list. [controls.py](controls.py) compares that
template with the fresh walk on X230's exact fixture in both orders, then
tests alternative bodies, an opaque proof and mutual declarations. The
missing-name test asks for a nonexistent target through the same lookup
as any other dependency.
