# M166 brief: the (T⁰) probe. Is the exceptional set E_0 of M163's Theorem B empty?

## The problem

On the chart $U=\{tcd\neq0\}\subset\mathbb C^7$ (coordinates $t,c,d,a,u,v,\eta$), with the fourteen constants
$\kappa$ (always $\delta\neq0$), let
$$Z(\kappa)=V(R_0,R_1,R_2,R_3,DR_1,DR_2)\subset U .$$
Let $\mathcal E_0$ be the set of $\kappa$ for which $Z(\kappa)$ has an irreducible component of dimension $\ge2$.

**(T⁰):** $\mathcal E_0=\emptyset$; that is, for every $\kappa$ with $\delta\ne0$, $Z(\kappa)$ is empty or a curve.

Find a $\kappa$ with a component of dimension $\ge2$, or the strongest evidence against one, at the places where one
is most likely. Better than evidence: reduce $\mathcal E_0$ to an explicit locus that you can compute or test, so that
"nothing found" says where a jumped fibre could still be.

Candidate places (S4, FU3):
- (i) the radial model ($\delta=1$, all other constants 0) and free fall ($g=k=0$);
- (ii) the next strata of the second-order test (S4's Appendix): where its quadratic form degenerates on the
  $\theta$-fixed families, and M163's resonant Killing data;
- (iii) the polar locus $Da\cdot Db=0$, where the profile map $\Pi$ is undefined.

Item (i) is done by the brief writer (below). The lane starts from (ii), (iii) and the structure.

**The decisive outcome.** A component of dimension $\ge2$ found anywhere ends the route: (T) then cannot become
"$Z(\kappa)$ is a curve". Otherwise pursue the question as far as you reasonably can in your time. Do not stop at the
first null result or after one failed elimination.

## Why it matters

If $\mathcal E_0=\emptyset$ and a uniform argument follows, (T) becomes a statement without derivations: "$Z(\kappa)$
is a curve". The threefold and surface nodes of (T) would then not need formalizing (S4, Sec. 1.3). S4 advises
formalizing the inside of (T) last, after this probe.

This is not about the truth of (N). (T\*₄), "every solution of the fifth-order system on $U$ is constant", is
already proved by composition. (T⁰) is *stronger* than (T): a two-dimensional component need not be $D$-invariant, so
a proof cannot use any derivative of the rows beyond $DR_1,DR_2$ (S4, Sec. 2.3 item 2).

## What is known

- **Files.** The rows and the derivation $D$: `swarm/M146/attach/rows/` (`README.md`: names, conventions, checks).
  $R_0$ = `R0_Xi`, $R_1$ = `R1_W12`, $R_2$ = `R2_W21`, $R_3$ = `R3_H04`. Constants: `dl hF hFF hFFF hFFFF omF omG
  lFF lFG lGG mFFF mFFG mFGG mGGG`. $\omega,\ell,m$ are the first, second and third derivatives of $\log w$ at $(1,0)$.
- **Theorem A** (M163, ACCEPTED): $Z(\kappa)=V(R_0,\dots,R_7)$, so the six generators suffice.
- **Structure in $\eta$.** $R_0$ has degree 2 in $\eta$, with $\eta^2$-coefficient exactly $-16\,cdt^2$, a unit on
  $U$. $R_1,R_2$ have degree 2. $R_3,DR_1,DR_2$ have degree 3, with unit leading coefficients. So $\eta$ is integral
  over the other six coordinates on $Z$.
- **Scaling** (M163 `work/symmetries.py`): weights $t:2$; $c,d,a,u,v:-1$; $\eta:-2$; $\delta:-3$; and so on. Fibres
  along an orbit are isomorphic, so $\delta=1$ costs nothing. For symmetric constants
  ($\omega_G=\ell_{FG}=m_{FFG}=m_{GGG}=0$), M163's involution $\theta$ preserves $Z(\kappa)$.
- **Theorem B** (M163, ACCEPTED; `swarm/M163/lane/result.md` l. 80-118, proof l. 355-425):
  - $(R_1,R_2,DR_1,DR_2)^\top=A\,m+r$ with $\det A=-\delta^8t^{-2}\,Da\,Db$.
  - On $U^\circ=\{Da\,Db\ne0\}$, $Z(\kappa)$ is the fibre of a profile map $\Pi_{\kappa_{\rm low}}:U^\circ\to\mathbb
    C^6$ over $(h_{FFF};m;h_{FFFF})$. $\Pi$ depends only on the eight low constants.
  - The incidence variety is irreducible of dimension 15, so $\mathcal E_0$ lies in a closed, scaling-stable set of
    dimension $\le12$. Nothing more is known about $\mathcal E_0$.
  - The proof's stratification of the polar locus ($\mathcal B_3^a,\mathcal B_3^b,\mathcal B_2$; there the
    $m$-fibres are lines or planes) is the starting point for (iii).
- **Where a 2-dimensional component must sit.** At a generic point $p$ of such a component $C$, the $6\times7$
  Jacobian $J_P$ of the generators has rank $\le5$.
  - If the rank is 5: $T_pC=\ker J_P$, and the quadratic form $q_p=\mathrm{Hess}(\ell\cdot N)|_{\ker J_P}$ vanishes
    identically. Here $\ell$ spans the left kernel and $N$ are the numerators.
  - If $q_p\ne0$, the tangent cone lies in at most two lines, and $\dim_pZ(\kappa)=1$ (S4's Appendix method).
  - The places to look are therefore $\{q\equiv0\}$, $\{\operatorname{rank}J_P\le4\}$ and the polar locus.
  - For a general map $\mathbb C^7\to\mathbb C^6$, counting excludes jumped fibres (M163 §4 item 3, l. 894-903).
    $\Pi$ is special: by parity, rank $\le5$ at every symmetric Killing point, and rank 4 at the resonant ones.
- **S4's Appendix** (`rounds/R19/strategy/strategy.tex` l. 496-528, unrefereed): at generic points of two
  $\theta$-fixed families (symmetric Killing data; non-stationary $\theta$-fixed points), rank $J_P=5$ and
  $q_p\neq0$. So no jump there generically. The strata where $q_p$ degenerates are untested.
- **Resonant Killing data** (M163 Theorem G, l. 218-295; `work/resonant_exact.py`, `resonant_family.py`). These are
  certified points and a curve of symmetric Killing data with $\dim T_p=2$. Near $p^*$ the fibre is a curve only
  because of a second-order nondegeneracy (numerically; M163 §3.7 Remark (b)). $\kappa^*$ is algebraic, not
  rational.
- **Free fall** (fact [6f16da08]): $h=2G^2/F$, $w=w_0F^4e^{\varphi(G/F^2)}$. In constants: $h$'s four constants 0,
  $\omega_F=4$, $\ell_{FF}=-4$, $m_{FFF}=8$, $\omega_G=\alpha$, $\ell_{FG}=-2\alpha$, $m_{FFG}=6\alpha$,
  $\ell_{GG}=\beta$, $m_{FGG}=-4\beta$, $m_{GGG}=\gamma$ (brief writer's computation). The wider stratum is $g=\omega_F-4=0$,
  $k=2\ell_{FG}+\omega_F\omega_G=0$.

## The brief writer's first test, and a tool

**The test.** A component of dimension $\ge2$ has two coordinates among $t,c,d,a,u,v$ that are algebraically
independent on it ($\eta$ is integral). So it meets $\{x=x_0,\ y=y_0\}$ for random values. Hence $\dim Z(\kappa)\le1$
iff all 15 coordinate-pair cuts are the unit ideal (mod $p$: a CLAIM). The first 12 pairs (those with $t$, $c$ or $d$)
already exclude every component on which one of $t,c,d$ is nonconstant.

**The tool.** `swarm/M166/brief/pair.py` (one cut) and `pairs.sh` (all 15):
- msolve over $\mathbb F_p$ on the six numerators, with a single guard row $z\,tcd-1$ (three guards blow up the
  last three pairs);
- `ENGINE=singular` is the second engine;
- `plant.py` plants a rational point in $Z(\kappa)$ by solving the six level-4/5 constants at it.

**Cost.** One $\kappa$ takes 1.5-2 min on 4 cores, peak 2.0 GB. Pairs with $t$, $c$ or $d$ take 0.5-4 s each;
$(a,u),(a,v),(u,v)$ take 15-30 s each.

Results (transcripts in `swarm/M166/brief/`):

| $\kappa$ | prime(s) | 15 cuts |
|---|---|---|
| radial model, $\delta=1$, others 0 | 65521; 65519 with other cut values | all unit |
| free fall $\alpha=\beta=\gamma=0$ | 65521 | all unit |
| free fall $\alpha=3/7,\beta=-5/3,\gamma=2/9$ | 65521 | all unit |
| random (`fl.random_consts(1)`) | 65521 | all unit |

Controls (`controls_p65521.txt`):
- cuts through a planted point return exactly that point (vdim 1, four pairs);
- random cuts at the same $\kappa$ are unit;
- Singular agrees on the pair $(t,c)$ at the radial model (134 s).

So (i) shows no jumped fibre, at the CLAIM level (msolve; one Singular pair). Pointwise tests are cheap. But a
random point of an irreducible family $\mathcal F$ of constants only tests whether $\mathcal F\subset\mathcal E_0$. It
says nothing about $\mathcal F\cap\mathcal E_0$.

## What is wanted, and what we learn

1. **Targeted search.** Constants obtained from points of the special strata:
   - the polar strata;
   - $\{q\equiv0\}$ and $\{\operatorname{rank}J_P\le4\}$, on the $\theta$-fixed families and off them;
   - the resonant Killing locus;
   - free fall and $g=k=0$, symmetric constants.
   
   A sound recipe: pick a point $P$ of the stratum, solve the constants that put $P$ in $Z(\kappa)$ (as `plant.py`
   does; mod $p$ is enough for an algebraic $\kappa^*$), then decide $\dim Z(\kappa)$ globally (all 15 cuts) or at $P$
   (local dimension). A random point of a stratum tests whether the whole stratum lies in $\mathcal E_0$.
2. **Structure.** Make the search exhaustive where you can, for example:
   - the dimension of the total jump locus $\{(P,\kappa_{\rm low}):\operatorname{rank}J_P\le5,\ q\equiv0\}$ (and
     rank $\le4$) and of its fibres over $\kappa$;
   - the third-order conditions on it;
   - the polar strata of Theorem B's proof with their $m$-lines.
   
   A statement of the form "$\mathcal E_0$ lies over the explicit set $X$, and $X$ was tested (or is empty)" is
   the result that would matter. A uniform argument (for instance gradings at the ends of the fibres, as the radial
   grading does for $N=0$; S4 Sec. 1.3) is welcome but not expected.

- **If a jumped fibre is found:** (T⁰) is false. The inside of (T) stays as it is, and the threefold and surface
  nodes are formalized. Record $\kappa$, the component and its equations, with two primes and a second engine (or
  exactly).
- **If nothing is found:** say precisely where a counterexample could still live. Without (2) that is the whole
  uncomputed $\mathcal E_0$ minus the tested strata, which is weak evidence. With (2) it is a named, smaller locus.

## Setup

- Development lane in the repository: Claude Opus, effort xhigh, 3 h from 2026-12-08 10:58 (orchestrator, at launch); extended by 45 min to 14:43 (the user: the workstation was suspended). Locally cores 0-3, through `swarm/sw run`;
  the pair test fits in 3 GB.
- The cluster (`rules/LANE.md`, Cluster) is available and is not rationed by this brief. Large-memory jobs are
  allowed, with no fixed floor.
- The cluster has limits (`rules/CLUSTER.md`: shared memory, delay for other lanes), and it does not replace
  thinking. First use the structure: $R_0$ monic in $\eta$, the monic degrees, the symmetries, the strata, the right
  elimination order and specializations.
- Submit a large job only when it is the decisive computation and nothing smarter is known. Give each job a stated
  purpose and a guessed size.
- The scripts in `swarm/M166/brief/` read the tracked rows, so they run on a clean checkout. The cluster's env `qs`
  has python-flint and Singular, and `qslib.msolve` picks the admitted build.

## Reading

- `swarm/M163/lane/result.md`: Theorems A and B (l. 52-118), the proof of B (l. 355-425), §4 item 3 (l. 894-903),
  §5 items 2-3 (l. 924-948), §6 first two bullets (l. 960-969). Theorem G (l. 218-295) when you reach the resonant
  data.
- `rounds/R19/strategy/strategy.tex`: Sec. 1.3 (l. 115-131), Sec. 2.3 item 2 (l. 242-245), FU3 (l. 456-469),
  Appendix (l. 496-528) with `symfibre.py`.
- `swarm/M146/attach/rows/README.md`; M163's `work/fl.py` (copied as `swarm/M166/brief/fl.py`), `work/fibre.py`
  (the matrix $A$ and the polar strata), `work/symmetries.py`.
- The brief writer's scripts and transcripts: `swarm/M166/brief/`.
