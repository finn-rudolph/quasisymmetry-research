# X13 notes

Status: active, exact polynomial engine built; a restricted mod-p exclusion
found, characteristic-zero and scope checks pending.

Read protocol, search brief, mission, round-3 report/referee sections M16,
X3, X7, X10, M18, X12, and the exact assembly and reduction proofs.
All writes are confined to X13; Python runs via swarm/sw run X13.

## Plan and reasoning

The full problem remains open. Use the vacuum witness system and the
correct affine cutoff h=6 at stages 9 and 10. The stage-2 normal form has
B0=e_z, u0=(a,0,1), H13=1 after spatial dilation, and free
(a,H11,H12,H23,s,t,w), with a nonzero and real s^2+t^2 nonzero.
M18's complex transfer discriminant must be tracked: finite-field rank
losses on its zero locus are not evidence against real rigidity.

First build a reproducible exact elimination engine with polynomial
equations and constant-pivot linear substitutions, starting with fixed
rational stage-2 data. This provides a tractable subcase if the general
seven-parameter model grows too large. Validate equations against both
certified stage-9 centers and retain all compatibility equations.
Do not infer characteristic-zero emptiness from unit ideals mod p alone.

## Round 1

`model.py` imports X12's exact rational bilinear assembly. At each level it
row-reduces the constant symbol augmented by the identity, parametrizes its
kernel, and substitutes only variables having a nonzero constant linear
coefficient. Thus this reduction loses no algebraic component. Arbitrary
nonlinear equations are retained, including redundant syzygies.

Fixed second jet: (a,H11,H12,H23,s,t,w)=(1,0,0,0,1,0,0), H13=1.
Through stage 8: 10 equations in 15 active variables, degrees <=8. Direct
msolve mod 32003 on stage 8 timed out at 90 seconds (no conclusion).

Restricted third-jet slice `line3`: free k3v0,k3v7, other six stage-3
symbol coordinates zero. These are raw coefficients, not arbitrary
abstract constraints: k3v0=[y^3]chi, k3v7=[y^2]u_z; the six fixed
coefficients are [y^2 z]chi, [y^2]u_x, [x^2]u_y, [xy]u_y,
[y^2]u_y, [xy]u_z. On this slice W=B0.(grad F x grad G)=-12 k3v0.
Stage 10 reduces to 63 equations in 11 active variables. Saturating by W,
msolve gives the unit ideal over F_32003 in 0.1 seconds (EXACT MOD P;
no real/rational inference yet). `runs/solve_line3.txt`.
Singular over Q at stage 9 timed out after 120 seconds; stage 10 Q is
running with the same cap. No claim of a stage-9 extension in this slice.

Next: finish Q test, independent equation/reduction audits, additional
primes, and broader slices/full fixed-second-jet model if tractable.
