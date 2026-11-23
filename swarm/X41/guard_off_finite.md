Last updated 2026-11-22 21:47 by X41 (Codex), structural assistant

# Exact finite-model exclusion away from the linear guard support

Evidence: exact rational resultants and finite-cover identities, exact finite-algebra arithmetic at p=65521, and the proof below. The new arithmetic chain awaits independent replay. Formal referee grading remains separate. The script's isolated modular diagnostic is not itself a characteristic-zero theorem.

Completed at this update: all four lines r=-16,-8,2,8. Every FULL original normalized stage-11 solution with nonzero offsets must satisfy L_r(A,z)=0, with L_r the actual line-specific support in `guard_generic_finiteness.md`. This conclusion retains all finite exceptional parameters. It does not classify the points on L_r=0.

## 1. Exact finite parameter branches

Let e!=0 be a possible original offset vector. All maximal minors of the exact necessary linear offset matrix M vanish. The source reductions in `guard_rank_elim.py` give necessary polynomials in A,B,z and necessary plane resultants R_i(A,z). Their common factor is q L_r^3. On L_r!=0, every exact quotient U_i=R_i/(q L_r^3) vanishes.

The verified factor product of U_0 splits the point into branches F_j(A,z)=0. `guard_off_support.py` and `guard_refine_norm.py` give, on each branch, two nonzero necessary univariate resultant bounds. Their gcd is still necessary. Remove powers of z and repeated factors and normalize to monic W_j(z). This is a set-theoretic reduction, which suffices for parameter and point exclusion. The two squarefree degrees at r=-16 are264 and428. The equations F_j,U_i, and the additional necessary U_i from `guard_refine_plane.py` are all retained; none is replaced merely by the W bound.

## 2. Finite A covers with every leading degeneration retained

Work over O=Z_(65521). Every monic W_j and every source coefficient used below is p-integral. Hence S=O[z]/W_j is finite free over O.

For a polynomial f_i(A,z), write d_i=deg_A f_i and l_i(z) for its leading A-coefficient. If these leading coefficients generate the unit ideal of S, then the quotient by all f_i is finite over S. Indeed, choose c_i in S with sum c_i*l_i=1 and put N=max d_i. The ideal then contains the monic polynomial

    sum_i c_i*A^(N-d_i)*f_i.

The driver first reduces every f_i coefficient modulo the exact rational W_j, recording the divisions. If the leading coefficients have a nonconstant common gcd with W_j over Q, it splits W_j into that gcd and the coprime complementary factor, and repeats on BOTH pieces. Thus degrees may correctly drop on a special parameter fibre. No leading-zero fibre is discarded. At r=-16 each original parameter branch needs one such linear-factor split.

On each resulting rational parameter piece the driver supplies an explicit modular Bezout combination of the leading coefficients and W equal to1. This lifts the leading-coefficient ideal to the unit ideal in S: its quotient is a finite O-module with zero reduction, hence zero by Nakayama. Therefore

    C_A=S[A]/(F_j, all retained U_i)

is finite over O on every piece.

## 3. Complete modular A/B elimination and finite B cover

The exact modular Euclidean calculation is over the ENTIRE algebra F_p[z]/W. Whenever a leading coefficient is a nonunit, the calculation records its gcd with W and splits into the two coprime factors. W is checked squarefree modulo p. Both children are treated. No irreducibility or rational-root assumption enters.

At r=-16,-8,8, the degree263/427 pieces split respectively into95+168 and95+332. The degree168 and332 parts and the separate degree1 leading-degeneration fibres have unit A ideals. On each degree95 part, the retained A equations give a monic linear gcd A-A0. At r=2 both squarefree parameter bounds have degree258; each splits4+254, with a unit A ideal on the degree254 part and a linear A graph on the degree4 part. Thus the reduction of C_A is explicitly identified, including every component.

Now impose the ORIGINAL necessary background polynomials in A,B,z from `guard_rank_elim.py`. On each surviving modular component, their leading B-coefficients have a recorded Bezout combination equal to1. Since C_A is finite over O, the quotient of C_A by the leading-coefficient ideal has zero reduction and is zero. Aligning B-degrees as in Section2 gives a monic B-polynomial in the necessary ideal. Therefore the quotient C_AB by these B equations is finite over O as well.

The modular Euclidean traces identify the full B quotient on each surviving component with B=B0. In particular C_AB/p C_AB is the explicitly recorded degree95 parameter algebra (degree4 at r=2); no A- or B-root is omitted.

## 4. All actual maximal minors exclude the residual algebra

Evaluate the full exact linear-module matrix M at A0,B0 modulo p. The driver computes its actual maximal minors, rather than using only the earlier selected subset. Repeated extended gcds of these minor values with W end at1 on every surviving degree95/4 component. Hence the finite O-algebra

    C=C_AB/(all maximal minors of M)

has zero reduction. Nakayama implies C=0. Every characteristic-zero nonzero-offset point with L_r!=0 would map to one of these finite algebras, so none exists.

This proof does not require compactifying the scalar offset: the finite background rank-drop algebra is already empty. The driver includes a later scalar/properness diagnostic for possible future branches, but no conclusion here depends on unexecuted or open scalar code.

## 5. Artifacts and scope

The rational norm source is `guard_refine_plane.py`, `guard_refine_norm.py` and their line-specific outputs. The finite-model driver is `guard_off_finite.py`; completed exact modular traces are `runs/guard_off_finite_<line>_p65521.json.gz` (possibly a bounded-chunk manifest) and the matching text log. Every rational parameter split, coefficient reduction, modular nonunit split, inverse, Euclidean normalization, leading-cover combination, actual matrix entry and minor-gcd witness is retained.

For r=-16 the finite-algebra pass took18.4 seconds and97MB. Its largest additional rational norm had degree1008 and took300 seconds, peak100MB; this norm is only an intermediate necessary bound. No elapsed-time or memory limit is used as a mathematical conclusion.
