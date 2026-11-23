Last updated 2026-11-22 21:52 by X41 (Codex), independent assistant

# Independent real resonance certificate

All five rational boxes in `runs/real_gamma_interval.json` pass independent
interval arithmetic using Python `Fraction`, without flint arithmetic or a
numerical root finder. The checker is `check_real_gamma.py`; its exact outcome
and source hashes are in `runs/check_real_gamma.json`, with the short log
`runs/check_real_gamma.txt`. It completed in 11.51 seconds at 34.6 MB.

These certificates prove **at least ten distinct real parameter pairs in the
constructed normalized stage-11 resonance locus, including four in the elliptic
region**. They do not give a complete real count or a complete classification
of the full resonance locus.

For each closed rational box X with centre c and positive radii rho, let C be
the saved rational approximate inverse. Its determinant is checked exactly
and is nonzero. The checker independently differentiates the four source
polynomials and bounds their Jacobian on X. Each weighted row sum of
`I-C*J(X)` is below 1, and each corresponding bound for
`abs(C*F(c)) + abs(I-C*J(X))*rho` is strictly below rho. In fact all maximum
contraction and self-map ratios are below `10^-36`.

Therefore `x -> x-C*F(x)` maps X into itself and is a contraction in the
rho-weighted maximum norm. Banach's theorem gives one fixed point in X.
Since C is invertible, it is a zero of F. The derivative bounds also imply
that the Jacobian is invertible at the zero. The proof uses rational endpoint
inequalities, not rounded residuals.

The source check independently inverts the weighted substitution
`A=a2/h^3, B=a3/h^5, r=g/h, z=h^-2` for the four selected rows. The first two
are scalar multiples of the actual original-forward F,G. The other two are
the old H rows from the previously independently replayed comparison
certificate. That certificate has new-H multiplier `h^2*g^2/960`, so their
vanishing implies the original-forward H rows vanish whenever h,g are nonzero.
The exact hashes of all these previously checked identities are verified.
Thus the points produce original normalized resonances via the certified
forward formulas.

Every box has z positive and avoids every original parameter guard factor;
the C-free determinant factor K also stays nonzero. For each box choose
`h=1/sqrt(z)` and `g=r*h`; the opposite signs give a second real pair.
The projected `(r,z)` boxes are pairwise disjoint, checked by exact rational
endpoint comparisons, so these ten parameter pairs are distinct. Two boxes
have `r*(r-4)>0` throughout; three have the opposite sign. Since
`g*(g-4h)=h^2*r*(r-4)`, exactly four of the ten certified pairs are elliptic.
This says nothing about additional real or elliptic pairs outside these boxes.
