Last updated 2026-11-27 13:12 by X48

# X48 result

**I105 and I104 are closed at 65521 with CLAIM grade.** Both results use the rational model and valuation transfer in theorem.md. The zero-amplitude branch of I104 also uses the WALLPK unit 1adf35ab. The work covers the bounded-low stratum with $\bar\kappa_6=\bar W_2=0$ and the sole low pole $e_{5,1}$ with $hs\kappa_6$ units and $v(e_{5,1})\ge-v(g)$. Every local run and cluster request has ended.

## I105

- **Exact graph and derivative.** The residue cover is the Laurent graph $F$ and the two vertical sheets at $4h^2+1=0$, with $e_{3,3}=1/8$ or $3/8$. The graph and both sheets lift exactly. On $F$, after 23 constant normal pivots, the selected determinant factors as $A_1 A_2 R$ up to a unit. Both auxiliary factors divide the first-order numerators, giving the exact integral identity $Jn^*+RS_1=0$ on the full graph. The ideal of the divided maximal minors is a unit at 65521, so $R$ is the rank divisor. See [theorem.md](theorem.md).
- **Quadratic exclusions and exceptional loci.** Z2PLANE closed the selected-minor open at 65521 (4316 s and 51 GB). The two $R$-unit auxiliary walls were closed by quotient and finite-algebra tests. Divided minors give the regular augmented-rank exclusion on $R=0$. The common exact linear row and binary pencils close $K_1$ and the rank-25 pieces over $D=0=C_V$, including the finite exceptional free lines. The two vertical sheets are closed by transverse tests of order one and two. See [strata.md](strata.md), [a1.md](a1.md), [k0.md](k0.md) and [rank.md](rank.md).
- **Last 16 directions.** Exact K0QF (30723016 and 30723402) gave a projected quotient of unweighted length 98. Restoring $h$ gave length 196 with zero source normal forms. The full augmented matrix reduced it to a reduced length-16 locus at $h^2=-1$, four quartic residue orbits. The exact polynomial section $P(S)=Q(S,t)=0$ lifts every point to $g=0$ with simple roots. On the twice-normalized chart, solving 25 scaled jet coordinates and $c=e_{6,4}$ gives six remaining variables. The Jacobian from the original cubic coefficients has rank six on all four orbits, independently checked on the first by direct coefficient extraction. Hensel uniqueness forces $g=0$. See [rank.md](rank.md), [i105_K0Q_algebra.txt](i105_K0Q_algebra.txt), [i105_K0_boundary.txt](i105_K0_boundary.txt) and [i105_K0_cubic.txt](i105_K0_cubic.txt).

## I104

The exact third-link slopes satisfy $c_1(0)=uP_5(0)$, with $u$ nonzero only for row $(9,041)$ and $F_4$. The fifth row determines $\overline{P_5/g}$. If $\overline{g e_{5,1}}=0$, WALLPK excludes the resulting point. For nonzero amplitude, the $P_5$ pivot eliminates $e_{3,1}$ and the remaining eight equations give a unit on the whole unit-$hs\kappa_6$ torus at 65521 (exact msolve, 15.5 s, 0.57 GB). Singular gives the independent line unit, and $F_1$ excludes all 710 points of the verified EC9 line algebra. See [theorem.md](theorem.md) and [i104_f1234_plane_run.txt](i104_f1234_plane_run.txt).

## What failed

- The proposed whole-plane residue cover by $F$ alone fails at the two vertical sheets. The original graph coordinates also introduce avoidable coordinate pivots. The residue and graph replacements are exact.
- The nominal A1 projection has extra points. The original line gave 36 artefacts, and the sign-descended plane gave length 317 before adding the complete compatibility rows. The plain plane run exceeded 64 GB. The finite-algebra test on the revised projection closed the wall.
- The original finite-direction K0Q plane crashed locally. K0QF with a squarefree guard finished on the cluster. Its non-unit contains genuine quadratic directions as well as projection artefacts. Raising the order using the exact section resolved the genuine ones.
- The unprojected I104 line solve did not finish. The exact slope cancellation and $P_5$ pivot give the smaller subsystem used in the proof.

## What this says about the structure

The regular I105 obstruction is governed by the primitive tangent and the exact divided minors, so the auxiliary factors of one selected determinant do not control the rank. On the true rank drop, the divided-minor identity isolates a common linear row before taking the least valuation. Differentiating the cached quadratic column twice at a vanishing tangent produces the binary pencil without regenerating the Hessian. This method closed the shared $C_V$ curve in the I105 model and was posted to X49. These are exact reductions with the application grades given above.

The finite test isolates the higher-order directions at $h^2=-1$. The exact quartic section was found by lifting that residue pattern and verifying all compatible minors over $\mathbb Q$. The computation does not explain the appearance of its quartic coefficients from a symmetry of the original equations. Also $W_3$ is identically zero on $F$, so it does not distinguish the second-order exceptional directions. These are observations from the exact identities and one-prime calculations.

## Next steps

- Referee the residue cover, divided-minor common-row argument and twice-normalized uniqueness proof. With the cached rational rows and exact finite bases, reproduce the final compatibility and cubic checks locally on four cores in roughly ten minutes. The original Z2PLANE reproduction, if requested, takes about 72 minutes on 16 cores with 51 GB measured peak.
- After referee review, incorporate the two valuation classes into the M93 lift using X45's chart transfer and WALLPK evidence. This is a proof-integration check using the existing facts and should take under an hour, with no new plane run required for that step.
