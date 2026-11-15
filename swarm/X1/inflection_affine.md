# Affine high coefficients at a simple curvature zero

## Circuit lemma (proved)

Let a formal-series expression be built from input functions and fixed
constants using addition, multiplication, inversion of units, linear Fourier
maps, differentiation in s, and the linear regularization

    T(a)=(a-a(0))/s.

Assign loss0 to inputs/constants, the maximum input loss to addition,
multiplication, inverse and Fourier maps, and one additional loss to d/ds
and T. If the output has lossR and all input perturbations have valuation
at least h>R, then its first variation has valuation at least h-R and its
nonlinear remainder has valuation at least2(h-R). Denominator constants
remain unchanged and hence remain units.

Proof is structural induction. Products of two first variations have order
at least2(h-R); unit inverse follows by the geometric-series identity.
Differentiation or T lowers the remainder order by at most1, whereas raising
the loss by1 weakens the proposed bound by2, so the induction is preserved.
For T, the remainders in question have positive valuation and their constant
coefficient is zero. The same induction shows that an extracted constant
coefficient at a node of lossR cannot change when h>R. This proves the claim.

## Application to the regularized S4 inflection tower (proved)

Use sig'(0)=0, sig(0)!=0, nu(0)!=0, sig''(0)!=0 and j1!=0, with
kap=-sig' nu/sig^3. Here kap is signed curvature in M7's regular v-frame,
not the nonnegative norm of the curvature vector. Then A=1/nu and w=sig'/s
are units. Each division by s
in M7/X1 is implemented as T, and its numerator constant is separately
imposed as a point equation. The circuit's conservative losses are

    X1 X2 X3 X4 : 0,5,8,13,
    Phi2 Phi3 Phi4 Phi5 : 1,6,9,14.

For completeness: X1 has loss0 and the frame derivative raises loss by1.
Equation(b) gives T2,T3,T4 losses1,6,9; division by w and the regularizing T
give their nonmean normal components losses3,8,11. The even mean force
equations add at most two further losses, giving X2 loss5 and X4 loss13.
The Jacobian equation raises neither of those bounds. A final s derivative
in Phi_n yields the displayed Phi losses. All extracted point equations
have input loss at most13.

At Taylor degree K the retained Phi_n degrees are L_n=K-R_n. For K>=43,
hold constants and function coefficients below h=K-14 fixed. The inequality

    2(h-R_n)>K-R_n

holds for every n because K>28+R_n and max R_n=14. Hence every retained
Phi equation is affine in the remaining coefficients. Every point equation
is unchanged, since h>=29>13. The statement holds in characteristic zero
and the primes used here; all arithmetic denominators must be units.

This justifies sequential affine attempts beginning from a solved K42 jet.
Consistency still has to be checked at every step. Failure would exclude
only that fixed lower seed, not all lower data. No fixed-cache formula is
asserted for the inflection tower; its tail Jacobian can be evaluated by AD.

More generally, at any degree K>=15, the sufficient window is
h>max(14,(K+14)/2). Thus h=max(15,floor((K+14)/2)+1) suffices before K43;
there may then be too few active columns to solve an extension. This is
only an affine identity, with no automatic compatibility assertion.

`check_inflection_affinity.py` passed exact random finite-perturbation checks
at both primes65537 and786433: planar K19 (h17), K27 (h21), K43 (h29),
and general K75 (h61). In each case F(x+D delta)=F(x)+J D delta exactly
modulo p, and every point row and its tail Jacobian was unchanged/zero.
The log is `runs/check_inflection_affinity.txt`. These tests validate the
implementation against the proved identity; they are not an existence proof.
