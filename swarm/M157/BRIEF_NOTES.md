# M157 brief notes (brief writer, 7 Dec)

**Outcome: no brief.** The first test answers the question. The pole table [58f63063] does not miss $S=4$. A
cancelling Frenet quadrupole cannot hide a pole at any $m$, so the list of pole types and its limits is complete at
$m\le1/2$. Everything here is internally checked (my scripts, one engine borrowed from M155's referee). A short
independent check settles it before the close (see the recommendation below).

## Closest earlier work

- **X73** (`swarm/X73/curvature_ends.md`): the pole table. At $m=q=1/2$, "the highest $\mathcal C_3,W_{11}$
  coefficients give $T\omega_F=10S-40$, $z_0(29T+16S-64)=0$".
- **M137** (`swarm/M137/a_proof.md`, `a_U1.txt`; ACCEPTED; its referee swept 506 strata): the same table by faces.
  - Families U, U1, U2, B, B2.
  - U1 vertex $(1/2,1/2)$: W11 face $-64X^2+4Z^2+29$.
  - U2 and B2 are entered only where U1 or B survive on a cancellation locus.
- **X88** (`swarm/X88/raw.py`, ACCEPTED): sections the raw rows at $K=1$, with $Q_j=t\,c_{[j]}$ and
  $\bar Q_j=d_{[j]}/t$. It solves C3 for $A$ (pivot $16cd/t$) and W11 for $D\eta$ (pivot $32cd$). M146's row files
  export this field, so M146's `D_e` is W11 divided by $32cd$.
- **M155** (rows 1-2, ACCEPTED) and its referee (`swarm/M155/REVIEW.md`, Important 2, open question 1,
  `review/w11_leading.txt`): found the factor $(2X_0-W_0)(2X_0+W_0)$ in the lowest coefficient of the residual
  $D_e$ (cleared by $c^2d^2t^2$). From that it concluded that X73 and M137 "omit" the factor $S-4$.

## What is new (first test, `brief/`)

1. **The factor $S-4$ is X88's pivot, not a factor of W11.**
   - The identity: $32\,D_e=c\,d\,t\,W_{11}$ modulo the C3 residual $D_u$, exactly, on $tcd\ne0$.
   - Here $W_{11}$ is the raw row (`res_L45.json`, sectioned by X88) in twisted jets, with no division by $c$ or $d$.
   - Proof of the identity: solve $D_u=0$ for $E_2$ (coefficient $ct/2$) and substitute. The difference becomes 0.
   - Files: `brief/de_identity_subst.py`, `.txt`.
   - So the lowest coefficient of $D_e$ is $c_0d_0/32$ times that of W11, and $4c_0d_0=4X_0^2-W_0^2$.
2. **The raw W11 at a type-(iii) pole** (M155's chart $t=p^2$, $x,\ell,w\sim p^{-1}$, evaluated in the M155
   referee's engine).
   - Lowest coefficient at $p^{-3}$, after the $D_a$ and C3 leading relations ($M_0=-2X_0$,
     $\omega_F=10W_0^2-40X_0^2$): $-2X_0^2W_0(64X_0^2-16W_0^2-29)=2X_0^4W_0(29T+16S-64)$. This is X73's equation
     exactly, with no factor $S-4$.
   - At $S=4$ it equals $\pm116X_0^3\ne0$. So at $S=4$ the lowest-order equations do **not** all hold: W11 fails.
   - The branch $(T,\omega_F)=(-154,0)$ exists only for M155's twelve residuals, where W11 enters only through
     $D_e$.
   - Files: `brief/w11_raw_iii.py`, `.txt`. The same file reproduces the referee's $D_e$ factorization.
3. **Slices of M137's U1 edge $q=m$ with a cancelling quadrupole** ($c_0=0$ or $d_0=0$; `brief/u1_slices.py`,
   `.txt`).
   - Residuals: the lowest coefficients of raw W11, raw C3, $D_a$ and the eight M146 rows. The rows are free of
     $c^{-1},d^{-1}$; the nominal orders are taken at generic data, and symbolic tails were checked absent.
   - Hypotheses $\delta X_0\ne0$. Each case is decided in Singular.

   | $m$ | all residuals | without W11 |
   |---|---|---|
   | $1/2$ | unit ideal | $\ell_0=-2x_0$, $\omega_F=0$, $154x_0^2+1=0$ (the referee's branch) |
   | $1/3$, $1/4$, $2/5$ | unit ideal | unit ideal |

   So small quadrupoles at $m<1/2$ die at the leading order. This is slices only; the general $m$ is M137's edge
   face $5m^2+8m+2$.
4. **Why no pole can hide behind a cancelling quadrupole, at any $m$.**
   - M137's face lemma (`swarm/M137/b_proof.md`, Setting) needs only rows that are polynomial in the chart functions
     at exact orders. Corrections tend to 0.
   - The rows are polynomial in the quadrupole jets (point 1) and so in $x,\ell,z,k^{\pm1/2}$. A vanishing leading
     coefficient of $Q$ or $\bar Q$ therefore never makes an exclusion false. It can only make a face vanish
     identically, i.e. leave a survivor.
   - M137 strips only factors that divide a guard, i.e. monomials in $X,Z$ for U1 (`strip_nonzero`). So the
     cancellation factors $(2Xm+X\pm Zm)$ are never dropped.
   - U1's surviving strata (`a_U1.txt`) are $m=1/2$ with $q<0$, $q=0$ or $q=1/2$, and $q=m>1/2$. Only the last
     carries the cancellation factor, and it is where U2 runs and excludes it.
   - B's survivors are the strata of types (i) and (ii). B2 is entered at $q=d>1/2$. Inside the other survivors the
     stated limits are consequences of the faces, so a cancellation there cannot put a place outside the table.
   - At $m\le1/2$:
     - $q\ne m$: no cancellation is possible. The leading coefficients are $\tfrac12(1+\tfrac1{2m})X$ or $\pm Z/4$.
     - $0<m<1/2$, $q=m$: the W11 face is $5m^2+8m+2\ne0$.
     - $(1/2,1/2)$: the survivors are $57904X^2+3711=14476Z^2+119795=0$, which is off $Z^2=16X^2$.
     - The case "a component identically 0" is covered by the same faces.
   - The table's limits are necessary conditions derived from valid faces. So **no pole lies outside the table.**
     Nothing changes for [c398917b] or for (N).

**Where a counterexample could still live.** No new place. Completeness rests, as before, on M137's strata decisions
(exact Gröbner bases, ACCEPTED) and on the row source `res_L45.json` (two referees). Neither is yet in certificate
form; that is M155-c.

## Likely failure point

None for the decision. The only weak spot is the evidence level: my checks are internal, and point 2 uses the M155
referee's engine, though not its residual set.

## Recommendation

- **Do not launch a 3 h lane.** The question is answered.
- **To settle it before the close: one short independent check**, a referee or a checking agent Q3: Opus xhigh,
  cores 0-11, 2 GB, about 30 min, no cluster. Its task:
  - re-derive, in its own code, the lowest coefficient of the raw W11 at type (iii) (directly from `res_L45.json`,
    not via M155's engine), and $32D_e\equiv cdtW_{11}\pmod{D_u}$;
  - grade point 4 (the face lemma on cancellation loci; where U2/B2 are needed);
  - give the merge texts below.
- **For the merge** (M155 REVIEW's proposed note on [58f63063], and commit 3ae86eb's "[58f63063] misses $S=4$"):
  - The note should read:

    > Note (M157 brief notes; checked by <referee>): M155's referee found a factor $S-4$ in the lowest coefficient
    > of M155's residual $D_e$ at a type-(iii) pole. It is X88's pivot: $32D_e=c\,d\,t\,W_{11}$ modulo the C3
    > residual, so the factor is in $D_e$, not in the row W11. The raw W11 has lowest coefficient
    > $2X_0^4W_0(29T+16S-64)$, which is X73's equation; at $S=4$ it equals $\pm116X_0^3\ne0$. So $S=4$ is excluded at
    > the lowest order, as X73 and M137 state. A cancelling Frenet quadrupole never invalidates a face, because the
    > rows are polynomial in the quadrupole jets. For unbounded $x$, a cancellation survives the faces only at
    > $q=m>1/2$ (M137's U2), so the table is complete at $m\le1/2$. Files: `swarm/M157/brief/`.

  - M155 REVIEW's Important 2 and open question 1 are answered. The note "X73 and M137 do not list" should not be
    merged.
- **For M155-c** (certifying the pole table, R18): this is the form the argument needs.
  - Residuals should be the division-free raw rows (C3, W11, W12, W21, H03, H04 in twisted jets), not M146's solved
    $D_u,D_e$. Those lose the leading equation wherever $c_0d_0=0$, and that is exactly where U2 and B2 live.
  - A face clause: the top coefficient of a polynomial residual at exact orders, with corrections tending to 0.
  - M137's strata as charts with symbolic exponents, decided with stored cofactors.
  - Cancellation loci are the only entries to the U2/B2 charts.
- **How this serves the round's aim.** It removes a reported gap in a hand input of (N) and replaces it with a
  one-line reason (polynomial rows, pivot $32cd$). It also gives M155-c its design rule.

First test: 4 runs, about 25 min wall time in all, cores 0-11, under 1 GB. An exact Gröbner version of the identity
(`std` of $(D_u,\text{torus})$, then `reduce`) was stopped by me after 8 min, unfinished; the substitution proof
replaced it.
