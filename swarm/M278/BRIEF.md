# M278: fourth-order quasisymmetric jets with a closed axis. The strata no fact covers, and the whole classification

**Rules:** `rules/LANE.md` (repository lane; write only in `swarm/M278/`).

## The problem

The user (20 Dec) wants the whole classification of the **fourth-order quasisymmetric solutions**, not more examples:
Taylor coefficients in $r$ up to fourth order that admit a closed axis, solve the MHD equations to that order and
are quasisymmetric to that order.

**Precise form.** Work in the real toroidal-flux Cartesian Boozer disk of `b29712d1`
([X162 disk.md §1](../X162/disk.md)) about a closed embedded axis. Its conventions: $r^2=2\psi$, $B_0=\eta=1$, $I_0=0$,
$\theta=\theta_B-N\varphi_B$, $l=g\varphi_B$, $w=\iota-N$, $n=w(0)/g$, $K=k^2$. The profiles are jets in $\psi$, and the
mean and cubic gauges are as there.

A **fourth-order QS jet** consists of:
- the Taylor coefficients of the embedding and of $b=|\mathbf B|$ through degree 4, and of $\beta$ through degree 3;
- such that the MHS equations ($\nabla\cdot\mathbf B=0$, $\mathbf J\times\mathbf B=\nabla p$, $p=p(\psi)$) hold at every
  degree these coefficients determine;
- and $b$ through degree 4 is a function of $r$ and $\theta$ only;
- with regular nested elliptic surfaces (definite Hessian of $\psi$ on the axis).

In the graph's numbering this is **P5**: level $L$ is physical order $L-1$. What P5 reads is set out in the last
paragraph of [X166 core.md §2](../X166/core.md#2-what-finite-symmetry-does-to-transport). The lane should confirm that
this is exactly the user's notion, and fix the convention if it is not.

$k>0$ and $\eta\ne0$ follow from a closed axis ([X166 core.md §1](../X166/core.md#1-disk-and-leading-geometry)).
$n=0$ is allowed. **Classify all such jets** up to Euclidean motions, gauges and arclength phase.

## What is known

Most of the classification is already proved. Put $w_0=\iota(0)-N$. The table lists what is known in each stratum.

| Stratum | Known | Where |
|---|---|---|
| $w_0=0$ | circle, $N=0$, $\tau=0$, $I_2=0$, $D\sigma=0$, $p_\psi(0)=0$ (axis data only; already at third order) | `365e972e`, [X166 §5](../X166/core.md#5-resonance-at-the-axis) |
| $w_0\ne0$, $p_\psi(0)=0$ (vacuum and force-free included) | four moving geometries, none closes; closed means circle | `4211353a`, `365e972e` |
| $w_0\ne0$, $mw_0\notin\mathbb Z$ for $m=1,2,3$ | no transport; moving data would need $2w_0\in\mathbb Z$; circle | `365e972e` (§3) |
| resonant, $p_\psi(0)\ne0$, no transport (any shear) | moving data are $\Gamma_0$ ($a=1$: M23's $F_4=D_4=0$) or one $a=2$ point that never closes | `3a5e47e5` |
| first transported pair active | impossible ($j_2=0$ is forced by X166 §2) | `cba99382` |
| quadratic first | $\Gamma_1$: matched conic, $F=D_1=0$, $V\ne0$ ($j_2=0$ forced) | `cba99382`, [X164 controls](../X164/controls.md) |
| cubic first, $j_2=0$ | one geometry, never closes | `ad58b373` ([X158](../X158/theorem.md)) |
| constant curvature, particular branch | Killing ($k,\tau,\sigma$ constant) | `121e6f10` |
| closure on $\Gamma_0,\Gamma_1$ | the lines meet at discrete points; closure iff one angle is in $\pi\mathbb Q$; no finite computation decides it | `b99627ae`, [M185 notes](../M185/BRIEF_NOTES.md), [M185 review](../M185/REVIEW.md) |

For $\Gamma_0$ and $\Gamma_1$: $K=A+\sqrt{A^2-1}\cos2\omega(l-l_0)$, $A>1$. Both are curves in $(A,I_2/n,n^2)$.

**Increments of the transported pairs** (`b29712d1`, second entry). Pairs at degree $j$ rotate at speed $mn$:
- the first pair changes $3Q_2$ by $2(pa+nb)$;
- the second pair changes $C_{32}$ and $Q_3$ by $-d/2$ and $2cp+3dn$;
- the cubic pairs change $5(C_{43},C_{42},Q_4)$ by $(3c_3-a_3,\ b_3-9d_3,\ 2p(a_3+9c_3)+4n(b_3+9d_3))$.

**Not covered.**

1. **Cubic-first transport with shear $j_2\ne0$ at $p_\psi(0)\ne0$** ($3w_0\in\mathbb Z$ or $w_0\in\mathbb Z$).
   - X158 assumes zero transform derivatives. For actual fields the plateau justifies this (`75fd8d98`). For jets it
     does not.
   - X166 §2 forces $j_2=0$ from a first addition of degree $j$ only when $j+2\le b_*$, and $b_*=4$ here. That is
     why X166 needs fifth order in this case.
   - First test ([cubic_shear.txt](brief/cubic_shear.txt)): in X162's engine, with free shear and the cubic kernel,
     $j_2$ does not couple to the cubic pairs at P5. The cubic increments are exactly the ones above. $j_2$ does enter
     the particular rows from P4 on ($C_{32}$, $Q_3$).
   - So this stratum is X158's problem with one more constant.
2. **The jet over a circle.** The facts fix the axis data, but no fact says that the whole fourth-order jet over a
   circle is axisymmetric.
   - For $w_0\ne0$ this should follow from the increments above and `121e6f10`. The pairs have distinct frequencies
     $mn$, so on constant data each must vanish. Check this and write it out.
   - For $w_0=0$ it is open:
     - every line closes at linear order;
     - `b29712d1` and X87's exporter divide by $n$;
     - in vacuum $\psi$ is not fixed by $\mathbf B$.
   - First test ([zero_transform_orders.txt](brief/zero_transform_orders.txt)): linearized vacuum at $w_0=0$ about
     $\nabla\varphi$, with QS meaning constant $b$ on closed lines. The kernel is the Euclidean motions alone from
     physical order 3 on. At orders 1 and 2 there are extra solutions at every harmonic.
3. **Sufficiency.** The rows are necessary conditions (`b29712d1`). On the particular branch the completion criteria
   are necessary and sufficient (`3a5e47e5`). Each datum that survives must extend to a whole fourth-order jet. Check
   this wherever it is not yet stated.

## What is wanted

1. Classify the cubic-first stratum with free $j_2$ at P5: its moving geometries and their dimension, and closure.
   Use the half-turn reduction of [X151 periodic.md](../X151/periodic.md) where the data are even about extrema.
2. Decide whether every fourth-order QS jet with a circular axis is axisymmetric through order four, or find the
   freedom that is not. Do this for $w_0\ne0$ and for $w_0=0$, with pressure ($p_{\psi\psi}$), current, shear and,
   in vacuum, the freedom of the flux label.
3. State **one theorem**: the complete classification of fourth-order QS jets with a closed embedded axis.
   - Go stratum by stratum, each line proved here or cited by fact ID.
   - State the hypotheses in the user's terms.
   - Include the closure residue as it stands.

Items 1 and 2 are each a result on their own. Do not try to decide whether meeting angles are rational.

**If it works,** the fourth-order picture is complete. The expected form is this. A closed axis forces axisymmetry
through order four, except possibly at discrete parameters on $\Gamma_0$ and $\Gamma_1$, where closure is an
arithmetic condition on one angle. The cubic stratum may add a third such set. A non-axisymmetric fourth-order
solution could then live only at those points, or outside the hypotheses (a degenerate axis Hessian).

**If the cubic stratum with shear has two parameters or more,** closed embedded non-circular axes should exist. The
reason is the one at P4: one parameter meets the lines, the other sweeps the angle (X165, `bec5ac7b`). These would be
the first non-axisymmetric fourth-order QS solutions with a closed axis; M23's closed examples fail at fourth order
(`1c5c866f`). Check that case with particular care.

**If it fails,** say which stratum resists, and why.

For the main goal exact fields are already rigid (`9bf982ee`), and P6 removes the moving data locally (`b2332274`,
`e775be49`, `dca0c785`; the last two at zero transform derivatives). The lane measures what fourth order alone forces.

## The third-order layer

Not needed. As in X151, X153 and X164, the P4 rows enter only as equations; no list of third-order solutions is
used. Lane M277 classifies third order in parallel; do not wait for it. Third order is not rigid (`e9ddaa30`,
`bec5ac7b`), so fourth order cannot be read off a third-order list anyway.

## Setup

- Model: Fable 5.2 xhigh.
- Repository: main checkout.
- Cores 10-11, 2 GB.
- Time limit: 4 h.
- Cluster: yes.

Engines:
- [X162 cartesian.py](../X162/cartesian.py) is ACCEPTED through `b29712d1`. It has free shear or transport;
  [brief/cubic_shear.py](brief/cubic_shear.py) combines them.
- X87's [boozer.py](../X87/boozer.py) (`a6ca8763`) divides by $\nu$.

## Reading

- `PROBLEM_STATEMENT.md`.
- [X166 core.md](../X166/core.md) §§1–3, 5.
- [X162 disk.md](../X162/disk.md) §§1–3.
- X158 [theorem.md](../X158/theorem.md), [places.md](../X158/places.md), [conics.md](../X158/conics.md) (cubic
  first at zero shear).
- X151 [level5.md](../X151/level5.md), [periodic.md](../X151/periodic.md),
  [quartic.md](../X151/quartic.md#constant-data-and-higher-degrees).
- X164 [level5.md](../X164/level5.md), [controls.md](../X164/controls.md).
- [M185 BRIEF_NOTES.md](../M185/BRIEF_NOTES.md) (closure).
- `swarm/M278/brief/` (first tests).
