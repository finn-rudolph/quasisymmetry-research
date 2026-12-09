# Careful review of lane M168: (N) and its definitions, written a third time

Referee (Claude Opus 5.5), Wed 9 Dec 2026, 10:21-10:31 EST (`date`). Lane commit 4d57b30 (branch `M168`, from 4ae2258).
Rules: `rules/lean/STATEMENT_REFEREE_CAREFUL.md`. Files: `review/back_translation.md` (blind, 10:23),
`review/equivalence.md` and `review/Equiv.lean` (against X92), `review/X92/` (X92's files as copied),
`review/check.txt` (the check), `review/blind/` (the blind packet).

## Verdicts

| Statement | Verdict |
|---|---|
| `QS.N` (`QS/Statements/N.lean`) | **FAITHFUL** |
| `QS.N_witness_pair` | **FAITHFUL** |
| `QS.N_witness_elliptic` | **FAITHFUL** |
| `QS.N_witness_elliptic_vacuum` | **FAITHFUL** |
| `QS/Defs/Space.lean`, `Curves.lean`, `Pairs.lean` (`E3`, `cross`, `partialDeriv`, `curl`, `divergence`, `IsClosedCurve`, `tangentLine`, `normalPlane`, `IsPair`, `beta`, `IsEllipticAt`) | **FAITHFUL** |

No edit is needed. `QS.N` says: for every closed embedded C¹ curve (γ, L), every open N ⊇ Γ and all B ∈ C^∞(N),
u ∈ C¹(N) with curl B = div B = div u = 0, [u, B] = 0, u·B = 1 on N and B ≠ 0 tangent to Γ, u ∥ B on Γ, the form
β_p(v, w) = ⟨D_v(B × u)(p), w⟩ is definite on the normal plane at no point p of Γ. This is Corollary 2 of
`swarm/M156/composition.tex` §0 with the user's three decisions (B ∈ C^∞ for C⁶, no (T), k ≥ 1 allowed in the
definition), nothing else.

Checked in particular:
- `∞` is C^∞, not ω: `QS.N` is `Iff.rfl` to the statement with `((⊤ : ℕ∞) : WithTop ℕ∞)`.
- No junk value: every `fderiv` (curl, div, bracket, β) is taken at a point of the open set N, where B, u and B × u
  are differentiable; `deriv γ` is a true derivative; no division, root or ℕ subtraction.
- Signs: curl, bracket (`lieBracket ℝ u B = (u·∇)B − (B·∇)u`) and cross product are the usual ones; (N) uses only
  their vanishing and definiteness of either sign.
- The choice of the orthogonal complement γ'^⊥ loses nothing: at points of Γ, β(γ', ·) = 0 (B × u vanishes along
  Γ) and β(·, B) = 0 (differentiate ⟨B × u, B⟩ ≡ 0), for any fields with u ∥ B on Γ, symmetric or not. So
  definiteness on γ'^⊥ is definiteness on ℝ³/T_pΓ, independent of the complement.
- Satisfiable and not trivial: the hypotheses are met (`N_witness_pair`, B = K/s, u = K), and each of
  curl B = 0, [u, B] = 0 is needed (the two elliptic witnesses).

## Source, result.md, N.md and the Lean: the differences

| Difference | Kind | Flagged by the lane |
|---|---|---|
| B ∈ C^∞ for C⁶; (T) dropped | decided by the user | yes (result 1, 2; N.md) |
| pairs for k ≥ 1 (source k ≥ 2), `1 ≤ k` a field | decided by the user; harmless (first derivatives only; source's Corollary 3 uses k = 1) | yes (result 7; N.md) |
| Γ a set in the source, a parametrization (γ, L) in Lean | harmless (every embedded closed C¹ curve has one; the conditions see γ only through Γ and T_pΓ) | yes (result 5) |
| "definite" read on v ↦ β(v, v) | harmless (β symmetric for a pair, proved: `IsPair.beta_symm`) | yes (result 4) |
| "u ∥ B" read as u ∈ ℝB | harmless (B ≠ 0) | yes (result 8) |
| N any open set ⊇ Γ, not necessarily connected | harmless (same as "open neighbourhood") | yes (result 10) |
| fields total functions E3 → E3 | harmless (N open; only values on N enter) | yes (result 10) |
| `B_ne_zero` redundant (u·B = 1 on N) | harmless | no (not needed) |
| non-vacuum witness: ellipticity at every point, curl ≠ 0 "somewhere in N" | harmless (see below) | yes (result, Witnesses) |

The clauses "curl B ≠ 0 at a point of N" and "[u, B] ≠ 0 at a point of N" are weak (the point may lie far from Γ, in
another component of N), but harmless: once (N) holds, any such witness has the condition failing in every open set
around Γ, else shrinking N would contradict (N). The lane says the same. The examples have them failing near Γ
anyway (curl B = (2 + 1/s)(y, −x, 0); [u, B] = (2yz/s, −2xz/s, 0)).

## N.md's mathematical remarks

All true.
- "T_pΓ and Π_p do not depend on γ, L, t": true. A regular injective periodic C¹ parametrization makes Γ a C¹
  submanifold; any other such parametrization is a C¹ curve in it, so its velocity spans the same tangent line;
  γ(t₁) = γ(t₂) forces t₁ ≡ t₂ mod L, and L is the least period (injectivity on [0, L)).
- "the source's Corollary 3 uses k = 1": true (cor:N2, third in the shared counter: "B ∈ C¹, u ∈ C¹").
- "B × u is C¹ on N": true for k ≥ 1.
- "u·∇|B| = 0": true. u·∇(|B|²/2) = B·(u·∇)B = B·(B·∇)u ([u, B] = 0) = −u·(B·∇)B ((B·∇)(u·B) = 0) = −u·∇(|B|²/2)
  (curl B = 0); |B| is differentiable since B ≠ 0 on N. Uses curl B = 0, [u, B] = 0, u·B = 1, not the divergences.
- "curl(B × u) = [u, B] + B div u − u div B = 0", "B × u vanishes on Γ", "near p, B × u = ∇ψ with ψ ∈ C²", "B, u
  tangent to the level sets", "points of Γ critical", "β_p = Hess ψ_p, symmetric": all true (Poincaré lemma on a
  ball for a C¹ closed form gives ψ ∈ C²). The bracket identity is also proved in Lean (`curl_cross`).
- "If Γ is elliptic at every point, the level sets of ψ near Γ are nested tori around Γ": true, but the sentence
  uses a ψ on a whole tube around Γ, while the paragraph built ψ only near a point. The missing step is short: α =
  (B × u)·dx is closed on a tube around Γ and its period along Γ is ∫_Γ α = 0 since α = 0 on Γ, so α = dψ on the
  tube; ψ is constant on Γ, its transverse Hessian is definite of one sign along Γ (continuity, Γ connected), and Γ
  is C² (an orbit of B), so in normal disks ψ is radially monotone and its small level sets are tori. Optional
  clause for N.md, if the user wants it: "(α vanishes on Γ, so its period around Γ is zero and ψ exists on a
  whole tube around Γ)".
- "A C¹ field with curl B = 0 and div B = 0 is C^∞ (Weyl's lemma), so a C¹ pair is a C^∞ pair": true (on a ball
  B = ∇χ, χ ∈ C² harmonic, hence C^∞; for C² harmonic functions the mean-value property suffices, as the source
  says). Consequently (N) here gives the C^k forms for every k ≥ 1, with Weyl's lemma as the only extra input.
- "one point is a weaker hypothesis than every point, so this is stronger than [2f15dd88]": true.
- The witnesses' formulas: rechecked by hand (u·B = 1, div, curl B = (2 + 1/s)(y, −x, 0), B × u = −∇ψ with
  ψ = (s − 1)²/4 + z²/2, β = −2a² − b²; [u, B] = (2yz/s, −2xz/s, 0); β = −2v_x² − v_z² at (1, 0, 0)) and by the
  lane's sympy script, rerun (output identical to `check_witnesses.txt`, ALL OK).

## The check

`swarm/sw lean M168 lean/check.sh` on 4d57b30 (`review/check.txt`): **PASS**. 15 rows, 0 frozen; 0 forbidden
constructs; build exit 0, `sorry` only in `QS/Proofs/N.lean` (`QS.N.proof`) and the earlier `TStar4.lean`; axioms
standard. `QS.N_witness_pair.proof`, `QS.N_witness_elliptic.proof`, `QS.N_witness_elliptic_vacuum.proof`: proved,
as the brief allowed. `N_witness_*.complete` and the lemmas of `N_defs.lean` build. N.md was committed (a0be1a9,
09:59) before any Lean (f20dc5e, 10:06). The witnesses test the hypotheses: the first shows `IsPair ∞` is
satisfiable, the other two that curl B = 0 and [u, B] = 0 are each needed.

## Equivalence with X92 (`review/equivalence.md`)

`QS.EquivX92.N_iff : QS.N ↔ QS.X92.N`, proved in Lean, no `sorry`, standard axioms (`review/Equiv.lean`, built in
`~/Code/mhd_wt/M168eq` with X92's files under `QS/X92/`). The definitions agree field by field for every k
(`isPair_iff`); curl, div, cross product and β are equal by `rfl`; the only differences are packaging (a bundled
`ClosedCurve` against `(γ, L)` with `IsClosedCurve`; `∃ c, u = c • B` against `u ∈ span{B}`). Witnesses: pair ↔,
vacuum ↔ (direct proofs); M168's non-vacuum witness (ellipticity at every point) implies X92's (at one point); the
converse holds only through M168's proof, not as logic. **No difference of meaning.** Since X92 was proved
equivalent to X90, the three formalizations of (N) agree.

## Ambiguities for the user

None that changes the meaning of `QS.N`. Two choices, both harmless:
- The non-vacuum witness: M168 asks ellipticity at every point, X92 at one point. Recommendation: M168's (stronger,
  and the notion of [2f15dd88]); either is fine.
- Which formalization to keep: M168 and X92 use the same file and declaration names (`QS/Defs/Space.lean`, …,
  `QS.N`), so merging M168 replaces X92's files. They are equivalent; the choice is the user's (style, the
  bundled curve or the explicit pair).

## For the graph and other lanes

Nothing changes the graph. Process: the worktree has no `swarm/.state/M168.cores`, so `swarm/sw lean M168` in it
falls back to a computed block (cores 8,9), not the lane's 0-3; I passed `SW_CORES=0-3` for the later runs (the
first check run and the blind packet ran on 8,9; nothing else was running).
