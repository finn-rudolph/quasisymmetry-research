# X170 · Does an angular QS torus force zero shear in a real-analytic filling?

Read `rules/COMMON.md` and `rules/LANE.md`. Round [R24](../../rounds/R24/aim.md): restrictions imposed by exact
quasisymmetry on finitely many flux surfaces of a real-analytic MHD equilibrium.

## The problem

Use the [notation of the open questions](../../OPEN_QUESTIONS.md#notation). The field $\mathbf B$ is **real analytic in
Cartesian coordinates on the solid torus $U$, including the axis $\Gamma$**. It is nonvanishing and solenoidal, and
$\mathbf J\times\mathbf B=\nabla p$. A smooth first integral $s$ has nested regular tori $S_s$ filling $U\setminus\Gamma$,
and $p$ is constant on each torus. No rotation about any line preserves $\mathbf B$. On one interior regular torus
$S_0=S_{s_0}$ the strength is angular QS: $|\mathbf B|=b(M\vartheta_B-N\varphi_B)$ with $b$ nonconstant and $(M,N)$
primitive. The angles are joint covariant and contravariant Boozer angles marked as in
[5a3f3149](../../knowledge/graph/5a3f3149.md). Nothing is required on other tori. Pressure, current, helicity and
the arithmetic of $\iota(s_0)$ are free.

**Question.** Must $d\iota/ds=0$ at $s_0$? Prove it or construct a counterexample. Cover the resonant branch
$M\iota(s_0)=N$ and the transverse branch $M\iota(s_0)\ne N$, in particular transverse QH ($MN\ne0$).

The first observation follows from accepted results. Check the brief writer's first test in 2 and the scope of 3 before use.

1. **Isolation is automatic.** If $\iota'(s_0)\ne0$, some nearby lines are not closed. A compact subsolid then
   contains only finitely many angular QS tori unless a rotation preserves $\mathbf B$
   ([90812a34](../../knowledge/graph/90812a34.md)). An analytic filling with a QS shell is rotational
   ([da88e81d](../../knowledge/graph/da88e81d.md)). So the question is whether **any** QS torus of a nonaxisymmetric
   analytic filling can carry shear.
2. **The resonant branch needs $p'(s_0)=0$.** On one torus with $\nabla p\ne0$, $G=\mathbf B\cdot\nabla|\mathbf B|^2=0$
   forces constant strength ([bde114cd](../../knowledge/graph/bde114cd.md), X145 verdict 2). With shear, $G$ vanishes
   to **exactly** first order in $s$ ([brief test](brief/resonant_shear.txt)). So
   [X140's single-torus test](../../knowledge/graph/a03ad950.md) ($G$ through normal degree two) never applies. No
   theorem covers a sheared resonant torus.
3. **Limits of finite-jet arguments on the transverse branch.**
   [X144 verdict 10](../X144/REVIEW.md#verdicts) ([0abde6c6](../../knowledge/graph/0abde6c6.md),
   [flat.md](../X144/flat.md)) gives smooth filled nonsymmetric fields with these properties:
   * exact $(4,5m)$ Boozer trace on $S_0$;
   * $\iota=m$, $p'=\gamma<0$ and $\iota'=\gamma/C\ne0$;
   * force residual vanishing with all derivatives on $S_0$.

   This defeats a universal exclusion that uses only finite jets of the smooth force equation and these
   trace conditions. It leaves open analytic growth constraints, convergence, and exclusions on other branches.
   [X148's shear series](../../knowledge/graph/7b714b57.md) is formal to all orders in shear.
   Consider what the nearby rational tori, the axis, or analyticity at fixed shear add. An analytic
   counterexample must satisfy force balance throughout the filling.

## What is known

* **Zero-shear examples.** Apart from X167's shell (below), where the field is rotational near the QS tori, every QS
  torus constructed so far in a filled nonsymmetric field has every field line closed:
  * [X141](../../knowledge/graph/99f4cd15.md): analytic vacuum, resonant QA, $\iota\equiv0$;
  * [X144](../../knowledge/graph/a808ac75.md) and [its $(4,5m)$ variant](../../knowledge/graph/987793c5.md):
    smooth force-free transverse QH, $\iota\equiv m$;
  * [X148](../../knowledge/graph/d4dd018b.md): smooth transverse QA and QH with $\nabla p\ne0$, $\iota\equiv m$.

  Whether X144 and X148 are analytic through the axis is M187's question. The other classes with functional freedom
  also close every line:
  * one-turn products ([93bf8dad](../../knowledge/graph/93bf8dad.md));
  * harmonic-morphism vacua ([M183 result](../M183/result.md#L214));
  * Landreman's integer family ($\iota=2$).

  Closed lines remove the small divisors.
* **Sheared analytic nonsymmetric fillings exist in closed form.** They come in finite-parameter families and have
  no QS torus in the charts and branches studied:
  * Jacobi vacua ([ref](../../refs/vacuum_nested_surfaces.tex), [b640a3af](../../knowledge/graph/b640a3af.md));
    their Gardner deformation is open, [0d9f7da2](../../knowledge/graph/0d9f7da2.md);
  * X147 Beltrami fields ([0c055d3d](../../knowledge/graph/0c055d3d.md));
  * Landreman and Issan sheared pressure families ([a8cbc327](../../knowledge/graph/a8cbc327.md)).
* **Shear at a transverse QH torus.**
  * X144 gives a necessary identity at integer $\iota$ with $\iota'\ne0$
    ([07660800](../../knowledge/graph/07660800.md), [shear.md](../X144/shear.md)). The $(4,5m)$ limit passes it.
    The missing conditions at finite shear are in [resonances.md](../X144/resonances.md).
  * [X150](../X150/result.md): at fixed shear the spectrum crosses rational pitches near the torus. Second-order
    fits exist at isolated shears. With adjusted profiles every finite order can be fitted, but the admissible shear
    may shrink as the order grows. Actual small-bend sequences are excluded under stated hypotheses. See
    [its verdicts](../X150/REVIEW.md#verdicts) and
    [open question 1](../X150/REVIEW.md#open-questions-and-next-steps), the first different rational slope at fixed
    shear.
* **Why the smooth sheared example ([X167](../X167/REVIEW.md#important), [5a842a33](../../knowledge/graph/5a842a33.md))
  does not settle this.**
  * Its sheared QA tori form a whole interval inside a subsolid where the field is rotational. Their shear is the
    shear of an axisymmetric field.
  * Rotation is lost on a different torus, inside a band of constant rational transform (zero shear), with
    infinite-order contact.
  * Its own [continuation theorem](../X167/continuation.md#1-statements-and-geometry) carries a one-sided rotation
    across a torus where $\Omega(N,B,[N,B])$ has no zero. At constant pressure the transform shear condition
    suffices. The flat departures constructed at an isolated resonance have $q-m/n=s^d l(s)$ with $d\ge2$
    ([a50197fe](../../knowledge/graph/a50197fe.md)). In the periodic cylinder a simple resonance admits none
    ([9a2eb965](../../knowledge/graph/9a2eb965.md)). The smooth mechanism thus ties loss of symmetry to zero shear.
  * For analytic $\mathbf B$ shells are rotational, flat contact is impossible and with nonzero shear the QS tori are finite in each compact subsolid of a nonsymmetric filling. The analytic
    question needs a torus near which $\mathbf B$ is nonrotational on every neighbourhood. This is unlike X167.
* **Parallel lanes.** M187 (analyticity of X144 and X148), X169 (two isolated tori) and M188 (a transverse QS torus
  in a nonaxisymmetric vacuum filling). A sheared torus found by M188 would answer this lane for vacuum. Read
  `swarm/M188/` before starting a vacuum existence search of your own.

## What is wanted

A proof or a counterexample, with exact hypotheses. For a numerically accessible candidate consider a reproducible check with
`qslib.acceptance` on $S_0$ (residuals at round-off, nonconstant strength, `killing_defect`) plus the shear. Partial
results count if stated precisely:

* $\iota'(s_0)=0$ on one branch. Possible branches:
  * resonant with $p'(s_0)=0$;
  * constant pressure;
  * transverse with $p'(s_0)\ne0$.
* A **non-local** obstruction for a natural analytic family at fixed nonzero shear, for example near the X144 or X148
  bases or the X150 cylinder. It should show that the conditions at the rational tori accumulating at $S_0$ cannot
  all hold while $S_0$ stays exactly QS. Distinguish new partial exclusions from conclusions about the general problem.
* An exact mechanism giving analytic nonsymmetric nested fillings with shear and a tractable
  equation for a QS leaf.

An isolated sheared smooth example would be useful additional progress on Question 2.c. Keep the analytic question primary.
A sheared QH example with non-resonance also addresses [6b43c62c](../../knowledge/graph/6b43c62c.md).

**If a counterexample is found:**
* Shear is not among the R24 restrictions.
* It would be the first analytic nonsymmetric filling with a QS torus surrounded by tori with nonclosed lines. By
  90812a34 its QS tori are finite in each compact subsolid, which bears on X169.

**If neither:** name the conditions and the family where the chosen route stops, and whether it stops at a finite
order or beyond all orders.

## Where to start

The decisive early question: **at fixed nonzero shear, what do the rational tori near $S_0$ impose on an analytic
field, and does exact QS on $S_0$ interact with those conditions?** With $\nabla p\ne0$ they are the Hamada-type
solvability conditions and their higher analogues. At constant pressure they are the conditions for the surfaces to
exist (no islands). Consider whether the analytic growth of the series itself is an obstruction.

The route is yours. Two different starting points: the resonant branch at $p'(s_0)=0$, where X140's resonance
machinery is close at hand; and the transverse branch at a Diophantine $\iota(s_0)$, where $S_0$ itself is not
resonant.

## Setup

Astra, persistent, in the repository. Cores 4–7, at most 1 GB locally (`SW_MEM_GB=1 swarm/sw run X170 ...`). The
cluster is available under `rules/LANE.md`. Five hours from launch. The orchestrator adds the start time. Write
`result.md` with precise hypotheses, proofs or reproducible evidence, remaining obstacles and a recommendation.

## Reading

[Question 2.c](../../OPEN_QUESTIONS.md#2c-does-quasisymmetry-on-one-flux-surface-force-zero-magnetic-shear-there);
the graph entries above; [X144 flat.md](../X144/flat.md) and [shear.md](../X144/shear.md);
[X148 shear.md](../X148/shear.md); [X150 result](../X150/result.md);
[X167 continuation §1](../X167/continuation.md#1-statements-and-geometry); [brief test](brief/resonant_shear.py).

Started 2026-12-13 20:56 workstation time. Finish by 2026-12-14 01:56.
