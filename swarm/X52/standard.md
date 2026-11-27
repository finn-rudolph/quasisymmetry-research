Last updated 2026-11-27 14:30 by X52

# Standard results used in the crossing argument

## Linear algebra and schemes

| Step | Standard reference | What the jet argument must supply |
|---|---|---|
| Linear equations by a row quotient, and duality with the left nullspace | Strang, *Introduction to Linear Algebra*, 6th ed., §3.5, p. 120 ff., the four fundamental subspaces. [Author's excerpt and contents](https://math.mit.edu/~gs/linearalgebra/ila6/Introduction%20to%20Linear%20Algebra%206th%20edition%20and%20A%20%3D%20CR_04.pdf) | The rows are $\Phi_6$ and the odd Jacobian. The displacement $v$ is fixed by the 3-jet, and high-coordinate changes of $M$ are absorbed in $\operatorname{im} C$. This is the substance of 75e0c575 and its wall extensions. |
| Block diagonalization, elimination with an invertible corner and rank additivity | Puntanen and Styan, in Zhang, ed., *The Schur Complement and Its Applications* (2005), §0.9, p. 14, equations (0.9.1)–(0.9.2), Aitken and Guttman. [Publisher chapter](https://link.springer.com/chapter/10.1007/0-387-24273-2_1) | An odd nuisance pivot gives $S$. A 13-column even pivot gives the residual column of the wall. The vanishing order of that column is a jet identity. |
| Cramer's rule and the cofactor formula for the inverse | Mattuck, *18.02 Supplementary Notes*, “Matrices and Linear Algebra,” §§2–3, pp. 6–8, formulas (14), (18)–(19). [Author's notes](https://math.mit.edu/documents/suppnotes/suppnotes02/m.pdf) | The inputs to ordinary Cramer are the two-by-two $S$ and the explicit combinations $L F$, on the invertible chart. The equality $S v=L F$ itself uses re-centring, even fibre independence and the high-row projection. Its pointwise version covers degenerate ranks. |
| Rank strata and finite locally free cokernel on a constant-rank chart over a reduced base | Stacks, Lemmas [07ZA](https://stacks.math.columbia.edu/tag/07ZA) and [07ZD](https://stacks.math.columbia.edu/tag/07ZD) on Fitting ideals. | The minor sizes are those for $A,C,C_8$, or the smaller block in a chosen chart. Rank conditions found by sampling remain observations on the sampled loci. |
| Radical containment and elimination of closed-point support | Stacks, Theorem [00FV](https://stacks.math.columbia.edu/tag/00FV), Hilbert Nullstellensatz, also after inverting $hgs$. | 2755f7f2 supplies the pointwise inclusion $V(F_1,\ldots,F_4)\subset E_T$. On a rank-$r$ chart one can use the $(r+1)$-minors of the augmented matrix. The $27$-minors give a necessary condition globally when $\operatorname{rank}C\le26$, and the converse uses rank 26. |
| Tangent space and the derivative of a morphism | Stacks, Definition [0B28, §33.16.3](https://stacks.math.columbia.edu/tag/0B28) and Lemma 33.16.6 of that section. | The relevant tangent space is that of the full stage scheme before imposing parity. The odd projection at a fixed point retains the two odd second-jet entries. The projection from the stage-9 row quotient to the stage-8 one applies because the new columns vanish on the old rows. |

## Prolongation and the field application

- Translation of truncated Taylor coefficients is the translation case of the jet prolongation formula in Olver,
  *Applications of Lie Groups to Differential Equations*, 2nd ed., Theorem 2.36, p. 110. Applied to this problem it
  requires a covariant residual of the correct differential order, the appropriate axis-type normalization, and
  one additional coefficient of each retained row. In vacuum these are M40, M63 and M66's inputs. The Cartesian
  pressure application uses the pressure row $Q$ and the pressure flux equation in the filtration.
  [Olver, publisher edition](https://link.springer.com/book/10.1007/978-1-4612-4350-2)

- Frenet–Serret transport is standard, for example Birkhoff and Rota, *Ordinary Differential Equations*, Ch. 6,
  §5, Example 3, p. 159. The jet-specific calculation is $v_P+v_u=gs$, the separate entries with the 3-jet
  coefficient $q$, and their pressure versions with $q_v$. The supply of the $z$-free rows by high stream
  columns also comes from the witness or pressure equations. The latter needs the corrected compatibility
  residual of M19. [Textbook chapter](https://math.mit.edu/classes/18.101/fa07/pub/br-ch6.pdf) · [M40, Lemma 1](../M40/theorem.md) · [M19, Lemmas 1–2](../M19/theorem.md) · [Pressure calculation](../../knowledge/graph/6770bf8b.md)

- The real field implications use the crossing and Hessian formulas, the $q=2\,\mathrm{nr2}$ dictionary on
  the face, and the rigidity argument once the proved finite targets force the vanishing low line data.
  The standard analytic step in Lemma F is uniqueness of the Taylor expansion for an analytic function at
  the base point, as in Krantz and Parks, *A Primer of Real Analytic Functions*, 2nd ed., §1.2,
  Corollary 1.2.7, p. 14 (pinpoint unverified in the publisher preview).
  M27 supplies the finite starting data and the induction making every coefficient vanish.
  Projection to a set of real parameter values only uses existence of the real field jet.
  [Krantz and Parks, Chapter 1](https://link.springer.com/chapter/10.1007/978-0-8176-8134-0_1) · [M27, §2](../M27/theorem.md) · [Container theorem, §§1–2 and SR1–SR2](../../rounds/R10/container_theorem.md)

## Dimension and genericity

- A smooth local complete intersection with independent differentials has the codimension given by those equations.
  In relative coordinates a full-rank Jacobian in the vertical directions gives a standard smooth presentation and
  a locally open map to the parameters. Use Stacks [00T6](https://stacks.math.columbia.edu/tag/00T6),
  [00T7](https://stacks.math.columbia.edu/tag/00T7) and [056G](https://stacks.math.columbia.edu/tag/056G).
  For an actual component and its image use the fibre-dimension formula [0B2L](https://stacks.math.columbia.edu/tag/0B2L)
  and generic fibre dimension [05F7](https://stacks.math.columbia.edu/tag/05F7). The Krull generator bound
  [0BBZ](https://stacks.math.columbia.edu/tag/0BBZ) bounds height above when zeros exist.
  X46's count requires dimension or transversality evidence **at zeros** for the column $Sv$. M100's
  sampled Jacobian ranks give a way to price the problem. To apply the criterion to an actual component,
  its equations, guards, and the vertical rank on it must be identified. The parity and high-column counts
  are obtained from the actual witness and pressure symbols. [X46 review](../X46/REVIEW.md) · [M100 review](../M100/REVIEW.md)

- A full-rank coefficient matrix at a point over a finite field certifies a nonzero minor there. Lifting that
  minor gives a generic lower bound on rank when the polynomial presentation is defined at the prime and the
  point lies in the domain under consideration. The existence of a generic point of a particular solution
  component on which the minor remains nonzero is a separate assertion. In particular a full ambient
  Jacobian at a point outside the variety does not certify the dimension of the variety. This is the
  distinction between the stage threshold as a planning count and the exact generic-validity result.
  [Stacks, rank via minors and Fitting ideals](https://stacks.math.columbia.edu/tag/07ZA) · [fc3ae9bc](../../knowledge/graph/fc3ae9bc.md)

## Estimates and lifts

- The wall limit of a left kernel in 0d44ccda is the continuity of the incidence relations for subspaces.
  Real Grassmannians are compact via the quotient by the product of orthogonal groups. See Edelman,
  Arias and Smith, *The Geometry of Algorithms with Orthogonality Constraints*, §2.3.2, p. 314.
  For the singular value estimates use Horn and Johnson, *Topics in Matrix Analysis* (1991),
  Theorems 3.1.2, pp. 148–149, and 3.3.16(c), p. 178. The Schur-complement proof uses the
  variational bound for the smallest singular value under uniformly invertible left and right factors.
  What needs proof here is the order-two corrected column, the existence of the rank-13 pivot and its
  regularity at the limit, and the U35 footprint. [Edelman, Arias and Smith](https://epubs.siam.org/doi/10.1137/S0895479895290954) · [Horn and Johnson, table of contents](https://assets.cambridge.org/97805214/67131/toc/9780521467131_toc.pdf) · [M94, verdicts 4–6](../M94/REVIEW.md) · [13108f34](../../knowledge/graph/13108f34.md)

- For a lift from a simple residue zero, the standard result is Hensel's lemma in the form of Stacks
  [04GG](https://stacks.math.columbia.edu/tag/04GG), items (2) and (8), the latter for an étale neighbourhood.
  An invertible square Jacobian gives an étale presentation, as in Stacks [00U0](https://stacks.math.columbia.edu/tag/00U0).
  A system with additional equations
  needs them checked on the lifted section. A solution over the completion of a henselian Noetherian
  local G-ring can be approximated to any prescribed finite $\mathfrak m$-adic order for a **finite
  polynomial system** by Stacks Theorem [07QY](https://stacks.math.columbia.edu/tag/07QY), Artin approximation.
  These results belong to boundary or lifting arguments where their ring, finite presentation, and unit-minor
  hypotheses are verified. The infinitesimal re-centring above uses the finite Taylor identities, while the
  shear calculation uses (4)–(6) in a chosen chart. Formal compatibility through all PDE stages as a convergent
  field would require its own analytic argument. [X50, review](../X50/REVIEW.md)

