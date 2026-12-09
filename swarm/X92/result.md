# X92 — the one-point closed-axis obstruction

`QS.N` states the unconditional smooth-field version of (N). For each closed embedded
$C^1$ curve, each open neighbourhood and each pair on it with $B$ smooth and $u$ of
class $C^1$, the transverse form fails to be definite at every point of the curve.
The main proof is the assigned `sorry` in `lean/QS/Proofs/N.lean`. All three witness
theorems have Lean proofs.

## Statements and sources

The English statement, definitions and witnesses are in `lean/statements/N.md`,
committed in `0410132` before the Lean files. The formalization and register are in
`e39d6e8`. All seven registered files use their proposed names and have state
`draft X92`. File paths in the table are relative to `lean/QS/`. Each proof file
has the same basename as its statement and exports the corresponding `.proof`.

| Lean name | Statement file | Source and reading |
|---|---|---|
| `QS.N` | `Statements/N.lean` | `swarm/M156/composition.tex` §0, Corollary 2, with the decisions in `swarm/X92/BRIEF.md`. The original is `swarm/M126/BRIEF.md`, “The problem”, and graph entry `2f15dd88`. |
| `QS.N_witness_pair` | `Statements/N_witness_pair.lean` | X92 brief, first witness. A full smooth-$B$ pair exists. |
| `QS.N_witness_elliptic` | `Statements/N_witness_elliptic.lean` | X92 brief, second witness. I chose to drop the curl equation alone and require a point of nonzero curl in the neighbourhood. |
| `QS.N_witness_elliptic_vacuum` | `Statements/N_witness_elliptic_vacuum.lean` | X92 brief, third witness. The vacuum field meets every pair condition except commutation. The bracket is nonzero somewhere in the same neighbourhood, and the form is definite at some point of the curve. |

## Choices that affect the proposition

- **Regularity.** M156 §0 defines a pair for $k\ge2$ and its Corollary 2 takes $k=6$.
  `IsPair` admits $k\ge1$, as requested for the later Weyl argument. All four statements
  specialize to $k=∞$ for $B$ and retain $C^1$ for $u$. This choice narrows the field
  class relative to the corollary and to the original $C^2$ assumption on $B$.
- **Location of definiteness.** M126 and the original graph statement use definiteness
  on the normal planes along the curve. M156's proof starts with a single elliptic
  point. Accordingly `QS.N` rules out even that one point.
- **Logical scope.** The guarded (T) appears in the source corollary as a premise.
  The assigned target is its conclusion. A future proof of `QS.N` must provide any
  use it makes of (T).
- **Meaning of definiteness.** `EllipticAt` uses M156's
  $\beta_p(v,w)=\langle D(B\times u)(p)[v],w\rangle$ directly. The sign is chosen
  once per point, before quantifying over all nonzero normal vectors. For a full
  pair the curl identity makes $\beta_p$ symmetric, and it equals the Hessian of
  any local primitive of $(B\times u)\cdot dx$. This formulation also gives a
  meaning to ellipticity for the noncommuting witness. In that example the bracket
  vanishes at the chosen axis point, so the curl identity still gives symmetry
  of the full form there.

## Representations and derivative domains

`Defs/Space.lean` uses real Euclidean three-space with its inner product,
the standard right-handed cross product, and Cartesian divergence and curl.
`Defs/Curves.lean` represents the curve by a regular periodic parametrization
injective on one half-open period. At parameter $t$ the tangent is the span of
$\gamma'(t)$ and the normal plane its orthogonal complement. A positive period,
global $C^1$ regularity and nonvanishing derivative are explicit. Injectivity on
one period makes any two parameters of the same point differ by an integer
multiple of the period. Periodicity gives equal velocities there. The induced
continuous injection of the compact parameter circle into Hausdorff three-space
is an embedding.

`Defs/Pairs.lean` separates the common conditions from the two equations tested
by the witnesses. All five field equations of a full pair hold on the open set.
Nonvanishing, tangency and pointwise parallelism are required on the curve.
Only values and derivatives inside the open set enter. Fields on it may be
extended arbitrarily outside it to obtain ambient functions. Openness,
$k\ge1$ and the stated regularity give true Fréchet derivatives for both fields
and their cross product at each point used. The example's inverse denominator
$s=x^2+y^2$ is strictly positive throughout its neighbourhood.

## Checked examples

In `Proofs/NCircle.lean`, take the unit circle, $U=\{s>0\}$,
$K=(-y,x,0)$ and $w=(xz,yz,1-s-z^2)$. For
$B=K/s+a w$ and $u=K+b w$, the two divergences vanish, both fields equal the
velocity on the circle, and $ab=0$ gives $u\cdot B=1$ throughout $U$.
The computed curl is $3a(-y,x,0)$ and the bracket $[u,B]$ is
$(2byz/s,-2bxz/s,0)$. At $p=(1,0,0)$ the normal plane is $v_y=0$, and
$\beta_p(v,v)=(a-b)(2v_x^2+v_z^2)$.

| Witness | $(a,b)$ | Verification |
|---|---|---|
| Pair | $(0,0)$ | Full pair with zero cross product. |
| Elliptic | $(1,0)$ | Positive definite at $p$. The curl is $(0,3,0)$ there and the fields commute throughout $U$. |
| Elliptic vacuum | $(0,1)$ | Negative definite at $p$. The curl vanishes throughout $U$ and the bracket is $(0,-2,0)$ at $(1,0,1)$. |

All requested notions could be stated. The later Weyl step, the proof using (T),
and the independent comparison with the earlier formalization remain for their
respective lanes.

## Verification

`swarm/sw lean X92 lean/check.sh` passed. It built the full project, found zero
forbidden constructs, audited 888 declarations, and reported all three
`QS.N_witness_*.proof` theorems as proved. The only X92 declaration using
`sorry` is `QS.N.proof`. These are internal checks. The draft awaits its
independent statement review.
