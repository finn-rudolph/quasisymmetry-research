# M160: fewest rows (S3-3; absorbs M145-a)

Round 18's aim (`rounds/R18/aim.md`): a more conceptual proof of (N) [2f15dd88] with less casework. S3's route 3
(`rounds/R18/strategy/strategy.tex`, Sec. 3.2 item 3 and follow-up S3-3): the system is heavily overdetermined, so
few rows should do the work. This lane finds out how few, node by node, and states (T) with them.

## The rows

Fix complex profile constants and $w_0\ne0$ ($\delta=1$ by the dilation). On X88's chart the field $D$ is solved
from C3 $=W_{11}=0$, so C3 and $W_{11}$ hold identically. The **eight fixed-profile rows** are
$6H_{03}, W_{12}/i, W_{21}/i, H_{04}, H_{13}, H_{22}, H_{31}, H_{40}$. X89 numbers its 24 generators $3i+j$: output $i$
in that order, derivative order $j=0,1,2$ (`swarm/X89/proof.md` §1). In the naming of `statements/N_periodic.md`
these rows are $R_0,\dots,R_7$.

- **The genuine rows** (M145 (H′) [9229f3d5]): $H_{03}, W_{12}, W_{21}, H_{22}$, 12 generators (rows 0-8 and 15-17).
- **S3's "6H03, W12, W21"**: rows 0-8, 9 generators. This is the genuine set *without* $H_{22}$, so it is fewer than
  the genuine rows. S3's route 3 writes "the genuine rows (C3, W11 in $D$; 6H03, W12, W21, H22) or fewer". Its
  first test, "9 equations instead of 24", is this set.

## The problem

1. **$N=0$ with fewer rows.** Take [866bc8b6] exactly as posed: every complex profile, no exceptional set,
   characteristic 0. Does it hold with
   - (a) the 9 generators (rows 0-8), and
   - (b) the 12 generators of the genuine rows?

   (a) implies (b). (b) answers [6bf976cc](b). [6bf976cc](a), the degree bound (V), is no longer used by (N); drop
   it.
2. **Rows per node.** For each node of the minimal route of (N) (S3's Fig. 1), record which rows it uses and to what
   derivative order, with file and line or certificate input. Then say whether the node holds
   - with the genuine rows,
   - with rows 0-8.

   The nodes, in order:
   - (I) and (III) of [bd5c8b3e];
   - the velocity boundary [beca9ab9];
   - dominance [5d4db2d5] (X78's proof or M148's);
   - $N=0$;
   - the surface leaves of [0e11e0c0];
   - the curve leaves: [c398917b], the pole table [58f63063], constant curvature [90f798f4];
   - $Q\equiv0$ [8af2d63b];
   - the inputs (C1)-(C6) of M147's top layer [f27f23fa].
3. **(T) with the fewest rows.** State (T) at $h_F\ne0$ [a282cf5c] with the smallest row set the table supports.
   If no smaller set works for all of (T), state its threefold half with fewer rows.

## What is known

- **Genuine rows suffice on an invariant $S$.** By (H′)'s corollary, on an irreducible $D$-invariant $S$ the eight
  rows vanish in $\mathbb C(S)$ iff the four genuine rows do. The reason is the relations (16)
  (`swarm/M145/hierarchy.md` §5). Modulo the rows of level $\le4$, C3$'$ and $W_{11}'$:
  $$H_{13}=\tfrac1{3\bar K}\big(2KH_{22}+\tfrac i2(W_{12}'+4QW_{21})\big),\qquad
  H_{04}=\tfrac1{4\bar K}\big(KH_{13}+iQW_{12}\big),$$
  and $\sigma$ gives $H_{31}, H_{40}$.
  - So for the genuine set the question is not truth. It is which certificates can be rerun or restated with the
    genuine rows. The existing certificates use all eight file rows, and reusing them needs identity (16) at
    degree 3 on the files (M145 REVIEW, Errors 2).
  - What the genuine set saves: the genuine rows need no quintupole $c_5^*$ (17). The certified input shrinks from
    8 $\sigma$-classes (8812 terms) to 5 (3795).
  - On an $S$ where rows 0-8 vanish, all five $H_{4-a,a}$ are multiples of $H_{22}$:
    $R_4=\frac{H_{22}}{6K^2\bar K^2}F_1^4$ (Lemma K).
- **$h_{FFFF}$ (a reading of the files by this brief).** Rows 0-8 contain no $h_{FFFF}$, and $W_{12}, W_{21}$ no
  $h_{FFF}$. In $H_{22}$ (order 0), $h_{FFFF}$ occurs in exactly one term, $-h_{FFFF}/(4t^2)$; compare
  $6H_{03}=\cdots-h_{FFF}$. So
  - $H_{22}=0$ says that a rational function $\Xi_5$ equals $h_{FFFF}$: the level-5 analogue of $\Xi_4=h_{FFF}$;
  - rows 0-8 are exactly the $h_{FFFF}$-free rows;
  - $N=0$ with rows 0-8 is $N=0$ uniformly in $h_{FFFF}$, without using that $\Xi_5$ is a first integral.

  Relation to X73's $\Phi=(\Xi_4,M,L)$ [d5aef20e]: not checked.
- **X89's proof** (`swarm/X89/proof.md`, `verify.py`; reruns in about a minute).
  - §1: five lifted boundary syzygies, `lifts.json`. Lift 4 uses rows 9, 10, 16; the others use only rows 0-8.
  - §2: closed fibre of length 42, by integer minors (`state_ranks.py`, `state_minors.json`) and local lengths.
  - §3: four-jets at $p_u, p_v$ (`branch_rank.py`, an echelon over $\mathbb Q(t,c,d,\text{profiles})$).
  - §4-5: the point $q$, from rows 0, 3, 6 (pivots) and 1, 2, 4, 7 (`radial.py`, `collision_certificate.py`,
    `axis_layer.py`).
  - Lift search and selection: `find_lifts.py`, `choose_lifts.py`.
- **Rows used, as far as known.**
  - (I): the $\eta^2$ coefficient of $6H_{03}$.
  - (III): level $\le4$ only (C3, $W_{11}$, $H_{03}$; `swarm/X88/surface.md`).
  - [beca9ab9]: checked for all 24 forms and for the 8 order-0 forms (X88 `boundary.py`).
  - M148's dominance: $R_0, R_1, R_3, R_5$ ($H_{03}, W_{12}, H_{04}, H_{22}$). Its boundary type $(0{:}1{:}-1)$ is
    excluded by a leading-form identity of $R_3, R_5$ (`swarm/M148/lane/result.md`).
  - X78's dominance: `swarm/X78/proj6_surfaces.md`, "the original rows through level five"; to be audited.
  - The curve certificates (`swarm/M152/cert/*.json`, `swarm/M155/cert/*.json`) list all eight rows as input.
- **First test** (this brief; `swarm/M160/brief/`, transcript `first_test.txt`). X89's own scripts were run with
  the row set as a parameter. Everything is mod 32003 except the symbolic echelon, so it is screening, CLAIM level.
  The 24-row control reproduces X89's and X88's numbers throughout.

  | | rows 0-8 (9) | genuine (12) | all (24) |
  |---|---|---|---|
  | affine fibre at 2 random points (also at $g=0$, $g=k=0$, $h_F=0$, for 9) | empty | empty | empty |
  | projective, random point (cover) | $4n+56$ | $4n+54$ | $4n+54$ |
  | velocity boundary at $G\ne0$ / $G=0$ | $4n+28$ / $4n+32$ | $4n+26$ / $4n+30$ | $4n+26$ / $4n+30$ |
  | boundary chart $a=1$ | as for 24 | as for 24 | length 4 |
  | lifts: boundary syzygies, degrees 7-8 | 23 | 37 | 140 (degrees 6-8) |
  | corrected closed fibre $J_0$ at $(3,5)$ | **length 42** | 42 | 42 |
  | local $T_n$ at $p_u, p_v$ ($n=4$) and $q$ ($n=5$) | 17,10,16,17; 9,2,4,6 | same | same |
  | four-jets at $p_u, p_v$, symbolic in positions and profiles | 17,10,16,17 | — | 17,10,16,17 |

  - Rows 0-8 with X89's four lifts that avoid rows 9-23 give length 46. New lifts are needed.
  - The extra boundary length 2 of rows 0-8 is an embedded point at $(a{:}u{:}v{:}w)=(0{:}1{:}-1{:}0)$: multiplicity
    18 against 16 (primary decomposition at $G=7/3$). That is M148's boundary type excluded with $H_{04}, H_{22}$.
  - Smaller sets: with rows 0,1,2,3,4,6,7 the affine fibre is still empty at random points, but $J_0$ has length 46.
    Orders $\le1$ give 52. With $6H_{03}$ and $W_{12}$ only there are no lifts through degree 9, and the jet at
    $p_v$ changes. Rows 0-8 is the smallest set tested on which X89's proof carries over with the same numbers.

## What is wanted, and what we learn

- **Wanted, in this order:**
  1. $N=0$ for rows 0-8 as an exact characteristic-0 certificate in X89's form, with a rerunnable verifier. If
     rows 0-8 fail, do it for the genuine 12.
  2. The table of rows per node for the threefold half: (I), (III), [beca9ab9], dominance.
  3. Then the surface and curve leaves and the top layer's inputs.
  4. The statement of (T) with the fewest rows.

  For every node outside $N=0$, "goes through with rows 0-8" needs an argument or a rerun, not a reading. Where a
  node needs $H_{22}$ (or $H_{04},\dots$), say why. If it might be false there, look for an invariant variety of the
  9-row system.
- **If it works:**
  - The trust base and the certificates of (T) shrink to the genuine rows, or to rows 0-8 for the threefold half
    (no quintupole, no 9000-term rows).
  - (T) reads as a statement in first integrals.
  - Where a counterexample could still live: nowhere new, since (N) is proved. The gain is understanding: which
    level-5 conditions each part of (T) needs. In particular, whether the threefold half needs the first integral
    $\Xi_5$ at all.
- **If it fails:** we learn where $\Xi_5=h_{FFFF}$ (or $c_5$) is essential, i.e. where level 5's third real condition
  does work. The expected place is dominance at the boundary type $(0{:}1{:}-1)$, or the curve and surface leaves at
  $t=0$, where every profile enters. An invariant surface or curve of the 9-row system would be a new object worth
  recording.

## Angle

S3's route 3. Make the row set a parameter of the existing scripts rather than writing new ones. The first test's
`common.py` shows how to reuse X89's modules with the row files in your own `scratch/`.

## Setup

- Lane in the repository; Claude Opus, effort xhigh.
- Cores 8-11 (`swarm/.state/M160.cores`), 2 GB; time limit 2 h from 2026-12-07 16:37 (orchestrator, at launch). The cluster is
  available.
- Running beside you:
  - **M158 (S3-1)** rebuilds the curve and surface ends at $t=0$ as a table of cones from raw rows, and records the
    rows each closing uses. For curve and surface leaves, cite its table where it exists; do not duplicate it. Its
    row names (W30, W31, H3v, H4v of the polarized rows) differ from X89's; give the map.
  - **M159 (S3-2)** works on X89's argument in the radial model and does not change rows. Keep X89's structure, so
    that both changes compose.

## Reading

- `swarm/X89/proof.md` and its scripts (above).
- `swarm/M145/hierarchy.md` §5; `swarm/M145/REVIEW.md` Errors 2 and Open questions 1.
- `rounds/R18/strategy/strategy.tex`: Fig. 1 (the nodes), Sec. 3.2 item 3.
- `swarm/M160/brief/` (`common.py`, `test1.py`, `first_test.txt`).
- Each node's files as the graph entries name them (`swarm/sw facts show <id>`).
