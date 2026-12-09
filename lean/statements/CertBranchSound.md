# Soundness of polynomial branch certificates

**Exact source.** M152/1, “Steps”, “What the checker does not check” and “Negative controls”,
in [FORMAT.md](../../swarm/M152/FORMAT.md), implemented by
[Checker.run_steps, split and unit](../../swarm/M152/check.py). M155/1 retains these algebraic
steps. The formalization concerns kinds 5 and 6 of the [certificate inventory](../../rounds/R19/formalization_plan/certificates.md).
The source of the real closing identity is [M148 Proposition 2, M152 certificate](../../swarm/M152/cert/static_M148_prop2.json).

## Branches and their meaning

Use the integer polynomials and their evaluation defined in [CertSound.md, Objects](CertSound.md).
A certificate starts with finitely many variables, a list of equations $E$ and a list of
polynomials $H$ required to be nonzero. A point of the branch over a field $K$ assigns values
to the variables, at which every member of $E$ vanishes and every member of $H$ is nonzero.
The certificate claims either that the branch has no point or that a specified polynomial $T$
in its original variables vanishes at every point. The claim is fixed before any split.

Each nonzero condition $h\ne0$ has its own fresh inverse symbol $i_h$. At a point it may be
assigned $1/h$. Its equation $h i_h-1=0$ is an available generator, alongside the equations
of the branch. Auxiliary coordinates are introduced in order. A polynomial used before an
introduction can refer only to coordinates already in scope. The two children of a split have
separate lists of assumptions. Equation and hypothesis references must name entries available
at that node. All supplied polynomials use increasing monomial codes with nonzero integer
coefficients, with the empty sum representing zero. This gives a unique form for checking a
zero hypothesis or a constant factor product.

Rational coefficients in an identity are cleared by a common positive integer denominator.
An equation or a nonzero condition can be represented by its integer numerator. A product
used as a unit is a nonzero integer coefficient times a product of positive powers of
identified nonzero polynomials of the current branch. This includes a monomial in variables
declared nonzero and the empty product $1$.

## Admitted steps

- **Linear combination.** Adjoin $r$ on checking $s r=\sum_j a_j e_j$ with stored multipliers,
  named equations and $s$ a positive integer.
- **Exact division.** Replace an equation $f$ by $q$ on checking $s f=Dq$ with $s>0$ and
  $D$ a unit product. Thus $q$ is the quotient by the stated divisor $D/s$.
- **Reduction.** Given equations $f,h$, replace $f$ by $r$ on checking $s f=q h+r$, with
  $s>0$ and stored quotient numerator $q$. Thus $f-r/s=(q/s)h$. The certificate may
  choose any such representative $r/s$ modulo $h$.
- **Keep.** Retain any specified list of current equations. Nonzero conditions persist.
- **Nonzero divisor.** Given $h\ne0$, check $s h=gq$ with $s>0$ and $q$ supplied. Adjoin
  $g\ne0$ with a fresh inverse.
- **Definition.** Introduce the next fresh coordinate $X$ and adjoin $D X-b=0$ for a unit
  product $D$ and an expression $b$ in the old coordinates.
- **Pivot.** From a specified equation $p$ check $s p=D x-b$, $s>0$, where $x$ is an existing
  coordinate other than an active inverse, and $D,b$ are independent of $x$. Remove $p$.
  For each remaining equation, nonzero polynomial and target $f$ of degree $d$ in $x$, take
  the polynomial $D^d f(x=b/D)$, using $d=0$ for zero. A changed nonzero polynomial of
  positive degree gets a fresh inverse. Previously assigned coordinates may still occur in
  the other equations. Common unit factors can subsequently be removed by exact division.
- **Normalization by dilation.** Assign integer weights $w_j$ to the coordinates. A polynomial
  is weighted homogeneous when its nonzero terms have the same weight $\sum_j w_j m_j$,
  where $m_j$ are the monomial exponents. Zero is homogeneous. Require homogeneity of the
  equations, nonzero polynomials, their inverse relations and the current target, if any.
  Specialize a nonzero coordinate $x$ of nonzero weight to $1$ in the equations, nonzero
  polynomials and target. The certificate identifies the hypothesis for $x$ and requires
  $x$ to be distinct from every active inverse. Rational weights in the source can first be cleared of denominators.
  This is a case reduction by rescaling over an algebraic closure. Vanishing of a homogeneous
  target descends to the original point. An identity expressed in the coordinates of the
  normalized slice, as in M148 Proposition 3, uses a homogeneous lift as its original target,
  or takes the normalized slice itself as the starting branch.
- **Zero/nonzero split.** For a nonzero polynomial $f$, check both the child with $f=0$
  adjoined and the child with $f\ne0$ and a fresh inverse. Each child starts from the parent.
- **Factor split.** For an equation $f$, check $s f=c\prod_j h_j^{e_j}$ with positive integer
  $s,e_j$, nonzero integer $c$, and a nonconstant product. Check exactly one child for each
  listed factor, with its equation $h_j=0$ adjoined. Factors need not be irreducible.
- **Unit and identity leaves.** Check $s=\sum_j a_j g_j$ for a unit leaf, or
  $s T'=\sum_j a_j g_j$ for an identity leaf, where $s>0$, the $g_j$ are named local
  generators, and the $a_j$ are supplied cofactors. Here $T'$ is the current form of the
  claimed target. A unit leaf can discharge either claim. An identity leaf requires a target.

The checker accepts a finite tree when every local check and every child check succeeds.
Computations of products include checks that their exponent sums fit the polynomial encoding.

## Statement

**QS.CertBranchSound.** If the branch checker accepts a certificate, then in every field of
characteristic zero, for every assignment to the variables, simultaneous vanishing of its
original equations and nonvanishing of its original hypotheses imply its original claim.
For a unit claim this is a contradiction. For an identity claim this is the vanishing of
the specified target at the given assignment. No values of auxiliary coordinates are assumed.

## Witnesses

1. The checker accepts the closing step of M152's smallest certificate. The two stored leading
   forms $T_3,T_5$ in M148 Proposition 2 are the input equations. The identity is
   $64t^2 T_5-384 T_3=-8m^5t^3cd(c+d)$. Its chart and the derivation of its leading forms
   are upstream inputs. Changing one integer cofactor in the packed identity causes rejection.
2. A branch with equation $x^2=0$ and hypothesis $x\ne0$ closes by exact division by $x$
   and a unit identity using $i_x$. Replacing the dividend by $x^2+1$ while retaining the
   quotient and the closing data causes rejection.
3. From $x^2y=0$, both factor branches certify $xy=0$. Omitting one child causes rejection,
   as does dropping its factor along with it while retaining the original equation.
4. In a split on $x$ with parent equation $x=0$, the nonzero child closes using its inverse
   generator. Trying to reuse that generator in the zero child causes rejection.
5. Small accepted trees exercise the substitution steps and a zero/nonzero split with an
   identity goal. A satisfiable identity branch has a point over the rationals with a nonzero
   hypothesis. Freshness, carry, scale and homogeneity controls check the restrictions used
   by those steps.
6. A second real witness is the complete factor split in the $W_0=0$ child of
   [M155 alternative 3, finite chart](../../swarm/M155/cert/alt3_finite.json). The starting
   equations are the split equation and the six other equations used by its two closing
   identities, at the point just before the split. Its nonzero hypotheses are $\delta$ and
   $X_0$. The two factors are $9X_0^2+1$ and $583X_0^2-5$. Each child keeps its named
   equations and uses the stored unit-ideal cofactors, including those for both inverse
   relations. The prefix of the JSON file supplies the input equations to this witness.
