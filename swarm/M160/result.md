# M160 result: fewest rows (S3-3)

**Headline.** The threefold half of (T), dominance included, holds with the three outputs $6H_{03},W_{12},W_{21}$:
rows 0-8, the $h_{FFFF}$-free rows. $N=0$ with rows 0-8 is an exact characteristic-0 certificate in X89's form
(`n0/verify9.py`, 60 s). So the threefold half needs neither $h_{FFFF}$, nor $H_{22}$, nor the first integral
$\Xi_5$, nor the quintupole.

The structural reason is an exact identity on the files (Lemma H″ below). The four $h_{FFFF}$-free combinations of
the five $H$ rows lie in the ideal of $R_0,R_1,R_1',R_2,R_2'$. On a 9-row invariant $S$ the eight rows therefore hold
with $h_{FFFF}$ replaced by the function $\Xi_5=h_{FFFF}+4t^2R_5$.

For the genuine rows the identity also settles the bookkeeping M145 REVIEW (Errors 2) asked for. Every 8-row
certificate of (T) stays valid verbatim after the exact substitution $R_j=c_jR_5+\mathrm{RHS}_j+q_jR_0$; no
certificate was rerun, and the η-quotients $q_j$ are not stored (corrected in M160-a, REVIEW error 1).

With rows 0-8 the surface half also goes through, except at one input. New computations close X84's case (i), X83's
$B=4$ survivor and X84's varying-ratio census without $H_{40}$. The input that remains is the transverse-divisor
reduction [b400eeac], which rests on the curve-leaf pole exclusions [c398917b]. As written, those use
$\Xi_5=h_{FFFF}$. A new probe (§4) rebuilds their equations with M155's own checker for the 9-row system. The two
bounded-spin closings of alternative 1 then close one order later: $R=2$ over $\mathbb Q$, $R=1$ modulo two
primes. The four square-root-spin alt1 closings also close over $\mathbb Q$; two of them need the $H$ rows taken
two orders further. Not settled: alt1_R1 over $\mathbb Q$, alternative 2 (pole type (ii), M152's
`curve_ii_full.json`) and alternative 3.

$Q\equiv0$ over $\mathbb C$ [8af2d63b] fails with rows 0-8: there is an explicit moving curve with
$H_{03}=W_{12}=W_{21}=0$ and $\Xi_5$ varying, off X88's chart.

All evidence below is **internally checked**: my own runs, or a sub-agent's reading as marked. Nothing here has been
refereed.

## 1. N = 0 with fewer rows (problem 1)

**(a) Rows 0-8 (9 generators): N = 0 holds at every complex profile, characteristic 0.** Evidence: exact,
internally checked. Files: `n0/verify9.py`, transcript `n0/verify9.txt`.

X89's proof carries over with two changes:
1. **The lifts.** X89's lift 4 used rows 9, 10, 16. It is replaced by a new 79-term lift in rows 0-7. Lifts 1, 2, 3, 5
   are X89's own.
   - The rows-0-8 boundary has syzygies of degree 7 (3) and 8 (20); 23 of them have a nonzero correction.
   - The selection (`n0/find_choose9.py`, mod 32003, discovery only) is written to `n0/lifts9.json`.
2. **The global bound moves from degree 9 to degree 10.**
   - At degree 9, $J_0$ has Hilbert function 58, against at most 21 with X89's 24 rows. It is 21 from degree 10 on.
   - Integer minors certify the bound (`n0/state_minors9.json`, `n0/state_ranks9.py`):
     - a 560×560 minor at degree 10 of the full ring;
     - 161×161 and 203×203 minors at degrees 10 and 11 after $a=-u-v$;
     - all nonzero, at both directions (3,5) and (2,3).
   - So $(R/J_0)_{n}\le21$ for $n\ge10$, and the corrected closed fibre has length at most 42.

Everything else of X89 reruns with the same numbers:
- the local lengths of $I_0$ (rows 0-8): 17, 10, 16, 17 at $p_u,p_v$ and 9, 2, 4, 6 at $q$;
- the symbolic four-jets over $\mathbb Q(t,c,d,\text{profiles})$ (`n0/branch9.py`): 17, 10, 16, 17 at both
  centres;
- the axis layer (`n0/axis9.py`);
- X89's `collision_certificate.py`, unchanged. A spy asserts that it reads only rows 0, 1, 2, 3, 4, 6, 7.

The verifier also checks that rows 0-8 hash as in X89's `verify.txt`.

The proof text changes in two places only: §1 (the five identities) and §2 (degree 9 becomes 10, rank 560 of 581).
In §3 the "other 23 rows" become 8. §6's Hilbert polynomials change, but they are not used for $N=0$.

**(b) The 12 genuine generators.** (a) implies (b), which answers [6bf976cc](b). [6bf976cc](a), the bound (V), is
dropped as the brief says.

**Smaller sets** (brief's first test, mod p): with rows 0,1,2,3,4,6,7, or orders ≤ 1, X89's numbers break ($J_0$ of
length 46 or 52), although random affine fibres stay empty. Rows 5 and 8 ($W_{12}'',W_{21}''$) enter lifts 1 and 3.

## 2. Lemma H″: on a 9-row invariant S the eight rows are one function

Exact on the files (M148's chart rows = X88's; `dom/h2_membership.sing`, `.txt`). Modulo $R_0$, by division in
$\eta$ (its $\eta^2$ coefficient $-16cdt^2$ is a unit), in the Laurent chart ring:
$$
\begin{aligned}
E_3&:=R_3-\tfrac{t^2}6R_5=-\tfrac{t^2}{24}R_1'-tc\big(\tfrac{t^2}6R_2+\tfrac t4R_1\big),&
E_4&:=R_4-\tfrac{2t}3R_5=-\tfrac t6R_1'-\tfrac23t^2c\,R_2,\\
E_6&:=R_6-\tfrac2{3t}R_5=\tfrac16R_2'+\tfrac{2d}{3t}R_1,&
E_7&:=R_7-\tfrac1{6t^2}R_5=\tfrac1{4t}E_6+\tfrac d{4t}R_2 .
\end{aligned}
$$
Here $R_1'=DR_1+(a-2c)R_1$ and $R_2'=DR_2-(a-2c)R_2$ are the charged derivatives, i.e. rows 4 and 7.

- The $h_{FFFF}$ coefficients of $R_3,\dots,R_7$ are $-\tfrac1{24},-\tfrac1{6t},-\tfrac1{4t^2},-\tfrac1{6t^3},
  -\tfrac1{24t^4}$ (`dom/fam_a_free.txt`). So each $E_j$ is $h_{FFFF}$-free. The coefficients $c_j$ are Lemma K's
  $\binom4j K^{4-j}\bar K^j/(6K^2\bar K^2)$ at $K=1,\bar K=1/t$.
- These identities are M145's (16) made explicit on the files; they need no Lemma K.
- **Consequence.** Put $\Xi_5:=h_{FFFF}+4t^2R_5$, which is $h_{FFFF}$-free. On an irreducible $D$-invariant $S$ with
  $R_0,R_1,R_2\in I(S)$, all derivatives vanish too, so $R_j=c_j(\Xi_5-h_{FFFF})/(4t^2)$ in $\mathbb C(S)$.
- So **a 9-row $S$ is exactly an 8-row $S$ in which $h_{FFFF}$ is allowed to be a function on $S$.** If $\Xi_5$ is
  constant on $S$, $S$ is an 8-row $S$ at the profile $h_{FFFF}:=\Xi_5|_S$.
- An argument transfers from 8 rows to rows 0-8 iff it uses the $H$ rows only through $h_{FFFF}$-free combinations.
  In the polarized basis of X75, X78, X83 and X84: $H_{40}$ is the only one of the 13 faces that contains $h_{FFFF}$
  (checked, `dom/wall9.txt`). So a 9-row $S$ kills every polarized row except $H_{40}$, which carries $\Xi_5$.
- **For the genuine rows,** the same identities put $H_{04},H_{13},H_{31},H_{40}$ in the ideal of the four genuine
  outputs through order 1, explicitly. This is the identity "(16) at degree 3 on the files" that M145 REVIEW Errors 2
  requires for reusing the eight-row certificates.

## 3. Rows per node (problem 2)

Row numbers follow X89; rows 0-8 are $6H_{03},W_{12},W_{21}$ at orders 0-2. "Free on S" means that on an invariant
$S$ every derivative of a vanishing row vanishes, so the order is no restriction there.

| Node | Rows used, as proved | With the genuine rows | With rows 0-8 | Evidence |
|---|---|---|---|---|
| (I) of [bd5c8b3e] | $\eta^2$ coefficient $-16cdt^2$ of row 0 | yes | **yes** | X88 `proof.md` l. 147-151 (reading) |
| (III) of [bd5c8b3e] | row 0 and the two $a\ne0$ boundary directions (K3)(3); second proof: C3, $W_{11}$, $H_{03}$ (level 4) | yes | **yes** | X88 `proof.md` l. 154-156, `surface.md` l. 3; (K3) below |
| velocity boundary [beca9ab9] | all 24 forms and the 8 order-0 forms (X88 `boundary.py`) | yes | **yes, except the Hilbert polynomials**: same conics and the same chart $a=1$, exactly; the constants become $4n+28$, $4n+32$ (mod p) | `n0/boundary9.py`, `.txt` (exact over $\mathbb Q[U,V,E,G]$); first test (mod p) |
| dominance [5d4db2d5], M148's proof | $R_0,R_1$ (Prop. 3), $R_3,R_5$ (Prop. 2), (K3) | yes | **yes**: Prop. 2 needs only $E_3\in(R_0,R_1,R_1',R_2)$, whose type-(a) top form is $m^5t^3cd(c+d)/48$; (K3) holds for rows 0-8 | `dom/fam_a_free.txt`, `dom/e3_membership.txt`, `n0/boundary9.txt` |
| dominance, X78's proof | "the original rows through level five" | — | not audited | |
| $N=0$ [866bc8b6] | 24 rows | yes | **yes**: rows 0-8 at orders 0-2; the step at $q$ uses rows 0,1,2,3,4,6,7 | §1 |
| surface (i), log loss carried by $Dx$ [0e11e0c0] | C3, trace, $H_{30},W_{30},H_{40}$; $H_{40}$ forces $a=0$ | yes | **yes, by new computations**: $\lambda>2$: the lowest weighted forms of $E^jH_{30},E^jW_{30}$ ($j\le3$) force $a=P=U=V=B=0$; $\lambda=2$: their residues generate (1); $0<\lambda<2$ uses only $P=0$ and the trace | `dom/spin9.py`, `dom/spin9_t0.py` (X84's own model; transcripts `.txt`) |
| surface (i), log-regular, X83 [1acb4528] | mixed rows, $H_{33}$; at $B=4$ all 13 faces fix the profile stratum; the transverse minor uses C3, $W_{11}$, $W_{30}$, $W_{31}$, $H_{30}$ | yes | **yes**: without $H_{40}$ the $B=4$ stratum is larger ($m_{FFF},m_{FFG},m_{FGG},m_{GGG},\ell_{GG}$ free, $\ell_{FF}=-\ell_{GG}$). The twelve $h_{FFFF}$-free faces with $D^0..D^2$ give full column rank 17 (9 jets and 6 profile-weighted $T$ columns) at $X=2$, both signs of $A$ | `dom/wall9.py`, `dom/wall9_normal.py` (X83's linearization imported), `.txt` |
| surface (i), transverse divisor [b400eeac] | the curve-leaf pole exclusions (alternatives 1-3) | yes | **partly**: it rests on [c398917b] (below); alternative 1 goes through for the 9-row system (§4; five of the six finite charts over $\mathbb Q$, alt1_R1 mod $p$), alternative 3 is open | §4 |
| surface (ii), constant ratio | $W_{31},H_{30}$ | yes | **yes** | X84 `algebraic_centre.md` l. 16-20 (sub-agent reading) |
| surface (ii), varying ratio | census of $H_{30},W_{30},W_{31},H_{40..44}$, Bézout 2197 | yes | **yes, by a new census**: with $H_{30},W_{30},W_{31},H_{41..44}$ (no $H_{40}$), all 2198 integer fibres $2\le r\le2199$ have length 2; degrees 7, 10, 8, 13, 13, 13, 11, so the Bézout bound is again 2197. $H_{30},W_{30},W_{31}$ alone give length 30 | `dom/census9.py` (X84's `position_samples.py` imported), `dom/census9_free.txt` (188 s) |
| surface (iii), first transverse layer | $H_{30}$, trace, $W_{30},W_{31}$ | yes | **yes** | X84 l. 52-57 (sub-agent reading) |
| one-slope theorem [5dc10038] | level 4 | yes | yes | facts |
| [6f1ca3a6] (M146) | $R_0$'s $\eta^2$ coefficient, (K3), the field | yes | **yes** ((K3) for rows 0-8 is now exact) | M146 `result.md` l. 179 (sub-agent reading) |
| curve leaves [c398917b] (M152, M155 certificates) | inputs list all rows | **yes**, by the identities of §2 | **as written no** (the finite closings use $H$ coefficients beyond the one that fixes $h_{FFFF}$, i.e. $\Xi_5$ constant). **For the 9-row system, new probes (§4):** both bounded-spin alt1 finite closings close at order 4 ($R=2$ over $\mathbb Q$; $R=1$ mod two primes). All four square-root-spin alt1 closings close over $\mathbb Q$ (W0±1 with the series +6 and the $H$ rows to order 11). The four alt1 first-exponent closings use no $H$ row in their identities (REVIEW verdict 8). **Open:** alt1_R1 over $\mathbb Q$, alternative 2 (pole type (ii), M152 `curve_ii_full.json`), alternative 3 (finite and first exponent) | `curve/probe9p.py`, `curve/probe9e.py`, transcripts `curve/*.txt` |
| pole table [58f63063] (M137) | every exclusion uses subsets of {C3, $W_{11}$, $W_{12}\pm W_{21}$} | yes | yes | sub-agent reading, `M137/a_fam.py` |
| constant curvature [90f798f4] | $H_{03},W_{11},W_{12},W_{21}$ | yes | yes | sub-agent reading, X73 `constant_curvature.md` |
| $Q\equiv0$ [8af2d63b] | real: level 4; complex reducible family: $H_{04}$ | yes | **real yes; complex NO**: see §4 | `dom/q0_family.py`, `.txt` |
| (C1)-(C6) of [f27f23fa] | level-5 rows only through (C4) = (T) and (C5) = [c398917b] | yes | as (T) and [c398917b] | M147 `composition.tex` l. 385 (sub-agent reading) |

**M158's names.** $W_{30}=W_{12}+W_{21}$ and $W_{31}=W_{21}-W_{12}$ are rows 3 and 6. Polarized $H_{30}\equiv8H_{03}$
modulo C3 and $W_{11}$. Polarized $H_{40}=\sum_aH_{4-a,a}\equiv\tfrac83H_{22}$ on $S$, and $H_{41..44}\equiv0$ on a
9-row $S$. So M158's six rows (C3, $W_{11}$, $W_{30}$, $W_{31}$, $H_{30}$, $H_{40}$) are the field, rows 0, 3, 6, and
$H_{22}$ (sub-agent reading of `X78/review/cont/wall/own_engine.py`).

## 4. Where Ξ₅ = h_FFFF does work

1. **The curve-leaf closings at $t=0$** [c398917b], and through them [b400eeac] and the transverse case of the
   surface leaf. As written they use $\Xi_5$ constant. New probes test them for the 9-row system.
   - **Method.** M155's own checker builds the residual coefficient equations of a certificate; the steps are
     not run. The checker confirms that only $R_3..R_7$ depend on $h_{FFFF}$, affinely:
     $\mathrm{res}_j=A_j+h_{FFFF}B_j$. On a 9-row invariant curve Lemma H″ gives $A_j+\Xi_5B_j=0$ for all five.
     Two encodings:
     - `curve/probe9p.py`: $\Xi_5=h_{FFFF}+\sum_{i\ge1}\varphi_ip^i$. This is exact on charts where all twisted
       coordinates are power series, since then $\Xi_5=h_{FFFF}+4\,\mathrm{res}_5$ is one.
     - `curve/probe9e.py`: $E_j:=B_5\,\mathrm{res}_j-B_j\,\mathrm{res}_5=0$, as series products, $h_{FFFF}$
       cancelling. Only orders whose convolution uses declared coefficients are kept. No ansatz is needed, so this
       is valid on every Laurent chart.
     - Both give necessary conditions, so the unit ideal excludes the chart for the 9-row system.
     - Singular `std` with the certificate's nonzero hypotheses, after linear pivots (alt1_R1's leading pivots, or
       greedy pivots with constant coefficients).
   - **Results.** All are internally checked; mod-$p$ results are screening only.

     | chart (M155 `cert/`) | 8 rows (certificate's system) | 9 rows |
     |---|---|---|
     | alt1_R1_finite (bounded spin $R=1$) | (1) at order 3 | order 3: a curve survives (dim 1). Order 4: (1) mod 32003 and mod 1000003; both encodings agree mod 32003. Over $\mathbb Q$: stopped at the memory cap (0.8 GB E-form, 1.5 GB $\varphi$-form) |
     | alt1_R2_finite ($R=2$) | (1) at order 3 | order 3: dim 1. **Order 4: (1) over $\mathbb Q$** (316 s), and mod two primes |
     | alt1_R2_sqrt W2ne1, alt1_R4_3_sqrt | — | **(1) over $\mathbb Q$** at the certificate's orders (289 s, 0.2 s); also mod 32003 |
     | alt1_R2_sqrt W0m1, W0p1 | (1) at the certificate's orders (mod 32003) | not (1) with $H$ to order 9 (dim 7). With the series extended by 6 coefficients and $H$ to order 11: (1) mod 32003, and **over $\mathbb Q$ for both** |
     | alt1 first-exponent charts (4) | — | unchanged: $H$ enters only through the pivot $R_3[0]\to h_{FFFF}$, which names $\Xi_5$'s leading coefficient (checked on the certificates: no H row in the identities' cofactors; M160 REVIEW verdict 8, ACCEPTED) |
     | alt3_finite | — | not settled: `std` mod $p$ timed out at 180 s; greedy elimination blew up in memory (stopped) |
     | alt3_first_exponent; alternative 2 (pole type (ii), M152 `curve_ii_full.json`) | — | not examined |
   - The extensions are copies of the certificates in `scratch/curve/`, steps dropped: order 4 by
     `curve/extend_cert.py`, $H$ to order 11 by `curve/extend_h.py CERT 6 11 OUT`.
     Order 3 was chosen for 8 rows. The $\varphi_i$, or the lost $R_5$, take one equation per order, so one more
     order is needed.
2. **$Q\equiv0$ over $\mathbb C$** (`dom/q0_family.py`, arithmetic on X73's printed control rows,
   `X73/review/zq_indep.txt`).
   - **The family.** X73's complex reducible moving family: $h_F=0$, $\omega_F=17/4$, all level-4 rows identically 0,
     section $K=1$, $\bar K=k$, $Dk=\delta$.
   - **Where rows 0-8 hold.** $W_{12}\equiv W_{21}\equiv0$ in $k$ iff $m_{FFF}=317/32$, $m_{FFG}=\omega_G=0$,
     $m_{FGG}=-5\ell_{GG}$.
   - **What remains.** There $H_{22}=-(35\delta^2+64h_{FFFF}k^2)/256\ne0$ and $H_{04}/H_{22}=1/(6k^2)$, as Lemma H″
     predicts.
   - **So** this is a moving curve on which $H_{03},W_{12},W_{21}$ vanish identically and $\Xi_5$ varies with $k$:
     an invariant curve of the 9-row system that is not an 8-row curve at any $h_{FFFF}$.
   - **Scope.** It lies at $Q=0$ (off X88's chart $cd\ne0$), at $h_F=0$, with non-real data. It does not touch (T)
     on the chart. It shows that rows 0-8 do not force $\Xi_5$ to be a first integral in general.
3. **The (N) route does not need it elsewhere.** Every other node in the table works with rows 0-8, by the reasons
   given.

## 5. (T) with the fewest rows (problem 3)

**(T₄), the genuine rows.** Fix all complex profile values with $w_0h_F\ne0$. On $tcd\ne0$ there is no irreducible
$D$-invariant $S$ of dimension $\ge2$, with $D\ne0$ on $\mathbb C(S)$, on which $H_{03}$ ($\Xi_4=h_{FFF}$), $W_{12}$,
$W_{21}$, $H_{22}$ vanish.
- Truth follows from M145's corollary.
- Every 8-row certificate stays valid verbatim after the exact substitution $R_j=c_jR_5+\mathrm{RHS}_j+q_jR_0$
  (§2). This is a substitution argument; nothing was rerun, and the $q_j$ are not stored.
- Certified input: the five σ-classes C3, $W_{11}$, $H_{03}$, $W_{12}$, $H_{22}$; no quintupole.

**(T₃), threefold half, the three outputs $6H_{03},W_{12},W_{21}$ (rows 0-8).**
- **Statement.** Fix complex profile constants with $w_0\ne0$ ($\delta=1$). On X88's chart there is no irreducible
  $D$-invariant $S$ with $\dim S\ge3$ and $t$ not constant on which $\Xi_4=h_{FFF}$, $W_{12}$, $W_{21}$ hold in
  $\mathbb C(S)$.
- **Scope.** All $h_F$, $h_F=0$ included. Uniform in $h_{FFFF}$: no $h_{FFFF}$ and no $\Xi_5$ appear.
- **Proof.**
  - (I): $\dim S\le2\dim B$.
  - $\dim B=3$ is excluded by $N=0$ (rows 0-8, §1).
  - $\dim B=2$: (III) excludes fourfolds. A threefold over a surface contradicts dominance (M148 with $E_3$ and (K3)
    for rows 0-8).
  - $\dim B\le1$ gives $\dim S\le2$.

**Surface half with rows 0-8.** Every part of [0e11e0c0] goes through with rows 0-8 and the $h_{FFFF}$-free
combinations, except one: the transverse-divisor input [b400eeac], which needs the curve-leaf closings. The
varying-ratio census is among the parts that go through: rerun without $H_{40}$, all 2198 fibres have length 2.

So (T) with rows 0-8 reduces to one open question. Do the local exclusions of X75's alternatives 1-3 [c398917b]
hold for the 9-row system, i.e. with $h_{FFFF}$ replaced by a Puiseux series $\Xi_5$ along the leaf? §4 answers
yes for all six finite alt1 charts (five over $\mathbb Q$, alt1_R1 mod two primes) and for the alt1 first-exponent charts
(checked on the certificates, M160 REVIEW verdict 8). It leaves open alt1_R1 over $\mathbb Q$, alternative 2 (pole type (ii), M152's `curve_ii_full.json`)
and alternative 3. That is the remaining place where the first
integral $\Xi_5$ might be needed.

## 6. Unfinished, pending, not pursued

- **X78's dominance proof**: not audited. M148's proof suffices for the table.
- **Curve certificates for the 9-row system.** §4's probes are computations, not M155-format certificates. One of the
  six alt1 finite charts (alt1_R1) is only screened mod $p$. Still to do:
  - certificates in M155's format with $E_j$ in place of $R_3..R_7$ (M155 `gen/`, one order higher);
  - alt3 (finite: `std` too slow; greedy pivots blow up);
  - alternative 2: M152's type-(ii) certificates (`curve_ii_full.json`).

  These decide whether [c398917b], and so (T) with rows 0-8, needs $\Xi_5$.
- **Referee items.**
  - Lemma H″ is exact on the files, but its use for the polarized faces of X83 and X84 rests on the bridge "the
    polarized $H_{4v}$, $v\ge1$, are $h_{FFFF}$-free combinations of the same five $H$ rows". It is supported by: only
    $H_{40}$ containing $h_{FFFF}$; M145's corollary; the sub-agent's reading of `own_engine.py`.
  - A direct check would rebuild $H_{41..44}$ from M148's rows.
- **The curve probes** replace M155's `run_steps` by a capture, so the residual equations are the checker's own;
  the scripts assert that only $R_3..R_7$ depend on $h_{FFFF}$, and affinely. What a referee should check: the
  E-form truncation rule (which orders are kept), and that Lemma H″ applies to the curve leaves (they are
  $D$-invariant curves on which rows 0-8 and the field hold). The results over $\mathbb Q$ are Singular `std`
  runs through `qslib`, exact but not replayable certificates.
- **The $\lambda=2$ case** uses X84's `Model(at_t_zero=True)`. I read it as the $\lambda=2$ residue model: both trace
  layers are present, $B$ is a unit, and the row residues are the joint minimal layers. A referee should confirm this
  reading.

## M160-a. Is D Ξ₅ in the differential ideal of rows 0-8? (REVIEW open question 2)

**Answer: not settled; there is neither a certificate nor a witness.**
- At random profiles the 9-row system on the chart is very rigid (mod-$p$ screening): every 9-row invariant set lies
  over a curve of positions, or is an equilibrium.
- Invariant curves over position curves could not be computed within 2 GB.
- A uniform identity would have to cover the special profiles, where 9-row invariant sets exist. Verdict 9 shows
  one off the chart, with $\Xi_5$ varying.
- Even a "yes" transfers less than the review hoped (point 1).

The structural points are standard differential algebra; the computations are screening.

**1. What the question is (exact).** Fix the profile, all complex constants with $\delta\ne0$. Let
$J=[R_0,R_1,R_2]$ be the differential ideal of rows 0-8 in the chart ring
$\mathcal O=\mathbb C[t^{\pm1},c^{\pm1},d^{\pm1},a,u,v,\eta]$.
- In characteristic 0 the minimal primes of $\sqrt J$ are differential. So $V(J)$ is the union of the irreducible
  $D$-invariant $S$ on the chart with rows 0-8 in $I(S)$.
- Hence $D\Xi_5\in\sqrt J$ iff $\Xi_5$ is a first integral ($D\Xi_5=0$ in $\mathbb C(S)$) on every 9-row invariant
  $S$ on the chart.
- Then each such $S$ is the union of the $D$-invariant level sets $S\cap\{\Xi_5=\lambda\}$. By Lemma H″ each level
  set is an 8-row invariant set at $h_{FFFF}=\lambda$.
- Correction to the review's "every 8-row argument transfers at once": this is so when $\Xi_5$ is constant on $S$.
  If $\Xi_5$ is a non-constant rational first integral, the levels have dimension $\dim S-1$.
  - For $\dim S\ge3$, (T) applied to the levels excludes $S$.
  - A 9-row surface would be a one-parameter family of 8-row invariant curves, each at its own $h_{FFFF}$. (T) does
    not exclude that directly; the 8-row curve exclusions [c398917b], which are uniform in $h_{FFFF}$, would have to.
  - So even a "yes" would not make the 9-row surface half automatic.
- The review's hope was a uniform certificate: an identity $c^\alpha d^\beta t^\gamma D\Xi_5=\sum P_{ik}D^kR_i$ with
  $P_{ik}$ polynomial in the chart variables and the constants.

**2. Generic profiles: the 9-row system on the chart is very rigid** (screening). Setup in `dxi5/`:
- `head.sing` loads M148's rows and field with the constants replaced by random integers mod 32003. `mk.py` runs it
  through qslib.
- Sizes at seed 1: $R_0$ has 479 terms, $R_1$ 1414, $R_2$ 1405, and $D\Xi_5$ 7783 (degree 12).
- **Two-coordinate slices.** At three random profiles (seeds 1, 2, 3), rows 0-8 have no common zero on the chart
  with $(c,d)=(5,7)$, $(t,c)=(3,5)$ or $(t,d)=(3,7)$ fixed. Each is a Singular std giving (1), in 14-29 s. A fourth
  profile (seed 4) at $(c,d)=(11,-13)$ and $(t,c)=(-7,17)$ also gives (1) (`dxi5/slice_*_K2_s*.txt`).
  - The same holds at the special profile of verdict 9's family: $h_F=h_{FF}=h_{FFF}=0$, $\omega_F=17/4$,
    $\omega_G=\ell_{FG}=m_{FFG}=0$, $\ell_{FF}=-73/16$, $m_{FFF}=317/32$, $m_{FGG}=-5\ell_{GG}$, the rest random. All
    three slices give (1) (27-54 s, `dxi5/slice_*_K2_q0.txt`).
  - A surface in $(t,c,d)$-space dominates one of the three coordinate planes. So the position image of $V$(rows 0-8)
    on the chart has dimension $\le1$.
  - So at these profiles every 9-row invariant $S$ on the chart lies over a curve of positions, or is an equilibrium
    (constant $t,c,d$ forces $Dt=Dc=Dd=0$, then $a,u,v,\eta$ are fixed).
- **One-coordinate slices** (to see invariant curves): not reachable on 2 GB.
  - Singular std with $c$ fixed: not finished in 10 min.
  - With $\eta$ eliminated by hand: stopped at 1.0 GB.
  - With an extra fibre hyperplane: timeout at 600 s.
  - msolve on the cleared rows, with or without $c$ fixed: killed by the 2 GB cgroup cap.
  - With derivatives to order 4 ($c$ fixed, 15 generators, 148k terms): timeout at 700 s.
- **Consequence.** Suppose a generic profile has no positive-dimensional 9-row invariant set on the chart. The
  slices exclude those over 2-dimensional position sets; they do not exclude curves over position curves. Then
  $D\Xi_5\in\sqrt J$ there vacuously: $1\in\sqrt J$, up to equilibria. Over $\mathbb Q(\text{constants})$ a
  "certificate" would then exist for a trivial reason and say nothing about $\Xi_5$. A uniform certificate has to hold
  at the exceptional profiles where 9-row invariant sets exist. Finding it is the same problem as proving the 9-row
  (T) there.

**3. Verdict 9 (the $Q\equiv0$ family).** At a special profile there is a 9-row invariant curve with $\Xi_5$ not
constant: $\Xi_5=-35\delta^2/(64k^2)$.
- It lies at $c=d=0$ ($c=\bar KQ/K$, $d=K\bar Q/\bar K$, X88 §1), where the chart's $u=Q'/Q$, $v=\bar Q'/\bar Q$ are
  undefined.
- So "Ξ₅ is a first integral of rows 0-8" is false on a state space that contains $Q=0$. It is not refuted on the
  chart.
- It shows that the special profiles are where 9-row invariant sets live, and that there $\Xi_5$ can vary. That is
  the case a certificate would have to exclude.
- At that very profile the chart is as rigid as at random ones: the position image of $V$(rows 0-8) has dimension
  $\le1$ (§2). So the family has no on-chart continuation over a 2-dimensional set of positions.

**4. For Next steps item 1 (the 9-row curve leaves).** There is no shortcut through a first integral. The 9-row (T)
at $h_F\ne0$ still needs the uniform local exclusions [c398917b] for the 9-row system:
- alt1_R1 over $\mathbb Q$;
- M155-format certificates for the six alt1 finite charts;
- alternative 2 (pole type (ii));
- alternative 3, finite and first exponent, where $\Xi_5$ may have a pole.

The screening of §2 supports that plan: at a generic profile, every 9-row invariant set on the chart already lies
over a curve of positions, so the curve leaves and their places are where the content is.

**5. Corrections from the review** (done in M160-a):
- Error 1: "every certificate reruns" is replaced by the substitution statement (headline, §5).
- Errors 2-3: §3's curve-leaves row now has all four square-root charts over $\mathbb Q$, and the open set is named
  {alt1_R1 over $\mathbb Q$, alternative 2, alternative 3}.
- Error 4: the sign of $\Xi_5$ in NOTES.md is fixed.
- Error 5: `dom/wall9_normal.py` now defaults to 2, and the transcript records the command.
