# M277 brief notes

## Closest earlier work

| Lane | What it did | Files |
|---|---|---|
| M23 | Found the $G\equiv0$ class, which passes P4 for all $(n,A,I_2)$. The class is isolated at one point (Lemma 9). | `swarm/M23/theorem.md` |
| X31 | Found a second component ($H=0$). Certified closed axes in both. | `swarm/X31/` |
| M141 | Ran a mod-$p$ census of symmetric P4 germs and found the helical family. | `swarm/M141/` |
| X151 | Classified P5 for moving real germs on the particular branch (Theorem P). Found a real P4 arc of constant $Y$ that M141's census missed. | `swarm/X151/` |
| X153 | Proved algebraicity of real orbits from $Q_2,C_{32},Q_3,C_{43}$. Left three rows open (`e34df4c1`). | `swarm/X153/` |
| X165 | Built closed embedded P4 axes with transported pairs, for every large $m$. | `swarm/X165/` |
| M126, M132, X67 (vacuum) | Worked on levels $\le4$. | Non-symmetric vacuum Q8 is still open. |

No lane has attempted completeness at third order on all strata.

## What is new

- The classification itself, with closure built in from the start: periodicity is used neither in X153 nor in X151's
  P5 classification.
- One list across the particular and transported branches.
- A hand-off format for M278.

## First test

Scripts in `swarm/M277/brief/`; outputs are the `.txt` files there.

`tower.py` takes the Jacobian of the jets $D^jR$ ($j\le24$) of the P4 residual in X151's polar chart, exact mod
1000003, at random points of known families.

| Family | Tangent dimension at fixed constants | With all 12 constants free | Reading |
|---|---|---|---|
| X31's component (3 points) | 1 | 5 = 3 parameters + orbit + gauge | a full local component |
| X151's constant-$Y$ arc | 1 | 2 = orbit + gauge | a rigid isolated component |

Controls:
- every $R_j$ vanishes on both families;
- shifting $\mathrm{pp}$ by 1 breaks them;
- the gauge direction $e_{c_{21}}+e_{c_{03}}$ is in the kernel, and $e_{c_{21}}-e_{c_{03}}$ is not.

Each run takes seconds. Evidence is exact mod $p$. By rank specialization the tangent dimension in characteristic zero is
at most the value mod $p$, and the lower bounds are evident.

What it shows:
- Near the known moving families the P4 variety has nothing else.
- Orbits are isolated at fixed constants, which is consistent with algebraicity.
- Sporadic rigid components exist, defined over fields of high degree (X151's arc, degree 21), and censuses miss them.

What it does not show: anything about components away from known points. The helical family and $G\equiv0$ were not
tested.

## Likely failure point

1. **Algebraicity from the three P4 rows** (`e34df4c1`). X153 needed $C_{43}$ in three places. Without it, a component
   of dimension at least 2 at fixed constants cannot be excluded. Periodicity is the obvious new input.
2. **The vacuum slice (Q8).** It has been open since round 3 across about ten lanes. A complete P4 list contains it.
3. **The transported branch** (`fec04cd5` and `f1667625` are open). It has infinitely many closed families (X165).

A complete classification within 4 h is unlikely. A theorem on the particular branch with closure, or a decision on
`e34df4c1`, is plausible, and so is a correct stratified list.

## Recommendation

**Launch.** The user wants it. The structural question is the natural next step after X153 and X151, and the family
list is what M278 needs for its closure question (`b99627ae`).

On the round's aim and where a counterexample could live: the lane does not reduce where an exact counterexample could
live, since fillings are already settled by `QS.PressureRigidity`. Its value is structural: the third-order moduli, and
with M278 the sharp order of closed-axis rigidity, which is P5 or P6.

What the brief changed against the problem as given, and why:
1. "Third order" is defined as P4 of `b29712d1`. The open equivalence with "QS through $r^3$" (`1728231a`) is named, so
   the lane can say which notion it classifies.
2. The transported branch and the degenerate strata are made explicit, so the result has a stated scope.
3. The brief says that five real families with closed or open members are already known, not one.
4. It specifies a hand-off file to M278, first version within the hour.
5. It notes that completeness cannot rest on censuses (X151's arc).
