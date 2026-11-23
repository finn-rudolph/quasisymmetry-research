Last updated 2026-11-22 21:01 by X41 (Codex)

# Simultaneous lifting of the 806 parameter sign orbits

The four original-forward core equations admit a much smaller point-location
calculation than a new elimination: lift their already verified finite-field
RUR by Newton iteration, transporting its primitive polynomial at every step.
This computes exact congruences for all1,612 points simultaneously. It does not
assume that this local p-adic subset exhausts the characteristic-zero locus or
is defined over Q.

## Even coordinates and Newton transport

Use t=g^2, X=a2/g, Y=a3/g, H=h/g. Each rational core polynomial has a fixed total
sign parity in(a2,a3,h,g). Divide only its common factor g^parity and replace
each remaining g^(2j) by t^j. The four resulting polynomials have coordinates
(t,X,Y,H). Their source parities are(1,0,0,0). All rational denominators are
prime-to65521 units, and t is a unit on the initial RUR.

Suppose a monic P(t) and coordinate polynomials X,Y,H solve these equations
modulo p^k. Work modulo p^(2k), with coefficients in the finite algebra
A=(Z/p^(2k))[t]/P. The four-coordinate Jacobian is a unit: on the initial source
zero its determinant is -t*J(t)/2, where g*J(t) was the independently verified
odd-coordinate determinant. Solve the Newton equation

    Jacobian * delta = -source_residual,

and verify it directly. Every entry of delta is divisible by p^k. Write its
entries as(delta_t,delta_X,delta_Y,delta_H). Set, reducing correction terms
modulo the OLD P,

    Pnew = P - rem(delta_t*P'),
    Xnew = X + rem(delta_X-delta_t*X'),
    Ynew = Y + rem(delta_Y-delta_t*Y'),
    Hnew = H + rem(delta_H-delta_t*H').

The isomorphism sends the new primitive coordinate to t+delta_t in the old
algebra. Taylor expansion modulo p^(2k) proves these formulas; products of two
corrections vanish. In particular Pnew stays monic of degree806. The new
coordinate formulas correct both the point and its parametrization by t.

The implementation then directly evaluates ALL four full source polynomials
modulo Pnew,p^(2k), requiring zero remainders. It also recomputes the Jacobian
at the NEW coordinates/modulus and Newton-refreshes its determinant inverse
there. Reusing the old inverse without this step would leave only p^k accuracy.
The updated inverse identity is explicitly checked. The mathematical argument
was independently audited in `moving_modulus_audit.md`.

## Completed exact congruences

`rur_newton.py` has completed all doublings through65521^128, i.e.2,048-bit
modulus, with every source and inverse check passing. Checkpoints are
`runs/rur_newton_p65521_k<precision>.json.gz`, for precisions2,4,8,16,32,64,128.
The k2 run took1.2s/38MB. Continuing k2->k64 took63.7s/117MB; k64->k128 took
68.6s/149MB. These are finite-algebra arithmetic runs, separate from the still
active main rational-function Groebner computation.

Independent Singular replay over Z/(65521^2) passed for k2 in33.4s/29MB:
monicity, every reduction to the original mod-p RUR, literal source parity
conversion, and all four source equations. A planted error of65521 is rejected,
so the check uses the full p^2 precision. Files `check_rur_newton.py` and
`runs/check_rur_newton_p65521_k2.*`. Higher checkpoints have direct checks by the
primary engine and are not presented as separately replayed by Singular.

Checkpoint serialization supports bounded gzip shards and hash-verified
restoration. A deliberate4.3MB synthetic payload round-tripped through four
files, each under852KB; the disposable files were removed and the short check
log is retained as `runs/rur_checkpoint_smoke.txt`.

## Rational reconstruction and the next full-length run

`rur_reconstruct.py` compares bounded coefficientwise rational reconstructions
at successive precisions. At k32/k64, only the trivial monic leading coefficient
of P is stable; no coordinate coefficient is stable. This is only a bounded
height observation. It does not disprove a rational representation: coefficient
heights may be much larger, or the chosen p-adic subset may not be Q-defined.

Comparison at k64/k128 likewise has only the trivial monic coefficient stable.
The new postprocessor `rur_derivative_reconstruct.py` also tests numerators
P'*X,P'*Y,P'*H modulo P, using denominator P'. This can avoid the much larger
heights of polynomial graph coordinates; it gives no nontrivial stable
reconstruction at k64/k128 either. Both are bounded observations, not exclusions.
The postprocessor is separate from the frozen cluster driver and can read its
returned checkpoints.

The cluster request sigma11_rur_newton continues from the committed k64
checkpoint to k1024 with1core,16GB,12hours, retaining every completed doubling.
It then compares reconstruction at k512/k1024. Full commands, output manifests
and interpretation are in `cluster/README.md`; the driver is
`cluster/run_rur_lift.sh`. Any complete reconstructed rational representation
still needs exact Q source substitution and independent-prime checks. Stable
coefficients alone will not be called a certificate.

This route locates a finite constructed subfamily. Full low-normal necessity,
the other guard strata, the total characteristic-zero degree and the real
elliptic subset remain separate questions.
