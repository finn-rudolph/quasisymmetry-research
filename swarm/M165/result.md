# M165 result: N = 0 as a readable text (X89-a)

**Headline.** `n0.tex` / `n0.pdf` (8 pages of text plus the notation table) is a readable proof of N = 0 [866bc8b6] for rows 0-8
($6H_{03},W_{12}/i,W_{21}/i$ at orders 0-2), with X89's 24-row theorem as a corollary and $(T_3)$ as the consequence.
Every step is labelled: proved by hand in the text [H], an accepted fact [A: verdict], or a certificate [C1]-[C8].
One command reruns every certificate: `swarm/sw run M165 swarm/M165/verify.py` (62-108 s, 2 GB; transcript
`verify.txt`). Nothing changes in truth.

**The structural gain.** X89's three cases at $q$ are the three vanishing orders (10, 12, $\infty$) of one function on
the velocity boundary: the norm $\Phi$ of row 1's residual restricts at $h=0$ to $r_0r_U$, the product of row 1's
first-layer residuals at the two isolated boundary points $x=0$, $x=U$ (Lemma 12). The face weights $(4,5)$ and $(2,3)$
are forced by the two vertices of $\Phi$'s Newton polygon: the profile-free $h^8$ and $z^{10}$ resp. $z^{12}$. The
machine steps left are three, each with a stated reason: the profile-free closed fibre, the four-jets at $p_u,p_v$,
and the face interiors at $q$.

## 1. Results

| # | Result | Evidence | File |
|---|---|---|---|
| 1 | The text: statement (rows 0-8), map, Lemmas 3-13, Proposition 14, Remark 15, Theorem 16 $(T_3)$, certificate table, "what remains computational", CLAIM boxes, notation table with clashes | rewrite of ACCEPTED material (X89 REVIEW 1-5, M160 REVIEW 1-5); the new hand arguments below are internally checked only | `n0.tex`, `n0.pdf` |
| 2 | Lemma 12(a): $\Phi(z,0)=r_0r_U$ (norm in the split boundary algebra $x^2=Ux$) | proved by hand, given Lemma 10 | `n0.tex` §8.3 |
| 3 | Lemma 12(b): $r_0,r_U\in z^5\mathbb C[[z]]$, $[z^5]r_0=[z^5]r_U=-\tfrac94k$, so $\Phi(z,0)=\tfrac{81}{16}k^2z^{10}+\dots$; from Q1, A2, A3 and the depth rule (the $z^{\le2}$ part of $B_1(z,0)$ cannot carry $g$) | hand, from ACCEPTED facts (M162 REVIEW 2.1, 2.2, A2, A3; M159 REVIEW 1) | §8.3 |
| 4 | Lemma 12(d) + Remark 15: at $g=k=0$, $B_i(z,0)=c_i\beta(z)$ (A3), so $\Delta_{1j}/h$ on the boundary is $\beta$ times the visible second layer; by Q2 at $g=0$ it starts at $z^9$, and $\Delta_*$ is the projection off the $h_{FGG},\hat w_{GGG}$ plane. $[hz^9]\Delta_*=\sum_jm_j([z^6h]A_1[z^3]B_j-[z^6h]A_j[z^3]B_1)$ | hand from ACCEPTED Q1, A1, A3; the identity and its value $-2592/25$, $-405/8$: exact, two implementations | §8.5, `verify.txt` |
| 5 | Lemma 10: the $h=0$ restriction at $q$ by the free-rank-2 comparison with the boundary ideal $\mathfrak b$ (X89 REVIEW verdict 1 / error 2, written out for rows 0-8 with M160 REVIEW 3). Also: rows 0, 3, 6 generate $\mathfrak b$ locally at $q$ mod $h$, though not globally | hand | §8.1 |
| 6 | Remark 7: at $(3,5)$ the corrected closed fibre is $V(I_0:h)$ for 24 rows and for rows 0-8, and $42=72-30$ (X88's state-limit and $G=0$ boundary Hilbert polynomials) | hand, from ACCEPTED X88 §3-4 | §5 |
| 7 | Lemma 13: one abstract Newton-polygon lemma, applied three times (replaces X89's three valuation paragraphs) | hand | §8.4 |
| 8 | `verify.py` part 1: M160's `verify9.py` unchanged, rows written to `swarm/M165/scratch/` | exact; output identical to `swarm/M160/n0/verify9.txt` (diff: only the final line and my time stamps) | `verify.py`, `verify.txt` |
| 9 | `verify.py` part 2, the brief writer's vertex test in **X89's lane engine** (`radial.py`, rows from X89's `generators.py`): $s_0(z,0)=0$, $s_1(z,0)=gz^3/(12C_0D_0)$; $\Phi(z,0)=r_0r_U$; $[z^5]=-\tfrac94k$; factors $-g(43g+42)/600$, $-g(47g-6)/200$ on (3,5) and $-g(22g+15)/160$, $-g(164g-15)/480$ on (2,3); at $g=k=0$: $A_j(z,0)=0$, $B_j(z,0)/B_1(z,0)=-\tfrac{21}2,-5,5$ ($j=2,4,7$) through $z^{12}$, $B_1(z,0)=18z^3+\tfrac{27}2\hat w_{GG}z^4$ on (3,5); $[hz^9]\Delta_*$ as in row 4 | exact, all 13 profiles symbolic; identical to the brief writer's run in the X89 referee's engine and rows (`brief/vertex_*.txt`): **exact, two implementations, internally checked, no referee** | `verify.py`, `verify.txt` |

The text uses row 9 (V) only in readings and Remark 15; every step of the proof rests on [H], [A] or C1-C8.

**Internal check of the text** (a sub-agent of mine, fresh read against all cited sources, `verify.txt` and
`verify9.txt`; internally checked, not independent): no gap in the main chain; every citation, grade and number
confirmed. It found 6 errors, all fixed: a sign in the norm identity ($x(s_1-x)=-s_0$; the displayed formula was
right); Remark 15 attributed both engines to `verify.py`; Lemma 12(c) equated $\Phi$'s $z^{12}$ coefficient with
$\mathcal P(0,g)$ (true only up to a rational factor); the by-product local algebra $K[x,h]/(x,h)^2$ is that of
$V(I)$, not of $I:h$; the map overstated "$z$-order 12" (fails at finitely many $g$ per direction); Remark 7 claimed
more than the closed point. Its 15 minor points were applied (notation $H$, $y$, $Y$; Q1(b) table cited; Q2 cited for
the absence of other monomials; C4 "dimensions"; bit sizes; attributions).

Checks of my own hand arguments against the data: $[z^3]B_1(z,0)=4c_1(C_0-D_0)$ from A3 gives 18 on (3,5) and 9 on
(2,3), as computed; $[z^4]B_1(z,0)=-6c_1\hat w_{GG}=\tfrac{27}2\hat w_{GG}$, as computed; the nuisance cancellation in
$\Delta_*$ follows from Q2's $\alpha_i=3c_i$ ($i\ne1,2$), $\alpha_1=\tfrac{13}3c_1$, $\alpha_2=\tfrac{79}{21}c_2$:
$20\cdot\tfrac47c_1c_2-9\cdot\tfrac43c_1c_4+9\cdot\tfrac43c_1c_7=0$ with $(c_1,c_2,c_4,c_7)=(-\tfrac94,\tfrac{189}8,
\tfrac{45}4,-\tfrac{45}4)$.

## 2. What this says about the structure (graded)

- **The case split is one boundary function** (proved, given accepted facts): $\operatorname{ord}_z\Phi(z,0)=10,12,
  \infty$ for $k\ne0$; $k=0\ne g$; $g=k=0$. Its two factors are the two boundary points' first-layer residuals; the
  $z^5$ term is Q1's $c_1k$ at both points, and at $k=0$ each point has its own $z^6$ coefficient.
- **Why a second direction** (reading, CLAIM-level data): a special $g$ is one where *one* boundary point's residual
  vanishes to higher order (or the faces share a root), and those $g$ move with the direction.
- **The three vertices used at $q$** are a state-limit number ($h^8$), the first layer at the two boundary points
  ($z^{10}$, $z^{12}$), and the second layer against the boundary ($z^9$ at $g=k=0$). Only the face interiors (no
  term below the segment; interior coefficients; resultants) are computed.
- **The lifts** compute the residual scheme of the state limit; its length 42 is $72-30$ (at (3,5)). The split
  $7+7+7$ is not explained.
- **For route 2 (S3):** the step that resists a conceptual statement is the four-jets at $p_u,p_v$ (C5). Accepted
  facts give only its profile-free *shape* at CLAIM level (M159 verdict 3: an $h$-preserving coordinate change; M162
  A4: not induced by a global weight-0 polynomial field). The closed fibre is profile-free; the faces at $q$ are reduced
  to their interiors.

## 3. What failed, and scope

- Nothing failed. Not attempted (research, excluded by the brief): a structural proof at $p_u,p_v$; removing the
  second direction; deriving the lowest weights at $q$; a local reason for 7.
- Remark 7 holds at $(3,5)$ only: X88's state-limit Hilbert polynomial $4n+72$ is for $T(1,3,5)$. The state-limit
  Hilbert polynomial of rows 0-8 is not computed (it would be $4n+74$ if M160's CLAIM $4n+32$ for the 9-row boundary
  at $G=0$ holds).
- The "by-product" local algebras at $q$ (§9 of the text) are X89 §6's argument; I checked that it uses only
  Lemma 9 and Proposition 14, so it holds for rows 0-8.

## 4. Unfinished runs, cluster requests

None. No cluster work.

## 5. Edits for the graph merge (not made; other lanes' files)

1. **[866bc8b6] text pointer.** Add: "Readable text (rows 0-8, X89's theorem as Corollary 2): `swarm/M165/n0.tex`,
   `swarm/M165/n0.pdf`; one-command verifier `swarm/M165/verify.py` (transcript `swarm/M165/verify.txt`, part 1
   identical to M160's `verify9.txt`). The three cases at $q$ are the vanishing orders 10, 12, $\infty$ of
   $\Phi(z,0)=r_0r_U$ (Lemma 12)."
2. **M148's Prop. 2 with $E_3$** (in [5d4db2d5]'s evidence, and as a note at `swarm/M148/lane/result.md` l. 180):
   "With rows 0-8: replace $R_3,R_5$ by $E_3=R_3-\tfrac{t^2}6R_5\in(R_0,R_1,R_1',R_2)$ (Lemma H''); its top form at the
   type-(a) weights $(1,1,2,3)$ is $m^5t^3cd(c+d)/48$, and $64t^2T_5-384T_3=-384\,\mathrm{top}(E_3)$, so the proof reads
   $\mu_2^5t^3cd(c+d)=0$ unchanged (M160 REVIEW 2, 4)."
3. **Lemma H'' into M145's `hierarchy.md` §5 (Genuine rows)**: the four identities of `swarm/M160/result.md` §2
   (E3, E4, E6, E7 modulo $R_0$) as the explicit form of (16) at degree 3 on the files (M160 REVIEW 6), with the
   remark that membership is pointwise (no $D$-invariance needed) and the $h_{FFFF}$ coefficients
   $-\tfrac1{24},-\tfrac1{6t},-\tfrac1{4t^2},-\tfrac1{6t^3},-\tfrac1{24t^4}$ of $R_3..R_7$.

## 6. Ideas not pursued, next steps

1. **Referee this text** (Opus, 1-2 h): read `n0.tex` against the cited verdicts; rerun `verify.py` from a copy. The
   new hand arguments (rows 2-7 of §1) are the only things to check beyond X89/M160.
2. **Second direction** (small, 1-2 h): at $(3,5)$ and the finitely many special $g$ ($-42/43$, $6/47$, the roots of
   the resultant's quadratic and octic), compute the next edge of the Newton polygon of $\Phi$ and a minor. If it
   closes, the case split is purely $(g,k)$ on one line. X89 REVIEW's mod-$p$ samples suggest it does.
3. **A local reason for 7 at $p_u,p_v,q$** (exploratory): the residual scheme of the state limit meets the boundary in
   three points; an intersection-multiplicity count would replace C4 at the closed fibre.
4. **Four-jets** (the hard one, route 2): make M159 verdict 3's coordinate change exact, uniformly in the profile.
   No cheap natural field is known (M159, M162-a).
