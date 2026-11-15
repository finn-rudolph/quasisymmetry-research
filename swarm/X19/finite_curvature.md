# Finite higher-contact tests at the original k=1 exception

Evidence: exact rational finite-dimensional linear algebra. These are
limited negative tests, not convergence, existence, or rigidity results.

Let J=DE_L(s), H=D²E_L(s), TN=T_sN_L and e1,e2,e3 be X17's three
normalized rotational modes. Let

    M=im J+sum_i H(e_i,TN).

The six pure quadratic columns form an independent quotient modulo M.
`directional.py` reconstructs all equations independently from X12's
factorial assembly and verifies the background, modes and rational
linear solves without numerical tolerances.

For the logarithmic mode e=e3, the script finds a symmetric tangent t
with delta u=partial_z and H(e,t) in im J. Its low potential is
-phi/rho. This is helical pitch. The kernel of the logarithmic mixed
map with delta u=0 has dimension3 at L11 and lies entirely in the
common kernel of all three mixed maps; the extra tangential direction
therefore cannot be a new fixed-K axisymmetric profile at this stage.

For the elementary P2 mode e=(23/120)e1+e2, the script instead chooses
a tangent t with delta u=0, in ker(H(e,.) mod im J) but outside the
common mixed kernel. Its exact vector is retained in the saved output.
This is a genuinely additional infinitesimal axisymmetric profile at
the finite stage. No all-order family is inferred from its low jet.

Write a symmetric background curve and its putative continued mode as

    s(h)=s+h t+h² s2+...,
    e(h)=e+h e_first+h² e_second+... .

The script solves exactly

    J s2=-H(t,t)/2,       delta u(s2)=0,
    J e_first=-H(t,e).

The next mode equation would have forcing

    R=H(t,e_first)+H(s2,e).

At pitch L11/L12 and P2 L11, R belongs to the enlarged space M; its
coordinates on all six pure quadratic quotient columns are zero.
The saved vectors verify every displayed linear solve. Results:

    runs/pitch_curvature_L11.json
    runs/pitch_curvature_L12.json
    runs/p2_curvature_L11.json

The fact R lies in M only says this particular projection gives no new
obstruction. M includes mixed terms with ALL THREE modes. The actual
allowed corrections in a particular continuation can span a smaller
space. Therefore these calculations do NOT prove that e_second exists,
that a mode-preserving symmetric family exists, or that any nonlinear
nonsymmetric branch exists. They also cannot rule out such a branch.

Reproduction from the repository root:

    SW_TIMEOUT=900 swarm/sw run X19 swarm/X19/directional.py --level 11 --pitch-curvature
    SW_TIMEOUT=900 swarm/sw run X19 swarm/X19/directional.py --level 12 --pitch-curvature
    SW_TIMEOUT=900 swarm/sw run X19 swarm/X19/directional.py --level 11 --pitch-curvature --p2

As always, redirect long-run output into X19/runs and poll to completion.
The three recorded runs ended normally. A separate restricted analytic
calculation in `screw_log.md` excludes a homogeneous second-order pitch
ansatz. Its assumptions are narrower than the finite test here; there
is no conflict between the two outcomes.
