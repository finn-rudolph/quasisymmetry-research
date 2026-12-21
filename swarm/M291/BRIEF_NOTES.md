# M291 brief notes

**What the user means (to confirm).** Candidates found, best match first:

1. **Uniform fourth-order vacuum barrier** [cb049dac](../../knowledge/graph/cb049dac.md) (X166, ACCEPTED):
   $\max_i E_{1,N_i}\ge C_1a^4$ on three vacuum tori, filled-core version too; "Constants are unevaluated". X166
   REVIEW open question 2 asks for "an effective constant and onset radius"; its next step 3 says "a quantitative
   estimate of the P5 gap would determine whether the asymptotic result has value at attainable radii". It is the
   only candidate that comes with a design reading (X166, "What a stellarator designer can use"). The brief is
   written for this one.
2. **X72 (22a)**, in [3a5d9eb7](../../knowledge/graph/3a5d9eb7.md): near a solid torus of revolution, vacuum,
   $\mathcal I+\mathcal J^2\ge c\,E^{10/3}M^{-8/3}$ (accepted in outline; $cE^{5/2}M^{-1}$ for convex cross-section,
   CLAIM). Here $\mathcal I,\mathcal J$ are QS residuals, $E$ is the distance from the azimuthal field and $M$ is an $H^{60}$ norm.
   "The constants depend on the reference domain and the choice of norms." It is a quantitative near-symmetry rigidity statement
   with an unknown $c$, but in $H^{60}$ near axisymmetry, which says little about designs.
3. **X143 one-leaf rigidity** [7c9b7f9f](../../knowledge/graph/7c9b7f9f.md): QS at one $0<s<s_*(R,M)$ forces
   symmetry on analytic pressure branches; $s_*$ is not explicit.
4. **Mirror-model consequences of 1** (X166 REVIEW verdict 15): bounce-drift RMS at least $ca^4$, $c'a^{17/4}$;
   same constants.

Explicit already, so not meant: the aspect bound [f483dbba](../../knowledge/graph/f483dbba.md)
($\rho_{\max}/\rho_{\min}>\sqrt e$). The P2 floor $0.10\,\epsilon^2$ (numerical, one family) is related to 1.

**Closest earlier work.** X166 (proof, design reading; `swarm/X166/tracing.md`, `strength.md`, `core.md`,
`result.md`); M13/M5/L1 (numerical floor about $3\times10^{-5}\rho^4$ in non-symmetric $|\mathbf B|$, one QA basin;
[358b7994](../../knowledge/graph/358b7994.md)); M182 (public design data and Boozer reader).

**What is new.** Making the class constant effective, its dependence on design parameters, and a direct comparison
with designs. No lane has tried it.

**First test.** [brief/escale.py](brief/escale.py) → [brief/escale.txt](brief/escale.txt), about 2 min on cores
18–19. It computes $E_{1,N}(s)$ on public Boozer spectra. Precise QA (vacuum, aspect 6): $E\approx2\times10^{-4}$ on all
127 surfaces, roughly flat in $s$, with no decay towards the axis (an on-axis or numerical term), and a minimum of
$E/s^2$ of $1.3\times10^{-4}$. At aspect 6, $(a/R)^4\approx7.7\times10^{-4}$. Any $a^4$ floor with M13's coefficient
gives about $10^{-8}$ there, four orders below what the design achieves. NCSX and the other QA files are higher and
are mostly outside the vacuum class. Float64; Boozer data near the axis not validated.

**Likely failure point.** (a) The P5 gap: the uniform constant comes from compactness applied to an algebraic
classification, and an effective version needs a quantitative stability of that classification (a small P5 residual
forces nearly constant curvature and torsion). A rigorous constant, if one comes out, will probably be tiny. (b) The
design reading is probably negative. The first test and M13 suggest that at realistic aspect ratios the floor lies
far below achieved residuals and engineering tolerances, unless the constant grows strongly with nfp, helicity or
transform. The brief asks the lane to settle that dependence, which is where a positive design statement could
still come from.

**Recommendation.** Launch, with the expectation stated. It answers the user's question either way and does not
serve the round's aim (R25 is formalization). Compared with the problem as given, the brief (i) asks for the
parameter dependence and the onset radius $a_0$, not only $C_1$, because a constant valid below a tiny $a_0$ says
nothing about devices; (ii) adds a numerical estimate of the true constant, since the rigorous one will be far from
sharp; (iii) points at the two degeneracies to sort out ($w_0\to0$ is forced; $\iota_0\to\tfrac12,\pm\tfrac13$ may be
an artifact of the method); and (iv) says that success does not move the exact problem.
