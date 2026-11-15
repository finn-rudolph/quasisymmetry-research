# Pressure translation seed: a new second-incidence curvature obstruction

Evidence: **exact Q finite-dimensional linear algebra**, independently audited
at primes 32003 and 32009. All displayed rank equalities were recomputed by
direct rational elimination; modular ranks are not used as characteristic-zero
upper bounds. Nonlinear rigidity still requires the separate incidence-family
geometry. All runs ended normally.

At X20's Gaussian translation seed with mu=1, use s=1-Im w(x+i y),
I=1+s, and T=-y partial_x+x partial_y. Introduce the screw parameter h and

    K_h=e_z+h(-y,x,0), ell=|K_h|²=1+h²(x²+y²),
    psi_h=s-h z T(s)+h²[f2+(z²/2)T²(s)]+O(h³),
    I_h(psi)=1+psi,
    P_h(psi)=(1+2h)(1-I_h(psi)²)/2,
    B_h=(K_h cross grad psi_h+I_h(psi_h) K_h)/ell.

The scalar f2(x,y) is the analytic Poisson solution with zero Cauchy data
f2(x,0)=partial_y f2(x,0)=0 and

    Delta_xy f2=-T²(s)+2(x partial_x+y partial_y)s
                    +(x²+y²)(1+s).

This is the second coefficient of the helical Grad-Shafranov equation.
The associated one-system profile functions are

    C(p,h)=-1-2h+2p, D(p,h)=1.

The prescribed Cauchy problem is noncharacteristic and admits an analytic
solution locally. In the finite calculation its Taylor coefficients are
computed by direct Poisson recurrence, over Q and over both finite fields.
The first two coefficients of the full packed background are t and s2:
X(h)=X0+h t+h² s2+O(h³).

`pressure_screw_curvature.py` independently substitutes this background into
EVERY cleared polynomial equation and verifies that its coefficients in h
of degrees 0,1,2 vanish. This check includes all Grad-Shafranov signs and the
profile substitutions; it is not merely a formal appeal to symmetry.

Next take J=DE(X0), H=D²E(X0), TN the zero-normalized-strain part of ker J,
and e the extra mode. Solve exactly over Q and each finite field

    J e1=-H(t,e).

The curvature column is obtained by direct polynomial substitution in six
coefficients: h degree at most two and epsilon degree at most one,

    R=[h² epsilon] E(X0+h t+h² s2+epsilon(e+h e1)).

Thus

    R=H(t,e1)+H(s2,e)+(1/2)D³E(t,t,e),

and ALL third-derivative terms are retained. The script separately checks
that the epsilon and h epsilon coefficients vanish. The pure column is
Q=H(e,e)/2, with e held in the same normalization throughout.

Direct exact-Q elimination and both modular runs give

| Matrix | Rank |
|---|---:|
| J | 1173 |
| [J,H(e,TN)] | 1195 |
| [J,H(e,TN),Q] | 1196 |
| [J,H(e,TN),Q,R] | 1197 |

The tangent dimension is 68. The second-incidence curvature is therefore
independent of the allowed mixed span and the pure quadratic column over Q
and at both tested primes. This resolves the earlier computation's overly large
mixed quotient for this particular analytic screw direction. It does not,
by itself, establish a whole-neighborhood exclusion: the matching persistent
incidence-family geometry remains necessary.

`pressure_screw_curvature_q.py` repeats the curve construction, all polynomial
substitutions, and all four rank calculations over Q. It then reduces the
ACTUAL rational kernel, mode, and first correction modulo each prime and
independently reconstructs the entire Jacobian, every mixed Hessian column,
and all six polynomial coefficients with the modular implementation. Every
entry matches at both primes. These are full-column identity audits, not only
agreements of projected ranks. The exact-Q run and both audits took 137 seconds.

Reproducer:

    SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run X22 swarm/X22/pressure_screw_curvature_q.py --level 11 --audit-primes 32003,32009
    SW_TIMEOUT=900 SW_MEM_GB=4 swarm/sw run X22 swarm/X22/pressure_screw_curvature.py --level 11 --primes 32003,32009

Saved outputs:

- `runs/pressure_screw_curvature_Q_L11.json`
- `runs/pressure_screw_curvature_Q_L11.txt`
- `runs/pressure_screw_curvature_L11.json`
- `runs/pressure_screw_curvature_L11.txt`
- `runs/pressure_screw_curvature_L11_p32003.npz`
- `runs/pressure_screw_curvature_L11_p32009.npz`

The compressed arrays retain t,s2,e,e1,R for independent checks. The script
uses only the X22 modular AD copy and read-only seed/layout imports. Each
prime run took under three seconds at the assigned 4 GB cap.
