# M278 brief notes · fourth-order QS jets with a closed axis

**Verdict: launch, re-scoped.** The fourth-order classification as posed is mostly in the graph already (table in
the [brief](BRIEF.md#what-is-known)). Two strata are not covered at the jet level, and nobody has stated the
classification as one theorem. The brief aims the lane at those two strata and the theorem. It does not ask for a
re-derivation.

## Answer as it stands (for the user)

Fourth order = P5 (level $L$ = physical order $L-1$). For a real fourth-order QS jet with a closed embedded axis and
a regular elliptic disk, the known facts give:
- the axis is a circle, unless $p_\psi(0)\ne0$ and $mw_0\in\mathbb Z$ for some $m\le3$ (`365e972e`).
- In that resonant case the only non-circular candidates are:
  - points of the curves $\Gamma_0$ (particular, M23's $F_4=D_4=0$) and $\Gamma_1$ (quadratic transport);
  - at those points closure holds iff the extremal normals meet at an angle in $\pi\mathbb Q$;
  - this is arithmetic on a discrete, apparently infinite set, and no finite computation decides it (M185).
- Everything else that moves never closes: the $a=2$ point, cubic-first at zero shear, the four geometries at
  $p_\psi(0)=0$.
- Not covered:
  - cubic-first transport with shear;
  - the full jet over the circle, which is new at $w_0=0$.

The M23 third-order example fails fourth order (`1c5c866f`).

## Closest earlier work

- **X166** (`365e972e`, `swarm/X166/core.md`). Finite-order symmetry for exact fields about a closed axis. It gives
  the table of sufficient orders: 3 at $w_0=0$, 4 if $p_\psi(0)=0$ or the transform is nonresonant, 5 otherwise.
  It also gives the $j_2$-forcing argument (§2). This lane's problem is that statement's jet form at order 4, in the
  one case X166 leaves to order 5.
- **X151** (`3a5e47e5`): the particular P5 classification with arbitrary shear. **X164** (`cba99382`, `4211353a`):
  transport at P5. **X158** (`ad58b373`): cubic-first at zero transform derivatives.
- **M185** (no launch). Closure on $\Gamma_0,\Gamma_1$ is arithmetic. Its review accepted the reduction, one exact
  nonparallel meeting per family, and local finiteness.
- **M23 / X31** (`e9ddaa30`, `1c5c866f`): third-order closed examples; the fourth-order loci; the fifth-order deaths.

## What is new

- **Cubic-first transport with $j_2\ne0$ at $p_\psi(0)\ne0$.**
  - X158's zero-transform-derivative hypothesis comes from the plateau (`75fd8d98`), which holds for fields, not for
    jets.
  - X166 §2 forces $j_2=0$ only for first degree $j\le2$ at fourth order.
- **The fourth-order jet over a circle.** The facts give axis data only. At $w_0=0$ the hierarchy cannot divide by
  $n$, and in vacuum $\psi$ is free.
- **One theorem** in the user's terms, with sufficiency checked.

## First test

Both runs used `swarm/sw run M278`, 1 GB, cores 10–11, a few seconds each. Exact over $\mathbb Q$, internally checked.

| Script | Result |
|---|---|
| [cubic_shear.py](brief/cubic_shear.py) → [txt](brief/cubic_shear.txt) | X162's ACCEPTED Cartesian engine, particular $\beta$ with free $j_2$ plus both cubic harmonics. **No P5 monomial contains $j_2$ together with a cubic oscillator.** The cubic parts are exactly `b29712d1`'s increments: $C_{43}\ni(3c_3-a_3)/5$, $C_{42}\ni(b_3-9d_3)/5$, $Q_4\ni(2p(a_3+9c_3)+4n(b_3+9d_3))/5$. $j_2$ enters $C_{32}$, $Q_3$ (3 and 4 terms) and the P5 rows (70, 39, 117 terms). So the open stratum is X158's system plus one constant in the particular rows. The degree-5 transport, where $j_2qR\beta_3$ first appears, lies outside the fourth-order jet. |
| [zero_transform_vacuum.py](brief/zero_transform_vacuum.py), [orders](brief/zero_transform_orders.py) → [txt](brief/zero_transform_orders.txt) | Linearized vacuum at $w_0=0$ about $\nabla\varphi$ (circle $R=1$). $\chi=e^{ih\varphi}F(x,Z)$, $\Delta\chi=0$ through degree $d-1$, QS as $\chi_{\varphi\varphi}=R\chi_R$ (constant $b$ on the displaced closed lines) through degree $d$. **The kernel is exactly the jets of $e^{i\varphi}/R$ and $Ze^{i\varphi}/R$ (translation and tilt) from $d=3$ on, and zero for $\lvert h\rvert\ge2$.** At $d=1,2$ there are extra kernels at every $h$. The test is linear, vacuum only and assumes closed lines (no shear, no pressure); it says nothing on nonlinear jets. |

## Likely failure point

The cubic stratum needs X158's place, conic and closure machinery redone with one more constant. If $j_2$ turns the
single X158 geometry into a curve, closure there is arithmetic again: an honest end, and no decision. A
two-parameter family is unlikely but would be the interesting outcome. The $w_0=0$ jet with pressure and shear has no
engine yet; vacuum looks rigid at linear order. The theorem itself is bookkeeping, but sufficiency on $\Gamma_1$ and
on the cubic stratum may need work.

## Recommendation

**Launch with this brief** (Fable 5.2 xhigh, cores 10–11, 2 GB, 4 h; 3 h may suffice).

It serves the user's classification project directly. It is outside the round's aim, as M277 is. If it works, the
fourth-order answer becomes one theorem whose only gap is a stated arithmetic residue.

What the brief changed against the problem as given, and why:
- The lane is not asked to classify from scratch: X151, X158, X164 and X166 have done most of it.
- The third-order layer is not used, so the lane neither redoes M277's work nor waits for it.
- Rationality of the closure angles is excluded (M185).

**For the orchestrator:**
- M277 is where the classification is genuinely open: P4 families have two or more parameters, and closed embedded
  non-circular P4 axes exist (`bec5ac7b`).
- Scope note for the graph: `ad58b373` and `dca0c785` hold at zero transform derivatives. For fields the plateau
  supplies that; for jets at fourth order it is open (item 1 of the brief).
