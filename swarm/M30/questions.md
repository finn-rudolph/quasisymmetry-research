# M30, phase 1: what the test reader wants the guide to answer

Read for this note: `SEARCH_INSTRUCTIONS.md` ("the search brief"); `refs/stellarators.tex`, sections 6.3–6.5,
8.3–8.4, 9, 10.3.1, 10.5, 11.7, 12, 14; passages of eight other papers in `refs/`, at the lines the search brief
gives; nothing else of the project. (The session header showed me, unasked, the git status, with a branch name, five
commit subjects and six file names, and two lines of a memory index; not used.) My test after one reading: can I
retell the main argument in five minutes and name the open problem I would start on?

## A. Questions, by priority (not in order of exposition)

1. **The headline as one displayed statement.** What is now known: a rigidity or non-existence theorem, a
   counterexample, or a reduction to finitely many checks? Its scope: deformations of symmetric equilibria, or all
   solutions; analytic, smooth or formal; a germ at a point, a neighbourhood of the axis, or a solid torus;
   $\nabla p\neq0$ only, or also vacuum and force-free; conditions on $C$, $D$, $\iota$; the degenerate cases left
   out. Is the conclusion "$\mathbf u$ is Killing" or "$(\mathbf B,p)$ has a continuous Euclidean symmetry"? On a
   compact solid torus such a symmetry can only be a rotation: is the conclusion then simply "axisymmetric"?
2. **The architecture on one page, with a status on every step.** The chain from the system
   $\nabla\times\mathbf B=-\mathbf u-D\mathbf B$, $\nabla\cdot\mathbf B=0$, $\mathbf B\cdot\nabla p=0$ to the
   conclusion, in a few steps or one diagram. For each step its input, its output and one label:
   proved by hand; exact computer algebra (over $\mathbb Q$, modulo a prime, at a random point?); floating-point
   evidence; conjecture. Name the weakest link. The search brief calls the rigidity "evidence, not a proof" (9th
   order, numerical): what exactly has changed since?
3. **What a jet is here.** The Taylor polynomial of which fields ($\mathbf B$ and $p$; also $\mathbf u$, the
   profiles $C$, $D$?), based where (a generic point, a point of the axis, or the whole axis with coefficients
   depending on the toroidal angle), to which order, modulo which group (Euclidean motions, scalings, relabelling
   of $p$)? What do "the jet solves the system to order $k$" and "a Killing field leaves the jet invariant" mean?
   For the first few $k$: the number of unknown coefficients, of independent equations, of surviving parameters.
4. **The structure of the overdetermined system.** Five first-order equations for four unknowns; if I compute
   correctly, the divergence of the first gives $\nabla\cdot\mathbf u=0$, which is the two-term form: a sixth
   first-order equation. What is the full completion: symbol and characteristics, the compatibility conditions and
   the order at which each appears, whether prolongation stabilises, and the size of the solution space (how many
   functions of how many variables) for the Killing family, for each degenerate family, and for whatever remains?
5. **Each finite statement.** (i) What it says in plain words. (ii) Why it is finite: a rank, an ideal membership,
   a count at one order that propagates to all higher orders (by which theorem)? (iii) In which direction the
   computation is rigorous: a rank at a random point or modulo a prime bounds the generic rank only from below.
   (iv) The exceptional set where the generic statement can fail, and what is done there.
6. **From finite order to the torus.** How does one pass from $k$-jets to all orders; from first-order deformations
   to nearby solutions; from formal to smooth solutions (is analyticity assumed or proved? the equilibrium
   equations are not elliptic); from germs to a solid torus (each jet is invariant under some Killing field: why
   the same one everywhere)? What happens where genericity fails ($\mathbf B\cdot\nabla B=0$,
   $\nabla B\parallel\nabla p$, the axis)? Where are compactness, nestedness and periodicity used, if at all?
7. **Open ends with entry points.** Each open question with a precise statement, the reason the method stops
   there, and the smallest self-contained subproblem. I would look first for: a reason for rigidity that needs no
   machine; the algebraic geometry of the variety of solution jets (components, dimensions, singular locus,
   reducedness along the symmetric family); the degenerate branches as sources of counterexamples.
8. **Degenerate branches and the two exceptions.** Isodynamic ($B$ constant on surfaces);
   $\mathbf J\cdot\mathbf B=0$; $\nabla p=0$; $\mathbf B=0$ on the axis; rational $\iota$ or all lines closed: each
   covered, excluded by hypothesis, or open? What are the "one extra deformation, not periodic" of
   $\mathbf J\cdot\mathbf B=0$ seeds and the "many" deformations of isodynamic seeds concretely, and what exactly
   stops each from being an answer?
9. **The set-up.** Which of the five forms is the working one; one pointer (paper, equation) per equivalence, and
   where $\nabla p\neq0$ or irrational $\iota$ enters; weak (Rodríguez–Helander–Bhattacharjee) or strong
   (Burby–Kallinikos–MacKay) quasisymmetry, and whether it matters under force balance; one list of the identities
   valid for every quasisymmetric equilibrium. $C$ is given in Boozer terms; what is $D$? My computation (notation
   of 9 and 12.1, $\mu_0=1$): $D=(MG'+NI')/(\iota M-N)=d(MG+NI)/d\psi_h$ and $C=(MG+NI)\,dp/d\psi_h$, with
   $d\psi_h=(\iota M-N)\,d\psi$. Confirm or correct. Where do the integers $M$, $N$ go in a local formulation?
10. **Garren–Boozer and the literature.** The Garren–Boozer count in a few lines (what is counted at orders 1, 2,
    3; what is assumed; why "overdetermined" is not yet "inconsistent") and how the project's argument relates to
    it. Are the necessary conditions I can look up used, re-derived or superseded: the extra conditions of the
    quasisymmetric Grad–Shafranov equation and $\mathbf u\times\mathcal V_1\cdot\mathcal V_2=0$
    (Burby–Kallinikos–MacKay), $\operatorname{tr}S=\det S=0$ (Burby et al.)? How does rigidity sit with
    quasisymmetry to any precision at large aspect ratio (Landreman–Sengupta) and with the weakly non-axisymmetric
    expansion of Plunk and Helander (cited in 14)?
11. **Smaller things.** One worked example: a symmetric equilibrium in the working form with $\mathbf u$, $C$, $D$
    explicit, its jet at a point, and the lowest order at which a non-symmetric deformation dies. Negative results
    (ansatz classes, the 2026 exact equilibria, searches far from symmetry), one line and one reason each. Which
    discrete symmetries (stellarator symmetry, field periods) are hypotheses and which only simplify a computation.

## B. Known from the stellarator text: cite, do not explain

- Equilibrium with $p=p(\psi)$, Grad–Shafranov (8.3, 8.4); flux surfaces, labels, coordinates, $\iota$ (6.3–6.5,
  7.5); magnetic and Boozer coordinates with $I$, $G$, $K$, the Jacobian $(G+\iota I)/B^2$ and the equation for
  $K$ (9); magnetic differential equations, parallel current, rational surfaces (10.1–10.3); force-free and
  vacuum fields, the Euler table (11.4–11.7).
- Near-axis expansion only in Mercier's lowest-order vacuum form (10.5). The quasisymmetric expansion and its count
  get one sentence each (12.1.2, 14): not known.
- Quasisymmetry in Boozer coordinates, QA, QH, QP, the two-term form with $F=(NI+MG)/(\iota M-N)$ and its
  equivalence with the Boozer definition (12.1); omnigeneity (12.2); field periods (12.3); stellarator symmetry,
  the half-turn about the line $\phi=0$, $Z=0$ combined with $\mathbf B\to-\mathbf B$ (12.4). The physical
  motivation: cut it.
- From general training, a line each at most: Killing fields, Lie derivatives, jets and formal power series,
  Cauchy–Kovalevskaya, symbols, Gröbner bases. Of the formal theory of overdetermined systems (involutivity,
  Cartan–Kuranishi) I know only the statements: state the one used.

## C. Not in the text (define it, or give paper and equation), and form

The symmetry field $\mathbf u$ and its three conditions; the triple-product, parallel-current and one-system forms;
$C(p)$, $D(p)$; weak versus strong quasisymmetry; isodynamic equilibria; the Garren–Boozer count; Grad's conjecture
and the 2026 exact equilibria; the hidden symmetry of every equilibrium; every project word (seed, Killing defect,
finite statement, lane and script names).

Form: a notation table against the stellarator text (label $\psi$ or $p$, $\mu_0=1$, signs, normalisation of
$\mathbf u$); on every claim a label (Theorem, Computation, Evidence, Conjecture) and a source (paper or project);
project references resolved in the text; short enough to read once.
