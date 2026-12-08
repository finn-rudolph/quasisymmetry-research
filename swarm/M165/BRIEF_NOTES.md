# M165 brief notes: N = 0 as a readable text (X89-a)

Brief writer: Claude Opus 5.5, 7 Dec 2026, 20:23-20:37, cores 4-7, 2 GB. Script and transcripts: `brief/`.

## Closest earlier work

- **X89**, the theorem and its proof. `swarm/X89/proof.md`, ACCEPTED exact. Its REVIEW asked for this text: next
  step 2 and "How far the aim is reached".
- **M160**, N = 0 with rows 0-8, ACCEPTED. It is X89's proof with two changes (`swarm/M160/n0/`). Lemma H'' and
  dominance with $E_3$ give $(T_3)$.
- **M159** (brief writer and referee), the radial readings:
  - the grading, exact;
  - at $p_u,p_v$ the coordinate flow and the $h_F$ shift, CLAIM;
  - the dictionary with M148.
- **M162 and M162-a**:
  - `meaning.md`, the meaning of $g$ and $k$, proved;
  - Q1 and Q2 at all positions, exact;
  - why $D_*$ needs three minors;
  - the negative result on a $(g,k)$-model;
  - $p_u,p_v$ negative, CLAIM.
- S3's `strategy.tex` (D5, D6, route 2) frames N = 0 as the threefold half's one uniform step.

## What is new

Nothing in truth. The new part is the presentation. The first test (below) adds one structural reading of the case
split at $q$.

## First test

`brief/vertex.py` uses the X89 referee's engine (`swarm/X89/review/indep_face.py`, rows from X88's `raw.py`), with all
13 profiles symbolic. It runs in 76 s per line (`vertex_3_5.txt`, `vertex_2_3.txt`). The question: can the endpoints
of X89's Newton faces at $q$ be read off accepted layer data, leaving only the face interiors as certificates?
Exact over $\mathbb Q$, internally checked; no referee yet.

- **Yes for the norm.**
  - On $h=0$ we have $s_0=0$ and $s_1=U$ ($g/180\,z^3$ on (3,5)), so $F(z,0)=r_0r_U$. Here $r_0$ and $r_U$ are row
    1's first-layer residuals at the two isolated boundary points $x=0$ and $x=U$.
  - Both start with $-\frac94kz^5$ (Q1's $c_1$).
  - At $k=0$ they start with $-g(43g+42)z^6/600$ and $-g(47g-6)z^6/200$ on (3,5). On (2,3) the factors are $22g+15$
    and $164g-15$.
  - So $F(z,0)$ is $\frac{81}{16}k^2z^{10}$ or $g^2(43g+42)(47g-6)z^{12}/120000$, or $\equiv0$ at $g=k=0$: X89's
    $P(0)$, $P(0,g)$ and its section.
  - **Reading.** The three cases of X89 are the three vanishing orders of one function on the boundary.
  - **Why two directions.** The special $g$ where a leading residual vanishes moves with the direction.
- **Yes for $D_*$ at $g=k=0$.**
  - The $hz^9$ coefficient of $D_*$ reproduces X89's $Q(0,g)$ up to a constant.
  - At $g=k=0$ it equals $\sum_jm_j([z^6h]A_1[z^3]B_j-[z^6h]A_j[z^3]B_1)$: Q2's depth-6 layer against the boundary
    $z^3$ coefficients. The $h_{FGG}$ and $\hat w_{GGG}$ parts cancel: −2592/25 on (3,5), −405/8 on (2,3).
- **Still computed.** The interiors of the faces and the resultant checks. At $k\ne0$, though, $F$'s face is
  $(a_1h^4+c_1kz^5)^2-eh^8$, with state-limit numbers $a_1$, $e$ (M162 REVIEW, "Concrete gain").

## Likely failure point

- **Padding instead of structure.** The lane may reformat X89 and attach the CLAIM-level readings ($p_u,p_v$ flow,
  the entry rule, k's Boozer formula) as if they carried steps. The brief forbids the latter.
- **Opaque steps.**
  - $p_u,p_v$: no accepted conceptual statement exists, so the 35-column echelon stays a certificate. M159 and
    M162-a found no short natural field.
  - The closed fibre's 3 × 7 stays a profile-free integer computation.
- **Time.** 6-8 pages of LaTeX in 3 h is fine if the lane does not start research.

## Recommendation

**Launch.** It serves the round's aim directly. N = 0 is the least readable node on (N)'s shortest route, and the
round's accepted results (M160, M162, M162-a, M159) are exactly what it needs.

Changes against the problem as given:
1. **The main theorem uses rows 0-8**, with the 24-row form as a corollary (M160 REVIEW next step 4). $(T_3)$ is its
   consequence section. This is how "M148's Prop. 2 with $E_3$" enters.
2. **The first test's vertex factorization is offered** as the organizing reading of the case split. It is CLAIM
   until refereed; a second implementation would make it exact by two.
3. **CLAIM items are listed explicitly** as remarks only.
4. **Edits to other lanes' files go to `result.md`** for the graph merge. Lanes write only in their own directory.
5. **M160-a is not needed.** N = 0 does not depend on whether $D\Xi_5$ is in the differential ideal. At most it is a
   remark in the consequence section.

Notes for the orchestrator:
- `swarm/M160/n0/verify9.py` writes rows into `swarm/M160/scratch/`. The lane should run it from a copy.
- The workstation had about 3 GB free at 20:30 (M165 brief writer).
