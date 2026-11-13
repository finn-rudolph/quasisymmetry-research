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

## 4. Fourth and fifth order: a floor in resolved harmonics (numerical)

Start: the first instance's third-order near-solution (nfp 2, radial cos(2 phi) axis coefficient frozen at
eps = 0.05, stellarator-symmetric, all coefficients O(1), third-order residual 1.25e-6 at nf = 5), padded to
P_5 / P_6; G_0 and p'(0) = 0.143 frozen; scipy trust-region least squares with column scaling (`obs7.py`; the
SVD-LM loop of `nae.py` crawls on these problems, the truncated tower being a high-index DAE in phi with
singular values falling like n^-5, `kerdang.py`).

    order (problem)      nf   min residual                          rms per toroidal harmonic j = 0, 1, 2, ...
    3rd  (P_4)           5    <= 1.25e-6 (not converged, falling)    7e-9 4e-9 3e-8 2e-7 4e-7 8e-7 | 8e-7 2e-7 5e-9
    3rd  (P_4)           9    <= 7.6e-7  (not converged, creeping)
    4th  (P_5)           4    2.556e-4 (converged: 1.74e-3, 3.51e-4, 2.569e-4, 2.556e-4 per 40 evals)
                                                                     1e-6 4e-5 2e-4 1e-4 3e-5 | 3e-5 8e-6 1e-6
    4th  (P_5)           5    2.105e-4 (converged: same value after 30 and 60 evals)
                                                                     1e-6 3e-5 2e-4 7e-5 7e-5 3e-5 | 2e-5 2e-5 7e-6
    5th  (P_6)           3    6.7e-3 (7.13e-3, 6.93e-3, 6.70e-3 per 40 evals; still falling 3 % per segment)
    ("|" separates resolved harmonics j <= nf from unresolved ones; `resmodes2.py`.)

Reading:
- Fourth order: the minimum is the same at nf = 4 and 5 within 20 %, and it sits in the resolved harmonic
  j = 2 (toroidal mode 4), where the unknowns have full Fourier freedom and still cannot cancel it. Adding
  modes does not help. This is an obstruction of the overdetermined system (cokernel 4 functions), not
  truncation error. The constants stay where they were (iota0 0.253, etabar -0.73).
- Third order: the residual climbs towards the truncation edge and is as large outside the resolved band as
  inside, i.e. truncation error of an underdetermined problem; consistent with the count of section 2.
- Fifth order: 30 times larger again.
So the configuration that looked like evidence for existence satisfies quasisymmetry through second order
genuinely, through third order to the accuracy that the free constants allow at nf <= 9, and fails at fourth
order at the level 2e-4 (eps = 0.05). Local minimum of a least-squares problem on one branch, one amplitude:
a numerical claim, not a proof, and it does not exclude other branches.

Amplitude scaling of the fourth-order floor (added by the orchestrator on 13 Nov from the runs the second P2
instance left queued; `obs7_N5_nf4_f05.txt`, `obs7_N5_nf4_f2.txt`, `resmodes2.py`). The non-axisymmetric
coefficients of the converged nf = 4 point were scaled by f = 0.5 and f = 2 and the least squares restarted:

    eps (frozen axis mode)   min residual P_5, nf = 4            iota0     rms in harmonic j = 0, 1, 2, 3, 4
    0.025                    6.17e-5 (flat: 6.211 ... 6.169 over  0.2253    5e-7 5e-6 6e-5 2e-5 5e-6
                             240 evals, run complete)
    0.05                     2.556e-4 (converged)                 0.2532    1e-6 4e-5 2e-4 1e-4 3e-5
    0.1                      <= 1.017e-3 (240 evals, falling 2 %  0.3609    5e-5 3e-4 7e-4 5e-4 3e-4
                             per 40 evals)

The residual grows by 4.1 and 4.0 per doubling of eps: floor = 0.10 eps^2 over a factor 4 in amplitude, sitting
in harmonic j = 2 at all three amplitudes. iota0 = 0.216 + 14.6 eps^2 within 0.001, so the three points lie on
one smooth family, which extrapolates to iota0 = 0.216 at eps = 0. Both tests set in the notes
before the runs (stable from nf = 4 to 5; a power law in eps) are passed, with exponent 2, not the 4 guessed
there: the constants do not reach harmonic 2. Reading: along this family the fourth-order equations can be
satisfied to first order in the non-circularity of the axis and fail at second order. Still numerical, one family, nfp = 2;
the eps = 0.1 value is an upper bound.

Fifth order (P_6) did not converge in any run (all runs complete, 13 Nov 18:00): nf = 3 gives 9.7e-4, 4.0e-3,
8.3e-3 at eps = 0.025, 0.05, 0.1 after 320, 400, 320 evaluations, each still falling by 2 to 3 per cent per 40
evaluations, and nf = 4 at eps = 0.05 gives 2.0e-3 after 320 evaluations, half the nf = 3 value and falling by
4 per cent per 40 evaluations (`obs7_N6_nf3.txt`, `obs7_N6_nf3_f2.txt`, `obs7_N6_nf3_f05.txt`, `obs7_N6_nf4.txt`).
Neither converged in the iteration nor in resolution: no conclusion. nf = 7 at fourth order was not run.
