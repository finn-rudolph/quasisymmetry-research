# P2 (second instance): what the truncated near-axis tower can and cannot decide

Continues `near_axis.md`. Everything here is numerical (rank counts with clean gaps, least-squares residuals)
unless marked otherwise. Code: `cok.py`, `cok2.py`, `p5ax.py`, `bif.py`, `bif2.py`, `bif3.py`, `obs5.py`, `obs6.py`.

## 1. Measured overdetermination, axis among the unknowns

Seed: a generic axisymmetric solution of P_N (not up-down symmetric, p'(0) = 0.3, iota0 = 0.158), residual
1e-15 for N = 2..6. (The "stall at 1e-2" of the axisymmetric P_5 solve in `linax.py` came from freezing
B_1, p'(0), I_2, B_2c, B_2s simultaneously; with only the scale G_0 and p'(0) frozen P_5 and P_6 converge in
6-8 iterations, `p5ax.py`.)

Linearisation at toroidal mode n (n = 2, 3), unknowns = mode-n parts of x_0..x_N and beta_0..beta_{N-1}.
"QS cokernel" = rank gained when mode-n perturbations of the B_k(theta) are also allowed, i.e. the number of
independent equations that quasisymmetry cannot satisfy by moving the geometry.

    P_N   QS order   mode-n unknowns   rank   kernel (complex)   QS cokernel (complex)   dim of axisym. family
    P_2   1          42                36     3                  0                       -
    P_3   2          72                68     2                  0                       -
    P_4   3          110               108    1                  1                       21
    P_5   4          156               154    1                  4                       28
    P_6   5          210               208    1                  8                       31

(dimension of the axisymmetric family: tangent space of {R = 0} with G_0 and p'(0) frozen; it contains the
z-translation and whatever P_N leaves dangling at top order.) The kernel at P_4..P_6 is one dangling complex
function with zero axis part. The cokernel 1, 4, 8 is exactly the Garren-Boozer cumulative count -1, -4, -8
at orders 3, 4, 5, now measured with the axis shape free. This also checks the order-4 and order-5 equations of
`nae.py` beyond "axisymmetric solutions exist": a wrong equation would not reproduce the count, and without
quasisymmetry the linearised system is surjective at every order tested, as it must be.

## 2. Consequence for the minimum-residual experiments (count)

Beyond second order the free data are one function of phi (the axis family that survives B_20 = const) and the
constants. With nf toroidal modes per function (general class):

    third order  (P_4):  (2nf+1) + 21  unknowns   vs   2 (2nf+1) equations   -> overdetermined only for nf >= 10
    fourth order (P_5):  (2nf+1) + 28             vs   5 (2nf+1)             -> overdetermined for nf >= 4
    fifth order  (P_6):  (2nf+1) + 31             vs   9 (2nf+1)             -> overdetermined for nf >= 2

So the third-order residuals of the first instance (1.25e-6, 1.46e-6 -> 7.6e-7 at nf = 5, 7, 9, none
converged) are in the underdetermined range: they would be small whether or not exact third-order solutions
exist. They are not evidence for existence, and no run at nf <= 9 can be. The second-order residual, in
contrast, decays cleanly: 4.7e-7, 4.0e-9, 4.4e-11 at nf = 5, 7, 9 (`resume_c_N3_nf*.txt`).
The decision has to be made at fourth order, where a floor must show at nf >= 4 if there is one.

## 3. Bifurcation seeds at third order

An axisymmetric seed where the mode-n kernel acquires an axis component needs the rank to drop by one more
complex dimension: 2 complex = 4 real conditions on the 21 seed constants (confirmed: the derivative of the
Lyapunov-Schmidt reduced matrix along the seed manifold has rank exactly 4, `bif3.py`). By count such seeds
could exist (codimension 4). Three searches from the generic seed (`bif.py`, `bif2.py`, `bif3.py`) did not find
one with O(1) constants: all drift to degenerate seeds (iota0 -> 0.005, coefficients 1e2 and growing, kernel
vector concentrated in x_4 with zero axis part). One starting point only; not a proof that none exists.
The same count at fourth and fifth order: 10 and 18 real conditions against 28 and 31 constants, so linear
bifurcation is not excluded by counting before QS order 6 or 7.
