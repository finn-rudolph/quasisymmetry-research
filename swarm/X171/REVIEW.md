# X171 statement referee report · careful review

2026-12-14 00:16:47 EST (from `date`). Reviewed commit `64c1fcc24b350f2333ecddb858580169ef75d1ff`
(last commit touching `lean-pressure/`: `bddc5ed`). Referee: Fable 5.2, cores 12–15.

## Important

**All seven statements and all eight definition files are FAITHFUL. No edit is required.** The Lean text says
what the contract, the graph entry [9bf982ee] and the English files say, with the same hypotheses, quantifiers and
domains. I found no junk value that can satisfy a hypothesis or a conclusion.

**The mechanical phase is unfinished: I could not run Lean.** `swarm/sw lean-pressure X171 check.sh` exits 2 with
`no lake on the path`, because this session's sandbox hides `~/.elan` (the toolchain). So the build and the axiom
audit were **not** rerun by me. What I could run passed (register, forbidden constructs, blind packet, import
closures; see [The check](#the-check)). The lane's own run at `0457f4e` reports PASS. **Do not freeze on this
review alone**: rerun the check outside the sandbox on these exact files first (sha256 list below).

Nothing here changes the graph or another lane's work.

I read, in order: the blind packet and Mathlib (phase 1, [back_translation.md](review/back_translation.md),
unchanged since); then `rules/COMMON.md`, `lean/README.md`, `lean-pressure/README.md`, the [brief](BRIEF.md),
[notes](NOTES.md), [result](result.md), the four English files in `lean-pressure/statements/`, the commented
originals, the register, the proof stubs and the interface test; and the sources: graph
[9bf982ee](../../knowledge/graph/9bf982ee.md) and [5a3f3149](../../knowledge/graph/5a3f3149.md), the
[contract and test cases](../../rounds/R24/formalization/README.md), [companions 41–44](../../rounds/R24/formalization/companions.md#public-results),
the [overview](../../rounds/R24/Q1_proof_overview/Q1_proof_overview.tex) pp. 1–2, X162 proof, force_free,
geometry §§1 and 5 and REVIEW (Important, verdicts 1–13, "From the circle to the given solid", "Pressure, current
and the physical tests"), X164 audit (head and §4) and REVIEW (Important, filling verdicts). I did not reread the
long inner proofs; this review is about what the statements say, not whether [9bf982ee] is proved.

## Verdicts

### Statements

| Statement | Verdict | Basis |
|---|---|---|
| `QS.AngularRigidity` | **FAITHFUL** | Hypothesis = contract items 1–6; conclusion = contract item 7, formula for formula. |
| `QS.PreferredHelicity` | **FAITHFUL** | Contract item 8 and companions 42: existence of the marking, the phase equals linking up to sign in every chart, ±(1,0) in the preferred marking. Conventions stated, see ambiguities 1–2. |
| `QS.ForceFreeProfile` | **FAITHFUL** | Contract item 9, first alternative ("quantify over any multiplier"). |
| `QS.PressureRigidity` | **FAITHFUL** | Companions 44: one existential for (o, e, r), then every level; the conjunction of 41–43. Equivalent to `AngularRigidity ∧ PreferredHelicity ∧ ForceFreeProfile` (both directions, hand check in the back-translation §3.4). |
| `QS.AngularRigidity_witness_resonant` | **FAITHFUL** | First test of the plan, in Cartesian form; the extra clauses (circle, symmetry, preferred (1,0) chart with X_φ = R²B) are true by my hand check. |
| `QS.AngularRigidity_witness_varying` | **FAITHFUL** | Second test of the plan; the Lean literal for the curl and ∇p ≠ 0 off the core hold exactly. |
| `QS.ForceFreeProfile_witness` | **FAITHFUL** | Existential test added by the lane, as its English says; satisfiable (the proposed field passes an independent exact check). |

### Definition files

| File | Verdict | Remarks |
|---|---|---|
| `QS/Defs/Space.lean` | **FAITHFUL** | Standard ×, curl, div; `partialDeriv F x j i` = ∂ⱼFᵢ. Port from `lean/` as recorded. |
| `QS/Defs/Curves.lean` | **FAITHFUL** | Contract 3: orbit in magnetic time. `deriv_ne_zero` is implied by γ′ = B∘γ and B ≠ 0; harmless. |
| `QS/Defs/Equilibrium.lean` | **FAITHFUL** | Contract 1 and 9. (curl B) × B = ∇p, in that order. |
| `QS/Defs/LeafAngles.lean` | **FAITHFUL** | Contract 5–6. c = ∇s·(B × Xᵢ)/\|∇s\|² is the contract's det(∇s/\|∇s\|², B, Xᵢ) = (ι_B ν_s)(Xᵢ); I get c = ι dφ − dθ in toroidal flux, as the contract says. |
| `QS/Defs/Filling.lean` | **FAITHFUL** | Contract 2 and 4. The lifted presentation is equivalent to a smooth embedding of S¹ × D². "Torus" for a level comes from `angular` plus regularity, not from `IsRegularLabel`; same structure, no loss. |
| `QS/Defs/Rotation.lean` | **FAITHFUL** | Contract 7; Rodrigues' formula as written there. |
| `QS/Defs/Marking.lean` | **FAITHFUL** | Contract 8. Winding by a continuous argument lift; W_f and the azimuth map as in the English. Part (2b) of `HasPreferredHelicity` follows from (2a); a restatement, harmless. |
| `QS/Defs/FillingExamples.lean` | **FAITHFUL** | The two prescribed fields, s, U, Γ, I, p as in the plan; divisions by R² are off the junk case on U. |

## Blind phase against the sources

My blind reconstruction agrees with the English and the contract on every hypothesis and conclusion. The 14
points I set aside in [back_translation.md §7](review/back_translation.md) resolve as follows.

| Blind point | Resolution |
|---|---|
| All targets are `def … : Prop` | Project convention (`lean/README.md`, Layout). |
| `PressureRigidity` concludes nothing about pressure | Correct: 44 is the conjunction of 41–43; "pressure" names the project, and the graph's pressure sentence is scope. |
| Vacuum, force-free and every helicity are included | Intended: X164, graph second evidence, plan "Scope and test cases". |
| Non-constant strength on every level, gcd = 1 | Source hypothesis; isodynamic levels are outside this endpoint (plan). |
| Per-level chart, pair and waveform, no continuity | Graph: "even if the phases are supplied separately"; X162 REVIEW link 1. |
| Charts and axis curve only C¹ | Overview p. 2 "What regularity is needed?"; contract 3 and 5. |
| B ≠ 0 on the axis; magnetic time | Contract 1 and 3. |
| I open, s outward, nothing on Γ or ∂U, U may be knotted | Contract 2 and 4. |
| p constant on levels is assumed; ∇p may vanish | Overview "Filling and pressure". |
| Sign of the force equation | Contract 1. |
| Marking conventions | Contract 8 asks for a stated convention; see ambiguities 1–2. |
| Profile conditional, on U∖Γ, smooth on I only | Contract 9. |
| Shapes of the witnesses | Brief and plan; see [Witnesses](#witnesses). |
| No witness shows a conclusion failing without a hypothesis | Not asked by the rule; the plan says not to demand impossible witnesses. |

One sentence of my blind text needs context: "not an established theorem in the literature" (§6.3) is about the
literature. The source here is the project's own reviewed proof, graph [9bf982ee], status proved.

## Differences between source, English and Lean

Each difference is an error, harmless, or an ambiguity. **I found no error.**

| # | Difference | Class | Flagged by the lane |
|---|---|---|---|
| 1 | Overview displays one pair (M, N) for all tori, in marked angles. Lean and English: each level has its own unmarked chart, pair and waveform. | Harmless: a weaker hypothesis, the one the graph statement and X162 link 1 cover. Re-marking by an integer change of basis keeps primitivity. | Yes (result, first scope bullet) |
| 2 | X162/proof assumes pressure nonconstant somewhere. Lean: no such assumption. | Harmless: X164 and X162/force_free remove it. | Yes |
| 3 | "Embedded closed field line" vs a C¹ periodic solution of γ′ = B(γ). | Harmless (contract 3). | Yes |
| 4 | "Compact connected embedded tori" vs compact, connected regular levels plus a torus chart. | Harmless. | Yes (docstring) |
| 5 | "Nested outwards, shrinking to Γ" vs compact sublevel sets D_t containing a neighbourhood of Γ and cofinal in its neighbourhoods. | Harmless (contract 4). | Yes |
| 6 | Forms b, c = ι_B ν_s vs four scalars on the chart. | Harmless; same sign and density. | Yes |
| 7 | Contract 7 notes that invariance of p follows. Lean does not conclude it. | Harmless: implied (p is constant on levels and continuous). | No |
| 8 | Contract 8: only the linking numbers ±1, 0 are needed. Lean's preferred marking fixes the sign −1 under W_f and adds azimuthal turns (0, 1). | Ambiguity 1–2 below. | Yes |
| 9 | Graph: "helicity ±(1,0)". Lean adds existence of a preferred chart and the identity ±(M, −N) in every chart. | Harmless: prescribed by contract 8 and companions 42. | Yes |
| 10 | Contract 9 offers two formulations; Lean quantifies over every multiplier. | Harmless; equivalent since B ≠ 0. | Yes |
| 11 | English: functions on U, γ into U. Lean: total functions on ℝ³, constrained on U only. | Harmless. | Yes |
| 12 | Plan: the witnesses "exercise the premise without invoking the conclusion". The resonant witness also states circle, symmetry and a preferred chart. | Harmless addition; true. | Yes |
| 13 | The force-free witness is existential in Lean; its formula is only in the English and the report. | Harmless; see ambiguity 5. | Yes |
| 14 | `deriv_ne_zero`, `IsOpen (U∖Γ)` and 2π-periodicity of b are implied by the other hypotheses. | Harmless redundancy. | Partly |
| 15 | result.md: "No endpoint, core value or radial order is specified", two lines after "regular outward label". | Wording in the report only. The Lean and the English do fix that s increases outward; I read "radial order" as order of vanishing at the core. | — |

## Ambiguities for the user

1. **Sign of the positive meridian.** Lane: orient the core by B, meridian right-handed about it, i.e. winding −1
   under W_f. Alternative: the opposite sign, or either. The conclusion ±(1,0) does not depend on it. Recommend:
   keep the lane's; it is the usual linking convention and is stated in the English.
2. **What "preferred marking" pins down.** Linking numbers alone (contract's minimal reading) leave the meridian
   free up to adding longitudes and the longitude's direction free. Lane: also zero azimuthal turns for the
   meridian and one forward turn for the longitude. Recommend: keep; this is what "meridian" and "oriented along
   the core" mean, existence is then the stronger claim, and part (2a) already gives ±(1,0) under the minimal
   reading.
3. **Helicity per torus or one pair.** One fixed pair (overview display, X162 statement) or separate data on each
   torus (graph, X162 link 1). Lean takes separate data. Recommend: keep; it is the stronger theorem and the one
   the graph states.
4. **Which circle in 42.** Every (o, e, r) satisfying 41's conclusion (lane) or the one produced by 41. Equivalent,
   since a circle fixes o, r and ±e and the helicity predicate is unchanged under e ↦ −e. Recommend: keep
   (companions 44 asks for the universal form).
5. **Third witness.** Existential (lane) or concrete definitions like the first two. The existential form lets a
   prover pick any example. Recommend: accept as is; making it concrete with the field in
   `statements/ForceFreeProfile.md` would be a sharper test but is optional.
6. **Multiplier in 43.** Any μ with curl B = μB on U, or the profile of J·B/|B|² directly. Equivalent. Recommend:
   keep.

## Witnesses

Stated: three (`AngularRigidity_witness_resonant`, `AngularRigidity_witness_varying`,
`ForceFreeProfile_witness`). Proved: none; all three are whole `sorry` stubs. The brief leaves witness proofs to
Opus, so this is within the brief. **Nonvacuity of all four theorems is therefore not yet checked by Lean.**

Do they test the hypotheses? Yes.

- `IsAngularFilling` is met in three regimes: vacuum with closed lines on every torus and constant pressure
  (zero phase speed, the resonant case the proof must allow); ∇p ≠ 0 everywhere off the core with a current
  that is not parallel to B; force-free with a nowhere-zero, non-constant multiplier.
- The two extra antecedents of `PreferredHelicity` (circle and symmetry) are met by the resonant witness, which
  also exhibits a preferred-marked (1, 0) representation on every level, so 42 cannot be true about nothing.
- The inner antecedent of `ForceFreeProfile` is met with μ = 0 (resonant) and with a profile that is not constant
  (third witness); it fails for the varying field, the vacuous case.

Independent checks of the examples (mine, "internally checked" in the sense of COMMON.md):

- By hand, every clause of the resonant witness, including an explicit solid chart
  F(a, ξ, η) = (√(1+ξ/2) cos a, √(1+ξ/2) sin a, η/(2√(1+ξ/2))) with s∘F = (ξ²+η²)/4, the orbit
  (cos t, sin t, 0), and the chart X(θ, φ) = Rot_φ C(θ) with C clockwise at speed ∝ R|∇s|: bθ = 0, bφ = 1,
  cφ = 0, cθ constant, windings (−1, 0) and (0, 1) with f = north.
- By hand, the chart for the varying field: X(θ, φ) = Rot_{φ+g(θ)} C(θ); bφ = 1, cφ = −1; the two θ-rows have
  the same sign, bθ + cθ = −σR|B|²/|∇s|, so the speed σ and the periodic shift g exist as the plan says.
- Exact arithmetic, a second engine with no code shared with the lane's sympy script (pure-Python polynomial
  arithmetic over ℚ in x, y, z, 1/R², 1/H; appendix). For each of the three fields: div B = 0, B·∇(label) = 0,
  the stated curl (0; the Lean literal (10y, −10x, 0); λB with λ = −16/H), the force equation, B·K and B × K
  for K = (−y, x, 0), and the strength at z = 0. All hold. A deliberately wrong identity is rejected.
- The lane's proposed force-free field is, up to the factor 8 in the label, the candidate I had found
  independently in the blind phase (back-translation §6.1).

I could not rerun the lane's [check_fields.py](check_fields.py): no sympy in this sandbox and no `.venv` in the
worktree. No generated data exists in this package, so there is no generator or sha256 to compare.

## The check

Command, as assigned:

~~~sh
SW_MEM_GB=2 SW_CORES=12-15 LEAN_NUM_THREADS=1 swarm/sw lean-pressure X171 check.sh
~~~

Result: **exit 2, nothing checked** ([review/check.txt](review/check.txt)). `lake` is not on the path because
the sandbox denies reading `~/.elan`. The wrapper also reported, as it did to the lane, that it runs in a
4096 MB scope where `SW_MEM_GB` does not apply. This is unfinished, not a failure of the lane's Lean.

| Step | By me | Evidence |
|---|---|---|
| 1. Register and hashes | **PASS** | The check's own functions (`read_register`, `project_files`), called without `lake`: 15 rows, 0 frozen, 24 project files, every file in `Defs/` and `Statements/` has a row. |
| 2. Forbidden constructs | **PASS** | `check.forbidden`: 0 hits. `sorry` occurs only as the whole proof of the 7 stubs in `QS/Proofs/`. |
| 3. Build | **not run** | Lane's record: [check.txt](check.txt) PASS at `0457f4e`; its build log on disk ends "Build completed successfully (5182 jobs)", 7 `sorry` warnings and no other warning; all 23 `.olean` files under `QS/` are newer than their sources; `git` shows no change under `lean-pressure/` since `bddc5ed`. |
| 4. Axioms | **not run** | Lane's `axioms.out` on disk: 127 declarations, the seven statements with `propext, Classical.choice, Quot.sound`, `sorryAx` only in the 7 stubs. |
| 5. Comparator | not applicable | No frozen target yet. |

Further mechanical facts I checked:

- The blind packet I reviewed is byte-identical to a fresh `check.sh blind` of the seven files at this commit
  (regenerated into a temporary directory and compared with `diff -r`).
- Import closures: `QS.Statements.PressureRigidity` imports only the seven definition files `Space`, `Curves`,
  `Equilibrium`, `LeafAngles`, `Filling`, `Rotation`, `Marking`. No statement imports a proof, test, or the
  example definitions, except the two example witnesses, which import `FillingExamples`.
- [`QS/Tests/PressureInterfaces.lean`](../../lean-pressure/QS/Tests/PressureInterfaces.lean) derives 44 from
  41–43 with no other premise and no `sorry` (read; compiled only in the lane's run).

Files reviewed (sha256, for the freeze):

~~~
614cd52b0c46f90cd83f1819a5b11b0a9cfa3fb3bd7baedca88f4b003667fbed  QS/Defs/Curves.lean
f53082a6a9ac564bccafc87b68744bcc2feab3bde3507965acf3c7604f4647d8  QS/Defs/Equilibrium.lean
6a8baf74007113cb48d85fd18454ebd3a70bba4622b7b0fd30a0d9d9e0a64209  QS/Defs/Filling.lean
89483426f53786296e1bc3962234f26722881c5f3c1bb937819c2128fcd36ac9  QS/Defs/FillingExamples.lean
ab034e2993c4ee28e49e82f005f75ce75a577e5091383d2ff807d4b4938fdf47  QS/Defs/LeafAngles.lean
b73778ca89d5f6f6b854390cc51cf7f2e5933992200584f1cf55350d15d9bc0d  QS/Defs/Marking.lean
6cd95232309edfe1410d1c1b673c9913eec164fac2e291b683ec73c7e4eea6dc  QS/Defs/Rotation.lean
488fec5a0037a8a150faae85705a541314ba022ada713e7b038618cf0118ad41  QS/Defs/Space.lean
f8589f0cc99409e320420284875c54349248ee5382b57c11aab208ddf31ae870  QS/Statements/AngularRigidity.lean
0ba4a4344334e36c7420725c312fa96940a0f0682ac4ff80f57d1cc4925c6ddb  QS/Statements/AngularRigidity_witness_resonant.lean
a65ed0373d367e2da2420a5d04293583d1d526e336c19ef4b86b3ff399318b4b  QS/Statements/AngularRigidity_witness_varying.lean
6cd4fa92a62a2874250cf17d92bf0989479d5286d8ede862276bcea9637c9ccc  QS/Statements/ForceFreeProfile.lean
154345e330605915999539d35c537d52836f5dd0fa8c7bb58b262be5dc155bc8  QS/Statements/ForceFreeProfile_witness.lean
c902159f8f54b9491b9ce8c7a6f29deaf1e2905b135300b4b6edfa9bc5ed732f  QS/Statements/PreferredHelicity.lean
9921dba7e96762fe6f5557eb49ae7d6160f83d2055ef1fab6f14fe3d3e71b1c6  QS/Statements/PressureRigidity.lean
~~~

## Errors and overstatements in the lane's report

No error in the statements, definitions or English. In [result.md](result.md):

- "No endpoint, core value or radial order is specified" reads as if the direction of the label were free; it is
  fixed (outward) in both the Lean and the English. Reword to "no order of vanishing at the core".
- The report does not say that invariance of p is left out of the conclusion although the contract mentions it.
  It follows from the stated conclusion, so nothing is lost.

Everything else I compared in the report matches the files: the counts of the check, the import closure of the
top statement, the coefficient pairs (1, 0), (1, −1), (H, −1), the identities of the third field.

## Changes to the graph or to other lanes

None. Notes that may save the proof lanes time, all hand checks:

- The chart half of `angular` is automatic from the other hypotheses (both leaf forms are closed and their wedge
  integrates to ∫|B|²/|∇s| ≠ 0); two joint charts of one level differ by an integer affine map. The real content
  of the hypothesis is the phase condition.
- `HasPreferredHelicity` (2b) follows from (2a), uniqueness of the winding number, and W_{−e} = reflection of W_e.
- `ForceFreeProfile` follows from `AngularRigidity` by the argument of companions 43; smoothness of L needs only
  that s is a submersion with connected fibres.
- For the witness proofs: the solid chart and the leaf charts written under [Witnesses](#witnesses).

## What remains before freezing

1. Run `swarm/sw lean-pressure X171 check.sh` outside this sandbox on the files with the hashes above; it must
   pass with the 7 expected stubs.
2. Decide ambiguity 5 (optional).

## Appendix · reproduction

Run from the checkout root. Standard library only. The session's permissions did not let me add script files, so
the two programs are given here.

Steps 1–2 of the check, with its own functions:

~~~sh
python3 - <<'EOF'
import importlib.util, os, re
ROOT = os.path.join(os.getcwd(), "lean-pressure")
spec = importlib.util.spec_from_file_location("check", os.path.join(ROOT, "check.py"))
check = importlib.util.module_from_spec(spec); spec.loader.exec_module(check)
os.chdir(ROOT)
files = check.project_files(ROOT); graph = check.import_graph(ROOT, files); fails = []
rows, problems = check.read_register(ROOT); fails += problems
fails += [rel + ": no row" for rel in files if check.dir_class(rel) in check.REGISTERED and rel not in rows]
fails += [f + ": row without file" for f in rows if not os.path.isfile(os.path.join(ROOT, f))]
print(len(rows), "rows,", len(files), "project files")
hits = check.forbidden(ROOT, files); fails += hits; print(len(hits), "forbidden hits")
for rel in files:
    for n, l in enumerate(check.strip_lean(check.read(os.path.join(ROOT, rel))).split("\n"), 1):
        if re.search(r"\b(sorry|admit)\b", l): print("sorry:", rel, n)
print(sorted(check.closure(graph, ["QS.Statements.PressureRigidity"])))
for f in sorted(rows): print(check.sha256(os.path.join(ROOT, f)), f)
print("PASS" if not fails else fails)
EOF
~~~

Exact identities of the three fields (polynomials over ℚ in x, y, z, w = 1/R², g = 1/H; zero test by clearing
w with R² and g with 16 − 32u, separately in each parity of the g-degree):

~~~sh
python3 - <<'EOF'
from fractions import Fraction as Fr
NV = 5
def mono(i):
    e = [0]*NV; e[i] = 1; return {tuple(e): Fr(1)}
def const(c): return {(0,)*NV: Fr(c)} if c else {}
def add(a, b):
    r = dict(a)
    for k, v in b.items():
        r[k] = r.get(k, 0) + v
        if r[k] == 0: del r[k]
    return r
def neg(a): return {k: -v for k, v in a.items()}
def sub(a, b): return add(a, neg(b))
def mul(a, b):
    r = {}
    for k1, v1 in a.items():
        for k2, v2 in b.items():
            k = tuple(p+q_ for p, q_ in zip(k1, k2)); r[k] = r.get(k, 0) + v1*v2
    return {k: v for k, v in r.items() if v != 0}
def sc(c, a): return {k: Fr(c)*v for k, v in a.items()} if c else {}
def pw(a, n):
    r = const(1)
    for _ in range(n): r = mul(r, a)
    return r
x, y, z, w, g = (mono(i) for i in range(NV))
q = add(mul(x, x), mul(y, y))
LABEL = None
def d(a, i):
    r = {}
    for k, v in a.items():
        for j in range(NV):
            if k[j] == 0: continue
            e = list(k); e[j] -= 1; base = {tuple(e): v*k[j]}
            if j < 3: dj = const(1) if j == i else {}
            elif j == 3: dj = mul(neg(mul(w, w)), sc(2, (x, y, {})[i]) if i < 2 else {})
            else: dj = mul(sc(16, pw(g, 3)), d(LABEL, i))
            r = add(r, mul(base, dj))
    return r
def is_zero(a):
    D = sub(const(16), sc(32, LABEL)) if LABEL is not None else const(1)
    for par in (0, 1):
        part = {k: v for k, v in a.items() if k[4] % 2 == par}
        if not part: continue
        L = max(k[3] for k in part); M = max(k[4] for k in part); tot = {}
        for k, v in part.items():
            tot = add(tot, mul(mul({(k[0], k[1], k[2], 0, 0): v}, pw(q, L-k[3])), pw(D, (M-k[4])//2)))
        if tot: return False
    return True
def grad(f): return [d(f, i) for i in range(3)]
def dot(a, b):
    r = {}
    for p, q_ in zip(a, b): r = add(r, mul(p, q_))
    return r
def cross(a, b): return [sub(mul(a[1], b[2]), mul(a[2], b[1])), sub(mul(a[2], b[0]), mul(a[0], b[2])),
                         sub(mul(a[0], b[1]), mul(a[1], b[0]))]
def curl(F): return [sub(d(F[2], 1), d(F[1], 2)), sub(d(F[0], 2), d(F[2], 0)), sub(d(F[1], 0), d(F[0], 1))]
def div(F): return add(add(d(F[0], 0), d(F[1], 1)), d(F[2], 2))
def allzero(v): return all(is_zero(c) for c in v)
def vsub(a, b): return [sub(p, q_) for p, q_ in zip(a, b)]
def at_z0(a): return {k: v for k, v in a.items() if k[2] == 0}
def report(name, **t):
    for k, v in t.items(): print("  %-34s %s" % (k, "ok" if v else "FAIL"))
    print(name, "all identities hold" if all(t.values()) else "FAILED"); return all(t.values())
s = add(pw(sub(q, const(1)), 2), mul(q, mul(z, z)))
K = [neg(y), x, {}]; ok = True
B = [mul(neg(y), w), mul(x, w), {}]
ok &= report("resonant", divergence=is_zero(div(B)), tangent=is_zero(dot(B, grad(s))), curl_zero=allzero(curl(B)),
             qB_is_K=allzero(vsub([mul(q, c) for c in B], K)), B_dot_K_1=is_zero(sub(dot(B, K), const(1))),
             B_cross_K_0=allzero(cross(B, K)))
B = [sub(sc(-2, mul(x, z)), mul(y, w)), add(sc(-2, mul(y, z)), mul(x, w)),
     add(sc(4, sub(q, const(1))), sc(2, mul(z, z)))]
ok &= report("varying", divergence=is_zero(div(B)), tangent=is_zero(dot(B, grad(s))),
             curl_is_Lean_literal=allzero(vsub(curl(B), [sc(10, y), sc(-10, x), {}])),
             force=allzero(vsub(cross(curl(B), B), [sc(-10, c) for c in grad(s)])),
             B_dot_K_1=is_zero(sub(dot(B, K), const(1))),
             B_cross_K=allzero(vsub(cross(B, K), [neg(c) for c in grad(s)])),
             strength_z0=is_zero(at_z0(sub(dot(B, B), add(sc(16, s), w)))))
u = add(pw(sub(q, const(1)), 2), sc(4, mul(sub(const(2), q), mul(z, z)))); LABEL = u
H = mul(sub(const(16), sc(32, u)), g)
B = [add(mul(mul(H, w), neg(y)), sc(-8, mul(mul(x, sub(const(2), q)), mul(z, w)))),
     add(mul(mul(H, w), x), sc(-8, mul(mul(y, sub(const(2), q)), mul(z, w)))),
     sub(sc(4, sub(q, const(1))), sc(8, mul(z, z)))]
lam = sc(-16, g)
ok &= report("force-free", H_squared=is_zero(sub(mul(H, H), sub(const(16), sc(32, u)))),
             divergence=is_zero(div(B)), tangent=is_zero(dot(B, grad(u))),
             curl_is_lambda_B=allzero(vsub(curl(B), [mul(lam, c) for c in B])),
             force=allzero(cross(curl(B), B)), B_dot_K_H=is_zero(sub(dot(B, K), H)),
             B_cross_K=allzero(vsub(cross(B, K), [neg(c) for c in grad(u)])),
             strength_z0=is_zero(at_z0(sub(dot(B, B), add(sc(16, u), mul(mul(H, H), w))))))
assert not is_zero(sub(dot(B, K), sc(2, H)))
assert not allzero(vsub(curl(B), [mul(sc(-15, g), c) for c in B]))
print("OVERALL:", "PASS" if ok else "FAIL")
EOF
~~~

Output of the second program in this review: every line `ok`, `OVERALL: PASS`.

## Orchestrator follow-up · 14 December 2026

The independent comparison above was complete. I matched all 15 reviewed
SHA-256 values at `64c1fcc24b` and ran `swarm/sw lean-pressure X171 check.sh`
outside the review sandbox with a private copy of the pinned Lean 4.36.0
toolchain. The check passed. The [second check](review/freeze.txt) with
the reviewed rows frozen also passed. Both runs found the seven expected
proof stubs. Proof work remains open.

I retained the conventions recommended above, including the existential
third witness. The varying multiplier is part of its mathematical test.
The label increases outward. Its order of vanishing at the core is
unspecified. Pressure invariance follows from preservation of the
prescribed levels and pressure being constant on each level.
