# M166 result: the (T⁰) probe (is $\mathcal E_0$ empty?)

Lane M166 ran on 2026-12-08 from 10:58 to 14:43 (extended by 45 min for a workstation suspension), on the workstation (4 cores, 3 GB) and with cluster requests w1, w2 and w3.

Evidence levels used below:
- **CLAIM**: one computation modulo one prime (msolve).
- **CLAIM, 2 primes**: independent random samples of the same stratum at two primes.
- **EXACT**: exact computation in one engine.
- **ARGUMENT**: a proof sketch written here, not refereed.

All paths are relative to `swarm/M166/`.

## 1. Summary (most important first)

1. **No jumped fibre was found.** At every constant vector $\kappa$ tested, all 15 coordinate-pair cuts of
   $Z(\kappa)=V(R_0,R_1,R_2,R_3,DR_1,DR_2)$ are the unit ideal mod $p$. This is the brief's test, msolve `-l 44` with
   one guard $z\,tcd-1$. So $Z(\kappa)$ has no component of dimension $\ge2$ at those $\kappa$.

   Each $\kappa$ is a random point of one of the strata the brief names. It was planted mod $p$ together with a point
   $P\in Z(\kappa)$ that lies in the stratum, and the local test of item 2 was run at $P$.

   | stratum | planted by | local test at $P$ | 15 cuts, $p=65521$ | 15 cuts, $p=65519$ |
   |---|---|---|---|---|
   | polar $\mathcal B_3^a$ ($Da=0$) | `polar.py a` | rank $J=6$: $Z$ is a smooth curve at $P$ | unit | w1 |
   | polar $\mathcal B_3^b$ ($Db=0$, $Da\ne0$) | `polar.py b` | rank $J=6$ | unit | unit |
   | polar $\mathcal B_2$ ($Da=Db=0$) | `polar.py b2` | rank $J=6$ | unit | w1 |
   | $\theta$-fixed, rank $J_+\le2$ (rank $J=4$) | `fixrank4.py` | 2 quadrics coprime (all 40 points of the fibre) | unit | w1 |
   | $\theta$-fixed, rank $J_-\le1$ (rank $J=4$) | `fixoddr4.py` | quadric and cubic coprime (all 33 points) | unit | unit |
   | $\theta$-fixed, rank $J\le3$ ($J_+\le2$ and $J_-\le1$) | `RANK3=1 fixoddr4.py` | rank 3 (no local test) | unit | unit |
   | $\theta$-fixed, rank 5, $q\equiv0$ (S4's open stratum) | `fixq0.py` | quartic $\ne0$ (all 1373 points) | unit (seed 1; seed 2: 2 of 15 cuts) | w1 |
   | symmetric Killing, rank 5, $q\equiv0$ (S4's first family, degenerate) | `DLNUM=1 killq0.py` | quartic $\ne0$ (all 366 points) | unit | unit |
   | symmetric Killing, rank $J_-\le1$ (rank $J=4$) | `KILLING=1 fixoddr4.py` | quadric and cubic coprime (all 9 points) | unit | unit |
   | symmetric Killing, rank $J_+\le2$ (rank $J=4$) | `KILLING=1 fixrank4.py` | 2 quadrics coprime (all 5 points) | unit | w1 |
   | M163's resonant Killing data (Theorem G equations) | `resonant_modp.py` | 2 quadrics coprime (all 119 points) | unit | unit |

   - The column for $p=65521$ uses seed 1. Each entry is a CLAIM.
   - Transcripts are in `runs/<stratum>_s1_p<p>*.txt`.
   - w1 is the cluster census, job 32245969: seeds 2-3 at 65521 and seeds 1-2 at 65519, for the strata above
     and also for free fall, $g=k=0$, symmetric $g=k=0$ and random constants. It had not returned at hand-back
     (§6).

2. **The local dimension is 1 at every planted point, and at every point of the random $\theta$-fixed fibres.** This uses a Lyapunov–Schmidt test that goes past S4's second
   order. The criterion is an ARGUMENT (§2.1); the computations are CLAIMs.
   - **Rank $J=5$.** Near $P$, $Z(\kappa)\cong\{v\in\ker J: g(v)=0\}$ for one analytic function $g$ on $\mathbb
     C^2$. A component of dimension $\ge2$ passes through $P$ if and only if $g\equiv0$. The 2-jet of $g$ is S4's
     $q/2$. `m166lib.ls_test` computes $g$ to any order along a kernel line.
   - **$\theta$-fixed points.** There $g$ is even, so its cubic vanishes identically. On S4's open stratum
     $q\equiv0$ the decisive order is therefore 4, and the quartic is nonzero.
   - **Rank $J=4$.** $Z$ is cut out by two functions on the 3-dim kernel. If their lowest forms are coprime, then
     $\dim_PZ=1$.
   - **$\theta$-fixed points with rank $J_-=1$.** Here S4's quadric test is inconclusive for every point, by
     parity: the two quadrics are proportional. The cubic of the odd combination decides instead.
   - **All points of each fibre, not just the rational ones** (`work/extls.py`, `ALLORBITS=1`).
     - The planting systems have finite fibres: 1373 ($q\equiv0$), 366 (Killing $q\equiv0$), 33, 40, 9, 5 and 119
       points.
     - The local test was run at one point of every Galois orbit, computing in $\mathbb F_p[\theta]/\phi$, so it
       covers every point of the fibre over $\overline{\mathbb F}_p$.
     - At $p=65521$, seed 1, every point has local dimension 1.
       - For $q\equiv0$: rank 5 and Lyapunov–Schmidt order 4 at all 1373 points, including the orbit of degree 1258.
         The same holds at all 366 Killing $q\equiv0$ points.
       - For the five rank-4 strata: the lowest forms are coprime at all points.
     - At the rational points, `extls` agrees with `m166lib.ls_test` and `corank2_higher`, which are separate
       implementations.
     - **Consequence:** every irreducible component of these seven $\theta$-fixed strata that dominates the random
       parameters has local dimension 1 at its generic points. In particular $\Sigma_4^\theta$ is a proper subset of
       every such component of $\{q\equiv0\}^\theta$.
     - The same holds at $p=65519$: all 1373, 366, 33, 40, 9, 5 and 119 points (CLAIM, 2 primes). Files:
       `runs/*_allorbits_s1_p6552{1,19}.txt`.
   - **Positive controls for both tests.** With $DR_2$ replaced by $DR_1$, $Z$ contains a surface.
     - `ls_test` then returns 0 up to order 6 (`runs/lscontrol.txt`).
     - The cuts $(t,c)$ and $(t,a)$ become NOT UNIT (vdim 2300 and 2896), while the real six generators are unit on
       the same cuts (`runs/paircontrol.txt`).
     - The resultant test of `extls.c2_ext` returns 0 for the two raw (proportional) quadrics at the `fixoddr4`
       point (`runs/c2control.txt`).
3. **$\mathcal E_0$ is the image of explicit jet strata** (ARGUMENT, §2.1). The strata are
   $$\Sigma_k=\{(\kappa,P): P\in Z(\kappa),\ \operatorname{rank}J_P\le5,\ j^kg_P=0\},$$
   together with the rank-$\le4$ analogue $\Sigma'_k$. Then $\mathcal E_0\subset\pi(\Sigma_k\cup\Sigma'_k)$ for every $k$.
   - On $U^\circ$ the high constants are $\Pi_{\kappa_{\rm low}}(P)$, so $\Sigma_k$ is the zero set of rational
     functions of $(\kappa_{\rm low},P)\in\mathbb C^{8}\times U^\circ$.
   - Expected dimensions inside the 15-dim incidence variety:

     | condition | general | $\theta$-fixed families (9-dim incidence) |
     |---|---|---|
     | rank $\le5$ | 13 | automatic |
     | $q\equiv0$ | 10 | 6 |
     | cubic $\equiv0$ | 6 | automatic (parity) |
     | quartic $\equiv0$ | 1, a single scaling orbit | 1 |
     | next order | empty (quintic) | empty (sextic) |

   - A 2-dim component $C$ puts $\{\kappa\}\times C$ into $\Sigma_\infty$. That set is 2-dimensional, which is more
     than the expected dimension. So a counterexample is an excess intersection of explicit jet conditions.
4. **Structure** (§2.2, §2.3).
   - On $\mathcal B_2$ the $m$-coefficients of $DR_1$ and $DR_2$ vanish (rank $A=2$). This gives two conditions free
     of the high constants, and a plane of $m$ in each fibre.
   - The top forms in $(a,u,v,\eta)$ depend on $\kappa,t,c,d$ only through $G=(\omega_F-4)/(tcd)$.
   - All six top forms vanish on two parabolic cylinders, for every $G$. So the ends of $Z$ are not decided at this
     order.
5. **Where a counterexample can still live** (§5):
   - non-generic points of the tested strata;
   - the off-$\theta$ stratum $\{q\equiv0\}$, which is cluster request w2;
   - $\Sigma_3$ and $\Sigma_4$ off $\theta$, and $\Sigma_4^\theta$ on $\theta$;
   - components lying entirely in rank $\le4$ off $\theta$, which is cluster request w3;
   - polar components at special $\kappa_{\rm low}$.

## 2. Structure (graded)

### 2.1 The Lyapunov–Schmidt criterion and the jet strata (ARGUMENT; parity facts checked numerically)

**Setup.** Let $P\in Z(\kappa)$, let $N$ be the six numerators, $J=DN(P)$, and suppose $\operatorname{rank}J=5$.
- Write $K=\ker J$ (dim 2) and choose a complement $W$ (the pivot coordinates).
- Let $\ell$ span the left kernel. Choose $n$ with $\ell\cdot n=1$, and let $Q$ be the projection onto
  $\operatorname{Im}J$ along $n$.

**Reduction.** The implicit function theorem solves $Q\,N(P+v+w)=0$ by an analytic $w=w(v)\in W$ with
$w(0)=0$ and $Dw(0)=0$. Near $P$:
$$Z(\kappa)=\{P+v+w(v):\ g(v)=0\},\qquad g(v)=\ell\cdot N(P+v+w(v)).$$
- $g$ is a germ in two variables. Hence $\dim_PZ=2$ if $g\equiv0$, and $\dim_PZ\le1$ otherwise.
- This holds at *any* point of rank 5 on a 2-dim component, not only at its generic points. So every rank-5 point of
  such a component lies in $\Sigma_\infty$.
- The 2-jet of $g$ is $\tfrac12\ell\cdot N''(v,v)=\tfrac12q$, which is S4's form.
- `ls_test` follows the arc $P+sv+\sum_{j\ge2}s^jw_j$, solving $Jw_j=-e_j$ while $\ell\cdot e_j=0$. The first $j$
  with $\ell\cdot e_j\ne0$ is the order of $g$ along $v$. A nonzero value proves $g\not\equiv0$.

**Rank 4.** $K$ has dimension 3, and there are two functions $g_1,g_2$. The tangent cone of the germ lies in
$V(\mathrm{in}f)$ for every $f\in(g_1,g_2)$.
- If the lowest forms are coprime, then $V$ is a curve cone in $\mathbb C^3$ and $\dim_PZ=1$.
- If the two quadrics are proportional, replace $g_2$ by $g_2-\lambda g_1$. Its quadric vanishes, and its cubic is
  $\ell_2\cdot[N''(v,w_2(v))+\tfrac16N'''(v,v,v)]$ with $w_2=-J_W^{-1}QN''(v,v)/2$.
- This is `m166lib.corank2_test` and `corank2_higher`.

**Parity.** Take symmetric constants and a $\theta$-fixed $P$. The generator space splits into a 4-dim even and a 2-dim
odd part, and the tangent space splits as 3 even + 4 odd directions. So $J=J_+\oplus J_-$ with $J_+$ of size
$4\times3$ and $J_-$ of size $2\times4$.
- **Rank $\le5$ always.** Hence every $\theta$-fixed point of $Z$ lies in the first stratum.
- **Rank 5.** $K$ is odd and $\ell$ is even, so $g(-v)=g(v)$ and all odd orders vanish.
  - Checked: the cubic is $(0,0,0,0)$ at the $q\equiv0$ points.
  - The jet conditions are $q$ (3 conditions), the quartic (5) and the sextic (7).
- **Rank 4 with rank $J_-=1$.** $K$ consists of three odd vectors, and the left kernel is one even and one odd vector.
  The odd one has no quadric, since $D^2f(v,v)=0$ for odd $f$ and odd $v$. So the two quadrics are proportional.
  - Checked: at `fixoddr4` seed 1 the computed quadrics satisfy $q_2=-q_1$.
- **Rank 4 with rank $J_+=2$.** $K$ is one even plus two odd vectors and the left kernel is even. The quadrics have no
  even–odd cross terms, and they are coprime at every point of the random fibres (both primes).

**Counts.** Inputs: the incidence variety is 15-dimensional (Theorem B), and rank $\le5$ has codimension 2 for a
$6\times7$ matrix. The jet conditions then cost 3, 4, 5 and 6 (binary forms of degree 2, 3, 4, 5).
- For the $\theta$-fixed incidence: 10 symmetric constants and Fix has coordinates $(t,c,u)$. The generators restrict
  to 4 independent functions, which gives dimension 9.
- The count matches the planting: `fixq0.py` fixes 6 random parameters on the 6-dim stratum and gets a finite set
  (1373 points).
- Rank $\le4$ has codimension 6, so it is 9-dimensional.

### 2.2 Polar strata (CLAIM, random points mod 65521; consistent with M163's stratification)

- **$\mathcal B_3^a$ ($Da=0$, $Db\ne0$) and $\mathcal B_3^b$ ($Db=0$, $Da\ne0$):**
  rank $A=3$. The left kernel of $B$ is supported on rows $R_1,DR_2$ for $\mathcal B_3^a$, and on rows
  $R_1,R_2,DR_1$ for $\mathcal B_3^b$.
  The consistency condition is cubic in $\eta$, and the solution space of the high constants is a line.
- **$\mathcal B_2$ ($Da=Db=0$):** rank $A=2$.
  - The rows $DR_1$ and $DR_2$ of $B$ vanish there at the random points tested. ($DR_1$ and $DR_2$ contain no
    $h_{FFF},h_{FFFF}$, and their $m$-coefficients vanish on $\mathcal B_2$.)
  - So $P\in Z$ needs $r_{DR_1}(P)=r_{DR_2}(P)=0$. These two conditions are free of all six high constants, of
    degrees $(3,5)$ in $(\eta,u)$, with a resultant of degree 14 in $u$.
  - The solution space of the high constants is a plane.
- At all three planted points rank $J=6$, so $Z(\kappa)$ is a smooth curve through $P$.

### 2.3 Ends (EXACT, Singular minAssGTZ; `work/topforms*.py`, `topdim.py`, `topforms_G.sing`)

- The top weighted forms of the six generators, with weights $a,u,v:1$ and $\eta:2$, have the form $s^kF_i(a,u,v,\eta;G)$
  with $s=tcd$ and $G=(\omega_F-4)/s$. Free fall is $G=0$.
- $R_0$'s top part at $a=0$ is $-(\eta-u(u+v))(\eta+v(u+v))$.
- The common zero set has two 3-dim components, $\{a=0,\eta=u(u+v)\}$ and $\{a=0,\eta=-v(u+v)\}$, for every $G$, plus
  two 2-dim ones.
- So at these weights the asymptotic test does **not** exclude 2-dim components with $t,c,d$ bounded. The ends along
  the two cylinders need a next-order analysis (S4 Sec. 2.3 item 2 expected an ends analysis).

## 3. Results with evidence and files

- **Polar $\mathcal B_3^a$, $\mathcal B_3^b$, $\mathcal B_2$** (`runs/polar_{a,b,b2}_s1_p65521.txt`): planted
  points, rank $J=6$, 15 cuts unit. CLAIM.
  - $\mathcal B_3^b$ is not covered by w1. Its second prime (`runs/polar_b_s1_p65519.txt`) is unit: CLAIM, 2 primes.
- **$\theta$-fixed rank $J_+\le2$** (`runs/fixrank4_s1_p65521.txt`): the planting system has 40 solutions; the 4th
  random attempt had 2 that are $\mathbb F_p$-rational. At the first, rank $J=4$, the quadrics are coprime, and the
  15 cuts are unit. CLAIM.
- **$\theta$-fixed rank $J_-\le1$** (`runs/fixoddr4_s1_p65521.txt`, `_pairs.txt`):
  - 33 solutions, 4 of them rational. At the first, rank $J=4$.
  - The quadrics are proportional (parity). After recombination, the even quadric and the odd cubic are coprime, and
    the 15 cuts are unit. CLAIM.
  - Seed 2 at $p=65521$ (`runs/fixoddr4_s2_p65521.txt`): 33 solutions, 4 rational. The local test gives dim 1 and
    the 15 cuts are unit.
  - At $p=65519$ (`runs/fixoddr4_s1_p65519.txt`): 33 solutions, 1 rational. The left kernel came out already
    split, with one quadric identically 0. That quadric's cubic is coprime to the other quadric, and the 15 cuts are
    unit. CLAIM, 2 primes.
- **$\theta$-fixed rank $\le3$** (`runs/fixrank3_s1_p6552*.txt`; `fixoddr4.py` with `RANK3=1`): both rank drops at once.
  - 14 unknowns, with $h_{FF},\omega_F$ added. 1455 solutions, 2 of them rational.
  - At the first rational point rank $J=3$, and the 15 cuts are unit. The same holds at 65519 (1455 solutions).
    CLAIM, 2 primes.
  - There is no local test at rank 3: that would need three functions on a 4-dim kernel.
- **$\theta$-fixed rank 5, $q\equiv0$** (`runs/fixq0_s1_p65521.txt`, `_pairs.txt`; seed 2 in `cluster/test_w1.txt`):
  - 1373 solutions; 3 rational at seed 1 and 1 at seed 2.
  - The Lyapunov–Schmidt order is 4 (the quartic is nonzero), so $\dim_PZ=1$.
  - The 15 cuts are unit at seed 1. At seed 2 only the cuts $(t,c)$ and $(t,a)$ were run, both unit. CLAIM.
- **Symmetric Killing, rank 5, $q\equiv0$** (`runs/killq0_s1_p65521.txt`). This is the stratum where S4's test
  degenerates on its first family, the symmetric Killing data.
  - Conditions: $D(P)=0$ at a $\theta$-fixed $P$, rank 5, and $q\equiv0$.
  - Here $t,c,\delta$ are random, and $\omega_F,\ell_{GG},m_{FGG},h_{FF},\ell_{FF}$ and the high constants are
    unknowns: 18 unknowns in all.
  - 366 solutions with orbit degrees [1,19,63,73,210]. At every point: rank 5 and Lyapunov–Schmidt order 4.
  - At the rational point $D(P)=0$ was checked, and the 15 cuts are unit (CLAIM).
  - At 65519 (`runs/killq0_s1_p65519.txt`): 366 solutions with orbit degrees [1,5,6,6,16,16,104,212]; every
    point has rank 5 and order 4, and the 15 cuts are unit. CLAIM, 2 primes.
  - A first version with $\delta$ unknown (19 unknowns) hit the 2.8 GB cap (`runs/killq0_dlvar_s1_p65521.txt`).
- **Symmetric Killing, rank $J_-\le1$** (`runs/killodd4_*`). This is the second way the rank can drop to 4 on the
  Killing family; the other way, rank $J_+\le2$, contains the resonant data.
  - `fixoddr4.py` with `KILLING=1`, with $\delta,t,c$ random. It has 12 unknowns: $u$, $\ell_{GG},\ell_{FF},h_{FF},\omega_F$
    and the high constants $h_{FFF},m_{FFF},m_{FGG},h_{FFFF}$, plus $x_1,x_2,x_3$.
  - 9 solutions, with orbit degrees [1,1,1,6] at 65521. Every point has rank 4 and proportional quadrics; after
    recombination the quadric and the cubic are coprime.
  - At 65519: 9 solutions with orbit degrees [1,1,7], and the same local outcome at every point.
  - At a rational point at each prime: $D(P)=0$ was checked, and the 15 cuts are unit. CLAIM, 2 primes.
- **Symmetric Killing, rank $J_+\le2$** (`runs/killrank4_s1_p65521.txt`, `_pairs.txt`): 5 solutions, 1 rational, with
  $D(P)=0$ checked. The quadrics are coprime and the 15 cuts are unit. CLAIM.
- **Resonant Killing data** (`runs/resonant_s1_p65521.txt`, `_pairs.txt`): CLAIM.
  - Equations as in M163's `resonant_exact.py`: $J_+e_+=0$ and $\Lambda^2e_+=\mu e_+$ with $\Lambda=DD(P)$, together
    with $D(P)=0$, $u=-\sigma$, $h_F=a^2+2\delta tc$.
  - Here $t,c$ are random and $\delta,\omega_F,\ell_{GG},m_{FGG},h_F,h_{FF},\ell_{FF}$ and the high constants are
    unknowns.
  - 119 solutions per $(t,c)$; the second attempt had 2 rational ones. At the first: rank 4, $D(P)=0$,
    $\mu=27424\ne0$, quadrics coprime, 15 cuts unit.
  - At $p=65519$ (`runs/resonant_s1_p65519.txt`): 119 solutions per attempt. At the first rational one: rank 4,
    $D(P)=0$, $\mu\ne0$, quadrics coprime, 15 cuts unit. CLAIM, 2 primes.
  - Note: M163's $\kappa^*$ is algebraic, so this is a random point of the same algebraic family over $\mathbb F_p$, not
    $\kappa^*$ itself.
- **All-orbit local tests** (`runs/{fixq0,fixoddr4,fixrank4,killrank4,resonant}_allorbits_s1_p65521.txt`):
  - Galois orbit degrees of the five fibres:
    - $q\equiv0$: [1,1,1,2,3,13,16,24,54,1258];
    - fixoddr4: [1,1,1,1,2,4,23];
    - fixrank4: [2,5,7,12,14];
    - Killing: [1,2,2];
    - resonant: [2,44,73].
  - Every orbit gives local dimension 1. The degree-1258 orbit took 187 s; all others took under 15 s.
  - At 65519 the orbit degrees are:
    - $q\equiv0$: [1,1,4,13,15,16,21,91,110,518,583];
    - fixoddr4: [1,2,4,6,7,13];
    - fixrank4: [4,7,29];
    - Killing: [2,3];
    - resonant: [2,2,115].

    Again every orbit gives local dimension 1. CLAIM, 2 primes.
  - A second random fibre of $q\equiv0$ (seed 2, $p=65521$, `runs/fixq0_allorbits_s2_p65521.txt`): all 1373 points
    have rank 5 and order 4 (10 orbits).
  - The Frobenius cycle types look like those of a random permutation: seed 2 of $q\equiv0$ gave
    [1,4,5,19,21,26,85,205,222,785]. This is consistent with a single dominant component of $\{q\equiv0\}^\theta$.
    That is a heuristic only.
- **Brief writer's item (i)**: radial model, free fall, random constants. All unit at 2 primes (BRIEF_NOTES). Not
  redone here.

## 4. What failed, and its exact scope

- **`planeh.py`** tried to eliminate the chart with $h_{FFF},h_{FFFF}$ free (msolve `-e 6`). It hit the 2.8 GB cap
  after 24 s at the first cut, at the radial $\kappa_{\rm low}$ with pair $(t,c)$ (`runs/planeh_radial_tc.txt`).
  - It would have tested a 2-parameter family of $\kappa$ at once.
  - Only the workstation was tried; it was not sent to the cluster.
- **`genq0.py`** plants the off-$\theta$ stratum (rank 5, $q\equiv0$, non-symmetric constants). It hit the 2.8 GB
  cap after 383 s with 20 unknowns, and after 145 s in an earlier 26-unknown version
  (`runs/genq0_s1_p65521.txt`). It was sent to the cluster as w2.
- **The asymptotic test** with weights $(1,1,1,2)$ is inconclusive (§2.3).
- **S4's quadric test is structurally inconclusive** at two kinds of $\theta$-fixed points: rank 5 with
  $q\equiv0$ (the cubic is $\equiv0$ too), and rank 4 with rank $J_-=1$ (proportional quadrics). This is not a
  computational failure. It is the reason the quartic and cubic tests above were needed.
- **Scope of all positive results.** Each planted $\kappa$ is a random point of its stratum, so it tests only whether
  the whole stratum lies in $\mathcal E_0$. A proper closed subset of a stratum is untested.
  - The 15 cuts were run only at $\mathbb F_p$-rational points.
  - On the $\theta$-fixed strata the local tests cover every point of the random fibre, which means every component
    that dominates the random parameters.

## 5. Where a counterexample can still live

Suppose $\kappa\in\mathcal E_0$ with a 2-dim component $C$. Every point of $C$ is then in $\Sigma_\infty$ if it has
rank 5, or in $\Sigma'_\infty$ if it has rank $\le4$ (§2.1). After this lane, the possibilities left are:

- **(a) Off $\theta$, rank 5.** $C$ meets no point of rank $\le4$ and none of the tested strata. Then
  $\{\kappa\}\times C\subset\Sigma_4$, where $\Sigma_4$ is expected to be 1-dim. Untested beyond the generic
  rank-5 points, where $q\ne0$ (S4).
  - The first test is w2: whether the cubic of $g$ is nonzero at generic off-$\theta$ $q\equiv0$ points.
  - Next would come $\Sigma_3$, expected 6-dim, and then $\Sigma_4$.
- **(b) Through $\theta$-fixed points of rank 5.** Such points lie in $\Sigma_\infty^\theta\subset\Sigma_4^\theta$.
  - $\Sigma_4^\theta$ is a proper closed subset of every component of $\{q\equiv0\}^\theta$ that dominates the
    random parameters: the quartic is nonzero at all 1373 points of a random fibre.
  - The same holds on the Killing sub-family: all 366 points.
  - It is expected to be finitely many scaling orbits, and it is not computed (§7).
  - Components of $\{q\equiv0\}^\theta$ that do not dominate $(t,c,\delta,h_F,h_{FF},\omega_F)$ are not seen by a
    random fibre.
- **(c) Rank $\le4$ off $\theta$.** Not planted on the workstation: `genrank4.py` hit the memory cap after 22 s.
  This is cluster request w3. Rank $\le4$ is 9-dimensional, and a 2-dim component there needs the two functions on
  $\mathbb C^3$ to share a factor.
- **(d) Special points of the tested strata.**
  - On the $\theta$-fixed rank-4 components and the Killing and resonant families, the local dimension is 1 at the
    generic points of every dominant component. So a 2-dim component could only pass through a proper closed subset
    of these strata.
  - $\mathcal B_3^a$, $\mathcal B_3^b$ and $\mathcal B_2$ were tested only at one random rational point each, plus
    w1.
- **(e) Inside the polar locus at special $\kappa_{\rm low}$.** There the $m$-fibres are lines or planes, so
  $\Pi$-based counting does not apply.
- **Ends.** Because of §2.3, an analytic argument at infinity would have to treat the two cylinder ends.

## 6. Unfinished runs and pending cluster requests

- **w1**, job 32245969, running since about 11:50 with a 3 h limit. It had not returned at hand-back, and the
  orchestrator will pass the outputs to the referee. It runs 28 tasks
  (`cluster/tasks_w1.txt`, `cluster/README.md`):
  - polar a and b2, fixrank4, killrank4 and fixq0, each at seeds 2-3 for 65521 and seeds 1-2 for 65519;
  - free fall with random $\alpha,\beta,\gamma$; $g=k=0$; symmetric $g=k=0$; random constants.

  Each task runs the local test and the 15 cuts. A `NOT UNIT` cut or `INCONCLUSIVE` local result would be a candidate.
  Otherwise the strata above become CLAIM, 2 primes.
- **w2**, jobs 32248674 ($p=65521$) and 32248675 ($p=65519$), submitted around 12:00 with a 12 h limit. They will
  likely end after this lane. Each run (`work/genq0.py`):
  - plants a random non-symmetric $(\kappa,P)$ with rank 5 and $q\equiv0$;
  - reports the Lyapunov–Schmidt order at $P$ (3 is expected: a nonzero cubic);
  - runs the 15 cuts.

  **What w2 decides:**
  - **Order 3 and unit cuts at both primes:** generic points of the off-$\theta$ $q\equiv0$ stratum are not in
    $\mathcal E_0$, and $\Sigma_3\subsetneq\Sigma_2$ there.
  - **Order $\ge4$:** an unexpected degeneracy, worth pursuing.
  - **Non-unit cut:** a candidate jumped fibre, to be confirmed with a second prime and a second engine.
  - **Memory cap at 60 GB:** the stratum stays untested; do not rerun larger without asking.

- **w3**, jobs 32250328 ($p=65521$) and 32250332 ($p=65519$), submitted around 12:21 with a 12 h limit
  (`work/genrank4.py`, `cluster/README.md`). Each run:
  - plants a random non-symmetric $(\kappa,P)$ with rank $J\le4$: 14 equations in 14 unknowns, the left kernel and
    five low constants, with $\eta$ free;
  - runs `corank2_higher` and the 15 cuts.

  **What w3 decides:**
  - **`dim1: True` and unit cuts:** generic off-$\theta$ rank-4 points are not in $\mathcal E_0$.
  - **A common factor, or a non-unit cut:** a candidate.

## 7. Ideas not pursued

- **Compute $\Sigma_4^\theta$**, expected to be finitely many $\kappa$ up to scaling. Then test the sextic and the
  pairs at its points. The formulation:
  - start from `fixq0.py`'s 16 unknowns and also free $\delta,h_F,h_{FF},\omega_F,c$, fixing $t=1$ by scaling (5 new
    unknowns for 5 new conditions);
  - add $w_2$: 3 even vectors, 9 unknowns, with $J_+w_2=-\tfrac12N''_+(k_a,k_b)$;
  - add $w_3$: 4 odd vectors in a 2-dim complement, 8 unknowns;
  - impose the 5 quartic coefficients.

  This makes 38 unknowns, too large for 3 GB; it could go to the cluster. If the set is empty over
  $\overline{\mathbb F}_p$ at two primes, that is evidence (CLAIM) that no 2-dim component passes through a
  $\theta$-fixed point of rank 5. The kernel and left-kernel normalizations miss some charts, and those would need
  separate runs.
- **Off $\theta$, compute $\Sigma_3$** in the same way, after w2 (non-symmetric; heavier).
- **The plane test (`planeh.py`) on the cluster.** It would detect components of $\mathcal E_0$ that dominate
  $(\kappa_{\rm low},m)$.
- **Next-order ends analysis** along the cylinders $\eta\approx u(u+v)$ and $\eta\approx-v(u+v)$ with $a=o(u)$.
- **A second engine** (Singular) for one planted unit result per stratum. This was not needed, since nothing was found.

## 8. Files

- `work/m166lib.py` (library):
  - generators mod $p$ and the affine system $B\,hi+n$;
  - `all_pairs` (15 cuts);
  - `local_test`, `ls_test` (Lyapunov–Schmidt to any order);
  - `corank2_test`, `corank2_higher` (rank 4, orders 2-3).
- Planting:
  - `work/polar.py` ($\mathcal B_3^a$, $\mathcal B_3^b$, $\mathcal B_2$);
  - `work/fixrank4.py` ($\theta$-fixed rank $J_+\le2$; `KILLING=1` for symmetric Killing);
  - `work/fixoddr4.py` (rank $J_-\le1$);
  - `work/fixq0.py` ($\theta$-fixed $q\equiv0$);
  - `work/killq0.py` (symmetric Killing, $q\equiv0$; use `DLNUM=1`); `fixoddr4.py` with `KILLING=1` (Killing, rank $J_-\le1$)
    or `RANK3=1` ($\theta$-fixed rank $\le3$);
  - `work/resonant_modp.py` (Theorem G data);
  - `work/genq0.py` (off-$\theta$ $q\equiv0$, cluster).
- Tests and other tools:
  - `work/kp.py` runs the local test or the cuts at a transcript's `KAPPA`/`P` lines;
  - `work/task.py` is the cluster census task;
  - `work/extls.py`: the local tests over $\mathbb F_p[\theta]/\phi$, at all Galois orbits (`ALLORBITS=1`);
  - `work/lscontrol.py`, `work/paircontrol.py`, `work/c2control.py` are the controls;
  - `work/topforms*.py`, `topdim.py` (ends); `work/planeh.py` (failed); `degs.py`, `uve.py`, `fixparity.py` (exploration).
- `runs/*.txt` are the transcripts; `cluster/README.md` holds w1 and w2; `NOTES.md` is the lane log.

## 9. Process remarks

- `swarm/sw run` runs Python only. Running a shell script needs `-c "import subprocess,sys; ..."`.
- msolve's solve mode at 16-26 unknowns exceeds 3 GB quickly. The off-$\theta$ planting systems belong on the cluster
  from the start.
- The workstation was suspended at least twice: around 12:35-12:58, and again around 13:24-13:38, when one
  transcript shows a "build" time of 867 s. Run times that span a suspension are inflated.
- Extension-field arithmetic (`extls.py`, plain `nmod_poly` modulo $\phi$) is cheap. One point of every Galois orbit
  of a 1373-point fibre takes about 4 min, so "test every point of the fibre" is affordable for the local tests. It
  is a better default than testing only the rational points.
