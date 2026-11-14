# L5: the chart (p, B², |∇p|²)

Lead 5 of the orchestrator's list (13 Nov); `reports/quasisymmetry.tex`, Section `sec:leads2`, item
"The chart". Aim: construct a non-symmetric solution, or prove the open class empty. Protocol: `swarm/README.md`.

## Why this lead
- C6's first lemma (`swarm/C6/lemma2_branchA.md`, `lemma3_branchB.md`, NOTES; refereed by P1): if
  $\mathbf u\cdot\nabla|\nabla p|=0$ then $\mathbf u$ is Killing (up to a flux-function factor). So a non-symmetric
  quasisymmetric equilibrium on tori has $p$, $B^2$, $|\nabla p|^2$ independent on an open set, and they can serve
  as coordinates there.
- In this chart the symmetric solutions do not exist, so a jet search needs no deflation and cannot slide back
  to a symmetric solution, and the flatness equations have no gauge freedom left (unlike the normal form
  $(p,s,t)$ of `swarm/C6/normal_form.md`, where $s$ and $t$ carry relabelling freedom).
- Target: the main open case of `sec:swarmopen`, class (b): a non-symmetric solution far from every generic
  symmetric one has all its 8-jets rank-deficient; the counts suggest a square hidden condition
  $O_2(J)\,\partial_s(E,F)=0$ (P1 NOTES R25), so the class is $\det O_2=0$ everywhere. $O_2$ was never extracted.

## Plan
1. **Set up the system in the chart** $x=(p,\,b=B^2,\,e=|\nabla p|^2)$. Unknowns: the inverse metric
   $g^{ij}=\nabla x^i\cdot\nabla x^j$ (with $g^{pp}=e$ known), the components of $\mathbf B$ and $\mathbf u$ in the
   chart (note $\mathbf u\cdot\nabla p=\mathbf u\cdot\nabla b=0$, so $\mathbf u$ points along $\partial_e$; $\mathbf B
   \cdot\nabla p=0$), the profiles $C(p)$, $D(p)$. Equations: flatness (Riemann tensor of $g$ zero), $|\mathbf B|^2=b$,
   force balance, $[\mathbf u,\mathbf B]=0$, $\mathbf B\times\mathbf u=\nabla p$, $\mathbf u\cdot\mathbf B=C$,
   divergence-free. Derive it by hand and verify symbolically (SymPy), including on a known solution written in
   a chart where possible (a symmetric one does NOT fit; use a check of the equations' derivation instead, e.g.
   by mapping back to the normal form of C6/P1, whose metric was checked to 50 digits).
2. **Formal analysis**: jet counts / prolongation at a generic point, exact mod $p$ (P1's style: `swarm/P1/`).
   Either the system is formally compatible with non-empty solution jets (then: search for solutions, without
   deflation), or a compatibility condition forces a contradiction (then: a nonexistence statement for this
   class, with its hypotheses: $\nabla p\ne0$, $C$, regularity).
3. **Link to class (b)**: express $O_2$ or the rank deficiency in the chart; does $\det O_2=0$ become a tractable
   equation there?
4. Jet search for actual solutions (numerical LM on jets, then exact check) if step 2 leaves freedom.

## Output
`swarm/L5/NOTES.md`, the derivation in `swarm/L5/chart_system.md`, scripts. The zero-parallel-current class
($C=D=0$, $\mathbf J\cdot\mathbf B=0$) is not pursued by the user's decision; if the chart system splits into that
branch and others, state it and follow the others.
