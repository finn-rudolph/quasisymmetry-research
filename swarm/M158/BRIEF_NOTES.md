# M158 brief notes (brief writer, 7 Dec 2026)

## Closest earlier work

- **M137** recomputed the pole part of [58f63063] with parametric faces: six rows, exponents as ring symbols, the
  common refinement of the top-group subdivisions, and lex Gröbner decisions. It has 210 strata in 13 families
  (166 excluded; the 45 survivors are the type (i)-(iii) leaves, $h_F=0$ branches, and cancellation loci passed to
  the U2/B2 families, which exclude them all; counted from the `verdict:` lines of `a_*.txt`). Its verdict is ACCEPTED, with a third engine at 506 strata by its referee.
  Files: `swarm/M137/a_proof.md`, `a_*.txt`, `engine.py`, `cells.py`. This is already the fan for curves, but as a
  hand-run decision table and not as a certificate.
- **M154** put curves and surfaces into one table over $t=0$ with one face file, `faces_hsym.txt`. It found that
  the faces are shared and the closings are not (rigid versus free residue of $Dz/z$). The curve half did not
  change. Files: `swarm/M154/result.md` §1-2.
- **M152 and M155** built the place lemma, the formats M152/1 and M155/1, and 13 curve certificates. The case split
  [58f63063] remained a hand input (M155 open question 2).
- **M157** wrote `review/fj.py` and drew the lesson that leading equations must never come from $D_e$.

## What is new

- The case split itself is computed from raw rows and checked, as a fan.
- Curves and surfaces share that fan: in the $D$-regular block the cones are literally the same, and only the
  residue rules differ.
- One certificate per surviving cone.
- It absorbs M155-c's rows 1-5 and 7(i). Not absorbed, and left as candidates or dropped:
  - M155-c's row 6 ([90f798f4], constant curvature, not over $t=0$);
  - row 7's entry-A part;
  - row 8 ([866bc8b6], the radial side: S3-2/X89-a).

## First test

`swarm/M158/brief/` holds the scripts and transcripts. Run on cores 0-3 with 1 GB:

    swarm/sw run M158 swarm/M158/brief/fan_rows.py 9                                    # 13 s, fan_rows.txt
    swarm/sw run M158 swarm/M158/brief/fan_rows.py 9 C3,L4_W11,W30,W31,H30,H40          # 4 s, fan_rows_six.txt
    swarm/sw run M158 swarm/M158/brief/fan_faces.py                                     # fan_faces.txt

sha256: `fan_rows.txt` d5753744..., `fan_rows_six.txt` 735ea7f7..., `fan_faces.txt` 566c5c40....

**The test asked for** an automatic cone enumeration from `faces_hsym.txt`, at a curve place, that reproduces
exactly the curve entries of M154's table.

**Results.**

1. **From the face file alone it does not.**
   - $w<1$ gives $L=2$ and $w\in\{0,1\}$, so the leaf $R=1$ (bounded torsion) is lost. The wall $w=1$ and $w>1$
     come out right.
   - The reason: `faces_hsym.txt` is the first nonzero $T$-layer at the wall scaling, i.e. the initial forms on the
     cone $w=1$ and its immediate neighbours. At $w\le0$ the $z$-free groups one layer higher in W11, W30, H31-H33
     and H41-H43 become initial.
   - M154 itself used only C3 and W31 there (`shared_faces.py`), which is correct. An automatic enumeration from the
     file is not: it would miss a leaf, so it would be unsound.
2. **From the raw rows it does, exactly** (X78 referee's face engine, all $T$-layers, groups by $Z$-degree and
   $T$-exponent; truncation checked on every cone).
   - Breakpoints: $\{0,\tfrac12,1,2\}$ with all 13 rows; $\{0,1,2\}$ with the six rows the closings use.
   - Results by cone:
     - $z\equiv0$, $w<0$, $w=0$: $R\in\{1,2\}$;
     - $0<w<1$: nothing;
     - $w=1$: $R=2$, or $R=\tfrac43$ with $\overline{tz^2}=4$;
     - $1<w\le2$: nothing.
   - This matches M154's R.0-R.3 curve entries and M137's family B at $d=0$. Internally checked, one engine.
3. **Not tested.** The pole cones (types (ii), (iii) for curves; II and Lo for surfaces) need orders of $x$ and
   $\ell$ as well. That is a fan in two or three exponents whose initial forms depend on the exponents (M137's
   setting).

## Likely failure point

1. **Pole cones with symbolic exponents.** The initial forms there carry the exponents as unknowns. On the
   cancellation loci of a Frenet quadrupole they vanish identically on a component, so the fan needs a new
   coordinate there (M137's U2/B2). M155/1 has no step that certifies a subdivision of exponent space: a
   first-exponent chart certifies one exponent. The lane must design the exhaustiveness check, and a referee must
   accept it. That is the main risk within 4 h.
2. **Surface closings.** The congruence chart (clause R) is the right home, but it lacks quotient symbols, two
   independent small elements (R.1) and resultant/Bézout steps over $\mathbb Q(b)$ (R.2). Realistically, the
   surfaces get the shared fan and keep their ACCEPTED hand closings, with the missing chart kind stated.

## Recommendation

**Launch.**

- **Why.**
  - The forced part of the curve half is small and computable. The $D$-regular block reduces to 7 cones on the
    $w$-line ($z\equiv0$ included) in 4 s; M137's 210 strata leave about 8 surviving leaves at $h_F\ne0$.
  - The case split is the largest hand input of [c398917b], and the lane makes it mechanical.
  - This is the round's aim directly: casework becomes a table whose rows are forced.
  - No new mathematics is expected. A missed cone would be a gap in (N), which is worth knowing.
- **What the brief changed against the problem as given, and why.**
  1. The fan comes from the raw rows' full Newton polygons, not from `faces_hsym.txt`. The first test shows the
     face file loses the leaf $R=1$.
  2. The $D$-regular $w$-line is done (first test). The lane's new work is the pole cones and the certificates.
  3. Curves first. For surfaces there is an explicit fallback: the shared fan plus the existing ACCEPTED closings,
     with the missing chart kind named, because M155/1 cannot yet express tangent-prime closings.
  4. Cones are taken from the rows each closing uses (the coarsest fan). H44 alone adds the breakpoint
     $w=\tfrac12$.
  5. Scope stated: $h_F=0$, entry A, [90f798f4] and the census are out. Of M155-c, rows 6 and 8 are not absorbed.
  6. Certificates in M155/1 only after M155-a's fixes of X1, X2.
