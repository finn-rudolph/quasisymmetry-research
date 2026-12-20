# M295 brief notes

**Closest earlier work.**
- **Existence, all perturbative:**
  - X141: resonant vacuum QA, small mode-2 seed, a moving-boundary inverse ([proof.md](../X141/proof.md)).
  - X144: force-free QH $(1,2m)$ for large $m$. Its leading correction is explicit, the exact field is not
    ([spin-checks.md](../X144/spin-checks.md)).
  - X148: QA and QH with pressure.
  - M187: analyticity of these fields.
  - [R25 shape answer](../../rounds/R25/qs_torus_shape/answer.md): why their tori are not surfaces of revolution.

  None of these is closed form.
- **Explicit families tested for QS tori, all negative:**
  - X145: Landreman, Issan, López, harmonic-morphism data (a8cbc327, c88d7cfc).
  - X146: Jacobi vacua.
  - X147: ellipsoidal Beltrami fields.
  - The Gardner deformation (0d9f7da2).
  - M183 B′–R: the harmonic-morphism class (2229f7c4).
- **The one structural tool that fits:** M183 Proposition A (93bf8dad, ACCEPTED). It applies when all field lines
  close and the pressure is constant: QS on one torus is then a field-only condition on one curve, and the filling
  is free.
- **Closed-form QS surfaces in the literature:** only the local slab and cylinder travelling waves of Sengupta et al.
  (`refs/Exact_QS_surface.tex`).

**What is new.** The closed-form requirement. Nothing in the repository supplies it, and no lane has tried.

**First test.** None run. I swept the graph instead (index sections "One flux surface" and "Explicit equilibria",
and the facts listed above). Every explicit toroidal family in the repository has been proved to have no QS torus.
Every existence result is a fixed point near an explicit seed.

The decisive cheap test belongs in the lane's first hour, because it is the construction itself. Does a
finite-harmonic line-time chart with constant pressure (Issan-type ansatz, $p'$ freed) exist? Can its candidate
equations on one curve be solved without a continuous symmetry?

**Likely failure point.** Overdetermination. The rank condition $d_SF\wedge d_SG=0$ is one function of two
variables. A curve plus finitely many parameters cannot match it unless structure forces it. That is the record of
X145–X147.

Building the curve into the ansatz removes the counting problem but moves the risk:
- the force-free equations for a finite-harmonic chart may have only symmetric solutions;
- or they may force a pressure slope. Issan's and Landreman's ansätze both fix $p'=-2$ in their normalization,
  which makes the tori the pressure levels.

I expect a negative structural result more often than an example.

**Recommendation.** Launch, with low expectations for an example. The lane is well posed. The failure mode is
informative: it would show that closed forms need an infinite line-time spectrum, much as M183 B″ did for pairs of
tori.

Why the constant-pressure closed-line class:
- pressure removes the freedom of the filling, and every explicit pressure family already fails on every pressure
  torus;
- both known seed types (X141 R-type, X144 T-type) live in this class;
- closed forms in the literature come from line-time ansätze.

The lane does not serve R25's formalization aim. It answers the user's request.

What the brief changed against the request:
- It defines "closed form" precisely. Implicit tori are allowed as level sets, as unions of lines through an
  explicit curve, or as chart images. The filling may be any smooth function shown to exist, because with constant
  pressure it is a free choice. Perturbative and recursive constructions are excluded.
- It strengthens "no rotation about a line" to "no nonzero Killing field commuting with $\mathbf B$ on any open
  set". For analytic fields a local Killing field extends, so this is the natural form. It also excludes screw
  symmetries. Each existence lane proved this form.
- It names the vacuum transverse case as harder, because it is open even for smooth fields (3c2a0e8c).

## Addendum 10:55: sources

- **Generator-degree exclusions** (the main finite-harmonic result): X170 REVIEW C9–C10, `swarm/X170/rational.md`
  Theorems 1–2 and `orbits.md`; facts dbb32847 and d5878711, both ACCEPTED. They exclude transverse designs with
  trigonometric generator orbits, unless the torus is one of revolution. Two windows remain: a static
  $J$-divisible top harmonic, and form (2) at $J=1$. X169 restricts planar lines (f8a0624e, 9d82e1fc; 74af2f38
  open).
- **Resonant finite spectrum:** X170 C6 (a63fcd5b) and A1–A9 (63f3e5d1, c8f8fa67, 97d4a312, e7405adc). Every one
  needs shear, plus nonconstant pressure for A1–A9. So type (R) at zero shear in $\mathcal K$ is not excluded. It
  is now the primary target.
- **Finite embedding spectra** preclude only shear: 71828523, 26c2e7eb, 2bc5eeb3.
- **Vacuum data:**
  - X145: c88d7cfc, and the rational case of fed719ab. A single torus, any filling.
  - X149: 35a48f9c, fefb7665, 14ac0715. Quasi-poloidal ($M=0$) only, filled vacuum, a broad list of closed-form
    potentials.
  - X140: a03ad950, a normal-order condition for resonant vacuum tori.
- **Two-torus results only:** M183 B″ and Theorem D (`swarm/M183/result.md` §§3.1, 5; 2229f7c4).
- **Published families:** 2e5d241d, a8cbc327.
- **X141, X144, X148:** a grep found no finite-harmonic exclusion in them.
- **Smooth scope:** vacuum fields and fields with constant $\lambda$ are analytic (elliptic regularity), so
  smoothness enters only through $\lambda$ on $D$ or through $p(\psi)$.
  - Proposition A is ACCEPTED for smooth $\mathcal K$ (93bf8dad).
  - X167's mechanism (5a842a33, `swarm/X167/REVIEW.md` L23) fails the strong non-symmetry requirement.
  - The localized "symmetric field, nonsymmetric choice of $S$" construction is flagged for the user. They may
    want to rule on it explicitly.
