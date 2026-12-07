Last updated 2026-12-06 by the brief writer of M151 (Claude Opus 5.5)

# Dictionary for `N_proof_nodes.md`

**What it states.** The nodes of the proof of (N) [2f15dd88] as S2's map lists them (`rounds/R17/N_proof_map/
proof_map.tex`), in the top-layer form of M147 (`swarm/M147/composition.tex`, ACCEPTED), without
proofs, for a literature lane (M150, then M151 in the repository; S2-8). Everything it calls proved is ACCEPTED in the
graph unless noted; the statement adds no new mathematics except the equivalent forms of (T\*) (elementary) and the
weights (R2) (checked).

| Statement | Graph fact / source | Remarks |
|---|---|---|
| Section 1, (N) | [2f15dd88]; setting of M147 Sec. 0 | "closed loop" for M147's "closed curve" |
| (F1) | M147 `prop:field` (a)-(c); M24 Lemma N, [9307579c] | $\nabla F=2FT'$ is M147's $2b^2T'$ |
| (F2) | M147 `prop:box` (a)-(c); M126 (S2) | the identity for $\partial_Gh$ is closedness of $d\psi$ |
| (F3) (a), (b) | classical (M147 `prop:end`); M126 Lemma 6.1(ii) (M147 (C7)) | |
| Sec. 3 conventions | M147 (C1); `swarm/X64/attach/polys/README.md` | |
| (L1) | M126 Thm 3(a) (M147 (C2)) | |
| (L2) | [64f35a61]: X64 `polys/c.txt`, `polys/C3.txt` | printed forms checked against the files |
| (L3) | [64f35a61]: `O.txt`, `w11.txt`, `e03.txt`, `e12.txt` | |
| (L4) | [c0286807] (X73 `res_L45.json`) | trust base; level 5 checked only at 7 sample axes (graph grade none) |
| (L5) | [7f4c1a9f] | |
| (L6) | [8af2d63b] (M147 (C6)) | |
| Sec. 4 chart, $D$, rows | `statements/invariant_curves_surfaces.md`; files `swarm/M146/attach/rows/` | verbatim, plus the lower/level-5 names |
| (R1) | M147 (C3), `lem:orbit`, `lem:riccati` (reality, $\tau$) | $\sigma=-2i\tau$ |
| (R2) | new; `swarm/M150/brief/weights.py` | |
| (R3) | M146 `brief/facts.txt` | |
| (R4) | [d5aef20e], transferred to the chart; `swarm/M150/brief/rank_check.py`, `consistency_check.py` | see below |
| (R5) | [beca9ab9] (M146 brief K3) | $\Gamma_\omega$ is X88's $G$ |
| (T\*) | conjunction of [a282cf5c] ($\dim S\ge2$), [c398917b] (curves, chart form as in `invariant_curves_surfaces.dictionary.md`), [90f798f4] ($t$ constant: Killing, i.e. stationary in the chart) | form (a): Zariski closure of an orbit (M147 `prop:tri`); form (b): $\sqrt J$ is a differential ideal in characteristic 0. Open at $h_F=0$: [30ee138c] |
| (P1) | [bd5c8b3e] (I), (D3), (V); dominance in [5d4db2d5] | |
| (P2.0)-(P2.4) | [5d4db2d5]; [28d6e278]; [669e3fa2]; [5e09f856]; [935284c5] | alternative: X89 (ACCEPTED, `swarm/X89/REVIEW.md`; not yet in the graph) |
| (P3) | [0e11e0c0] | |
| (P3.1) | [b400eeac] | |
| (P3.2) | [1acb4528] with [0d12eb98] and [a5f03b8f] | $z=2(c-d)-\beta t$ of [0d12eb98] replaced by $c-d$ (same pole order, $t\to0$) |
| (P4) | [c398917b]; pole table [58f63063]; type-(ii) balance from X75 `arclength.md` (X75 REVIEW v2) | $\beta=-\delta/2=iw_0/4$; types (i)-(iii) are X73's alternatives 1-3 |
| (P5) | [90f798f4] | |

**(R4), a precision.** [d5aef20e] says the seven level-5 rows are consistent where $Da\,Db\neq0$. On the chart this
needs $R_0=0$ ($h_{FFF}=\Xi_4(P)$): at random rational points with random $h_{FFF}$ the augmented rank is 6, with
$h_{FFF}=\Xi_4(P)$ it is 5 = rank (`consistency_check.txt`). The rank formula $3+[Da\neq0]+[Db\neq0]$ holds at random
points of the three strata (`rank_check.txt`). The statement says "where $R_0=0$ and $Da\,Db\neq0$".

**Pointers and proof shapes in the brief** come from S2's "Possibly in the literature" (proof_map.tex Sec. 5);
the cubic of (P2.2) is X84 `maximal.md` (1).

**Checks** (scripts and transcripts in `swarm/M150/brief/`, run through `swarm/sw run M150`; all exact over $\mathbb Q$
or $\mathbb Q(i)$, with every constant symbolic where stated):
- `check_printed.py`: the printed sextupole relation and $\mathcal C_3=Y+\bar Y+Z$ equal `c.txt` and `C3.txt`.
- `check_c3.py`: $\mathcal C_3$ vanishes identically on the chart with the attached $A$ (section $K=1$; all constants
  symbolic), so the printed level-3 condition and the attached field agree; $\mathcal C_3$ is invariant under complex
  frame rotations.
- `weights.py`: (R2) for all seven components of $D$ and all eight chart rows (constants symbolic).
- `rank_check.py`, `consistency_check.py`: (R4) at random rational points.
- `source_rows/load.sing` (`brief/source_rows_load.txt`): $W$ on the axis is constant along the axis, $\mathcal C_3$ is real.
- `stage.sh` copies the attachments (M146's rows with the provenance comments removed, the source rows, three
  references) and runs both loaders' self-checks.
Not checked here: the statements of Section 5 themselves (they are graph facts); (L4)'s rows beyond M146's checks.
