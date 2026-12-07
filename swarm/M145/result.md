# M145 result: the near-axis hierarchy, levels 2–5, written from the PDE, with an aligned checker

**First:** no mismatch found. The statement's level $n$, its constants ($\log|w|$, $h(1,0)=0$, $w_0$), the
complexified jets and the conventions of the row files agree with a derivation from the definitions. Two
wording points, not errors. Level 2 includes $h(1,0)=0$ (that is $R_0=0$), which the brief's target statement
leaves implicit. The "iff" is stated for any harmonic $\chi$ and any profile pair satisfying (D); for a QS germ it
would be vacuous. All thirteen rows (C3 and the twelve of `res_L45.json`) agree symbolically with an engine written from the definitions.
The new structural fact: the genuine rows need **no quintupole**. On a $D$-invariant $S$, (T)'s eight rows reduce
to four, $H_{03},W_{12},W_{21},H_{22}$. The certified input for a formal proof of (T) shrinks from 13 rows
(15 182 terms) to five $\sigma$-classes (3795 terms).

## Results

1. **The text** `hierarchy.md` (247 lines; evidence: internally checked, CLAIM until refereed).
   - **Path.** From the QS germ (items 1–3 of `statements/N_closed_axis.md`) to the rows, in X60's tube-operator
     form, with numbered equations (1)–(17).
   - **Contents.**
     - (D) from $\operatorname{div}B=0$ in $(\chi,F,G)$; $h$'s Taylor coefficients by an explicit recursion (3)
       through order 4; the transport identity (4) with proof.
     - The tube metric and operators (5)–(9); Laplace degree by degree.
     - Lemma B (which $q_j$ enter $F_m,G_m,H_m,W_m$, $h(F,G)_m$, $w(F,G)_m$); level 2 (11); Lemma M (pivot
       $-2n(n-1)i\bar K^2$, every $n$).
     - Theorem (H) (the "iff" of the brief, stated for any harmonic $\chi$ and any profile pair satisfying (D)) and
       its proof.
     - Lemma L (leading part of (4): $\mathcal DS_m=[F_1,R_{m+1}]$ given level $m+1$); Lemma K (the kernel of
       $[F_1,\cdot]$ is $\lambda F_1^d$); Theorem (H′) (genuine rows); the coefficient relations (16) and their
       solved forms.
     - The corollary for (T); the smallest certified input; the hand/machine split; the conventions.
   - **Shared base made explicit.** The base shared with the other engines (level $n$, (D), $w=w_0e^L$, $|B|=1$, the
     parallel frame) is derived in §1–2 from the statement.
2. **The checker** `hierarchy_check.py` (18 s, 0.1 GB; a rewrite of `brief/tube5f.py`). Transcript
   `hierarchy_check.txt`: ALL CHECKS PASS. Every line is tagged with its equation of the text. It builds
   everything before reading the files, prints their sha256, and imports no code, row or multipole of M126, X64
   or X73. Exact, over $\mathbb Q(i)$, Laurent in $K,\bar K$.
   - **(13).** C3 and the twelve rows agree symbolically, and the files are $\sigma$-symmetric.
   - **(4).** The transport identity holds exactly at fibre degrees 0–3 on the engine's own series. This is a joint
     test of (D), Laplace and (7).
   - **(16), new.** The transport identity, written with the **file rows** at degrees 1, 2, 3, is exactly zero. The
     top-row coefficients equal the hand formula. $\Lambda_2=[F_2,R_2]-w_0\omega_GR_2$ is a multiple of C3 alone
     (12 terms). $\Lambda_3$ has 282 terms, linear in C3, C3$'$, $W_{11}$, $W_{11}'$ and $H_{3\cdot}$. This is the
     exact certificate that $H_{12},H_{21},H_{30}$ follow from $H_{03}$, and $H_{04},H_{13},H_{31},H_{40}$ from
     $H_{22},W_{12},W_{21}$, modulo lower rows.
   - **(17), new.** $W_{12},W_{21},H_{22}$ built with $c_5$ left free contain no $c_5$ and equal the files. $c_5$
     enters $H_{13},H_{31}$ (no derivative) and $H_{04},H_{40}$ (with $c_5'$).
   - **Negative controls** (`hierarchy_check_neg.txt`, each exit 1):
     - `hFFGG` changes exactly the five L5_H rows and breaks (4) at degree 3.
     - `laplace` breaks (4) from degree 1, (15), C3 and every row.
     - `area` breaks (4) from degree 2 and every row of levels 4–5.
     - `row` (one monomial added to the file's $H_{13}$) breaks (13), $\sigma$ and (16) at degree 3.
3. **M126 Prop. 7.1 sharpened** (exact, from (16)). $KH_{12}-3\bar KH_{03}+iQW_{11}$ is a multiple of C3, with
   no derivatives of C3 or $w_{11}$.

## What this says about the structure (graded)

- (Proved by hand, given the rows.) One identity, (4), explains every row count. At each level the $W$ rows of
  degree $n-2$ are the only new information besides one $H$ coefficient. This holds because $R_{n-1}$ is forced to
  be $\lambda F_1^{n-1}$ once $S_{n-2}\equiv0$. The genuine rows are C3; $W_{11},H_{03}$; $W_{12},W_{21},H_{22}$:
  $n-2$ new real conditions at level $n$.
- (Exact.) The quintupole never meets a genuine level-5 row. It is pinned by the pure $W_3$ parts and reaches only
  the $H$ rows that are redundant on $D$-invariant sets.
- (Hand, from Lemma B and (12); checked at $n=5$.) $c_n$ enters $R_{n-1}$ only through
  $\mathcal D\langle d_vq_n,d_vF_1\rangle+\langle d_vq_n,d_vG_1\rangle$, i.e. $\mathcal D$ of a pure polynomial plus a
  pure polynomial. So it reaches only the coefficients $\bar Z^{n-1},Z\bar Z^{n-2}$ and their conjugates.
  - For $n\ge5$ the genuine $H$ coefficient can be chosen free of $c_n$ ($H_{22}$ at $n=5$; $H_{23}$ at $n=6$).
  - At $n=4$ all four coefficients of $R_3$ are reachable, so this argument frees no $H$ row from the octupole
    (not checked by machine); at $n=3$, C3 contains $c_3$ through $Q''$.

## What failed, open points

- Nothing failed.
- Lemma B (degree bookkeeping) is proved by hand for $q_j$ as a whole. The machine checks it only for the
  harmonic part $X_n$ (where the multipole first enters).
- The tube formulas (5)–(7) are hand-proved and shared by construction with the engine. They are independently
  implemented in M126's and X73-referee's engines, which agree with the files. No check against an exact
  Cartesian field was rerun here; M126 `test_helical.py` did that through degree 3.
- The corollary for (T) is proved by hand (Lemmas L, K and the identity (16)). It was not rerun on X88's field.

## Unfinished runs, cluster

None.

## Ideas not pursued

- **(T) with four rows.** (T)'s proofs (X88 generators, X84/X86 leaves) could be rerun with $H_{03},W_{12},W_{21},H_{22}$
  and their derivatives in place of the eight rows. They are equivalent on $D$-invariant $S$. The inputs lose
  about 10 000 terms, but fibre-length bounds that use the eight rows through a fixed derivative order (X88 (V))
  may change: a degree count is needed. About 1 h to test on X88 `top.py`.
- A referee could grade [c0286807] and [64f35a61] on `hierarchy.md` + `hierarchy_check.py` (about 1 h: read §1–5,
  rerun, read the negative controls).
- Level 6 with the same checker: raise MAXL to 6 and extend the row symbols of (16). The genuine rows at level 6
  would be $W_{13},W_{22},W_{31}$ and one $H$ coefficient, e.g. $H_{23}$, which needs no $c_6$. That is 4 real
  conditions, $n-2$. This could be compared with X78's level-6 export [195cd454]. An hour or two (q_6, R_5 are
  larger).
