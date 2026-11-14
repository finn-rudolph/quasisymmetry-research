# A safe affine-extension bound for the local tower

## Lemma (formal algebra, generic axis point)

Let k be a characteristic-zero field, or a field of characteristic p larger than all derivative orders used. Let f=(f_1,...,f_m) be formal series in s. Let F be a rational expression in f_i and their derivatives of orders at most R, with all denominators units at the chosen base jet. If h>R and each perturbation delta f_i belongs to s^h k[[s]], then

    F(f+delta f) = F(f) + D F(f)[delta f] mod s^{2(h-R)}.

Thus the coefficients of F through degree L are affine functions of the input coefficients of degrees >=h, with all lower coefficients held fixed, whenever 2(h-R)>L. This includes several such rational expressions with individual bounds R_i,L_i, provided the inequality holds for every i. Constants in the expressions are held fixed.

### Proof

Write y for the finite list of derivative series d^j f_i/ds^j, j<=R. Each increment delta y has s-order at least h-R. A polynomial in y expanded at y+delta y differs from its constant and linear parts by products of at least two increments, so its remainder has order at least 2(h-R). If Q(y) is a unit, Q(y+delta y)=Q(y)+dQ(delta y)+O(s^{2(h-R)}). Expanding the inverse by the geometric series gives

    Q(y+delta y)^-1 = Q(y)^-1 - Q(y)^-2 dQ(delta y)
                       + O(s^{2(h-R)}).

Multiplication by the numerator proves the claim for a rational expression. The inverse exists because delta y has positive order and does not change Q(0). Differentiation of the input increments does not lower order by more than j, also in the stated positive characteristics. This proves the lemma.

## Application and limits

At a generic point, M7's eliminated tower is rational in the input functions and their derivatives, provided sig(0), kap(0), sig'(0), j1 are nonzero. A safe derivative-order bound for Phi_n is the recorded loss K-v in `exact_tower.py`: for the general N=4 tower these are 2,5,7,10 for Phi_2,...,Phi_5. (Some losses are conservative.) The retained coefficient degree is L=v=K-R. Therefore h>max_n (K+R_n)/2 is sufficient; h=floor((K+10)/2)+1 works at N=4. For K=75, h=43 suffices.

This makes the block of input coefficients of degrees >=43 affine at K=75. Its exact coefficient matrix can be read from the modular Jacobian, and eliminated by field Gaussian elimination. It does **not** make the whole tower affine, nor does it show that the remaining equations in lower coefficients have a common zero. In particular, repeatedly solving an affine extension for arbitrary lower jets is not justified: its cokernel can impose new conditions on those lower jets.

This application is only stated at a generic axis point. Division by s at a curvature zero changes the valuation accounting; no curvature-zero bound is asserted here without tracking those losses separately.

For completeness, the derivative bound can be checked without relying solely on precision bookkeeping: X_1 depends on input derivatives through order1. If X_j has differential order<=2j-1, equation(b) gives T_n order<=2n-2; equation(a) and the mean radial equation give Pn_n order<=2n-1. The Jacobian equation has only Xt_b with b<=n-1 and therefore gives Pb_n order<=2n-1. Induction proves the bound for X_n, and Phi_n consequently has order<=2n-2. The more conservative bounds used above are therefore sufficient at every listed n.
