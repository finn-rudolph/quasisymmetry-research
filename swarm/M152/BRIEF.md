# M152: one valuation lemma and one certificate format for the leaves of (N)'s algebraic core

The problem is round 17's follow-up S2-5 (`rounds/R17/N_proof_map/proof_map.tex`, Sec. 4 item 5 and "Follow-ups" item
5). The round's aim, agreed with the user, is a proof of (N) [2f15dd88] that is understandable, simpler and ready to
formalize. Almost every computer step of the algebraic core has the same shape:
- a place over $t=0$ (or over $x=\infty$, or at infinity of a fibre) of a function field with a derivation;
- weights and a uniformizer, often ramified;
- the leading forms of the rows there;
- then a nonzero coefficient, a unit ideal, a rank or a resultant.

Today each leaf does this ad hoc, in its own chart and its own engine. About six engines and 30 scripts are
involved, and the unit-ideal transcripts record "[1]" without cofactors (proof map Sec. 0, items 2-3).

## The problem

1. **The lemma.** State and prove once a weighted-leading-form lemma at a place of a differential function field
   $(F,D)$, $F=\mathbb C(S)$, $S$ an irreducible $D$-invariant subvariety of the chart of
   `statements/N_proof_nodes.md` Sec. 4, with the rows in $I(S)$. It must cover every use in the surviving leaves
   (table below):
   - the static part: weighted leading forms of polynomial relations;
   - the derivation: transversal places of any order, and divisors tangent to the flow (D-regular places);
   - ramification of any index;
   - the recursion beyond the leading order, with resonances and free parameters;
   - log terms, where a leaf needs them.

   Each leaf should then cite one clause of the lemma and check only that clause's hypotheses.
2. **The certificate format.** A machine-readable certificate per leaf, containing:
   - the node and the stratum it covers, with the case split that covers the node;
   - the input (the canonical rows, by sha256);
   - the chart, as a substitution from the canonical chart, with uniformizer, ramification and the form of $D$;
   - the weights;
   - the leading forms;
   - the closing step, with its data: stored cofactors for identities, a stored nonzero minor for a rank, and so on.
3. **A small independent checker.** It reads only the canonical rows and the certificates. It shares no code with
   the scripts that generate the certificates. It does no search (no Gröbner bases, no factoring search): it
   substitutes, expands, multiplies and compares, and fails closed. Deterministic recomputations, such as a
   resultant or a determinant, are allowed if the certificate says so.
4. **Regenerate the certificates of the surviving nodes** in this format, in the canonical chart, and check them.
   Each regenerated leaf is a second exact derivation, in another chart and engine than its original.

### What survives S2-1 to S2-3 and X89

This round's reviews are not yet in the graph.

**Gone from (N)'s closure:**
- the threefold prime tree: X78 verdict 4, [28d6e278], [669e3fa2], [5e09f856], [935284c5];
- the degree bounds of [bd5c8b3e] (IV), (V) for dominant $S$.

These are replaced by N = 0 [866bc8b6] (X89 REVIEW, verdicts 1-6) with the dominance half of [5d4db2d5]. M146
(S2-1) did not produce a single argument, so the curve and surface nodes stay (M146 REVIEW, "What it answers"). In
[c398917b] only the $h_F\neq0$ part is needed, and in [58f63063] only the poles (M147 REVIEW, prunings).

The leaves that use a place, with their current engines:

| Node | Place | Closing step now | Second engine now |
|---|---|---|---|
| [58f63063], pole part | places of a curve over $t=0$ (poles of $k$): types (i) $x,\ell$ bounded; (ii) $x$ bounded, $\ell$ unbounded; (iii) $x$ unbounded | faces, residue polynomials, lex Gröbner (M137) | M137 parametric engine; a third at 506 strata |
| [c398917b], $h_F\ne0$ (X75 `alt2.md`, `alt1.md` to its $h_F=0$ split, `alt3.md`, `arclength.md`) | the same places | about 10 unit identities $I\cdot A=1$ (cofactors not stored), resultants up to degree 556, gcds | mod 65521 and 65519 only, except exact at the corner |
| [90f798f4] | places over $x=\infty$ of a curve with $t$ constant | top forms of W11, H03; resultant 398856092112; one face coefficient; one augmented determinant | X73 referee `cc_indep.py` |
| [0e11e0c0] (i), (iii), one-slope theorem (inside [d5aef20e]) | generic prime over $t=0$ of the $(t,x)$ projection (tame ramification); prime over $s=\infty$; first transverse layer | Newton-polygon certificate; 3x3 determinants from series of degree 12; one resultant and faces | X84 referee's own engine |
| [1acb4528] | D-regular ("log-regular") prime over $t=0$, moving centre | determinant $-B(B-1)(B-4)$; resultants up to degree (151,18); a Bézout identity; a 9x9 minor | X83 referee, Singular |
| [0d12eb98] 5(a) | D-regular prime, $c,d$ bounded | Taylor flow with polynomial-log jets; unit identities | X78 v5 engine; X75 `alt1_jets.py` complement mod $p$ only |
| [0d12eb98] 5(b), C8 | D-regular prime, the square-root wall | residue relations without a lift; faces; amplitude split | X78 engines |
| [a5f03b8f] | D-regular prime, $c,d$ bounded | $t$-adic recursion to $n=3$ | X78 referee's Frenet engine |
| [5d4db2d5], dominance (M148 Secs. 1-7) | places at infinity of the generic fibre over $B$ | M148's (L); the identity $64t^2T_5-384T_3=-8m^5t^3cd(c+d)$; $R_0$ against $R_1$ one order below a common factor | M148 referee's Python |
| [866bc8b6], the step at $q$ (X89) | Newton polygon in $(z,h)$ at a collision point | face polynomials, two resultants | X89 referee's own |

Not place-type, but on the same rows, are [beca9ab9] (ideal equalities, Hilbert polynomials) and the census of 2198
fibres in [0e11e0c0] (ii). Keep them in their present form unless the format covers them without effort.

## What is known that the lemma needs

- **Valuations and transversality.** M146 `lane/result.md` Sec. 1.2 (ACCEPTED, M146 REVIEW verdict 2):
  - a valuation is *transversal of order $k$* if $\nu(Df)=\nu(f)+k-1$ for $\nu(f)\ne0$ and $\nu(Df)\ge k$ otherwise;
  - every place of an invariant curve with $D\ne0$ is transversal (Fact 1);
  - Fact 2 gives the leading coefficients over finite positions.

  Remark 2.3 there (accepted in outline; the ramified case is not written) splits the divisors of a surface into
  transversal ones and ones tangent to the flow, $D=z^kD'$.
- **D-regular = small derivation.** "D-regular" in `statements/N_proof_nodes.md` Sec. 5 is Aschenbrenner, van den
  Dries and van der Hoeven, Lemma 4.4.2. The condition $D\mathcal O_v\subseteq\mathcal O_v$ follows from
  $D\mathfrak m_v\subseteq\mathfrak m_v$ (M151 REVIEW, ACCEPTED).
- **The static clause** is M148's (L) (`swarm/M148/lane/result.md` l. 89-93). M148's Prop. 3 adds the next order:
  compare two rows one order below a common leading factor.
- **The pole types of curves.** X73 `curvature_ends.md` gives them; the arclength lemma (X75 `arclength.md`) makes
  complex arclength a local coordinate at type (ii); M137 `a_proof.md` recomputes the table. In the canonical chart,
  types (ii) and (iii) are places of transversal order 0 with $\nu(t)=2$, and type (i) has order 1 ($Dt/t$ bounded).
  This is the brief writer's reading, checked only for type (ii) (first test). M146 §6.4 (ACCEPTED) reproduces type
  (iii)'s constraints from leading forms at the weights $(-2,1,1,1,1,1,2)$.
- **Log terms.** Only [0d12eb98] 5(a) uses them: X78 `bounded_speed_divisor.md` maps the completed valuation ring
  into $K[[p]][[v]]$ by the Taylor flow of $D$, and gets exponential-polynomial and polynomial-log jets. Two other
  leaves work in the residue field with its induced derivation and need no lift: X78 5(b)
  (`logarithmic_unbounded.md`, "relations ... without a choice of a leading-coefficient lift") and [a5f03b8f]
  (`regular_center.md`, congruences mod $t^j\mathcal O$). Whether the lemma needs log terms at all, or the graded
  ring of the valuation suffices, is part of the problem.
- **Ramification.** It is unbounded at some primes (X83 REVIEW verdict 3, in the note of [1acb4528]), so the lemma
  must allow any index.
- **The canonical rows.** `swarm/M146/attach/rows/` (README there; `laurent.py` and `load.sing` load them). The
  level-5 rows are ACCEPTED (exact) with two symbolic derivations (M145 REVIEW). A second exporter reproduces X88's
  24 generators exactly (X89 REVIEW). On a $D$-invariant $S$ the eight rows hold iff the four genuine rows H03, W12,
  W21, H22 hold (M145 REVIEW verdict 8). sha256: `field.txt` 6d5aaf15..., `rows_chart.txt` 481d57c7...,
  `rows_jet.txt` bd716e9d....
- **A cheap exact certificate type.** M146 §6.2a, "finishing modulo $p$" (ACCEPTED, M146 REVIEW verdict 8):
  an exact zero-dimensional Gröbner basis of a subsystem, monic and $p$-integral, plus one modular unit-ideal
  computation, is a proof over $\mathbb Q$ with small data.

## The first test (brief writer)

Files are in `swarm/M152/brief/`.

- **One curve leaf in the canonical chart** (`curve_pole_ii.py`, `curve_pole_ii.txt`, about 240 lines, 1.5 s). This is
  X73's pole type (ii), the place of X75 alternative 2. The setup:
  - a uniformizer $p$ with $t=-p^2/4$ and $D=V(p)\,d/dp$, $V=1+v_1p+\dots$;
  - $c+d=V/p+x$ from $Dt/t$, $c-d=w$ bounded, and $u,v,\eta$ from the field;
  - the residuals of the remaining field equations and of $R_0,R_1,R_2,R_5$ as truncated Laurent series in $p$, with
    all jets and $\delta,h_F,h_{FF},\omega_F,\omega_G$ symbolic.

  It reproduces X75's leading conditions exactly, up to the rows' monomial normalization:
  - $[p^{-4}]R_1=-60v_1$;
  - at $v_1=0$: $[p^{-3}]R_1-24[p^0]C_3=12(h_F-2x_0^2)$;
  - $[p^0]C_3=2(h_{FF}-x_0^2(\tfrac{29}2-\omega_F-4x_0\omega_G))$ at $h_F=2x_0^2$.

  Relative order 7, with 26 jet unknowns and 5 constants symbolic, takes 15 s for the largest row. So the curve leaves can be expressed
  in the canonical chart, by a small engine, in seconds.
- **Size of stored cofactors** (`cofactor_sizes_alt2.py`, `cofactor_sizes_alt2.txt`). The six unit identities of
  X75 alternative 2, with Singular `lift` cofactors:
  - inputs: 7-92 KB;
  - cofactors: 29 KB, 849 KB, 648 KB, 29 KB, 538 KB and 861 KB, about 3 MB for this one leaf. The bulk is large
    rational coefficients.

  The same leaf also needs three resultants of degree 386-556; Bézout cofactors for those would be much larger.

## What is wanted, in order

1. The lemma with a complete proof (`lemma.md` or `.tex`), with the hypotheses that each clause needs. Say which
   leaves use which clause.
2. The format, written down, and the checker (`check.py`), with negative controls: a perturbed certificate, and a
   perturbed row, must fail.
3. Pilot certificates, one per clause:
   - [c398917b] alternative 2 complete (type (ii): order 0, ramification 2, the recursion, unit identities and
     resultants; the first test did its leading stage);
   - a D-regular divisor ([a5f03b8f] is the smallest);
   - one static leaf (M148's Prop. 2 identity, already in the canonical chart);
   - the log leaf, [0d12eb98] 5(a), if the lemma keeps logs.
4. Then the remaining leaves of the table. Curves first: their only second engines are mod $p$.
5. A coverage table of every leaf. For each: the clause it uses, its chart, its closing step, the certificate's size,
   and its status (regenerated and checked; not done, and why).

Cofactors go in git if each file is under 2 MB (`rules/COMMON.md`). If a leaf's cofactors are larger, look for a
smaller certificate, and say what you chose:
- record the unit-pivot substitutions as steps;
- use a smaller subsystem;
- use "finishing modulo $p$";
- use a deterministic recomputation.

Mark in each certificate which steps are identities with stored cofactors and which are recomputations; the
formalization scoping (S2-6) needs that count.

## What we learn

- **If it works.**
  - The algebraic core becomes data that one small program checks from the canonical rows.
  - The lemma is the one statement a formal proof needs, with identities closed by `linear_combination`-type
    certificates.
  - Each regenerated leaf is a new exact second derivation in another chart and engine. For the curve leaves it is
    the first exact one.
  - M146-a (one argument at $t=0$ for curves and surfaces), M148-a (the dominance proof with certificate files) and
    X89-a (N = 0 as a readable text with a certificate table) can all write in this format.
- **Where a counterexample could still live.** Nowhere new: the lane adds no mathematics to (N), which is already
  proved. Trust would then rest on:
  - the rows (two derivations);
  - the hand steps (the composition, [b400eeac], [bd5c8b3e] (I) and (III), M148's and X89's hand arguments, and
    the case splits that say the strata cover each node);
  - the lemma;
  - the checker.

  A leaf that does not regenerate in the canonical chart would be a real finding. Put it into your status line as
  URGENT at once.
- **If it fails.** We learn which leaves do not fit one lemma or one format (tangent divisors, log terms, or
  certificates too large to store). These are the hard parts of a formalization, and S2-6 needs to know them.

## Setup

- A development lane in the repository. Claude Opus, effort xhigh.
- Cores 0-7, memory 4 GB. Run everything through `swarm/sw run M152 ...`.
- Time limit 4 h, from 2026-12-07 02:50 (orchestrator, at launch).
- The cluster is available.
- Write only in `swarm/M152/`. Keep the generators apart from the checker (for example `gen/`, `cert/`, `check.py`).
- Do not edit `qslib/`. A shared helper worth adding goes into your result as a proposal.

## Reading

- `statements/N_proof_nodes.md` Secs. 4-5: the chart, the rows, places, D-regular.
- `swarm/M146/attach/rows/README.md`.
- M146 `lane/result.md`:
  - Sec. 1 (valuations, Facts 1-2);
  - Remark 2.3;
  - Sec. 4 (Lemma 4.1, Prop. C);
  - §6.2a ("finishing modulo $p$").
- M148 `lane/result.md` Sec. 1 ((L)) and Props. 2-3.
- X75 `arclength.md` and `alt2.md` (the model curve leaf; script `alt2_certificate.py`); X73 `curvature_ends.md`.
- X78 `bounded_speed_divisor.md`, `logarithmic_unbounded.md`, `regular_center.md`.
- X84 `slope_projection.md`; X83 `wall.md`.
- The proof map, Sec. 0 (soft spots 2-3) and Sec. 3 (the node table).
- This brief's first test: `swarm/M152/brief/`.
