# M154: one argument at t = 0 for invariant curves and surfaces, and the surfaces at h_F = 0

Round 17's aim, agreed with the user: a proof of (N) [2f15dd88] that is understandable, simpler and ready to
formalize. This lane is candidate M146-a of `rounds/R17/LANES.md`, the second attempt at follow-up S2-1 of the proof
map (`rounds/R17/N_proof_map/proof_map.tex`, Sec. "Follow-ups", item 1). The proof map counts the curve and surface
nodes it would replace at about 1450 lines, 40% of the hand text.

## The problem

The statement is `statements/invariant_curves_surfaces.md`: the chart $U=\{tcd\ne0\}$, the derivation $D$, the
eight rows $R_0,\dots,R_7$. The files are in `swarm/M146/attach/rows/` (see the README there; `laurent.py` and
`load.sing` load them). Fix constants with $\delta\neq0$. An *$S$ of the statement* is an irreducible $D$-invariant
$S\subset U$ with $\dim S\in\{1,2\}$, $R_0,\dots,R_7\in I(S)$, $D\ne0$ on $\mathbb C(S)$, and $t$ not constant on $S$.

1. **One argument at $t=0$ (the main task).** At $h_F\ne0$, show that no $S$ of the statement exists, by one
   argument built at the valuations of $\mathbb C(S)$ (or of a finite extension) with $\nu(t)>0$, i.e. at the poles
   of the curvature $k=1/t$. On a curve these are places; on a surface they are prime divisors. Both can be
   transversal or tangent to $D$, in the sense of M152's Lemma 0. "One argument" means:
   - one framework and one chart;
   - one case table for curves and surfaces together;
   - every entry closed once, by a proof or by a pointer to the exact accepted clause it uses.

   Entries that hold for one dimension only are allowed where the mathematics differs. Mark the entries that the two
   dimensions share. The statement is already known at $\delta h_F\ne0$: curves by [c398917b], surfaces by
   [0e11e0c0]. So this part is about a shorter and clearer proof, not about new truth. Whether the result is shorter
   than the present proofs is part of the question, and the answer may be no.
2. **The hypotheses.** List entry by entry where $\delta\ne0$ and $h_F\neq0$ are used.
3. **$h_F=0$ (wanted if the argument allows).** Exclude the surfaces of the statement at $h_F=0$. This is candidate
   X89-b: the last open piece of (T) at $h_F=0$ [30ee138c]. The curves are already done at $h_F=0$ ([c398917b] holds
   at all constants). What is left, precisely, is under "What is known", h_F = 0, below.

## What is known

**Framework**
- M146 (`swarm/M146/lane/result.md`; grades in `swarm/M146/REVIEW.md`, "Verdicts"):
  - §1: valuations, transversal of order $k$; Fact 1 (every place of a curve is transversal); Fact 2.
  - §2, Lemma A and Corollary A1 (ACCEPTED, all constants): velocities stay finite over finite positions. So a curve
    is finite over its position curve, and every place of a curve at which a coordinate has a pole lies over the
    boundary of the position torus.
  - §3, Theorem 1 (ACCEPTED, all constants, $h_F=0$ included): no surface whose position image is a curve. What
    remains is $S$ generically finite over its position image.
  - §4, Lemma 4.1 and Prop. C (ACCEPTED, $\delta\ne0$): no transversal valuation of "all-large" type.
  - §7.1: for $\delta\ne0$, $(t,a)$ are positions and $(c,d)$ velocities.
  - The inflection stratum of §6 is at $t=\infty$, the wrong end, and is not needed.
- M152 `lemma.md` §0-§4: Lemma 0 (shift $k$, residue derivation $\bar\partial$, multiplier $\phi$: transversal,
  tangent, D-regular) and clauses E, S, G, C, R. The lemma is ACCEPTED. The certificate format and the checker
  (`FORMAT.md`, `check.py`) are ACCEPTED. New certificates can use them.

**Curves at $t=0$, all constants.** Notation: $x=a+\delta t/2$ (the centre), $\ell=Dk/k=-Dt/t=2(x-c-d)$. On the
normalization of a curve a nonconstant $k$ has a pole. X73's three pole types, [58f63063] with M137's table
(`swarm/M137/a_proof.md`, "Statement"):
- (i) $x,\ell$ bounded, a D-regular place with $x^2\to h_F$. At $h_F\ne0$, $\ell/x\in\{1,2\}$ with bounded torsion,
  or $\ell/x\in\{4/3,2\}$ on the square-root wall with $Y=4$. At $h_F=0$, $x,\ell\to0$.
- (ii) $x$ bounded, $\ell^2/k\to-1$.
- (iii) $x$ unbounded.

Types (ii) and (iii) are transversal of order 0 with $\nu(t)=2$. This reading comes from M152's brief notes and is
heuristic for type (iii). Exclusions: [c398917b], through X75's `alt1.md`, `alt2.md`, `alt3.md`, `arclength.md` and
M137's `b_proof.md` (type (i) at $h_F=0$). M152 has a certificate of type (ii) in this chart, for all constants with
$\delta\ne0$ (`swarm/M152/cert/curve_ii_full.json`, ACCEPTED).

**Surfaces at $t=0$**
- [b400eeac] (X75 `orbit_closure.md`, last section; all constants): every prime divisor over $t=0$ is invariant for
  the saturated foliation. A transverse divisor would carry leaves that are curve germs of the pole types above, so
  the transversal entries of the table are the curve entries.
- X84 `slope_projection.md` ([0e11e0c0] (i)). At the generic prime over $t=0$ of the $(t,x)$ projection there are
  three branches:
  - D-regular: excluded by X83 at $h_F\ne0$ ([1acb4528]). This is the only use of $h_F\ne0$.
  - Transverse: excluded by [b400eeac].
  - $Dx$ carries the logarithmic loss: excluded by a weighted-residue argument, uniform in profiles and in $h_F$.
- X84 `algebraic_centre.md` ([0e11e0c0] (ii), (iii); all $h_F$) treats the case where $x$ is algebraic over
  $\mathbb C(t)$. Then the $(t,a)$-image of $S$ is a curve and the positions lie on a line over it. This case is
  closed at the prime over $s=c+d=\infty$ and a first transverse layer. This is the $(t,a)$ fibration M146's
  referee proposed: it is already done at every $h_F$. A rewrite in the style of M148's Prop. 1
  (`swarm/M148/lane/result.md` §2) is optional; spend at most an hour on it. A purely $t=0$ treatment of this case
  meets divisors with constant $X$, which at $h_F=0$ are X83's open "$X=0$" nodes. Avoid them.
- D-regular primes: [0d12eb98] (X78 5(a), 5(b), C8); [a5f03b8f] (bounded positions give a constant residue of $x$, at
  all $h_F$); [1acb4528] (X83 `wall.md`: the square-root wall with varying residue $X$, at $h_F\ne0$).
- **A hint of one table** (heuristic, the brief writer's reading). The D-regular surface prime with varying residue
  $X$, where $\bar\partial X=h_F-X^2$, is the moving version of curve type (i): there $\bar\partial=0$ forces
  $X^2=h_F$.
  - X83 divides by $X$ and works with $(b,l,p,H)$, where $H=h_F/X^2$ and $EH=-2H(H-1)$. That system has two
    invariant lines:
    - $H\equiv1$ carries the curve data of type (i): $\bar\partial=0$, $X^2=h_F$.
    - $H\equiv0$ is $h_F=0$, the first test below.
  - A generic $H$ is the surface at $h_F\ne0$.
  - X83's surviving amplitude $B=4$ with $L=4X/3$ is the curve's $\ell/x=4/3$ with $Y=4$.
  - M155's brief writer (unrefereed; `swarm/M155/brief/`) found that at a type-(i) curve pole C3's leading
    equation is $h_{FF}+\omega_F+2\omega_G=6+3R/2$ at $h_F=1$, i.e. 9 at $R=2$. That is the profile relation of
    X78's stationary wall, $h_{FF}+\omega_F+2\omega_G=9-9B/4$, at $B=0$. The same relation comes out of the C3 face
    in `swarm/M154/brief/faces_h1.txt` at $B=0$, $u=v=0$, $X=1$, $L=RX$.

  So the curve pole and the D-regular surface prime meet the same face, and one residue system may hold all three
  cases.

**$h_F=0$**
- [30ee138c] with X89 (N = 0 [866bc8b6], dominance [5d4db2d5]): (T) at $h_F=0$ reduces to surfaces. Then:
  - M146's Theorem 1 removes the surfaces over a position curve;
  - X84 (ii), (iii) remove those whose $(t,x)$-image is a curve;
  - X84 (i) removes the transverse branch and the branch where $Dx$ carries the loss.

  What is left is a D-regular prime over the generic point of $t=0$ of the $(t,x)$ projection, with:
  - residue $X$ of $x$ transcendental, $\bar\partial X=-X^2$;
  - spin $z=2(c-d)+O(t)$ of pole order $w\in(0,1]$ in units of $\sqrt t$.

  These are X83 `tree.md`, rows "R, $h_F=0$, $0<w<1$" and "R, $h_F=0$, $w=1$", and its "Open residues". X83's
  $X=0$ rows do not arise here, because $X$ is transcendental.
- **The first test below closes $w=1$** at $h_F=0$ (CLAIM, one engine). That leaves **$0<w<1$ with varying $X$**.
  - Its first faces are in X83 `tree.md` ("For $0<w<1$ ...") and X78 `logarithmic_unbounded.md`.
  - The spin-linear face gives $(4X-3L)(2X-L)=0$.
  - At $L=2X$ the trace gives $\bar\partial P+P^2=XP$, which allows $P=0$.
- At $h_F=0$ the scaling symmetry makes the residue system autonomous after dividing by $X$. That is what made the
  first test short.
- If X89-b closes, (T) holds at $h_F=0$, and with it (D): no real QS pair along a closed curve with $W\ne0$ and
  $h_F=0$. That implication is M144 REVIEW verdict 5, accepted in outline. Only real profiles are needed for (D).

## The first test (brief writer; `swarm/M154/brief/`, `run_firsttest.sh`, about 1 min)

X83's square-root-wall argument, rerun at $h_F=0$. The setting is a D-regular prime with $w=1$ and varying $X$.
Same engine as X83: the X78 continuation referee's `own_engine.py`, raw rows only. The only change is $h_F=0$.
- At $h_F=1$ the regenerated faces are byte-identical to X83's `brief/vwall_faces.txt`.
- At $h_F=0$, X83's elliptic coordinate $H=h_F/X^2$ is identically 0, so X83's resultant argument (with $H$
  transcendental) does not apply as written.
- Scaling instead ($l=L/X$, $p=P/X$, $b=B$, $E=\bar\partial/X$) gives an autonomous field on $(b,l,p)$. The
  profile-free conditions are:
  - W31's face, $N=F\cdot G_0$, with $F$ X83's factor and $G_0$ of degree 7;
  - $E^2f-2Ef=0$ from $C_3$, where $q(X)=\omega_FX^2+h_{FF}$ at $h_F=0$.

  H33 vanishes identically there.
- Results (exact over $\mathbb Q$):
  - Moving $b$ is impossible: on $F$, $\operatorname{Res}_l$ is a nonzero polynomial of degree 30 in $b$; on $G_0$,
    a double resultant of degree 530.
  - Constant $b\notin\{0,1,4\}$: the gcd of the coefficients is 1, and there is no fixed point.
  - $B=1$: no invariant divisor.
  - $B=4$: two survivors, $L=4X/3$ and $L=4X$, each on an explicit profile stratum with $\omega_G,\ell_{GG},m_{GGG}$
    free.
  - At the first transverse order (X83's `wall_normal.py` at $h_F=0$, both signs of $Z$), the columns
    $n_0,n_1,n_2,v_0,\dots,v_3,T$ have full rank 8 for every value of the free profiles. Neither survivor exists.
- Grade: **CLAIM** (internally checked, one engine). It needs a second derivation; see "What is wanted", item 4.

## What is wanted

1. The argument of problem 1. Give the statement and the case table over $t=0$, and a proof or an exact pointer for
   every entry. Where a computation decides an entry, add a certificate in M152's format.
2. The hypothesis ledger of problem 2.
3. $h_F=0$: the node $0<w<1$ with varying $X$. If it closes, write "no surface of the statement at $h_F=0$" with
   every node of the reduction above. That is X89-b.
4. A second, independent derivation of the first test's $w=1$ result: another engine or chart, for example
   M146's chart with `laurent.py`, or a certificate checked by M152's `check.py`.
5. A page count against the present proofs.

## What we learn

- **If problem 1 works:** nothing new becomes true. [c398917b], the pole part of [58f63063], [0e11e0c0],
  [1acb4528], [0d12eb98], [a5f03b8f] and [b400eeac] become one argument. At $\delta h_F\ne0$ no counterexample can
  live here anyway.
- **If problem 3 works:** (T) holds at every complex profile and (D) follows. A counterexample to (T) or (R5) could
  then live only off the guarded chart:
  - $K\bar KQ\bar Q=0$;
  - a closed axis with $W=0$, the tracked degenerate-axis gap;
  - or in a flaw of the dominance input [5d4db2d5].
- **If it fails:** we learn why curve places and surface divisors at $t=0$ need separate analyses, and the $h_F=0$
  frontier is fixed at one local node with its first unresolved equation.

## Angle

Start at $t=0$, the poles of $k$, where the known curve proof works. M146 started at $t=\infty$ and found a regular
point in disguise there. The route is yours.

## Setup

- Development lane in the repository.
- Fable, effort xhigh.
- Cores 0-5, 4 GB.
- Time limit 4 h, from 2026-12-07 09:22 (orchestrator, at launch).
- Cluster through the orchestrator (`rules/LANE.md`).

## Reading

- `statements/invariant_curves_surfaces.md`
- `swarm/M146/lane/result.md` §1-§3, §7.1
- `swarm/M152/lemma.md` §0-§4
- `swarm/M137/a_proof.md` ("Statement")
- `swarm/X84/slope_projection.md`, `swarm/X84/algebraic_centre.md`
- `swarm/X75/orbit_closure.md`, last section
- `swarm/X83/wall.md`; `swarm/X83/tree.md`, the R rows and "Open residues"
- `swarm/M154/brief/`, the first test
