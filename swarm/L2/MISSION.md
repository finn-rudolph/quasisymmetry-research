# L2: closed field lines around a regular axis, weakest definition

Lead 2 of the orchestrator's list (13 Nov); `reports/quasisymmetry.tex`, Section `sec:leads2`, item
"Closed field lines around a regular axis". Aim: construct, or close the class. Protocol: `swarm/README.md`.

## Why this lead
- When all field lines are closed, the definitions split (report, "Normal form and the three definitions";
  `swarm/C1/zero_axis_rigidity.md` Sec. 0, `swarm/C3/closed_line_boozer.md`): the symmetry-field and
  triple-product forms (W) are weaker than the Boozer/two-term form (B); in (W), $C$ and $D$ may vary from line
  to line.
- The only exact non-symmetric weakly quasisymmetric fields known (the twisted elliptic pinch) have closed lines,
  but are open tubes and cannot be bent around a zero-field axis (C1, codex A04).
- Both searches exclude closed POLOIDAL lines around a zero-field axis. Not excluded: closed TOROIDAL lines around
  a regular axis ($\mathbf B\ne0$) with $B$ varying along them. C1 (`swarm/C1/NOTES.md` item 10, R8, by hand,
  not checked by code): Boozer form dies at first order (curvature zero), the weak form survives first order with
  axis curvature proportional to $dB_0/dl$ (inflection points at the extrema of $B_0$); a hand count suggested
  overdetermination from order 2-3, not done.
- C3 (`swarm/C3/NOTES.md`, P3): the rank count for (W) at a seed was inconclusive ($d_W-d_{\rm sym}=6..9$ at
  $N=10$, under-prolonged, needs $N\ge12$, which exceeded 6 GB in that implementation). The closed-line seed
  `iota2` (Landreman, $\iota=2$) is in C3's scripts (`two_term_rigidity.py`).

## Plan
1. **Near-axis expansion in the weak form**, regular closed axis, all lines closed ($\iota$ rational, simplest
   case lines closing after one toroidal turn or after $M$ turns), $B_0$ varying along the axis. Derive order by
   order (symbolic, SymPy) and decide at which order the system becomes overdetermined, or find that it stays
   underdetermined. Start from C1's coordinates (item 10) and check its first-order result by code.
2. **Exact rank count for (W) at a closed-line seed** with a leaner implementation than C3's (modular arithmetic,
   sparse matrices, exploit the seed's symmetry by Fourier mode), at $N=12$ or beyond, until the gap is clean.
3. If both point to freedom: build a candidate (series or numerical solve) and test it. A cheap acceptance test
   from codex A04 (`git show codex:results/agent_reports/A04.tex`): on a quasisymmetric surface with closed lines,
   all moments $\oint B^{2m}\,d\theta$ along the lines of a surface are equal.

## Definition caveat
Such a field satisfies the triple-product / symmetry-field definition, not the Boozer one that
`SEARCH_INSTRUCTIONS.md` takes as standard. The user has not yet said whether a (W)-only field counts. Pursue it
anyway, and state in every bulletin line which definition a result meets; tag a (W)-only candidate as `CLAIM`
with "(W) only", not `FOUND`. Closed lines with $B$ constant along them are isodynamic (C3), not an answer.

## Output
`swarm/L2/NOTES.md`: the order-by-order counts, the rank table, proofs in separate `.md` files, scripts. Use
`git show codex:<path>` to read the codex branch; do not check it out.
