# M165 brief: N = 0 as a readable text (X89-a)

Lane in the repository. Read `rules/COMMON.md` and `rules/LANE.md`, then this brief.

## The problem

Write the theorem N = 0 [866bc8b6] as a readable text: a few lemmas with proofs, plus one certificate table, as
conceptual as the accepted material now allows. It replaces X89's `swarm/X89/proof.md` (178 dense lines, ACCEPTED)
as the text a mathematician reads. This is the round's aim (`rounds/R18/aim.md`) applied to one node: (N) is proved,
and N = 0 is the step of its shortest route that is hardest to read.

**Statement to prove (rows 0-8 form).** Fix the 13 complex profile constants and $w_0\ne0$ ($\delta=1$ by the
dilation). At the generic point of the position torus, the nine generators $6H_{03}$, $W_{12}/i$, $W_{21}/i$ with
their first and second derivatives (ordinary for $6H_{03}$, charged for the others; X89's rows 0-8, the
$h_{FFFF}$-free rows) have empty affine zero scheme on the cover $\eta=2w^2$; equivalently $h\in\sqrt I$ for their
nominal homogenizations. There is no exceptional profile set; $h_F=0$ and $\omega_F=4$ are included. X89's 24-row
statement follows.

**Consequence to state** (one short section): $(T_3)$, no invariant threefold with rows 0-8 (M160 REVIEW verdict 5):
X88's (I) and (III), N = 0, and dominance by M148's proof with $E_3$ in place of $R_3,R_5$.

## What is known

**The proof and its certificates.**
- X89's proof: `swarm/X89/proof.md`. Its review, `swarm/X89/REVIEW.md`, verdicts 1-5 (all ACCEPTED, exact).
  - The architecture: radial degeneration; relation lifting; corrected closed fibre of length 42 = 3 × 14 at
    $p_v,p_u,q$; a finite family over $A=\mathbb C[[C-C_0,D-D_0,z]]$ split into three summands; four-jets at
    $p_u,p_v$; the quadratic algebra, norm, minors and Newton faces at $q$.
  - The precisions in "Errors and overstatements" items 1-4 are part of the job:
    - the rescaled variables;
    - the cleaner reason for the $h=0$ restriction at $q$ (verdict 1, first bullet). With rows 0-8 it rests on
      M160 REVIEW verdict 3: the tops of rows 0-8 generate the chart's boundary ideal exactly; rows 0, 3, 6 alone
      do not;
    - the map through the local ring;
    - overloaded notation.
- Rows 0-8 (M160 REVIEW verdict 1, ACCEPTED, exact; `swarm/M160/result.md` §1(a)). X89's proof changes in two
  places:
  - lift 4 is replaced by a 79-term lift in rows 0-7 (`swarm/M160/n0/lifts9.json`);
  - the global bound moves to degree 10 (integer minors 560 of 581, then 161, 203).
  - Everything else reruns with the same numbers: local lengths, four-jets (ranks 18, 25, 19, 18 with 8 rows), axis
    layer, collision certificate. The collision certificate reads rows 0, 1, 2, 3, 4, 6, 7 only.
  - Verifier: `swarm/M160/n0/verify9.py` (60 s; transcript `verify9.txt`). It writes rows into
    `swarm/M160/scratch/`; run it from a copy, as the M160 referee did, or with your own output path.
  - X89 §6's Hilbert polynomials are for the 24 rows. With rows 0-8 the boundary polynomials change (CLAIM, M160
    REVIEW verdict 3). N = 0 does not use them.

**The grading.** In X89's radial grading every term has depth $\ge0$; depth 0 is profile-free (the state limit) and
depth 1 is empty. The first depths of the constants are:

| constants | depth |
|---|---|
| $h_F,\omega_G$ | 2 |
| $\omega_F$ | 3 |
| $\ell_{GG}$ | 4 |
| $h_{FF},\ell_{FG}$ | 5 |
| $\ell_{FF},m_{GGG}$ | 6 |
| ... | ... |
| $h_{FFFF}$ | 11 |

Source: M159 REVIEW verdict 1, ACCEPTED, exact (`swarm/M159/REVIEW.md`). The velocity-top layer is
$t^\nu cd\,f(a,u,v,\eta,G)$ with $G=(\omega_F-4)/(16tcd)$ ([beca9ab9]; M162 REVIEW 1.6-1.7). Z/3 on each radial line
is the stabilizer of the dilation, a selection rule on every face (M162 REVIEW 2.3, proved).

**The boundary at $a=1$.** It consists of two isolated points $(u,v,\eta)=(U,0,U/2)$ and $(0,U,-U/2)$, $U=4G/3$
(M148's directions (d), (e)). They collide at $q$ iff $g=0$. M148's $a=0$ types are $p_v$, $p_u$ and the crossing of
the conics. (M159 REVIEW verdict 4.)

**What $g$ and $k$ are** (`swarm/M162/meaning.md` §1-4; M162 REVIEW 1.1-1.5, ACCEPTED, proved).
- $h(1,G)-2G^2=\frac g2G^2+\frac k6G^3+O(G^4)$.
- The model $h=2G^2/F$ is "$\log|B|$ affine in Boozer time".
- Stellarator symmetry gives $k=\omega_G=\hat w_{GGG}=0$, so $(N_\sigma)$ uses only X89's $k=0$ branch.
- The 4 is C3's top coefficient $(\partial_G^2(2G^2)-h_{GG})|g|^2$.
- Beware: in meaning.md §4, $g$ is also M145's complex field.
- k's Boozer formula is CLAIM.

**The layers at $q$** (`swarm/M162/q.md` §3-6; M162 REVIEW 2.1-2.6 and addendum A1-A3).
- Boundary ($h^0$): only $g$.
- First layer, at all positions (Q1, ACCEPTED, exact):
  - at $g=0$ the x-constant part is $c_ik\,t^{-2}c^{-1}d^{-1}$, and $\omega_G,h_{FG},\hat w_{GG}$ only move the
    base point;
  - the x-part is $B_i=[2c_it(2c-2d-3\hat w_{GG})+\kappa_ik]/(t^2cd)$;
  - at every $g$, through depth 6 only $g,k$ occur.
  - So X89's $g=k=0$ identity is Q1 at $k=0$.
- Second layer at depth 6 (Q2, all positions, ACCEPTED): only $1,g,g^2,h_{FGG},\hat w_{GGG}$.
- The norms' faces see only $k$, resp. $g$ (accepted in outline: the lowest weights are computed).
- At $k=0$ the minors carry a rank-2 nuisance $hz^6\varphi(\alpha_jh_{FGG}+\beta_j\hat w_{GGG})$. That is why $D_*$
  needs three minors.
- Negative (ACCEPTED): the faces are not a $(z,h)$-coordinate change of a $(g,k)$-model; $h_{FGG}$ is a modulus.

**First test of this brief** (exact, internally checked; `swarm/M165/brief/vertex.py`, transcripts
`vertex_3_5.txt`, `vertex_2_3.txt`; X89 referee's engine, all profiles symbolic).
- On $h=0$ the pivot algebra is $x^2=Ux$, so the norm factorizes:
  $$F(z,0)=r_0\,r_U,\qquad r_0=A_1(z,0),\quad r_U=A_1(z,0)+B_1(z,0)\,U.$$
  These are row 1's first-layer residuals at the two isolated boundary points.
- On (3,5):
  - $r_0=-\frac94kz^5-\frac{g(43g+42)}{600}z^6+\dots$
  - $r_U=-\frac94kz^5-\frac{g(47g-6)}{200}z^6+\dots$
- So the pure-$z$ vertex of $F$'s Newton polygon sits at:
  - $z^{10}$ with $\frac{81}{16}k^2$ when $k\ne0$;
  - $z^{12}$ with $g^2(43g+42)(47g-6)/120000$ when $k=0$ (X89's $P(0,g)$ up to a constant factor);
  - nowhere when $g=k=0$ ($F(z,0)\equiv0$, the section).
- On (2,3) the factors are $22g+15$ and $164g-15$. So the second direction is there because the leading residual at
  an isolated point can vanish at a special $g$, and that $g$ moves with the direction.
- The pure-$h$ vertices ($h^8$ of $F$, $h^7$ of $D_*$) are state-limit numbers.
- X89's $Q(0,g)$, the $hz^9$ coefficient of $D_*$, is reproduced up to a constant factor.
- At $g=k=0$ it equals $\sum_jm_j([z^6h]A_1[z^3]B_j-[z^6h]A_j[z^3]B_1)$. This is Q2's depth-6 layer against the
  boundary coefficients $[z^3]B_j$ (18, −189, −90, 90 on (3,5)); the $h_{FGG},\hat w_{GGG}$ parts cancel in $D_*$.
- So what stays computed at $q$ is the interior of the faces and the no-common-root checks. At $k\ne0$ the face of
  $F$ is $(a_1h^4+c_1kz^5)^2-eh^8$, with $a_1$, $e$ state-limit numbers and $c_1=-9/4$ (M162 REVIEW, "Concrete
  gain").

**At $p_u,p_v$** (readings only; none may carry a proof step).
- The profile acts on the four-jets by an $h$-preserving coordinate change. CLAIM, M159 REVIEW verdict 3, addendum
  A1.
- $h_F$ acts by the shift $\eta\mapsto\eta\mp h_F/2$. CLAIM, A2.
- Depths $\ge7$ go by support alone. Exact, verdict 2.
- No global weight-0 polynomial field induces the $\omega_G$ class. CLAIM, M162 addendum A4.
- The four-jet echelon over $\mathbb Q(t,c,d,\text{profiles})$ stays the certificate.

**For the consequence.**
- Lemma H'': $E_3,E_4,E_6,E_7$ lie in the ideal of rows 0, 3, 4, 6, 7, and $\mathrm{top}_{(a)}(E_3)=m^5t^3cd(c+d)/48$
  (M160 REVIEW verdicts 2-4).
- M148's Prop. 2 is at `swarm/M148/lane/result.md` l. 180.
- (I) and (III) are in X88 `proof.md` §5.
- M160-a (running until about 21:50, `swarm/M160/NOTES.md`) asks whether $D\Xi_5$ lies in the differential ideal of
  rows 0-8. N = 0 does not depend on the answer; cite it in a remark if it is in when you write the consequence.

## What is wanted

- **`swarm/M165/n0.tex` and its PDF**, about 6-8 pages. The repository's readable texts are LaTeX: S3's
  `rounds/R18/strategy/strategy.tex`, M147's `composition.tex`. It should contain:
  - the statement;
  - a short map of the proof;
  - the lemmas with complete proofs;
  - the consequence $(T_3)$;
  - a notation table (X89 REVIEW error 4; note the clashes of $g$, $F$, $D$, $P$, $Q$, $A$, $k$ across X89, M145 and
    M162);
  - a section "what remains computational, and why", with the open questions.
- **Label every step.** Each step is one of:
  - proved by hand in the text;
  - an ACCEPTED fact cited by graph ID or verdict;
  - a certificate in the table.
  CLAIM-level readings go into marked remarks and carry no step.
- **The certificate table.** For each entry give:
  - what it certifies;
  - its size;
  - the command and time;
  - its file;
  - the verdict that accepted it.

  Ideally a single command in your directory reruns every certificate for rows 0-8. M160's `verify9.py` already
  covers rows, lifts, minors, local ranks, four-jets, the axis layer and the faces. If the text uses Q1/Q2 or the
  vertex factorization in place of a certificate, the table must point to them.
- **New computations only where a sentence of the text needs one.**
  - The vertex factorization is a candidate. It is CLAIM until refereed; a second implementation would make it
    exact-by-two.
  - Research questions go into the text's open questions, not into this lane. Examples: the $\omega_G$ fields at
    $p_u,p_v$; removing the second direction; deriving the lowest weights.
- **Write only in your directory.** Do not edit X89's, M148's or M145's files. List in `result.md` the edits the
  graph merge should make:
  - [866bc8b6]'s text pointer;
  - M148's Prop. 2 with $E_3$;
  - Lemma H'' into M145's `hierarchy.md`.

## What we learn

- **If it works.** N = 0, the step of (N)'s route that is hardest to read, has a text a referee can read in one
  sitting.
  - The case split becomes three vanishing orders of one boundary function.
  - The machine steps are reduced to a short, named list: the profile-free closed fibre, the four-jets at
    $p_u,p_v$, and the face interiors at $q$.
  - Nothing changes in truth. N = 0 is proved, and no counterexample territory is touched. A counterexample to (T)
    could still be only a surface, or lie off the chart, as before.
  - The list of computational steps is the research agenda for making the threefold half fully conceptual.
- **If it fails.** Say exactly which step resists a conceptual statement and why: the closed fibre, $p_u,p_v$, or
  the faces. That is a finding for S3's route 2.

## Setup

Claude Opus, effort xhigh, in the repository. Cores 4-7 (`swarm/.state/M165.cores`); memory 2 GB for your own runs
(`SW_MEM_GB=2`; the workstation is nearly full). Time limit 3 h from 2026-12-07 20:38 (orchestrator,
at launch). Running beside you: M164's brief writer (cores 0-3), M160-a (8-11), M163 (independent, 12-15). No cluster
work is expected.

## Reading

- `swarm/X89/proof.md` (all), `swarm/X89/REVIEW.md` (verdicts 1-5, errors, open questions).
- `swarm/M160/REVIEW.md` verdicts 1-5; `swarm/M160/result.md` §1(a), §2; `swarm/M160/n0/verify9.txt`.
- `swarm/M162/meaning.md`; `swarm/M162/q.md` §3-6; `swarm/M162/REVIEW.md` (2.1-2.6, addendum A1-A4).
- `swarm/M159/REVIEW.md` verdicts 1-4 and addendum A1-A5.
- `swarm/M165/brief/vertex_3_5.txt`.
- When you need them: X88 `swarm/X88/proof.md` §1-5 ([beca9ab9], [bd5c8b3e]); `swarm/M148/lane/result.md` §1-4.
