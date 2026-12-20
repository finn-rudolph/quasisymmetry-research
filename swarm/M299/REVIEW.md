# M299 review: the rigid-ellipse stratum at third order, and singular places for two free functions

Referee, 20 December 2026 (13:55–14:30 EST), cores 4–5. I read `BRIEF.md`, `BRIEF_NOTES.md`, `result.md`,
`result_1.md`, `NOTES.md`, `proof.md` and the scripts named below, and the graph facts and files the lane touches
(M277 classification.md and REVIEW.md, X87 exporter.md and poles.md, X151 finite_poles.md and infinity.md,
`e34df4c1`, `b29712d1`, `a6ca8763`, `158f9204`, `3a5e47e5`, `8760daf8`, `e8042d77`, `1abc2ccc`, `d3bf4be9`,
`c2950829`, `58f63063`, `1c5c866f`, `e9ddaa30`). My scripts and their outputs are in [review/](review/). No lane file
was changed (`git status` shows only `review/`).

**In one paragraph.** **Theorem 1 holds: ACCEPTED.** It is re-derived from the equations on: X87's direct E1–E5
exporter, which the lane did not use, run on a differential ring of the stratum, gives rows identical to the lane's
X162 rows as exact polynomials (42, 365 and 1154 terms). My own code then reproduces each step: the top coefficients
and weight bounds of Lemmas 2.1–2.2 (step T3), the leading balance at the pole (step T1, whose case analysis and
resonance polynomial I also re-derived by hand), and the obstruction (4.1) (step T2). After $b_{02}$ and $a_2$ are
eliminated, $[\lambda^{-5}]C_{32}=\pm12iA(A^2-1)$ at both places. So a constant-shape ellipse turns uniformly, already
for $Q_2=C_{32}=0$ on a local arc. **Proposition G holds for Laurent data: ACCEPTED.** I re-derived (6.1) verbatim on
X87's general rows with my own Laurent engine. What the lane did not see: most of §6 re-derives an existing P4 pole
table. That table is X87's `poles.md` (CLAIM, in `e8042d77`), with `c2950829` for the zeros and `1abc2ccc` for the
fast pole. Proposition M is X87's "unbounded tilt" resultant after the substitution $a=-2/m$. The surviving branch
$y=0$ of G is the known fast pole. Two items in §6 are new: these exact proofs without an algebraicity hypothesis, and
the places over finite non-zero $K$ ($G'$, and M at $0\le m<1$). The value of §6 for the graph is mainly as an
independent second engine for X87's CLAIM rows.

## Verdicts

Reruns of the lane's evidence scripts (`swarm/sw run M299 swarm/M299/<f>.py`, default arguments; outputs diffed
against the committed `.txt` with timings stripped; [review/rerun.sh](review/rerun.sh),
[review/rerun/summary.txt](review/rerun/summary.txt)):

| Script | Time | Result |
|---|---|---|
| `lowest.py`, `algebraic.py`, `q2form.py` | 4 s, 1 s, 1 s | identical |
| `genpole3.py`, `genpole_y0c.py`, `genpole_mixed_m.py`, `genpole_zero_m.py`, `genpole_xreg_m.py` | 8, 5, 5, 4, 3 s | identical |
| `check_pole_modp.py` (V2), `m126_pole.py` (V3), `check_genpole_modp.py` (V4), `check_alpha_modp.py` (V5), `check_mixed_modp.py` (V6) | 2, 3, 2, 2, 4 s | identical |

My own checks (all exact; the rows come from X87's `boozer.py` and nothing else, and the series engine
[review/laurent.py](review/laurent.py) is mine):

| Script → output | Time | What it checks |
|---|---|---|
| [x87_stratum.py](review/x87_stratum.py) → [.txt](review/x87_stratum.txt) | 0.9 s | X87's exporter on the stratum ring $S^2=-k^4+2Ak^2-1$, $Dk=-S(w+n)/k$, $DS=2(k^2-A)(w+n)$, $\sigma=-S/K$, $\tau=w(A-1/K)+I_2-n/K$; the exporter checks Riccati. $Q_2^{\rm X87}=\tfrac23\cdot$RHS of (1.1), i.e. **(1.1) exactly**; only even powers of $k$ |
| [compare_rows.py](review/compare_rows.py) → [.txt](review/compare_rows.txt) | 1.7 s | X87's $Q_2,C_{32},Q_3$ on the stratum **equal** the lane's `rows.py` polynomials (from X162) |
| [t3_check.py](review/t3_check.py) → [.txt](review/t3_check.txt) | 0.9 s | Lemma 2.1 in my reduction: $g_1$ quadratic in $v$ (193 terms), $Xg_1$ cubic; $w$-degrees $(4,2,1)$ for $f_0,f_1,f_2$ and $(5,3,2,0)$ for $h_0..h_3$, so bounds $4-\tfrac32j$, $5-\tfrac32j$ hold with equality exactly at $f_2,f_0,h_2,h_0$. Tops $-6e^2/K$, $-5n(A^4-1)/K$, $12e^2S/K^2$, $-10n(A^4-1)S/K^2$; $\hat f_2\hat h_0-\hat f_0\hat h_2=120e^2n(A^4-1)S/K^3$. One full resultant at a rational point $(A,K,S,n,\text{constants})$: degree 13 in $w$ |
| [t2_check.py](review/t2_check.py) `1 balance` → [t2_balance.txt](review/t2_balance.txt) | 2.8 s | T1's balance: with $\zeta_0$ free, $[\lambda^{-4}]Q_2=(\zeta_0-8e^2)/3$ |
| `t2_check.py ±1` → [t2_eps+1.txt](review/t2_eps+1.txt), [t2_eps-1.txt](review/t2_eps-1.txt) | 3.3 s each | T2 at both places ($\zeta=K\pm iS-A$ built by its own recursion $\zeta'=\pm2i(w+n)\zeta$; ODEs and conic verified on the series). $[\lambda^{-4,-3}]Q_2=0$; pivots $-8e^2n^2$ ($b_{02}$ in $[\lambda^{-2}]Q_2$) and $\pm\tfrac{64}9ie^2$ ($a_2$ in $[\lambda^{-1}]Q_2$); after eliminating both, $C_{32}=0$ below $\lambda^{-5}$ and $[\lambda^{-5}]C_{32}=\pm12iA(A^2-1)$, $[\lambda^{-6}]Q_3=72A(A^2-1)$. (4.1) and its $Q_3$ analogue hold verbatim (with $i\mapsto\pm i$) |
| [x87_general.py](review/x87_general.py) → [.txt](review/x87_general.txt) | 0.9 s | X87's rows on a free-jet ring ($x$-jets, $h=1/K$-jets): 111, 723, 1889 terms, even in $k$ |
| [g_check.py](review/g_check.py) `A,B,C` → [A](review/g_check_A.txt), [B](review/g_check_B.txt), [C](review/g_check_C.txt) | 0.2, 0.3, 5.7 s | Proposition G: $[\lambda^{-6}]Q_2=16Y_{-2}^2$; $[\lambda^{-5}]Q_2=0$, $[\lambda^{-4}]Q_2=\tfrac23(\kappa_0+4(1+y^2))$; on $\kappa_0=-4(1+y^2)$, $[\lambda^{-3}]Q_2=0$, $C_{32}=0$ below $\lambda^{-6}$, $[\lambda^{-6}]C_{32}=-\tfrac{3(1+y^2)}n[\lambda^{-2}]Q_2$, **(6.1) verbatim** |
| [gprime_check.py](review/gprime_check.py) → [.txt](review/gprime_check.txt) | 2.6 s | Proposition $G'$: lowest coefficients zero, both identities verbatim; at $y=0$, $[\lambda^{-3}]Q_2=16K_1/(3K_0)$ |
| [b1_check.py](review/b1_check.py) `±1`, [b1_free_y.py](review/b1_free_y.py) → [+](review/b1_eps+1.txt), [−](review/b1_eps-1.txt), [free](review/b1_free_y.txt) | 1.6 s each | $m=-1$, $x$ regular: $[\lambda^{-4}]Q_2=\tfrac43(4y^2+1)$; with $y=\pm i/2$, $Q_2$ solved for $x_2,x_4,\dots,x_7$; then $[\lambda^{-4}]C_{32}=\pm\tfrac32i\kappa_0$ |
| [mixed_m.py](review/mixed_m.py), `xreg` → [.txt](review/mixed_m.txt), [xreg](review/mixed_m_xreg.txt) | 6, 13 s | all leading groups $\lambda^{e_0+e_1m}$ with symbolic $m$ (own grouping) |
| [mixed_res.py](review/mixed_res.py) → [.txt](review/mixed_res.txt) | 10 s | Proposition M: $q_m$ and $c_m$ as the lane states; $\operatorname{Res}_\xi=144(m-5)^2(m-2)^3(4m-9)(13m-31)^2$; with $Q_3$: the root $m=-1.5231357$ |
| [m1_check.py](review/m1_check.py) → [.txt](review/m1_check.txt) | 11.5 s | $m=1$: all three tied leading coefficients divisible by $(\kappa_0^2\xi^2+n^2)(\kappa_0^2(\xi+1)^2+n^2)$; the $Q_2,C_{32}$ cofactors meet only on $80\kappa_0^2+841n^2=0$ at $\xi=-44/29$, where the $Q_3$ cofactor is $-6365529n^6/50\ne0$ |

### Theorem 1 and its corollaries

| # | Result (hypotheses) | Grade | Evidence | What is missing |
|---|---|---|---|---|
| 1 | **Theorem 1.** Particular branch without transported pairs, $B_0=\eta=1$, $I_0=0$, $n\ne0$. First-order ellipse of constant shape, $K=A+e\cos\phi$, $K\sigma=-e\sin\phi$, $A>1$, $\phi$ real $C^5$ on an interval, $\tau$ from Riccati. If $Q_2=C_{32}=0$ identically for some constants (complex allowed), then $u=\phi'$ is constant. $Q_3$ is not used. | **ACCEPTED** | Rows: second exporter (X87), identical to X162's. Steps T3 and T2 in my own code, T1 by hand (below) | — |
| 1a | Step (1.1), the collected form of $Q_2$ on the stratum | ACCEPTED | X87's $Q_2=\tfrac23\,$RHS(1.1) exactly | — |
| 1b | **Step T3 (algebraicity).** Lemma 2.1 (tops, degrees) and Lemma 2.2 ($\deg_w\operatorname{Res}_v(g_1,Xg_1)=13$, top $\pm\hat f_2(120e^2n(A^4-1)S/K^3)^2\ne0$ for all constants). Then $w$ is a non-constant function on a curve $\hat C$ with derivation $D=2iz(w+n)\,d/dz$, and $Q_2=C_{32}=0$ in $\mathbb C(\hat C)$. | ACCEPTED | Tops and bounds recomputed (`t3_check.py`); the isobaric weight argument read (indices sum to 6; bound $3\cdot4+2\cdot5-\tfrac32\cdot6=13$; only $f_2,f_0,h_2,h_0$ attain their bounds; the top is $\pm\hat f_2\operatorname{Res}_{2,2}$ of two even quadratics). Degree 13 on one full resultant. The reduction to an interval with $w\ne0$ and the function-field argument read: correct | — |
| 1c | **Step T1 (where the pole is; $Q_2$ only).** A pole of $w$ lies over $z\in\{0,\infty\}$; $w=\pm i/\lambda+a_0+a_1\lambda+\cdots$ (integer exponents), $\zeta\sim8e^2\lambda^{-2}$, $K\sim4e^2/\lambda^2$. | ACCEPTED | By hand. In each case $1/\delta$ is holomorphic with a zero of order $N-1$ ($N=a+b$ in I, III; $N=b$ in II). Case I: $2e^2(w^2)''$ dominates for $\theta<1$. Case III: the two dominant terms sum to $4e^2c^2\theta(\theta+2)\ne0$. Case II: $c=i\rho/2$; $\rho<2$ forces $\rho=3$, $\rho>2$ leaves one term, $\rho=2$ gives $\zeta_0=8e^2$ (also in code). Non-integer exponents: the linearisation $4ie^2\delta(r-1)(r+1)(r-2)/r$ re-derived from the three dominant terms | see Errors 3 (one order estimate misstated; conclusion unaffected) |
| 1d | **Step T2 (obstruction (4.1)).** $[\lambda^{-5}]C_{32}=\tfrac{e^2}n[\lambda^{-1}]Q_2+\tfrac{ie^2(6a_0+7n)}n[\lambda^{-2}]Q_2+12iA(A^2-1)$, identically; mirror image at $z\to0$. | ACCEPTED | `t2_check.py ±1`: by elimination and as a verbatim identity, at both places, on X87's rows. Lane's V2 (raw rows mod $p$) and V3 (M126 vacuum, $96iA(A^2-1)$) reran identical | — |
| 1e | $Q_3$ analogue $[\lambda^{-6}]Q_3=\dots+72A(A^2-1)$ | ACCEPTED | `t2_check.py` | — |
| 2 | **Corollary 2.** Every P4 solution in the stratum is Killing ($u\equiv0$), M23's $G\equiv0$ conic ($u\equiv2n$), or a conic (C) with $\omega\ne n$, which is `x31` with $H=0$. | ACCEPTED for "$u$ constant $\Rightarrow$ Killing or a conic (C)"; **accepted in outline** for naming the conics `x31` with $H=0$ | Theorem 1; $A=1$ and $u\equiv0$ checked by hand (Riccati forces $Y$ and $\tau$ constant). The $H=0$ part is X31's "P4 iff $H=0$", accepted in outline in `1c5c866f` | the "only if" of X31's characterisation, as in `1c5c866f` |
| 3 | **Corollary 3 (vacuum).** In vacuum the stratum carries only Killing data and M277's vacuum conic. | ACCEPTED for "no non-conic solution in the stratum, in vacuum"; in outline for "exactly one conic orbit" | Theorem 1 at $\mathrm{pp}=I_2=I_4=0$; uniqueness on the conic stratum is M277 REVIEW 1b (in outline). The reading in M126's picture (circle $\cosh d=A$) is taken from the brief; I did not check it | as in M277 REVIEW 1b |

### Proposition G and the other singular places (§6)

| # | Result (hypotheses) | Grade | Evidence | What is missing / relation |
|---|---|---|---|---|
| 4 | **Proposition G.** Particular branch, $n\ne0$. Formal Laurent series at $\lambda=l-l_0$: $K=\lambda^{-2}(\kappa_0+\kappa_1\lambda+\cdots)$ with $\kappa_0\ne0$, and $x=-n\sigma$ a power series. If Riccati, $Q_2=0$ and $C_{32}=0$ hold coefficientwise, then: (1) $Y$ has at most a simple pole ($[\lambda^{-6}]Q_2=16Y_{-2}^2$); (2) $\kappa_0=-4(1+y^2)$; (3) (6.1) holds, so $y=0$. Hence $K=-4\lambda^{-2}+\cdots$ and $Y$ is regular. The stratum pole is the case $y=iA$, $x_0=-in$. | **ACCEPTED** (for Laurent data) | `g_check.py A,B,C`: each step, and (6.1) verbatim on X87's general rows with my engine. Lane: `genpole3.py` (X162), V4 (raw rows mod $p$; M126 vacuum $-96y(1+y^2)$), reran identical. The multipliers in (6.1) are polynomial, so no case split is needed. A naive elimination would need one: the $\kappa_3$ pivot of $[\lambda^{-1}]Q_2$ is $2(4-y^2)/(3(1+y^2))$ | Puiseux data ($K=\kappa_0\lambda^{-2}(1+O(\lambda^{1/q}))$) not covered. Known as a CLAIM: the $b=1$ case of X87's "bounded tilt, unbounded speed" row ($z=O(1)$), for algebraic orbits |
| 5 | **Proposition $G'$.** $K=K_0+K_1\lambda+\cdots$ ($K_0\ne0$), $x=-1/\lambda+x_0+\cdots$ (Laurent): $Y=y/\lambda+\cdots$, $y=K_0x_0/n$, and $y(1+y^2)=0$; at $y=0$, $K_1=0$. | ACCEPTED (Laurent data) | `gprime_check.py`; V5 reran identical | new at P4 (X151 Lemma C is at P5) |
| 6 | **Proposition M.** $K\sim\kappa_0\lambda^m$, $x\sim\xi/\lambda$, $\xi(1+\xi)\ne0$, $m<1$ real, Puiseux corrections allowed: $Q_2=C_{32}=0$ is impossible. | **ACCEPTED** | My grouping on X87's rows. For $m<1$ the groups $\lambda^{2m-6}$ ($Q_2$) and $\lambda^{3m-8}$ ($C_{32}$) are the unique lowest ones, and no group below them sums to zero, so Puiseux corrections cannot reach these coefficients. Leading coefficients and resultant as the lane states | For $m<0$: X87's resultant (Errors 1). New for $0\le m<1$ |
| 7 | Zeros of $K$: $m>1$ impossible by $Q_2$ ($[\lambda^{-4m}]Q_2=n^4/(6\kappa_0^4)$); $0<m<1$ with $x$ regular impossible ($\tfrac23m^2(m+3)$). | ACCEPTED | `mixed_m.txt`, `mixed_m_xreg.txt`: the groups are the unique lowest ones on these ranges, for $x\sim\xi/\lambda$ and for $x$ regular | — |
| 7′ | Zeros: $0<m<1$ with $x=o(1/\lambda)$ but not regular; $\tfrac12<m<1$ with $\xi=-1$ | CLAIM (exact, reran identical) | `genpole_zero_m.py` | an own derivation |
| 8 | $m=1$: the factor $(\kappa_0^2\xi^2+n^2)(\kappa_0^2(\xi+1)^2+n^2)$ in all three rows; off F1, F2 excluded (needs $Q_3$; $Q_2,C_{32}$ leave $\xi=-44/29$). | ACCEPTED | `m1_check.py` | the factor is `c2950829`'s $(A^2+1)((A+2B)^2+1)$, $A=\kappa_0\xi/n$, $B=\kappa_0/(2n)$ |
| 8′ | F1, F2 admissible "at the orders computed" | CLAIM | lane only | — |
| 9 | $x$ regular at a pole of $K$: $-1<m<0$ impossible ($Q_2$) | ACCEPTED | `mixed_m_xreg.txt`: $(-4,0)$ is the unique lowest group for $-1<m<1$ | — |
| 10 | $m=-1$, $x$ regular (Laurent): impossible by $Q_2,C_{32}$ | ACCEPTED | `b1_free_y.py` ($y=\pm i/2$ forced; $y=0$ excluded), `b1_check.py` ($\pm\tfrac32i\kappa_0$) | the $b=2$ case of X87's table (CLAIM there) |
| 11 | $m<-2$, $Y\not\sim\lambda^{m/2}$ impossible; $m=-3,\dots,-6$: $[\lambda^{3m/2-2}]C_{32}=-\tfrac34m(3m-2)y^3$ | CLAIM (exact at random points; reran) | `genpole_xreg_m.py`, `genpole_BC.py` | X87 excludes all $0<b<1$, i.e. all $m<-2$ (CLAIM). The two are independent |
| 12 | §6.1: the branch $y=0$ of G is consistent through relative order 5 ($\mathrm{pp},\kappa_3,x_4$ determined) | CLAIM (exact, reran identical) | `genpole_y0c.py` | this is `1abc2ccc`'s fast pole; `d3bf4be9` carries it through degree eight at P5 |
| 13 | Control at X151's `arc` type ($m=-2$, $\xi=-1$): $x_0=0$; double pole of $Y$ excluded ($-\tfrac{31}2y^3$); the arc's branch open | CLAIM (random points) | lane only | — |
| 14 | `polesub.py`: unit ideal mod 65521 | CLAIM (one prime), superseded by (4.1) | — | — |

## Errors and overstatements

1. **result.md:45 ("Proposition M (new …)") and the §6 table as a whole: most of it is already known in the graph,
   which the lane did not cite.**
   - X87's [poles.md](../X87/poles.md) already gives a P4 pole table with pressure, for algebraic orbits, as a CLAIM
     in `e8042d77`. In its "unbounded tilt" step the $Q_2,C_{32}$ faces have resultant
     $(a+1)^3(5a+2)^2(9a+8)(31a+26)^2/2592$.
     - Under $a=-2/m$ and $t=X/Y=-a\xi$, this resultant is the lane's $144(m-5)^2(m-2)^3(4m-9)(13m-31)^2$, and
       $t^2(t-a)^2$ becomes $a^4\xi^2(1+\xi)^2$.
     - So Proposition M for $m<0$ is X87's "$X=aY$".
   - For the $m=1$ zeros, the lane's factor is `c2950829`'s $(A^2+1)((A+2B)^2+1)$.
   - The branch $y=0$ of G is the fast pole: `1abc2ccc`, and `d3bf4be9` through degree eight at P5. §6.1, with its
     relative order 5 at P4, is weaker than both.
   - X87's "bounded tilt, unbounded speed" row (CLAIM) claims to exclude several places that the lane lists as open:
     every speed exponent $b\ne1$, which covers $x$ regular at all $m\ne-2$, including $-2<m<-1$ and the other
     $m<-2$. X87's $a\ne b$ cases likewise exclude poles of $x$ of order $>1$ at poles of $K$.
   - In vacuum, X73/M137 (`58f63063`) has the corresponding level-5 table; X151's Theorem H (`8760daf8`) has it at P5.
   - **Correct statement:** §6 is an independent derivation of most of X87's P4 pole table and of `c2950829`. It uses
     X162's rows, formal Laurent or Puiseux germs, and no algebraicity hypothesis. It adds two things at P4: the places
     over finite non-zero $K$ ($G'$, and M at $m=0$), and M for zeros of order $<1$.
2. **result_1.md:81.** The claim that G is "the first constraint on non-conic solutions that is not tied to a stratum"
   is wrong; see 1. result.md no longer makes it, but result_1.md is in git.
3. **proof.md:133 (Case III).**
   - The text says "the others are $O(\lambda^{-2\theta-1})$". This is false for the term
     $e^2\frac SKw'(-2nw)$: its order is $\lambda^{-\theta-2}$, which is larger than $\lambda^{-2\theta-1}$ for
     $\theta<1$.
   - It is still $o(\lambda^{-2\theta-2})$, so the contradiction stands.
   - Correct: "the others are $o(\lambda^{-2\theta-2})$".
4. **proof.md:18** cites "(§3, Remark)" for the $Q_3$ variant; the Remark is in §2.
5. **result.md:36 and the table of proof.md §6.2: scope.** The table is headed "formal/Puiseux expansions, $m$ real".
   - That holds for Proposition M and for the leading-group exclusions (items 6, 7, 9).
   - $G$, $G'$, $m=-1$, regime C and the arc control are computed on Laurent data. For odd $m$, regime C uses series
     in $\lambda^{1/2}$.
   - So these rows say nothing about germs whose corrections have other fractional exponents. The propositions
     themselves state Laurent data correctly.
6. **result.md:30.** "Corollary, with the same evidence": the vacuum corollary's "single conic orbit" inherits M277
   Theorem C's uniqueness, which is accepted in outline (M277 REVIEW 1b). Corollary 2's naming of `x31` likewise
   inherits `1c5c866f` (in outline).

## Relation to the graph

**Theorem 1: new.** Proposed fact (proved, ACCEPTED). Title: *A constant-shape first-order ellipse turns uniformly at
third order (M299 Theorem 1)*.

> In the particular system of [`b29712d1`] (no transported pair; $B_0=\eta=1$, $I_0=0$, $n\ne0$, $k>0$), let the
> first-order ellipse have constant shape: $\operatorname{tr}MM^\top=K(1+\sigma^2)+1/K\equiv2A$ with $A>1$. Then
> $K=A+e\cos\phi$ and $K\sigma=-e\sin\phi$, with $e^2=A^2-1$, $\phi$ real and $C^5$ on an interval, and $\tau$ is
> fixed by Riccati. If $Q_2=C_{32}=0$ hold identically for some constants (complex ones allowed), then $\phi'$ is
> constant. So every P4 germ with constant ellipse shape is Killing ($\phi'=0$), M23's $G\equiv0$ conic
> ($\phi'=2n$), or a conic (C), which is X31's $H=0$ by [`e9ddaa30`], [`1c5c866f`]. The identification of the
> conics is in outline there. No rigid ellipse turns non-uniformly, neither as a local arc nor periodically, and
> $Q_3$ is not needed. In vacuum the stratum carries only Killing data and M277's vacuum conic (uniqueness in
> outline).
>
> Proof: three exact steps.
> - T3: the resultant $\operatorname{Res}_v(g_1,Xg_1)$ of $C_{32}$ reduced by the $Q_2$ flow has $w$-degree 13,
>   with a constant-free top coefficient. So a non-constant $w=\phi'/2-n$ lies on an algebraic curve and has a pole.
> - T1: by $Q_2$ the pole lies over $e^{i\phi}\in\{0,\infty\}$, with $K\sim4e^2/\lambda^2$.
> - T2: there $[\lambda^{-5}]C_{32}$ equals a polynomial combination of $Q_2$ coefficients plus $12iA(A^2-1)\ne0$.
>
> Evidence: exact, ACCEPTED (M299 REVIEW).
> - The rows were re-exported with X87's direct exporter on the stratum ring and are identical to X162's.
> - The referee recomputed Lemmas 2.1–2.2 and (4.1) in own code at both places, and re-derived T1 by hand.
>
> Files: `swarm/M299/proof.md`, `swarm/M299/result.md`, `swarm/M299/rows.py`, `swarm/M299/algebraic.txt`,
> `swarm/M299/lowest.txt`, `swarm/M299/q2form.txt`, `swarm/M299/check_pole_modp.txt`, `swarm/M299/m126_pole.txt`.
> The referee's scripts are in `swarm/M299/review/` (`x87_stratum.py`, `t3_check.py`, `t2_check.py`); they are
> not committed, so commit them with the merge if they are cited.

Placement:
- Reference it from [`e34df4c1`]. On this stratum it answers that fact's question: there is no orbit of
  transcendence degree $>1$, and indeed no non-conic orbit.
- For M277's strata table (classification.md §5): under the row "particular, moving, not a conic", add the sub-row
  "constant ellipse shape: complete (M299)".
- What it means for M277's (*):
  - (*) holds on this stratum, locally.
  - A counterexample must change its ellipse shape; the constant-curvature stratum is separate.
  - The theorem is a test of (*), not a step toward its proof.

**Proposition G: new as an exact statement, and evidence for a CLAIM row.** Proposed fact (proved, ACCEPTED). Title:
*At a double pole of the curvature with regular tilt, third order forces the fast pole (M299 Proposition G)*.

> In the particular system of [`b29712d1`] with $n\ne0$, take formal Laurent germs $K=\lambda^{-2}(\kappa_0+\kappa_1\lambda+\cdots)$
> with $\kappa_0\ne0$, and $x=-n\sigma$ a power series. If Riccati, $Q_2=0$ and $C_{32}=0$ hold coefficientwise,
> then $Y=\tau-I_2+n/K$ has at most a simple pole, with residue $y$, and $\kappa_0=-4(1+y^2)$. Moreover
> $[\lambda^{-5}]C_{32}=-\tfrac{1+y^2}n[\lambda^{-1}]Q_2+\tfrac{3\kappa_1+4x_0(1+y^2)}{4n}[\lambda^{-2}]Q_2-12y(1+y^2)$
> identically, so $y=0$: $K=-4/\lambda^2+\cdots$ and $Y$ is regular.
> - No algebraicity hypothesis is used.
> - Not covered: germs with fractional corrections.
>
> The rigid-ellipse pole of Theorem 1 is the case $y=iA$.
>
> Evidence: exact, ACCEPTED.
> - The lane derived it on X162's rows; the referee derived it verbatim on X87's rows with an own Laurent engine.
> - Two further checks: mod $p$ on the raw rows, and in M126's vacuum hierarchy ($-96y(1+y^2)$).
>
> Files: `swarm/M299/proof.md` §6, `swarm/M299/genpole3.txt`, `swarm/M299/check_genpole_modp.txt`.

Under [`e8042d77`]'s pole-table evidence (X87 `poles.md`, CLAIM), add M299 as independent evidence for three steps:
- the "bounded tilt, unbounded speed" row at $b=1$ ($z=O(1)$), for Laurent germs;
- the exclusion at $b=2$ ($m=-1$, $[\lambda^{-4}]C_{32}=\pm\tfrac32i\kappa_0$ after $Q_2$);
- the "unbounded tilt" step $X=aY$ (Proposition M: same resultant; derived exactly with symbolic exponent in two
  exporters, and valid for Puiseux corrections).

I propose to raise these three steps to ACCEPTED. The rest of X87's table is untouched.

**Proposition $G'$ and Proposition M on $0\le m<1$: new at P4.** Proposed fact (proved, ACCEPTED). Title: *Places over
finite non-zero curvature at P4 (M299)*.

> In the same system, let $K$ be regular with $K(l_0)\ne0$, or let $K$ have a zero of order $m<1$, and let $x$ have a
> simple pole at $l_0$. Then the residue of $x$ is $-1$ (Proposition M).
> If moreover $K,x$ are Laurent and $K(l_0)\ne0$, then $Y=y/\lambda+\cdots$ with $y(1+y^2)=0$. At $y=0$ also
> $x_0=K_1=0$ (Proposition $G'$).
> M277's `helical` family has a place of this kind, with $y=0$.
>
> Evidence: exact, ACCEPTED. Files: `swarm/M299/proof.md` §6, `swarm/M299/genpole_alpha.txt`,
> `swarm/M299/check_alpha_modp.txt`, `swarm/M299/genpole_mixed_m.txt`.

At P5, X151's Lemma C ([`8760daf8`]) is the stronger statement: there $x,p,Y$ are regular over finite non-zero $k$.
$G'$ is consistent with it: P5 removes the case $y=0$, and with it `helical`.

**Zeros ($m\ge1$):** these agree with [`c2950829`] (in outline). They are a second derivation of its leading factor,
not a new fact.

**Contradictions:** none. Theorem 1 agrees with the local completeness of `x31` (M277 §3). X151's arc is not on the
stratum: on it $\partial_p\operatorname{tr}MM^\top=2p(4n^2+4p^2+3t^2)/(nt(t^2-4n^2))\ne0$, with $p$ moving ([review/arc_trace.py](review/arc_trace.py) → [.txt](review/arc_trace.txt), from M277 `families.py`'s arc data).

## Open questions

1. **(*) for algebraic orbits at P4.** Is every real periodic P4 orbit on the particular branch that has moving
   curvature and is algebraic a conic?
   - The places at finite $l$ are listed: X87's table, with M299 as a second engine, and `c2950829`.
   - What is open is the type in which $x,l$ are bounded at a pole of $k$. These places are at infinite $l$, and every
     conic has its places there.
2. **Algebraicity at P4 ([`e34df4c1`]).** This is exactly the missing global step for two free functions. With $C_{43}$
   added it holds ([`158f9204`]), and P5 is classified ([`3a5e47e5`]). At P4 it is open.
3. **One-function strata.** Let $\Gamma$ be an algebraic curve in the $(K,K\sigma)$-plane other than a circle. Are the
   P4 germs with $(K,K\sigma)\in\Gamma$ conics or Killing only? Every algebraic P4 orbit lies on such a stratum.
4. Does the fast pole occur on any actual P4 solution that is not algebraic? Its formal tower is consistent to relative
   order 5 at P4 and to degree eight at P5.

## What it answers

The brief's wanted item 1, a theorem that every P4 solution in the stratum has $u$ constant, is delivered. It is
stronger than asked: it holds for local arcs, it needs $Q_2$ and $C_{32}$ only, and it allows complex constants. The
vacuum slice is stated, as asked; M300's shooting should find no orbit on the circle $\cosh d=A$ except the vacuum
conic.

The brief also asked whether the method extends to two unknown functions. The lane's answer is right: the local step
extends and the global step does not. But the local step had largely been done already, for algebraic orbits, in X87's
P4 pole table. The brief notes did not point to it, so the lane re-derived it.

Premise check: the brief asked a finite, well-posed question, and its own caveat stands. Success tests (*); it does not
advance a proof of (*). The global step for (*) is [`e34df4c1`] together with the places at infinite $l$, and neither
is touched.

## Tools and techniques

- **Algebraicity from a top-degree resultant** (Lemma 2.2). Weighted degree bounds make the top coefficient of
  $\operatorname{Res}_v$ a resultant of two even quadratics. This gives algebraicity with 13 symbolic constants without
  computing the elimination. It is reusable on any one-function stratum.
- **Obstructions as identities with polynomial multipliers**, as in (4.1) and (6.1). They need no pivots and no case
  splits. In G the natural pivot $2(4-y^2)/(3(1+y^2))$ vanishes at $y=\pm2$, so an elimination would have needed a
  case split.
- **A function with poles only at finite $l$.** On the stratum, $w=\phi'/2-n$ is constant exactly on conics, and
  $Q_2$ puts its poles at finite $l$. That is why the conics, whose places are at infinite $l$, never enter. An
  analogue for two functions would close open question 1; this is my suggestion, not the lane's.
- **X87's exporter on a stratum ring** ([review/x87_stratum.py](review/x87_stratum.py), 30 lines). It gives the
  stratum rows in 0.3 s, with Riccati checked by the exporter, and is a template for any one-function stratum.

## Important

- **Theorem 1 is ACCEPTED** and can enter the graph as proposed above.
- **§6 duplicates X87's P4 pole table and `c2950829`.** The graph merge should record it as independent evidence for
  those rows, which raises three CLAIM steps of `e8042d77` to ACCEPTED. It should not record §6 as new facts, except
  $G'$ and M on $0\le m<1$. Proposition M's resultant is X87's after $a=-2/m$.
- No accepted fact is shown wrong.
- Process: brief notes that list "closest earlier work" should also search the graph for the tool the lane will use;
  here, pole tables at P4. A `facts search pole` would have found `e8042d77`, `1abc2ccc` and `c2950829`.

## Next steps

1. **Lane: (*) for algebraic P4 orbits (open question 1).** Collect the places at finite $l$ (X87's table, M299,
   `c2950829`, $G'$), then attack the bounded type at infinite $l$. Look for a function $f$ that is constant exactly
   on conics and whose poles cannot lie at infinite-$l$ places, the analogue of $w$; candidates are $DG$ and the
   defect of $\operatorname{tr}MM^\top$. Workstation-sized.
2. **Lane: other one-function strata (open question 3)** with the X87 stratum chart and the Lemma 2.2 argument. This
   is cheap, and it tests (*) on more strata of the same kind.
3. **Referee task:** cross-check X87's remaining CLAIM rows ($b\ne1,2$; $a\ne b$; the $a=1$ split) with M299's
   `genpole_xreg_m.py` and `genpole_BC.py` machinery, which is an independent engine.
4. For [`e34df4c1`]: compute the differential dimension of the P4 system on the particular branch. This decides
   whether P4 alone can force algebraicity, or whether transcendental orbits must be searched for.
