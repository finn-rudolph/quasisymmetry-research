# Review of M157's first test (brief writer, no brief): is the pole table [58f63063] complete?

Referee: Claude Opus 5.5, 7 Dec 2026, cores 0-11. I reran the brief writer's three scripts. They reproduce
byte for byte: `w11_raw_iii.py` 1.0 s, `de_identity_subst.py` 0.7 s, `u1_slices.py` 8.0 s. The committed
`u1_slices.txt` has one extra trailing line, "[exited with code 0]".

I also redid points 1-3 in my own code (`review/`). That code is independent of M155's referee's engine and its
`twisted_rows.json`, and of X88's `raw.py`.
- **My own section.** I derived the section of X73's frame rows by hand from `export_L5.py`'s rule (below).
- **My own chart engine.** It has formal jets and does exact Laurent arithmetic with no truncation. It runs
  directly on `res_L45.json`, X64's `C3.txt`, and M146's `field.txt` / `rows_jet.txt`.

**Summary.** The brief writer is right. The factor $S-4$ that M155's referee found comes from X88's pivot $32cd$
inside M146's $D_e$. It is not in the row $W_{11}$. The raw $W_{11}$ excludes $S=4$ at the lowest order, as X73 and
M137 state. Small Frenet quadrupoles at $m\le1/2$ are covered by M137's U1 faces.
- M155 REVIEW's proposed note on [58f63063], its Important 2 and its open question 1 should be **withdrawn**.
- M155 REVIEW's error 1 stays, but only as a statement about M155's own residual set.

## The section I used (derived from `swarm/X73/brief/export_L5.py`)

`export_L5.py` declares $u_0=1/K$ and $\bar u_0=1/\bar K$ (`INV_PAIRS`), with the rules $DK=g-2\bar KQ$,
$D\bar K=\bar g-2K\bar Q$ and $Dg=h_FK-2\bar gQ$. Take the section $K=1$ with $k=K\bar K=1/t$, $a=g/K$,
$b=\bar g/\bar K=a+\delta t$, $c=Q\bar K/K$ and $d=\bar QK/\bar K$. Then:
- $D t=t(2(c+d-a)-\delta t)$, $Dc=c(u+\sigma)$ and $Da=h_F-a^2-2\delta tc$, with $\sigma=\delta t+2(c-d)$;
- $Q_j\mapsto t\,c_{[j]}$ and $\bar Q_j\mapsto d_{[j]}/t$, where $c_{[j+1]}=Dc_{[j]}-\sigma c_{[j]}$ and
  $d_{[j+1]}=Dd_{[j]}+\sigma d_{[j]}$;
- $K_0=u_0=1$, $\bar K_0=1/t$, $\bar u_0=t$, $g_0=a$, $\bar g_0=(a+\delta t)/t$, and $I=1$ (the $W$ rows).

This is X88's section and M155's clause T, re-derived by hand.

**Chart (type (iii)).** $t=p^2$, $x=X/p$, $c=G/p$, $d=H/p$, where $X,G,H$ are formal functions whose Euler
derivatives $\theta^jX$ etc. are independent symbols. Then $\ell=2(X-G-H)/p$, $w=(G-H)/p$ and $D(p)=-\ell p/2$.
- Every quantity is exactly $p^{-s}\cdot$(polynomial in $p$, the jets and the constants).
- A coefficient that vanishes identically with the jets as symbols vanishes for every Puiseux tail in
  $\mathbb C[[p^{1/N}]]$, not only for integral tails. The brief writer's charts used integral tails only.

## Verdicts

### 1. The raw $W_{11}$ at a type-(iii) pole: ACCEPTED

**Statement.** In M155's type-(iii) chart ($t=p^2$; $x,\ell,w=O(p^{-1})$; $X_0\ne0$), the raw row $W_{11}$ is
`L4_W11`$/i$ cleared by $t$, with no division by $c$ or $d$.
- Its lowest coefficient sits at $p^{-3}$:
  $-\tfrac12W_0(24X_0^4-28X_0^3M_0+\dots-10M_0^2)$, the brief writer's polynomial exactly.
- At $M_0=-2X_0$ (from $D_a$; the C3 relation is not needed) it equals
  $-2X_0^2W_0(64X_0^2-16W_0^2-29)=2X_0^4W_0(29T+16S-64)$. This is X73's $z_0(29T+16S-64)=0$
  (`curvature_ends.md` l. 77) and M137's U1 vertex face $-64X^2+4Z^2+29$.
- At $S=4$ ($W_0=\pm2X_0$) it equals $\pm116X_0^3\ne0$.

**Evidence (mine).** `review/w11_iii_own.py` → `review/w11_iii_own.txt` (0.3 s).
- No coefficient below $p^{-3}$ exists, even with formal jets. So the equation holds for every Puiseux tail.
- C3's lowest coefficient (at $p^{-2}$ after clearing) gives $\omega_F=10W_0^2-40X_0^2$, and $D_a$ gives
  $X_0(2X_0+M_0)$. Both agree with the brief writer and with M155's referee.

**Scope.** Complex data, all constants, $\delta X_0\ne0$.

### 2. $32D_e=c\,d\,t\,W_{11}$ modulo the C3 residual, and the origin of the factor: ACCEPTED

**Statement.** On $tcd\ne0$, on $\eta=(r_2-s_2)/2$:
$32cd\,[(r_3-ur_2-s_3+vs_2)/2-D_e]=W_{11}$ modulo $D_u=(r_2+s_2)/2-A$. In M155's cleared form this is
$32\,D_e=cdt\,W_{11}\pmod{D_u}$. Moreover $(r_2+s_2)/2-A=t\,c^{-1}d^{-1}\,C_3/16$ exactly. So M155's cleared
$D_u$ is $t^2C_3/16$ and carries no pivot.

**Evidence (mine).** `review/identity_own.py` → `review/identity_own.txt`.
- My own section of `L4_W11` (108 terms) has pivots $16cd$ and $-16cd$ in $r_3$ and $s_3$.
- After $r_2=A+\eta$, $s_2=A-\eta$ the difference is 0. Without imposing $D_u$ it is not 0 (138 terms).
- The $D_u$ identity is checked by the same substitution.

This is the jet form. The twisted form follows by clause T (ACCEPTED). The brief writer's twisted check
reproduces.

**It explains M155's referee's factor.** In my engine (`review/branch_own.py` → `review/branch_own.txt`):
- M146's cleared $D_e$ has lowest coefficient
  $-\tfrac1{64}X_0^2W_0(2X_0-W_0)(2X_0+W_0)(64X_0^2-16W_0^2-29)$ at the leading relations. This is exactly
  `swarm/M155/review/w11_leading.txt`.
- $D_{e,\rm low}-c_0d_0W_{11,\rm low}/32$ vanishes at the leading relations, and $D_{u,\rm low}=0$ there.
- With $c_0d_0=(4X_0^2-W_0^2)/4$ at $M_0=-2X_0$, the factor $(2X_0-W_0)(2X_0+W_0)$ is the pivot $c_0d_0$.

So among M146's twelve residuals only $D_e$ loses information at $c_0d_0=0$. $R_0..R_7$ are the raw rows in jet
form, and $D_u$, $D_v$ are $C_3$ rescaled.

### 3. The branch $(T,\omega_F)=(-154,0)$ survives only without the raw $W_{11}$: ACCEPTED

**Statement.** These are the lowest-order equations at type (iii), with $\delta X_0\ne0$ and all constants free.
- **M146's twelve residuals** (M155's set) leave X73's three residues and the branch $W_0=\pm2X_0$, $M_0=-2X_0$,
  $\omega_F=0$, $154X_0^2+1=0$.
- **Adding the raw $W_{11}$** removes the branch. The generic eliminant is then X73's table exactly:
  $W_0(8\omega_F+145)$, $W_0(57904X_0^2+3711)$, and at $W_0=0$ the two $S=0$ residues.
- **The raw frame rows instead of M146's** (C3, $D_a$, `L4_H03`, `L5_*` from `res_L45.json`) give the same
  pattern: the branch survives without $W_{11}$ and is removed with it.

**Evidence (mine).** `review/branch_own.txt`: Singular, exact over $\mathbb Q$, 0.1 s per system, 22 s in all.

| Set | generic $W_0$ | $W_0=2X_0$ | $W_0=-2X_0$ |
|---|---|---|---|
| twelve | three residues + branch | $\omega_F=0$, $154X_0^2+1$ | same |
| twelve + $W_{11}$ | X73's three residues | unit | unit |
| M146 $R_0..R_7$, C3, $D_a$ | 1-dim family | branch | branch |
| raw rows, no $W_{11}$ | 1-dim family | branch | branch |
| raw rows + $W_{11}$ | X73's three residues | unit | unit |

### 4. Small Frenet quadrupoles at $m\le1/2$ are covered (BRIEF_NOTES point 4): ACCEPTED

**Statement.** Take a place over $k=\infty$ with $x$ unbounded, $x\sim Xk^m$ and $0<m\le1/2$. Whether or not a
Frenet quadrupole's leading coefficient cancels (or the quadrupole vanishes identically), the place satisfies
M137's U/U1/U10 conclusions: $m=1/2$ and one of the three listed $(T,S,\omega_F)$ rows. No place at $m\le1/2$ has
a cancelling quadrupole.

**The argument, checked step by step.**
- **(a) Rows without division.** M137's faces come from rows that are polynomials in $k^{\pm1/2}$, the monomials
  and their inverses, $\xi,\lambda,\zeta$, the corrections and the constants:
  - `b_proof.md`, Setting;
  - `engine.py` docstring: $Q^F=(a-\ell/2-i\tau)/2$, $Q_{j+1}=(D+2i\tau)Q_j$, $u=\bar u=k^{-1/2}$;
  - `a_fam.py` `build_U1`.

  No division by a quadrupole occurs. The face lemma needs exact orders only of $x,\ell,z$. So a cancellation
  $Z=\pm(2m+1)X/m$ is just a point of the stratum's parameter space, and every face stays a valid necessary
  condition there.
- **(b) No cancellation factor is stripped.** U1's guards are $[X,Z]$ (`a_fam.py` l. 134). `strip_nonzero`
  (`b_cert.py` l. 63) removes only irreducible factors that divide a guard. So no cancellation factor is ever
  removed.
- **(c) U1 decisions at $m\le1/2$** (`a_U1.txt`):
  - every stratum is excluded except $m=1/2$ with $q<0$, $q=0$ or $q=1/2$;
  - on the edge $q=m$, $0<m<1/2$, the W11 face is the constant $5m^2+8m+2$ (l. 100), which has no root
    $m>0$;
  - at $(1/2,1/2)$ the basis is $57904X^2+3711$, $14476Z^2+119795$ (l. 215). There
    $Z^2/X^2=479180/3711\ne16$, so it is off the cancellation locus. Consistent with verdict 1: the W11 face is 29
    at $Z^2=16X^2$.
- **(d) No cancellation at the other survivors.** For $q<m$ the quadrupole is $\sim\tfrac12(1+\tfrac1{2m})Xk^m$.
  For $q>m$ it is $\sim\pm\tfrac Z4k^q$. For U10 it is $\sim\tfrac12(1+\tfrac1{2m})Xk^m$. None can vanish.
- **(e) Where U2 is needed.** Cancellation loci on which all faces vanish identically occur only on $q=m>1/2$
  (`a_U1.txt` l. 94, 139, 148 and the vertices). That is exactly where M137 runs U2.

**Scope.** All complex constants, every rational $(m,q)$ with $0<m\le1/2$, including $z\equiv0$. The conclusion
holds as accurately as M137's strata decisions, which are exact Gröbner bases, ACCEPTED, and re-decided by M137's
referee in a third engine.

**What a full proof (certificate level) would still need.** Nothing new mathematically. For "machine-checked" it
needs M155-c:
- M137's U/U1/U10 strata as charts with symbolic exponents, decided with stored cofactors;
- the face lemma as a checked clause, including "every row is a polynomial in the chart functions";
- division-free raw rows as residuals.

The brief writer's design rule for M155-c is right, with one correction: only $D_e$ loses its leading equation at
$c_0d_0=0$, not $D_u$ (verdict 2).

**BRIEF_NOTES point 3** (the slices $m=1/3,1/4,2/5$, and $1/2$): **CLAIM**.
- They reproduce. They are slices, in charts with integral tails only.
- They are consistent with point 4, and point 4 makes them unnecessary.

## Errors and overstatements

1. **BRIEF_NOTES point 4**, "The rows are polynomial in the quadrupole jets (point 1)". The reason is not point 1
   (the $D_e$ identity). It is that `res_L45.json` and C3 are polynomials in $Q_j,\bar Q_j$, and that M137's
   section writes $Q_j$ polynomially in $x,\ell,z,k^{\pm1/2}$. The conclusion is unaffected.
2. **BRIEF_NOTES, "For M155-c"**: "Those [$D_u,D_e$] lose the leading equation wherever $c_0d_0=0$". This holds
   for $D_e$ only. $D_u=t^2C_3/16$ exactly.
3. **BRIEF_NOTES' proposed merge note**:
   - "So $S=4$ is excluded at the lowest order, as X73 and M137 state": X73 and M137 do not mention $S=4$. Their
     $W_{11}$ faces exclude it.
   - "the table is complete at $m\le1/2$": the table is complete at every $m$ (M137's U2 for $q=m>1/2$). The note
     should say what is new: no cancellation survives at $m\le1/2$.
   - The corrected text is below.
4. **M155 REVIEW**, to be withdrawn or corrected:
   - **l. 22 (summary)**: "X73's and M137's derivations of [58f63063] omit the factor of $W_{11}$ that produces it".
     Withdraw. The factor is in M146's $D_e$, not in $W_{11}$.
   - **Error 1 (l. 255-263)** stays as a correction of M155's `result.md`, which speaks of its own leading
     equations. "The last family is not in X73's table" should read: "it is not in X73's table because the raw
     $W_{11}$, whose lowest coefficient is $\pm116X_0^3$ there, excludes it; with $W_{11}$ only through $D_e$ the
     leading equations miss this".
   - **Relation to the graph, the note on [58f63063] (l. 305-310)**: do not merge.
   - **Open question 1 (l. 316-324)**: answered by verdict 4. Close it.
   - **Important 2 (l. 369-375)**: withdraw.
   - **What it answers**, "Open question 1 shows it deserves a certificate": the certificate (open question 2,
     M155-c) is still worth doing, but no longer because of a gap.

## Relation to the graph

- **[58f63063]** is unchanged, and nothing contradicts it. The note proposed in M155 REVIEW must not be merged.
- If the merge wants a record (useful for M155-c and for readers of commit 3ae86eb), the proposed note is:

  > Note (M157 first test; refereed `swarm/M157/REVIEW.md`, ACCEPTED): the type-(iii) residue list is complete; no
  > branch $S=4$. With M146's solved residuals the lowest-order equations at a type-(iii) pole also admit
  > $W_0=\pm2X_0$ ($S=4$, one Frenet quadrupole without pole, $T=-154$, $\omega_F=0$; M155 REVIEW). That is because
  > $32D_e=c\,d\,t\,W_{11}$ modulo the C3 residual, so $D_e$ carries X88's pivot $c_0d_0$. The raw $W_{11}$ has
  > lowest coefficient $2X_0^4W_0(29T+16S-64)$ at $\ell/x\to-2$ (X73's equation; M137's U1 vertex face), equal to
  > $\pm116X_0^3\ne0$ at $S=4$. With formal jets no lower coefficient exists, so this holds for every Puiseux tail.
  > A cancelling Frenet quadrupole never invalidates one of M137's faces: the rows on the symmetric Frenet section
  > are polynomials in $x,\ell,z,k^{\pm1/2}$ (no division by a quadrupole), and the guards strip only $X,Z$. At
  > $m\le1/2$ no U1/U10 survivor lies on a cancellation locus (edge $q=m<1/2$: W11 face $5m^2+8m+2$; vertex
  > $(1/2,1/2)$: off $Z^2=16X^2$). Cancellations survive the faces only at $q=m>1/2$, where M137's U2 excludes
  > them. Files: `swarm/M157/BRIEF_NOTES.md`, `swarm/M157/brief/`, `swarm/M157/review/`.

- **[c398917b]**: M155's evidence line (M155 REVIEW) is unaffected. Its type-(iii) certificates close every place,
  $S=4$ included.

## What it answers

- **The question.** The question of M157 (= M155-b) was whether [58f63063] misses $S=4$, and whether it covers
  small quadrupoles at $m\le1/2$.
  - It does not miss $S=4$.
  - It covers small quadrupoles at $m\le1/2$.

  Both answers rest on ACCEPTED inputs (X88's section and pivots, M146's field, M137's strata decisions) plus the
  two identities checked here. No 3 h lane is needed.
- **The premise.** It was a reasonable worry, but it came from reading the solved residual $D_e$ as if it were the
  row $W_{11}$.

## Tools and techniques

- **Formal-jet chart engine** (`review/fj.py`, about 200 lines). With $t=p^e$ and the chart functions as formal
  functions (jets as symbols), every row at a pole chart is an exact Laurent polynomial in $p$. No truncation is
  needed.
  - It shows at once whether lower coefficients vanish only for integral tails or for all Puiseux tails.
  - It is a cheap second engine for M155-c's leading equations. Here: all 22 rows in 21 s.
- **The lesson for M155-c.** Take leading equations from division-free rows. A solved residual (here $D_e$)
  multiplies the leading coefficient by its pivot, and that pivot creates spurious branches exactly on the
  cancellation loci.

## Important

1. **Withdraw M155 REVIEW's Important 2, open question 1, its proposed note on [58f63063], and l. 22's
   attribution.** [58f63063] has no gap at $S=4$ or at small quadrupoles with $m\le1/2$. Correct M155 REVIEW's error
   1 as in "Errors and overstatements" 4. Commit 3ae86eb's message ("[58f63063] misses S = 4") is superseded.
2. M155-c should use the raw rows (or $D_u$, which is $C_3$) for leading equations, and never $D_e$.

## Reproduction (from the repository root; cores 0-11)

| What | Command | Time | Transcript |
|---|---|---|---|
| brief writer's $W_{11}$ at type (iii) | `swarm/sw run M157 swarm/M157/brief/w11_raw_iii.py` | 1.0 s | identical to `brief/w11_raw_iii.txt` |
| brief writer's identity | `swarm/sw run M157 swarm/M157/brief/de_identity_subst.py` | 0.7 s | identical |
| brief writer's slices | `swarm/sw run M157 swarm/M157/brief/u1_slices.py` | 8.0 s | identical (up to the trailing exit line) |
| my $W_{11}$, C3, $D_a$ at type (iii), formal jets | `swarm/sw run M157 swarm/M157/review/w11_iii_own.py` | 0.3 s | `review/w11_iii_own.txt` |
| my identity, jet form, and $D_u=t^2C_3/16$ | `swarm/sw run M157 swarm/M157/review/identity_own.py` | 0.3 s | `review/identity_own.txt` |
| my 22 residuals at type (iii); $D_e$ against the pivot; the branch (Singular) | `swarm/sw run M157 swarm/M157/review/branch_own.py` | 22 s | `review/branch_own.txt` |

Engine: `review/fj.py` (imported by all three). Python-flint is used only for polynomial arithmetic, and Singular
through `qslib.singular.run` (fail-closed).
