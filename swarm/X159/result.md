# X159 result

**CLAIM. Quadratic transport cannot be the first active degree at
either $q=2$ or $q=1$.** See [theorem.md](theorem.md) for the
statement, proof map, dependencies and applications. This excludes
a real Taylor germ satisfying the ten identities of the brief with
nonzero second pair and no first pair. Spatial return conditions
are unnecessary. The proof allows both cubic pairs simultaneously
when $q=1$, both quartic pairs at both denominators, free pressure
slope and real profiles without reflection symmetry.

For the smooth filling in the brief, the claim and the
[X151 interface](../X151/applications.md) would settle denominator
two by circularity. For denominator one the reviewed cubic
exclusion in [X152](../X152/REVIEW.md) then leaves only genuine
first-degree activation among these low degrees. The first-degree
case and other core regimes are outside this result.

## Evidence and dependencies

All new mathematical exclusions are **CLAIM** awaiting a referee.
The displayed finite algebra checks are **exact**, internally checked.
No change to the knowledge graph is requested until review.
I use the accepted X152 dimension, algebraic and signed-place
arguments, and parts of the accepted [X153](../X153/REVIEW.md)
proof after checking their transfers. In particular I use X152 W
for two slot identities on its projected section. I do not need a
hypothetical lift of that section or the single-point pilot here.

* [Bounded tilt](bounded.md) removes dimension three and every
  bounded tilt at a clock endpoint over generic curvature in
  dimension two. The [signed chart](chart.md) retains both
  oscillator signs and also covers the exceptional shifted residue.
  [Positive branches](section.md) lead to the [fast point](fast.md)
  where a fifth/sixth order combination fixes the leading clock.
* [Large shifted torsion](steep.md) and [full velocity](large.md)
  with the [second signed section](wide.md) leave $X$ strictly
  larger than $p,T$.
* [Bilinear comparison](moments.md) and [ordinary poles](ordinary.md)
  put a pole of the norm over a clock endpoint. The degree-five
  Euler resonance in the bilinear comparison also handles the
  possible cubic contribution.
* [Finite section](horizon.md), [reciprocal section](inverse.md)
  and [normal tests](normals.md) close the last case. These have
  separate tests for the exceptional profiles, including a
  uniform two-projection calculation at $d_{\rm prof}=-3/4$.

Run `bash swarm/X159/verify.sh` from the repository root.
[The driver](verify.sh) regenerates the transcripts one job at a
time with one thread and 2 GB. [engine.py](engine.py) compares
the particular specializations of X152's four reduced rows to
the X87/X151 construction, checks the second-pair corrections,
and verifies the reciprocal regrouping ([output](engine.txt)).
[fastfree.py](fastfree.py) checks the fast logarithmic quadratics
with arbitrary shifted $Z$ ([output](fastfree.txt)).
The [replay log](verify.txt) records all 36 checks. The clean run
finished with exit status zero at 06:27 EST on 13 December 2026.

## Structural interpretation and failed routes

The following is a heuristic for related problems. The apparent
extra freedom on the signed section depends on how one approaches
it. At bounded $X$ the full unscaled tilt is a center coordinate.
At growing $X$ the reciprocal tilt is the useful coordinate. In
both charts a variable with strictly positive logarithmic rate
forces an invariant branch of the needed sign. A generic normal
lift of the two-dimensional angular graph is unnecessary. In the
large tilt chart the product $fW=\Pi y c^2$ plays a similar role,
splitting the only generic linear kernel into two smaller tests.

* A direct rational basis on all bounded-tilt slots at $P$ timed
  out at 75 seconds. [A weighted product identity](membership.py)
  and smaller bases resolve the same cases. The direct rational
  basis in the first large-torsion chart hit the 900 second cap.
  Differentiating one linear equation and a gcd test replaced it.
* The $k=0$ chart with $n/(k^2X)$ retained had rank defects in
  the first normal rows. This did not rule out a lift. The
  $k=\infty$ reciprocal chart gave two regular equations and
  resolved the missing direction. Exploratory upper rows in
  [upper.py](upper.py) were unnecessary.
* Symbolic rational simplification of the mixed $Vc$ coefficient
  and full symbolic row reduction at the reciprocal curve hit
  900 and 80 seconds respectively. The coefficient span and
  univariate minors avoid those operations. The full projection
  alone loses the distinction between $P$ and $G_5$ in the final
  normal test. It is used only at the first scale. A restricted
  projection then separates $G_5$.
* During cleanup a missing zero substitution in a helper caused
  an assertion in the first combined replay. I replaced the implicit
  slope by its explicit formula and retained the check against the
  entire linear matrix. The earlier fast calculation had specialized
  the integration constant $Z$. Rechecking with it free addresses
  the shift introduced by the growing and decaying transport.

## Recommendations for a first-pair lane

**Exact interface check, no exclusion asserted.** [bridge.py](bridge.py)
and [its transcript](bridge.txt) keep the first pair present.
In the raw reduced $Q,C,M,N$ the terms involving the second pair
have no first-pair factor. On the polar flow the second pair still
adds zero to $D\alpha$, $-d_2/(2G)$ to $D^2\beta$ and exactly the
same correction to $Q_3$ as in this lane. Here $\beta$ denotes
the angular rate. Consequently the parts of (1) in
[the reciprocal chart](inverse.md) factored by the growing $z$
can still be separated explicitly. In particular try the
combination $N_{\rm all}-2(\delta-\Lambda)R/15$ before classifying
a pole of the new amplitude. Riccati and the equations for
$u,v,c,y$ give the same product rule for the two amplified factors.
This is a way to remove their explicit contribution.

With the first pair $(a_1,b_1)$, $3Q_2$ itself gains
$2(a_1p+b_1n)$, so $D\alpha$ changes. Recompute the field,
all induced jets and the remainder $N_b$. The unforced norm
elimination, the leading coefficients in the moment lemma and the
negative-branch classification have **not** been transferred to that
problem. I would first test the four Euler balances with the first
pair included and determine whether the remaining terms are
regular after the same subtraction. I estimate one to two hours
on a 2 GB workstation for that diagnostic. A full lift analysis
would be a separate research task. This respects the reservation
of the unbounded first-pair case for another lane.

## Work left

Independent review should start with the valuation selection in
[ordinary.md](ordinary.md), the two identities (2) of
[inverse.md](inverse.md) and the uniform estimates (6)–(8) of
[normals.md](normals.md). I would allow a referee several hours
for a separate derivation and a local replay. No cluster computation
is needed by the proposed proof.

No runs remain active or unfinished. No cluster requests were
submitted. The exploratory timeouts above gave no results and
were superseded by the completed checks.
