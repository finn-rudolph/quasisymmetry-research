# M277: all third-order quasisymmetric solutions with a closed axis

**Rules:** `rules/LANE.md` (repository lane; write only in `swarm/M277/`).

## The problem

**Third order** means P4 in the Boozer disk of [`b29712d1`](../../knowledge/graph/b29712d1.md)
([X162 disk.md §§1–3](../X162/disk.md)). The setting:

- toroidal flux $\psi=r^2/2$, $\theta=\vartheta_B-N\varphi_B$, $B_0=\eta=1$, $I_0=0$, arclength $l$, $D=d/dl$;
- $n=(\iota_0-N)/g\ne0$;
- curvature $k>0$. This is forced by the nonzero linear strength, since $\nabla|B|=kN$ on the axis;
- $K=k^2$, $x=-n\sigma$, $p=D\log k+x$, $Y=\tau-I_2+n/K$ (X151 calls it $T$), $G=p^2+Y^2$.

P4 is Riccati
$$Dk=k(p-x),\qquad Dx=x^2+n^2(1-K^{-2})+2nY/K$$
together with $Q_2=C_{32}=Q_3=0$ identically along the axis. One set of real constants is used along the whole axis:
$b_{20},b_{11},b_{02},c_{30},c_{21},c_{12},c_{03},j_2,I_2,I_4,\mathrm{pp}$. The radial covariant component is the
particular $\beta$. On a rational plateau it may also carry the transported pairs of degree $j\le2$ (disk.md §2).
Level $L$ is physical order $L-1$, so P4 is M23's "third order", X28's level-3 conditions, and the third order at which
Garren–Boozer's count first overdetermines. It stands for the user's notion: Taylor coefficients in $r$ up to third order
that solve the MHS equations and are quasisymmetric up to that order. It is open whether level 4 is exactly
"$|B|$ QS through $r^3$ in some flux label" ([`1728231a`](../../knowledge/graph/1728231a.md), vacuum, about an
hour). State which notion you classify. If they differ, say how.

**With a closed axis** means the data above live on a closed regular curve in $\mathbb R^3$: $k,\tau,\sigma$ (and any
pairs) are periodic, and the curve closes in space.

**Wanted: the complete classification.** List the families (components). For each give:

- an explicit parametrization of the axis data and of all constants;
- its dimension;
- its real points;
- the exact conditions for a closed axis, and for an embedded one.

Then prove that every third-order solution with a closed axis lies in one of them. Cover each of the following strata,
or exclude it with the reason:

- particular and transported $\beta$;
- $G\equiv0$ and $G\not\equiv0$;
- constant and moving curvature;
- the vacuum and force-free slices ($\mathrm{pp}=0$, and also $I_2=I_4=0$);
- the degenerate cases $n=0$ and $\eta=0$, which the disk excludes.

A complete theorem on a stated part (for example the particular branch), with the other strata explicitly open, is a
result. So is a structural theorem that settles how large the P4 solution set can be.

The user believes that one third-order example is known, from M23. In fact several families are known (below). What is
missing is completeness.

## What is known

**Rows and tools.**

| Tool | What it gives |
|---|---|
| [X28 theorem.md](../X28/theorem.md), Theorems A and B | the elimination, the levels and the resonance alternative |
| [`swarm/X87/boozer.py`](../X87/boozer.py) | direct E1–E5 exporter, validated in [`a6ca8763`](../../knowledge/graph/a6ca8763.md) |
| [`swarm/X162/cartesian.py`](../X162/cartesian.py), [`swarm/M276/rows4.py`](../M276/rows4.py) | rows with transported pairs, through P5, in 2 s |
| [`swarm/X151/polar.py`](../X151/polar.py) | the P4 system where $G\ne0$, in under 1 s |
| [`swarm/M277/brief/tower.py`](brief/tower.py) | the brief's test (below): exact mod $p$, seconds per point |

[`swarm/X151/polar.py`](../X151/polar.py) writes P4 as a 7-dimensional rational flow on $(k,x,p,Y,\alpha,\beta,D\beta)$,
with polar rates $\alpha,\beta$ of $(p,Y)$. $Q_2$ gives $D\alpha$ and $C_{32}$ gives $D^2\beta$. One residual $R$
remains (from $Q_3$, 1152 terms), and a P4 orbit is an orbit on which $R\equiv0$
([X153 theorem.md](../X153/theorem.md)). The constants enter the Laurent coefficients of the rows triangularly, as in
[X151 cone_cert.py](../X151/cone_cert.py).

**Known real third-order families.** All moving closed examples known so far have
$K=A+e\cos(\text{const}\cdot l)$, with $\tau$ affine in $1/K$.

1. *Killing.* These are circles with compatible constants: $2I_2/n=k^2(1+\sigma^2)+k^{-2}$, any $\mathrm{pp}$
   ([X151 circles.md](../X151/circles.md)). Helices are also Killing, and they never close.
2. *M23's class, $G\equiv0$* ([`e9ddaa30`](../../knowledge/graph/e9ddaa30.md), [M23 theorem.md](../M23/theorem.md)
   Thm 6).
   - Form: $K=A+\sqrt{A^2-1}\cos 2n(l-l_0)$ and $\tau=I_2-n/K$. All $(n,A,I_2)$ pass, with explicit constants.
   - Closed embedded nonplanar members at $I_2/n=0,1/5,2/5$, certified ([X31 closure_proof.md](../X31/closure_proof.md)).
   - Closed members along curves for $I_2\ne0$: numerical CLAIM (M23).
   - Real $G\equiv0$ forces this class ([X153 REVIEW §1](../X153/REVIEW.md)).
3. *X31's component* ([`1c5c866f`](../../knowledge/graph/1c5c866f.md), [X31 pressure_new_family.md](../X31/pressure_new_family.md),
   rechecked in [X151 REVIEW](../X151/REVIEW.md) item 5).
   - Form: the same $K$ with frequency $2\omega$, $\sigma=D\log k/\omega$, $Y=(\omega-n)(A-1/K)$ and $I_2=J+(n-\omega)A$.
   - Condition: P4 holds iff $H(n,\omega,A,J)=0$. The constants are in `swarm/X31/runs/pressure_frequency_solutions.json`.
   - Seven certified closed branches.
4. *Helical family.* Here $k$ and $Y$ are constant and $p$ varies. It has dimension 3 and never closes
   ([`1685d63f`](../../knowledge/graph/1685d63f.md)).
5. *X151's constant-$Y$ arc.* One isolated real orbit, whose $(n,t,I_2)$ come from a degree-21 rational univariate
   representation. Since $Dp>0$ it is never periodic ([X151 constant_T.md](../X151/constant_T.md), REVIEW §8). The
   symmetric mod-$p$ census of M141 missed it ([`3fc450df`](../../knowledge/graph/3fc450df.md)). So no completeness
   claim can rest on a census.
6. *Transported.*
   - P4 germs with an active first pair lie on dependent clock curves ([`2d1e44ec`](../../knowledge/graph/2d1e44ec.md)).
   - Closed embedded nonplanar P4 axes exist for every large $m$ in two families:
     - active second pair at zero pressure, $w=m/2$;
     - active first pair with $\mathrm{pp}\ne0$, $w=m$.

     See [`bec5ac7b`](../../knowledge/graph/bec5ac7b.md) and [X165 helix.md](../X165/helix.md).
   - Dimension bound with an early pair: [`c85d154f`](../../knowledge/graph/c85d154f.md).
   - Open: [`fec04cd5`](../../knowledge/graph/fec04cd5.md) and [`f1667625`](../../knowledge/graph/f1667625.md).

**Complex only.** [`700884f7`](../../knowledge/graph/700884f7.md) and [`9e2e3e60`](../../knowledge/graph/9e2e3e60.md).
A complete list for real data must therefore use reality.

**Vacuum slice.** This is the old question Q8 ([`4b1dee36`](../../knowledge/graph/4b1dee36.md)): does any closed
non-planar vacuum axis pass third order?
- It is open far from the circle.
- The symmetric census finds only the open helical point P* ([`85a384b9`](../../knowledge/graph/85a384b9.md), CLAIM).
- Closed orbits of the vacuum flow exist off the hypersurface, but none is known on it
  ([`4f93b5f8`](../../knowledge/graph/4f93b5f8.md)).

A complete classification settles Q8 as a special case.

**Structure.**

- *With one fourth-order row.* With $C_{43}$ added, every real analytic moving orbit is algebraic over
  $\mathbb C(k)$, with closure of dimension one ([`158f9204`](../../knowledge/graph/158f9204.md),
  [X153](../X153/theorem.md)). Whether $Q_2,C_{32},Q_3$ alone already force this is open
  ([`e34df4c1`](../../knowledge/graph/e34df4c1.md)). X153's proof uses $C_{43}$ at the stationary directions, in its
  Proposition G and on the final surface (X153 REVIEW, open question 3).
- *Fourth order is classified* on the particular branch ([`3a5e47e5`](../../knowledge/graph/3a5e47e5.md),
  [X151 level5.md](../X151/level5.md)). Only families 2 and 3 survive P5 as moving real germs, at $\omega=n$ and
  $\omega=n/2$, with scalar tests. Constant curvature is Killing at P5 ([`121e6f10`](../../knowledge/graph/121e6f10.md)).
- *Places and poles at P4 on algebraic orbits.* See [`1abc2ccc`](../../knowledge/graph/1abc2ccc.md), [`c2950829`](../../knowledge/graph/c2950829.md)
  (no curvature zero at a real place) and [X87 poles.md](../X87/poles.md).
- *Closure is extra information.* Neither X153 nor X151's classification needs periodicity. On a closed axis all data
  are bounded, periodic and real analytic.

**First test.** The scripts are [tower.py](brief/tower.py), [x31_point.py](brief/x31_point.py) and
[cone_point.py](brief/cone_point.py), with outputs `brief/*.txt`. The test takes the Jacobian of the jets
$D^jR$, $j\le24$, at random $\mathbb F_p$ points ($p=1000003$). Both checked families are full local components of the
P4 variety:

| Family | Tangent dimension at fixed constants | Tangent dimension with all 12 constants free |
|---|---|---|
| X31's component (three points) | 1 (an isolated orbit) | 5 = 3 parameters + orbit + gauge ($c_{21}=c_{03}$) |
| X151's arc | 1 | 2 = orbit + gauge |

The checks behind these numbers:
- the jets $R_j$ vanish at every point, as they must;
- perturbing $\mathrm{pp}$ breaks them;
- the gauge vector lies in the kernel (`brief/controls.txt`).

So near the known moving families there is no other third-order solution, and orbits are locally isolated at fixed
constants. This says nothing about components elsewhere. The helical family and $G\equiv0$ were not tested.

## What we learn

The exact problem for fillings is settled by `QS.PressureRigidity`: a smooth QS filling with a regular axis is
axisymmetric. This lane is about structure, as the user asked: how much third-order quasisymmetry exists with a closed
axis, and in what shape.

**If it works:**
- the complete third-order moduli, which is the near-axis design space of Garren–Boozer and Landreman–Sengupta;
- with M278, the exact order at which closed near-axis QS becomes rigid. P4 has closed non-Killing solutions and P6 is
  rigid. Closure at P5 is open ([`b99627ae`](../../knowledge/graph/b99627ae.md));
- an exception to the list could only lie in the strata you exclude. Name them.

**If it fails:** the place it stops is the finding. For example, a third-order component of dimension at least 2 at
fixed constants, or transcendental real orbits, would answer `e34df4c1` negatively and be new.

## Hand-off to M278 (fourth order, running in parallel)

M278 restricts your families by $C_{42},C_{43},Q_4$ (and the cubic pairs). Keep two files:

- `swarm/M277/components.json`, machine-readable;
- `swarm/M277/components.md`, the same for a human reader.

Each entry has:
- a label;
- the branch: particular, or transported with $w$ and the active pairs;
- the stratum;
- the orbit, either as formulas for $K,\sigma,\tau$ (and pairs) in $l$, or as an algebraic curve with its vector field;
- the parameters and their constraints;
- every constant, plus the pair amplitudes, as functions of the parameters;
- the dimension;
- its real, periodic and closed members (with the closure conditions);
- the evidence grade;
- a command that checks P4 on it.

Use the variables and gauge of `b29712d1`, with $c_{03}=0$ or the $c_{21}=c_{03}$ gauge stated. Write a first version
with families 1–6 within your first hour, then add entries with a time stamp. Never change an entry silently.

## Setup

- Fable 5.2, xhigh effort.
- Cores 8-9, 2 GB.
- Time limit 4 h.
- Cluster available.

## Reading

Only what the problem needs:
- [X162 disk.md](../X162/disk.md) §§1–3;
- [X153 theorem.md](../X153/theorem.md) and its REVIEW open questions;
- [X151 result.md](../X151/result.md), [level5.md](../X151/level5.md), [constant_T.md](../X151/constant_T.md) and
  REVIEW §§5–8;
- [M23 theorem.md](../M23/theorem.md) Thm 6;
- [X31 pressure_new_family.md](../X31/pressure_new_family.md);
- [X165 helix.md](../X165/helix.md) and [examples.md](../X165/examples.md);
- the facts linked above.
