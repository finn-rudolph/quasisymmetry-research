# M276: the early transported pairs on a definite closed-line plateau, by a new argument

**Rules:** `rules/LANE.md` (repository lane; write only in `swarm/M276/`). No Lean source is edited.

## The problem

Take the hypotheses of [30](../../lean-pressure/statements/DefiniteCircle.md): a smooth angular filling, oriented core
data, primitive Hessian of rank two. Use the normalized Boozer disk of
[17](../../lean-pressure/statements/DefiniteBoozerDisk.md) in the two gauges of
[18](../../lean-pressure/statements/RadialTransport.md#force-and-gauges). The transported part $H=\beta-\beta_{\rm part}$ solves
$(D+\omega R)H=0$, and its degree-$j$ Taylor coefficient is a sum of pairs $(a_{jm},b_{jm})$, $1\le m\le j$,
$m\equiv j \bmod 2$, which rotate at speed $mn$ with constant length. If one pair is nonzero, then $w=\iota-N=p_*/h$
is constant on a whole interval $[0,\delta_0)$ and $h$ divides $m$. On that interval every magnetic line closes,
and the normalized magnetic flow has one common return. This is the **closed-line plateau**
([18](../../lean-pressure/statements/RadialTransport.md#the-centered-difference), `75fd8d98`).

The **first pair** is $(a_{11},b_{11})$. The **second pair** is $(a_{22},b_{22})$.

**Prove that on such a plateau neither pair can be the first active one:**
1. the first pair vanishes;
2. if it does, the second pair vanishes too.

The proof must not use [24](../../lean-pressure/statements/ActiveClockField.md)–[28](../../lean-pressure/statements/IndependentClockExclusion.md),
nor the clock, place and pole machinery behind them, nor their facts (`cba99382`, `497c0ed0`, `80be88ca`,
`e775be49`, `f7336e11`, `aaa773f7`). Those arguments are what this lane would replace.

Any input from the physical filling may be used:
- the pointwise equilibrium on the whole neighborhood;
- closure of the axis and of every line;
- [31](../../lean-pressure/statements/MagneticTimeAnalytic.md) (analyticity in magnetic time);
- the rows of [19](../../lean-pressure/statements/PressureRows.md) at any level;
- 08, 17–19, 20–23, `809fb40f` (not 26: its present proof runs through 24–25).

A stronger conclusion is just as good:
- $h\equiv0$ near the axis (no transported term in any degree);
- or, directly, that the axis is a circle.

Either item alone is a result. Item 1 alone is worth having.

## What is known

**Where this sits.** Today [29](../../lean-pressure/statements/PressureP6Rigidity.md) splits by first transported
degree:
- degrees one and two go to 25 (dependent clock) or 28 (independent clock);
- degree three goes to 26;
- the rest goes to 23.

Lane X313 (running beside you) is writing a route from 19 to 30 with "early pairs excluded" as a separate box. Your
result would fill that box. The X312 cost map ([math_cost_map.md](../X312/math_cost_map.md), ranks 1 and 4) names
24–28 as the largest case trees. M273 times 25 alone at 71,261 s of home build time.

**The defect.** `a2d18233` gives $J=-fK-(D_0+h)B$, with $B\,h=0$ and $\alpha-\bar\alpha=r_h\,d\Psi$. On the disk the
centered transport is $(\iota-N)r_h$ (`a0ec4287`). Pointwise force fixes $\beta-H=\beta_{\rm part}$ (18). It leaves
$H$ free. So $H$ is constrained only by the Euclidean embedding, that is, by the rows of 19.

**Increments of the pairs** (`b29712d1`, second entry):
- The first pair changes $3Q_2$ by $2(pa+nb)$.
- With no first pair, the second pair $(c,d)$ changes $C_{32}$ and $Q_3$ by $-d/2$ and $2cp+3dn$.
- Notation: $p=D\log k-n\sigma$, $Y=\tau-I_2+n/K$, $K=k^2$, and Riccati
  $2\tau+K D\sigma+n(K^{-1}+K(1+\sigma^2))=2I_2$.

**Endings you may aim at.**
- **08:** constant $k,\tau$ on the closed axis give a circle.
- **`46338eb0`:** in disk units the first pair is $\chi=2a$, $D_l\chi=-2nb$ on the axis, with
  $\chi=B\cdot(\nabla F\times\nabla\lambda)$. So item 1 is the statement "$\chi=D_l\chi=0$ at one point".
- **M275 O6.1** ([result §7](../M275/lane/result.md#7-o6--axis-jets-and-the-shape-loop), ACCEPTED in
  [its review](../M275/REVIEW.md)). Let $h_K=\mathcal L_K g$ for the smooth generator $K$ of 05. If $h_K$ and
  $\nabla h_K$ vanish on $\Gamma$, then $\Gamma$ is a circle.
  - By O6.3(1), $h_K|_\Gamma=0$ already means constant curvature and $a=\tau_F$.
  - O6.3(4) and (d) give the first-order Riccati and signed-area forms of the axis data.

**What any proof has to pass.** These controls are ACCEPTED in the [X312 review](../X312/REVIEW.md). They are not
equilibria.
- **§5 controls** ([returnexample.md §5](../X312/returnexample.md#5-stronger-controls-starting-from-either-embedded-p4-family)).
  - *Properties:* smooth embedded definite tubes with noncircular axes. They have all angular strength and pairing
    jets, an exact common normalized return and an exact orbit-averaged force covector to all orders.
  - *Force:* the pointwise force error starts in transverse degree **four**.
  - *Pairs:* one family has an active first pair and nonzero pressure slope ($w=m$). The other has an active second
    pair and constant pressure.
  - *Not claimed:* angular charts on the actual tori.

  So the first pair can only be excluded by using pointwise force in degree four (the P5 rows $C_{42},C_{43},Q_4$),
  or by information about the actual tori that no Taylor jet at the core carries.
- **Circulation alone** ([returnarea.md (2)](../X312/returnarea.md#2-at-any-first-unresolved-degree)). The degree-$j$
  coefficient of the circulation ratio sees only the flow average of the shape-$(j+1)$ curl.
  - Hence its first and second variations see nothing that the §5 controls violate. Higher variations see only
    averages, which are exact there.
  - A variation of the signed-area identity in the label directions, of any order, therefore cannot exclude the
    first pair by itself. It can serve only as one ingredient beside the pointwise degree-four equations. More
    generally, nothing built only from kinematics, the common return, the angular jets, orbit averages of the force
    and pointwise force through degree three can exclude it.
- **The n=2 control** ([returnmode.md](../X312/returnmode.md)). Linearized P5 around a circle admits a first pair, with
  closed spatial first variation and a common return. An argument linear in the wave cannot work.
- **Second pair.**
  - P5 with periodic intrinsic data allows it: the X164 matched conic, which is
    [29's second witness](../../lean-pressure/statements/PressureP6Rigidity.md#witnesses).
  - [shortrows.md](../X312/shortrows.md) and [nearrows.md](../X312/nearrows.md): any one of $Q_4,C_{42},C_{43}$ can
    be the only failed row on embedded axes. Any two fixed combinations of the unscaled rows can vanish there.
  - Excluding the second pair therefore needs a piece of P6, for example the polar part of $Q_5$
    ([scalar.md](../X312/scalar.md)), or spatial closure. Closure of the P5 conics at nonzero slope is open (`b99627ae`).
- **Locality.** The first-pair exclusion is already a local P5 statement on real germs (`cba99382`), proved with the
  machinery to be replaced. What the plateau adds is periodicity of each pair with the axis length, closure, and the
  equilibrium off the core. These may allow periodic integral arguments where the current proof compares places on
  an algebraic curve. [moment.md](../X312/moment.md) is a model of such a replacement in rank zero.

**Signature check** (optional; use it if it helps).
- The equations, the filling and both endings make sense for the flat metric of signature (2,1) with a spacelike
  axis.
  - 08 (with a non-null principal normal) and O6.1 hold there verbatim, since a closed orbit of an infinitesimal
    isometry is a circle in a spacelike plane.
  - So if definiteness is needed, it is spent before the ending.
- Lane X313's brief writer translated the first disk metric ([X313/brief/lorentz_frame.txt](../X313/brief/lorentz_frame.txt)):
  - $G=p^2+Y^2$ becomes $Y_L^2-p^2$;
  - $\operatorname{tr}M\ge2$, the source of $A>1$, has no analogue;
  - the $K^{-1}$ term of Riccati changes sign.
- The present P5 first-pair argument spends definiteness at "$G=0\Rightarrow p=Y=0$"
  ([X164 level5.md line 27](../X164/level5.md#L27)) and in reality and conjugation on the clock curve.
- A step proved by ring identities, differentiation and integration by parts holds verbatim in $\mathbb R^{2,1}$
  (M126 Theorem 2, `1120cdc4`).
- No $\mathbb R^{2,1}$ counterexample to 30 is known. The recorded example is a rotational vacuum field and satisfies
  30's conclusion. So surviving in $\mathbb R^{2,1}$ does not refute a step. Still, say where your key step uses
  definiteness, or that it does not.

## What is wanted

`swarm/M276/result.md`:
- **The theorem proved**, with its exact hypotheses (interval, Taylor center or whole neighborhood; slope and
  denominator assumptions) and the interface it fills in 29/30. For each item give a complete written proof.
  - Exact computations come with a script and output.
  - For every step, say which hypotheses it uses: pointwise degree-four force, closure, definiteness. Check the step
    against the §5 controls and returnmode, which must fail it.
- **If it fails:**
  - the natural identities you tried;
  - which control satisfies each one, or a new control.

  A precise negative (a class of arguments with a control in it) is a result.

**What we learn.**
- **If it works**, 30 needs neither 24–25 nor 27–28. For the new theorem `fc0f10e6` the same holds, since its path
  passes through 30. Counterexamples to 30 could then sit only where the existing proof already excludes them:
  - transport first in degree three (26);
  - the particular branch and degree at least four (20–23).

  No new exceptional set appears. With $h\equiv0$, 26 goes too.
- **If it fails**, we learn which pointwise information carries the early-pair exclusion. That decides whether the
  clock analyses can be simplified at all, or only re-proved more cheaply (M273's side).

## Angle

X312 review, [next steps item 1](../X312/REVIEW.md#next-steps): start on an actual rational plateau and keep nonzero
pressure slope, pointwise force and the first sinusoid. The controls above add one constraint: the pointwise
degree-four equations must enter nonlinearly. The route is yours.

## Setup

- **Model:** Fable 5.2, xhigh.
- **Machine:** cores 12–15, 2 GB. Your own tests stay at 1.5 GB at most, through `swarm/sw run M276`.
- **Time:** 4 h from the start time the orchestrator records.
- **Cluster:** you have it ([rules/LANE.md](../../rules/LANE.md), Cluster).
- **Rows:** exact row engines are in [X162](../X162/) (`cartesian.py`, `terminal.py`, `level6.py`; term counts in
  `plateau.txt`) and in [X312](../X312/) (`frame.py`, `conic.py`, `returnarea.py`).

## Reading

- The statements [17](../../lean-pressure/statements/DefiniteBoozerDisk.md),
  [18](../../lean-pressure/statements/RadialTransport.md), [19](../../lean-pressure/statements/PressureRows.md),
  [29](../../lean-pressure/statements/PressureP6Rigidity.md) and [30](../../lean-pressure/statements/DefiniteCircle.md).
- From X312: [returnarea.md](../X312/returnarea.md), [returnexample.md](../X312/returnexample.md) §§2 and 5,
  [returnmode.md](../X312/returnmode.md) and [frame.md](../X312/frame.md).
- Facts `a2d18233`, `b29712d1`, `46338eb0`, `cba99382` (read only its statement, to see what is to be replaced):
  `swarm/sw facts show <id>`.
- M275 [result §7](../M275/lane/result.md#7-o6--axis-jets-and-the-shape-loop), O6.1–O6.3.
