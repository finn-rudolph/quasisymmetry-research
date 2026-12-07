# M158: the curve and surface ends at $t=0$ as one table of cones (S3-1)

Round 18's aim (`rounds/R18/aim.md`): a more conceptual proof of (N) [2f15dd88] with less casework. The largest
remaining casework is at $t=0$: the places of invariant curves (types (i)-(iii), the pole table [58f63063] with
M137's 210 strata, X75's alternatives, 13 M152/M155 certificates) and the generic primes of invariant surfaces
(M154's entries R.0-R.3, II, Lo). S3 (`rounds/R18/strategy/strategy.tex`, Sec. 2 rows C2-C6 and S2-S4, route 1)
found that the top-level splits are Newton-polygon splits and the rest are artifacts. This lane turns that into one
computed, checked table.

## The problem

Fix complex constants with $\delta\ne0$ and $w_0h_F\ne0$, all profile constants free. Chart, orders and residues as
in M154 `result.md` §1: $T=\sqrt t$, $x=a+\tfrac\delta2t$, $\ell=-Dt/t$, $z=2(c-d)-\beta t$, $Dx=h_F-x^2+\beta tz$,
$\beta=-\delta/2$; orders $m=-\nu(x)$, $d=-\nu(\ell)$, $w=-\nu(z)$ in units of $\nu(T)$.

1. **The fan.** Compute, from the raw division-free rows, the cones of the Newton-Puiseux fan at $t=0$ in these
   orders, for
   - (a) the places over $t=0$ of a $D$-invariant curve (transversal: residue derivation $0$), and
   - (b) the generic prime over $t=0$ of the $(t,x)$ projection of a $D$-invariant surface ($x\in\mathcal O$, its
     residue $X$ transcendental; tangent: $\bar\partial X=h_F-X^2$ for $w<2$).

   For each cone: its initial forms, and whether finite algebra of the initial forms (with the guards of the cone)
   excludes it, or it survives as a leaf. Exhaustiveness must be a checked statement a referee can rerun, not a
   reading.
2. **The closings.** Close every surviving cone by one certificate from raw rows in format M155/1, or say exactly
   why the format cannot express it.
3. **The table.** Cones $\times$ (curve closing, surface closing), each with the rows it uses, against today's
   leaves.

Out of scope: everything at $h_F=0$ (it serves (D), not (N)); entry A ($x$ algebraic over $\mathbb C(t)$, not over
$t=0$); constant curvature [90f798f4]; the census of [0e11e0c0].

## What is known

- **Framework.** The place lemma [b3997828]: `swarm/M152/lemma.md` (Lemma 0: shift, residue derivation, transversal
  and tangent places; clauses E, S, G, C, R) and `swarm/M155/lemma_addendum.md` (clauses T, P). Which valuations
  occur and why curves and surfaces differ (Lo surface-only, III curve-only, the residue of $Dz/z$ rigid,
  $P=wL/2$, at a curve place and free at a tangent prime): M154 `result.md` §2.1-2.3; hypothesis ledger §4.
- **The curve case split today** ([58f63063], ACCEPTED, but a hand input of [c398917b]): X73
  `curvature_ends.md`; recomputed by M137 (`swarm/M137/a_proof.md`; Setting in `b_proof.md`). M137 used six rows on a
  symmetric Frenet section in $k=1/t$, exponents as ring symbols, the common refinement of the rows' top-group
  subdivisions, and lex Gröbner decisions: 210 strata in 13 families, 166 excluded. The cancellation loci of a
  Frenet quadrupole ($q=m>\tfrac12$; $d=q>\tfrac12$) need an extra coordinate (families U2, B2).
- **Curve closings in M155/1** (ACCEPTED; hand input: the case split). They are `swarm/M155/cert/alt1_*.json`
  (10 certificates: type (i), bounded $R=1,2$; wall $R=\tfrac43$; wall $R=2$ with $W^2\ne1$ and $W=\pm1$),
  `alt3_*.json` (2: type (iii)) and `swarm/M152/cert/curve_ii_full.json` (type (ii)).
- **Surface closings** (ACCEPTED hand proofs): R.0 [a5f03b8f], R.1 [e7997b82] (`swarm/M154/subwall.md`), R.2
  [1acb4528], R.3 [0d12eb98] 5(b), II via [b400eeac] or M154 §2.4 ($x_0^2=h_F/2$ at every type-(ii) place, accepted
  in outline), Lo [0e11e0c0](i) (X84 `slope_projection.md`).
  - The natural chart for $D$-regular primes is M152's congruence chart (clause R; pilot
    `swarm/M152/cert/dreg_a5f03b8f_first.json`).
  - Known gaps of that chart: quotient symbols (M152 `result.md` §1.3 and §6 item 4); two independent small
    elements $1/z$, $tz^2$ for R.1 (M154 `result.md` §8); resultants and Bézout identities over $\mathbb Q(b)$ for
    R.2.
- **Checker and format.** `swarm/M155/check.py`, `FORMAT_M155.md` (format M155/1 [b5a0c4ca]: twisted jets,
  first-exponent charts, clause P). Its fail-open rules X1-X4 in first-exponent charts were fixed by M155-a (commit
  4534478; `swarm/M155/result.md`, M155-a section); M155's referee is checking the fixes now (an addendum to
  `swarm/M155/REVIEW.md`). Use the fixed `check.py`; if the addendum finds a remaining hole, you will get a message.
- **Leading equations** come from raw rows or from $D_u=t^2C_3/16$, never from the solved residual $D_e$. $D_e$
  carries the pivot $c_0d_0$ ($32D_e=cdt\,W_{11}$ modulo the C3 residual), and that pivot creates spurious branches
  on cancellation loci (M157: `swarm/M157/review/identity_own.txt`, `branch_own.txt`).
- **Engines.**
  - The X78 continuation referee's face engine `swarm/X78/review/cont/wall/own_engine.py`: raw rows X64 `C3.txt`
    and X73 `res_L45.json`, the 13 polarized rows, $x,\ell$-jets, $Z=Tz$ and its jets exact.
  - M157's formal-jet engine `swarm/M157/review/fj.py`: exact Laurent polynomials in $p$ at a pole chart, Euler jets
    as symbols, all 22 rows in 21 s. Second engine.
  - M155's referee engine `swarm/M155/review/engine.py`.
- **First test (this brief, `swarm/M158/brief/`).** The $D$-regular block at a curve place is a one-parameter fan in
  $w$.
  - Method (`fan_rows.py`): the face engine with all $T$-layers kept; the monomials of each raw polarized row are
    grouped by ($Z$-degree $j$, $T$-exponent $k$); a group has order $k+j(1-w)$. With $X=h_F=1$ and
    $Z_k/Z\to((w-1)L/2)^k$.
  - With all 13 rows (`fan_rows.txt`, 13 s): breakpoints $w\in\{0,\tfrac12,1,2\}$. With C3, W11, W30, W31, H30, H40
    (`fan_rows_six.txt`): breakpoints $\{0,1,2\}$; the extra $\tfrac12$ comes from H44 alone.
  - Profile-free eliminants:
    - $z\equiv0$, $w<0$, $w=0$: $(L-2)^2(L-1)$;
    - $0<w<1$: $\langle L-2,\ w(w-1)\rangle$, so nothing;
    - $w=1$: $\langle(L-2)(3L-4),\ (L-2)(B-4)\rangle$;
    - $1<w\le2$: the unit ideal.

    These are exactly M154's type-(i) curve entries and M137's family B at $d=0$.
  - The same enumeration from M154's face file `faces_hsym.txt` (`fan_faces.py`, `.txt`) gives $L=2$ on all of
    $w<1$ and **loses the leaf $R=1$**. That file holds only the wall layer (the star of the cone $w=1$). At $w\le0$
    the $z$-free groups one $T$-layer higher (W11, W30, H31-H33, H41-H43) are initial. An enumeration from the face
    file would therefore be unsound.
  - The breakpoints depend only on the rows' polygons, not on the residue derivation. So in the $D$-regular block
    the curve and surface cones are the same cones; only the residue rules differ.

## What is wanted, and what we learn

- **Wanted:** items 1-3 above, curves first (all three types at $h_F\ne0$), then surfaces in the same fan.
  - Reuse an existing certificate where its leading equations come from raw rows. Otherwise regenerate it.
  - The fan and every leading equation in two engines, independent from the equations on.
  - The table says which rows each closing uses. The cones should be those of the rows actually used: the coarsest
    fan, so H44's $w=\tfrac12$ is not a cone.
- **If it works:** [58f63063]'s case split becomes a checked computation. The curve half becomes "a fan plus one
  certificate per leaf", and the surface half shares the same case split.
  - Where a counterexample could still live: nowhere new. Every cone is already closed by ACCEPTED proofs. For (N),
    the gain is that the completeness of the case split, the largest hand input of [c398917b], becomes mechanical.
  - A surviving cone that the fan finds and the pole table lacks would be a gap in (N). Report it at once.
- **If it fails:** we learn which cones resist automatic enumeration and why. The expected place is the pole cones
  where the initial forms carry the exponents as unknowns, or vanish identically on a component and need a new
  coordinate (M137's U2/B2). We also learn which closings the format cannot express. Both are inputs for any later
  formalization.

## Angle

S3's route 1: the pole types, spin orders and roots $R$ are edges and roots of the Newton polygon at $t=0$. The
artifacts (chart sections, solved residuals, elimination orders, too few rows, duplicate proofs) sit one level
below and should disappear from the table. It is a reorganization with a reason (rigid versus free residue), not
one argument for curves and surfaces.

## Setup

Lane in the repository; Claude Opus, effort xhigh; cores 0-3 (`swarm/.state/M158.cores`), 2 GB; time limit 4 h
from 2026-12-07 16:32 (orchestrator, at launch); the cluster is available. M155's referee runs light checks on cores 0-3
beside you until about 17:00.

## Reading

- `rounds/R18/strategy/strategy.tex` Sec. 2 (rows C1-C7, S1-S6) and Sec. 3.2 route 1.
- `swarm/M154/result.md` §1-2 and §4.
- `swarm/M137/a_proof.md`, and `b_proof.md` (Setting).
- `swarm/M152/lemma.md` with `swarm/M155/lemma_addendum.md`; `swarm/M152/FORMAT.md` and
  `swarm/M155/FORMAT_M155.md`.
- `swarm/M157/review/fj.py`.
- `swarm/M158/brief/fan_rows.py` and its transcripts.
