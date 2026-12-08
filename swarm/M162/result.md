# M162 result: the meaning of g and k, and why q sees only (g, k)

Claude Opus 5.5, 7 Dec 2026, 18:09-21:09, cores 4-7. No cluster requests. All computations exact over Q, internally
checked (CLAIM); nothing refereed. Pages: `meaning.md` (item 1, the X89-a page) and `q.md` (item 2).

## Most important

1. **At q the first velocity layer sees only k (at g = 0); the other first-layer constants act by a translation.**
   With $\omega_F=4$, all other constants and the positions $t,c,d$ symbolic, the x-constant parts of the first-$h$ remainders of all 24 rows
   at the boundary point of $q$ are $c_i\,k\,t^{-2}c^{-1}d^{-1}$ ($c_i\in\mathbb Q$) [scope corrected after review (b); the x-parts
   carry $\hat w_{GG}$ only $\propto c_i$, see M162-a]. The constants $\omega_G$, $h_{FG}=h_F\omega_G$,
   $\ell_{GG}$, which (V) allows in that layer, only move the branch point ($\partial_hv_0$, $\partial_he_0$ carry them) and
   drop out of every residual. This extends X89's axis-layer identity ($g=k=0$) and is the brief's "coordinate change
   before the reduction", at the first layer. [`q/axis_k.py`, `q/axis_k.txt`; exact, all positions]
   **Second layer (line form):** through radial depth 6 the first two $h$-layers of the centred residuals
   $\tilde A_i$ contain only $g,k,h_{FGG},\hat w_{GGG}$; the last two only at $z^6h$, affinely, with row coefficients
   $\alpha_i,\beta_i$ that are exactly the $k=0$ nuisance of the minors and explain why $D_{12}$ sees $h_{FGG}$ but not
   $\hat w_{GGG}$ at the $k$-face. Everything else that depth and Z/3 allow is absent; the other constants
   ($h_{FG},\hat w_{GG},\hat w_{FGG},k\hat w_G$) enter at depth 7. [`q/layer2.py`, `q/layer2_*.txt`; exact on three
   lines with $g$ symbolic, identical supports]
2. **Why the norms' faces see only k resp. g (proof modulo computed lowest weights).** With
   $N=\tilde A^2-B^2\,\mathrm{disc}/4$, the face monomials of $\tilde A,B,\mathrm{disc}$ are either at $z^0$
   (profile-free), in $\mathrm{disc}(z,0)$ (velocity boundary: only $g$), in $\tilde A(z,0)$ (first layer: only $k$
   plus $g$-multiples from $z^6$ on, by result 1), or at $z^3$ (only $g$ fits, by radial depth plus a Z/3 symmetry).
   [`q.md` §6]
3. **Negative: the faces are not a coordinate change to a (g,k)-model.** At the $k$-face, $N$ agrees with the model
   through weight 44, but $D_{12}$ differs at weight 39 by $\frac{42213744}{49}h^3z^6$ ($\propto h_{FGG}$). No coordinate change
   in $(z,h)$ with units, preserving $N$, produces it (first-order problem unsolvable; positive control solved).
   [`q/model.py`, `q/model.txt`]
4. **The k = 0 minors carry exactly two more coefficients, and D_* is the projection.** Every minor's face is
   $Q_j(g)+h z^6\varphi(\alpha_jh_{FGG}+\beta_j\hat w_{GGG})$, $\varphi=343gz^3-210z^3-15212160h^2$, with
   $h_{FGG}=\ell_{FF}+h_F(\ell_{GG}+\omega_G^2)$ and $\hat w_{GGG}=w_{GGG}/w_0$. The nuisance has rank 2, so a $g$-only
   combination needs three minors; $D_*=20D_{12}-9D_{14}+9D_{17}$ is one. $\varphi$ is the face of every $B_j$: the
   nuisance enters through the row-dependent correction of $\tilde A$, three weights above its face (the second
   velocity layer at depth 6). [`q/faces_kzero.txt`, `q/branch.txt`]

## Results, with evidence

| # | Result | Evidence | File |
|---|---|---|---|
| 1.1 | $h_G=0$, $h_{GG}=\omega_F$, $h_{GGG}=k$; $h(1,G)-2G^2=\frac g2G^2+\frac k6G^3+\dots$ | proved (hand); exact check | `meaning.md` §1, `meaning/check.txt` |
| 1.2 | model $h=2G^2/F$ ⟺ $(F\partial_F+2G\partial_G)L=4$ ⟺ $1/\lvert B\rvert^2$ affine in $s$ ⟺ $\log\lvert B\rvert$ affine in Boozer time; $\beta_{\tau\tau}=g\beta_\tau^2+\frac{2k}3\beta_\tau^3+\dots$ on $\lvert B\rvert=B_0$; not a scaling class | proved (hand) | `meaning.md` §2 |
| 1.3 | stellarator symmetry ⟹ $h,w$ even in $G$ ⟹ $k=\omega_G=\ell_{FG}=0$ | proved (hand) | `meaning.md` §3 |
| 1.4 | Boozer formulas for $g$ (from M151 Result A) and $k$ | $g$: algebra; $k$: brief writer's fit, not recomputed | `meaning.md` §3 |
| 1.5 | at $Q=0$: $[Z\bar Z]H_2=4\lvert g\rvert^2+\frac{13}2h_F\lvert K\rvert^2$ (the 4 = 5 − ½ − ½); C3 from $H_2-h(F,G)_2$ | proved (hand); exact in M145's engine, equals the file C3 for all $Q_j$ | `meaning.md` §4, `meaning/check.txt` |
| 1.6 | (V) on the chart files: top only $\omega_F$ (always with $a^{2j}$); next layer only $\omega_F,k,\omega_G,\ell_{GG},h_F\omega_G$ | exact (second export, independent of the brief writer's raw check) | `meaning/check.txt` |
| 1.7 | profile part of X88's (K3): velocity tops depend on the profile only through $G=(\omega_F-4)/(16tcd)$ | proved given (V) | `meaning.md` §5 |
| 2.1 | first layer at $q$, $g=0$: x-constant parts of the residuals $=c_ik\,t^{-2}c^{-1}d^{-1}$ (all positions) [scope corrected] | exact | `q/axis_k.txt` |
| 2.2 | line form: $\tilde A_i(z,0)=c_i'kz^5+g(\dots)$ through $z^{16}$, lines (3,5), (2,3) | exact | `q/layer1_*.txt` |
| 2.2' | second layer: $[z^mh^{0,1}]\tilde A_i$, $m\le6$, only $g,k,h_{FGG},\hat w_{GGG}$; table through $z^8$; $\alpha_i=3c_i$ except rows 1, 2; $\beta_1=\beta_2=0$; matches `q/branch.txt` | exact (three lines) | `q/layer2_*.txt`, `q.md` §6 |
| 2.3 | Z/3: $z\mapsto\zeta z$, $c\mapsto\zeta^{2\,\mathrm{dil}(c)}c$ multiplies each of the 24 rows by a constant | proved (dilation + radial degrees); checked on all rows | `q.md` §4, `q/z3.txt` |
| 2.4 | norms: only $k$ (k-face, through weight 44) / only $g$ ($k=0$ face) | exact | `q/enter*.txt`, `q/faces_k.txt` |
| 2.5 | not a coordinate change to the (g,k)-model | exact (first-order equivalence) | `q/model.txt` |
| 2.6 | $k=0$ minors: nuisance $=h z^6\varphi(\alpha_jh_{FGG}+\beta_j\hat w_{GGG})$, rank 2; $\varphi\propto$ face of $B_j$ | exact | `q/faces_kzero.txt`, `q/branch.txt` |
| 2.7 | leading residual rank one (minors one $h$ above naive weight) | exact (weights) | `q.md` §5 |
| 2.8 | entry table: in the minors a Taylor coefficient of order $n\le3$ and depth $d$ first enters as $z^dh^{9-2n}$; norms one $h$ later; fails at order 4 | exact data; the rule is a reading | `q/linear_k*.txt`, `q.md` §2 |
| 2.9 | near the faces, $N,D$ are affine in the Taylor coefficients $h_{ab},\hat w_{ab}$ ($g,k$ fixed), not beyond (k-face: minors to 44, $N$ to 48; $k=0$: $N$ to 27, minors to 22); the pivot algebra is not | exact, with control | `q/linear_*.txt` |

All $q$ statements are on X89's radial lines $(3,5)$ (and $(2,3)$ where stated), with the referee's row export.

## What this says about the structure (graded)

- (Solid) The three cases of X89 are the first two coefficients of the profile on the axis level against the
  free-fall model $2G^2/F$; $k=0$ contains stellarator symmetry.
- (Solid, given (V)) Every $\omega_F=4$ at the velocity boundary is $G=0$: C3's top coefficient $(2\cdot2-h_{GG})|g|^2$.
- (Exact at the first layer at all positions, at the second on three lines; a reading beyond) $q$ is organised by
  velocity layers and radial depth. Boundary: $g$. First layer: $k$ (the rest is a translation). Second layer at
  depth 6: $h_{FGG}$, $\hat w_{GGG}$. All other constants: depth $\ge7$. The norms near their faces see only depth
  $\le6$ of the first layer; the minors see $z^6h$, which is why at $k=0$ they need $D_*$.
- (Reading) The profile enters the intrinsic scalars near the faces through the jets of $h$ and $w$, not through
  $L$; the constraint (D) plays no role there.

## What failed, with scope

- "Coordinate change in $(z,h)$ to a $(g,k)$-model" (brief's first option): fails at the $k$-face, weight 39, for
  the pair $(F,D_{12})$ on line (3,5), profile `rand`. At $k=0$ it fails already at the face for any single minor.
  A coordinate change on the full chart (not only $(z,h)$) is not excluded beyond the first layer.
- The entry rule $z^dh^{9-2n}$ is not derived, and fails for order-4 coefficients.
- (V) is not proved by hand (sketch in `meaning.md` §5).

## Unfinished / not done

- Item 3 ($p_u,p_v$) not attempted: item 2 gave a translation at the first layer of $q$, not a new natural field.
  The translation of result 2.1 ($\delta v\ni\frac12\omega_G(c^{-1}-d^{-1})+\frac1{10}h_{FG}/(tcd)$,
  $\delta\eta\ni-\frac12\omega_G/c-\frac1{20}h_{FG}/(tcd)-\frac18\hat w_{GG}/(tcd)$) is
  the obvious candidate to test against M159's $\omega_G$ class at $p_u,p_v$ (about 1 h, M159's `sparse_fields.py`).
- No cluster requests; no runs pending.

## Ideas, and what I would try next

1. Hand proof of result 2.1: at $g=0$ the boundary point is $u=v=\eta=0$. Show that the $\omega_G,\ell_{GG},h_{FG}$
   terms of the first velocity layer of the field (D_u, D_v, D_e) and rows are the Lie derivative of the boundary
   part along a translation field. That is a statement about A and $D_e$ (field.txt), small enough to do by hand
   (2-3 h).
2. Proposition Q2 at all positions: X89's axis-layer linear algebra (`q/axis_k.py`) carried to second order in $h$,
   with the quadratic algebra (1-2 h). Then "through depth 6 only $g,k,h_{FGG},\hat w_{GGG}$" is a statement about the
   rows, not about lines.
3. If 1 and 2 hold, X89-a can state the $q$-step as: layer 0 gives $g$, layer 1 gives $k$, layer 2 gives the
   $D_*$-plane; the faces follow from weights. That would replace the 25-digit face polynomials' profile-independence
   by a structural lemma, though not the polynomials themselves.
4. The Z/3 symmetry applies to every radial argument in the swarm (any line); it may shorten other face checks.

## For the orchestrator

- S3's "scaling-covariant" reading of $\omega_F=4$ is wrong (brief writer; confirmed by hand here, `meaning.md` §2).
- The brief's (V) claim is confirmed on the chart export; one refinement: in the chart rows $R_1..R_7$, $k$ does not
  reach the next layer at all; only $R_0=\Xi_4-h_{FFF}$ carries it.

## M162-a (continuation, 19:53-22:23): Q1/Q2 at all positions, p_u/p_v, review fixes

All exact over Q unless marked; internally checked (CLAIM); the review is in `REVIEW.md`.

1. **Q2 holds at every position (exact).** `q/allpos.py` solves the pivot rows at all positions ($t,c,d$ symbolic,
   Laurent) as power series in $(h,g)$ with the numeric boundary Jacobian (det 8230118400), all 13 constants
   symbolic. Radial depth of a term $h^ng^mt^ac^bd^e$ is $n-(a+b+e)$; the line images reproduce the line engine's
   per-row second layer exactly (126 entries on (3,5), (2,3); `q/allpos_vs_line.txt`). The second layer $[h^2]\tilde A_i$:
   depth 5 $k$; depth 6 $1,g,g^2,h_{FGG},\hat w_{GGG}$; other constants from depth 7 (same table as on the lines). At $g=0$
   it is a finite Laurent polynomial (depths 5-10), so the table is complete; with $g$ exact through depth 8 (stable
   from $g^2$ to $g^3$). [`q/allpos_depth_H2_G0.txt`, `..._H2_G2.txt`, `..._H2_G3.txt`; `q.md` §6]
2. **Q1 at $g\ne0$ (exact through depth 11, all positions): yes through depth 6, no beyond.** First layer
   $[h^1]\tilde A_i$: depth 5 $k$, depth 6 $g,g^2$, then $g\,h_{FG}$ at depth 7 (proportional to $c_i$: it corrects the
   leading element), and in the row-dependent part (what minors see) $g^2\hat w_{GG},g^2h_{FG}$ at depth 10. These are
   not translations of $(v,\eta)$ or changes of $x$ (absorbed by the pivot solve). The leading norms and minors at
   all positions are $k$-only at $g^0$; at $g^1$ the norms see $gkh_{FG}$, the minors $gkh_{FG}$ and $gk\hat w_{GG}$. [`q/allpos_depth_H1_G3.txt`, `..._G4.txt`,
   `q/allpos_q1g.txt`]
3. **The referee's x-part formula confirmed by a second implementation:**
   $B_i^{(1)}=[2c_it(2c-2d-3\hat w_{GG})+\kappa_ik]/(t^2cd)$, $\kappa_1=\kappa_2=0$ (`q/allpos_q1g.txt`, $g^0$ block).
   The depth rule (constant depth $\le$ radial depth) and Z/3 hold on all 5678 monomials computed.
4. **p_u, p_v: negative (CLAIM, mod two primes at two random positions; `q/pupv.py`, `q/pupv_*.txt`).** One mechanism for
   the three points would be one global h-preserving vector field of weight 0 on the velocity space with
   position-dependent coefficients. At $q$ the $\omega_G$ layer is induced by such a field (the 8 fields with
   coefficients in $(h)$; e.g. $h(\gamma_a\partial_a+\gamma_u\partial_u+\gamma_v\partial_v+\gamma_h\partial_h)$). At $p_v$ and at $p_u$
   the $\omega_G$ class is not induced by any of the 24 weight-0 polynomial fields (rank 22), nor jointly.
   - Controls: $h_F$ is induced at $p_v$ and at $p_u$ separately but not jointly (M159's $\pm\frac12h^2\partial_\eta$), and is
     trivial at $q$; a random layer on the same supports is induced nowhere; the $\omega_G$ deformation at $q$
     reproduces Q1's values inside the run.
   - So the q-shift is not M159's coordinate change, and there is no single global weight-0 field for the three
     points. Not excluded: fields that are not polynomial in the velocities. I stopped there (1 h box).
5. **Text fixes from the review.** (a) `q.md` §6: on mirror pairs $\beta_i/c_i$ changes sign, $\alpha_i/c_i$ does not.
   (b) Q1: only the x-constant part of the first-$h$ remainder is $k$-only (`q.md` §6, "Most important" 1, table 2.1).
   (c), (d) `meaning.md` §2 ($w=F^{2c}\psi(G/F^c)$) and Prop. 3 (the $\nabla\chi$ sign). Not changed: (e) table 1.7
   (the statement is X88's [beca9ab9]; this lane re-derived it); (f) the negative of §1 holds for any two profiles
   with the same $(g,k)$ and different $h_{FGG}$, as the referee says.

**Still open.** A hand reason for Q1(a) (why $\omega_G,h_{FG},\hat w_{GG}$ go into the pivot solution) and for Q2's depth-6
content; a non-polynomial (or profile-nonlinear) global field for $\omega_G$ at the three points.
