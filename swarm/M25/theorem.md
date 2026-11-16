# M25: the stellarator-symmetric vacuum problem as an ODE system on the symmetry line

Evidence levels. Sections 1-5 are exact: hand proofs where a proof is given, and polynomial identities over Q verified by the
scripts named (python-flint `fmpq_mpoly`; sympy for the two independent validations of Section 7). Section 6 collects what the
ODE system decides; everything there that rests on Groebner bases over F_p is a CLAIM and is labelled so. Finite jets and
formal solutions are not fields; the system below consists of NECESSARY conditions on the restriction to l of an analytic
solution, and (on W != 0) it is also sufficient for a formal solution along l (Lemma 1, Proposition 2).

## 0. Summary

- **The line system (Lemma 1, Proposition 2).** For an analytic stellarator-symmetric solution (chi, u) of the witness system E
  with W != 0 on the line l, E is equivalent to three scalar equations for chi alone, Delta chi = 0, T = 0, D = 0, and the
  restriction to l is an explicit infinite system of polynomial ODEs in the complex line functions lambda = c_1'/c_1,
  gamma_3, gamma_5, ...: the component w^n of T determines gamma_(n+4) (pivot -(n+4)(n+3)(n+2)(n+1) V00), the other
  normal-harmonic components of T and D are conditions on lower functions. In the grading by "stage" (= order of the jet of
  chi) the conditions are (Delta^k T)_{p,0}, (Delta^k D)_{p,0} with stage p + 4 + k, each LINEAR in the jets of its stage.
- **Real line functions (Lemma 3).** k = F'/(2F), h = turning rate of B0, a (direction of u0), g = W/(2k|B0|^6), and the strain
  s on l. Dictionary: 24 gamma_3 = (-5k^2 - 3h^2 + 3k' - 2ga) + i(2g - 6kh + h'); 4ks = 2(ka)' + 4kh - 4(k^2+h^2)a - (1+a^2)g.
- **The principal ODE (Proposition 4).** At stage 5 there is exactly one real ODE: 2 k^2 g s' = S1(k,h,g,a,s; k',h',g'; k'')
  (48 terms, displayed). On s = 0 it is a combination of the two Killing conditions:
  S1|_(s=0) = 2k^2 (8kh + g) U_im - 4k^2 (5k^2 + 4h^2 + ga - 4k') U_re, where U = c_1 (u_c)'' (U = 0 <=> u restricted to l is affine).
- **Level 3 (Proposition 5).** The hidden conditions (Delta T)_{1,0}, (Delta D)_{1,0} are equivalent (given the principal ODE,
  s a h k g != 0) to: g''' = Phi_g (pivot s a), k'''' = Phi_k (pivot h a), and ONE real ODE of stage 5, CA = 0, linear in
  (k''', h''', g'') with dCA/dh''' = -32 (1+a^2) h a^2 k^5. Hence on the branch s a h g k != 0 the solutions of the line
  system are curves in a 12-dimensional phase space (k,k',k'',k''',h,h',h'',g,g',g'',a,s), on which the conditions of level
  5, 7, ... are 5, 7, ... further equations.
- **Branches and Theorem L (Section 6).** A line falls into one of the cases G (generic), U (h = 0 on the line), S (s = 0 on
  the line), W (W = 0 on the line). Theorem L: (P_G) + (U) + (S) => u Killing, where only (P_G) is a pointwise statement about
  generic second jets (4 parameters) and (U), (S) are line statements (3 parameters each, small systems).
- **What is decided:** see `result.md`. In short: on slices every branch covered by the chi-only system is decided by exact
  computation mod p (generic: no jet at nominal stage 10; umbilic line: none at stage 9; zero-strain line: u0'' = 0 at stage 9);
  X29's open pointwise umbilic slice is empty at nominal stage 10 for the values of W tried; no parametric (all-second-jets)
  decision of the generic branch or of the zero-strain branch was obtained.

## 1. Setting. The chi-only form of the witness system

E:  Delta chi = 0,  div u = 0,  [u, grad chi] = 0,  u . grad chi = 1;   B = grad chi, F = |B|^2, G = B.grad F, H = B.grad G,
W = det(grad F, grad G, B) = B . (grad F x grad G).  sigma(x,y,z) = (x,-y,-z); l = x-axis; chi o sigma = -chi, sigma_* u = -u.

    T := det(grad F, grad G, grad H),        D := grad W . (grad F x grad G).

### Lemma 1 (E in terms of chi alone)
(a) On every solution of E: T = 0 and D = 0, and grad F x grad G = W u.
(b) Conversely, if chi is harmonic with T = 0, D = 0 on an open set where W != 0, then u := grad F x grad G / W solves E
    with chi; it is the only witness there.
(c) If chi o sigma = -chi then F, H, W are sigma-even, G is sigma-odd, T and D are sigma-odd, and the u of (b) is
    anti-invariant.

Proof. (a) For curl-free B, (B.grad)B = grad F / 2. u(F) = 2 B.(u.grad)B = 2 B.((B.grad)u + [u,B]) = 2 B(u.B) - 2 u.(B.grad)B
= -u(F), so u(F) = 0 (M18's identity). Then u(G) = B(u(F)) + [u,B](F) = 0 and u(H) = 0 likewise. So the three gradients are
orthogonal to u != 0: T = 0. grad F x grad G is orthogonal to grad F and grad G; where it is non-zero it is parallel to u, and
its product with B is W while u.B = 1: grad F x grad G = W u (also true where both sides vanish, by continuity on the closure
of {W != 0}, and trivially if grad F x grad G = 0 on an open set). div(grad F x grad G) = 0, so u(W) + W div u = 0, u(W) = 0
and D = W u(W) = 0.
(b) u.B = 1, u(F) = u(G) = 0 by construction and u(H) = T/W = 0. [u,B](F) = u(G) - B(u(F)) = 0 and [u,B](G) = u(H) - B(u(G)) = 0,
so [u,B] = nu u for a function nu (the common kernel of dF, dG is spanned by u), and
nu = [u,B].B = B.(u.grad)B - B.(B.grad)u = u(F)/2 - (B(u.B) - u.(B.grad)B) = u(F) = 0. div u = -u(W)/W = -D/W^2 = 0.
Uniqueness: a witness satisfies u(F) = u(G) = 0, u.B = 1. (c) Parities of F, G, H are clear; W o sigma = W because
det(D sigma) = 1 and exactly one of the three vectors changes sign; T and D pick up one more sign.  QED

Remark. T = 0 alone is the surface-free test of L4 (weak quasisymmetry without a flux function); D = 0 is the additional
condition div u = 0 of the normalised witness (class (b)). M24's Lemma S' uses T = 0 only.

## 2. Line variables and the structure of the line system

### 2.1 Normal expansion
w = y + i z. A sigma-odd harmonic chi near l is given by complex functions c_1(x), c_3(x), c_5(x), ...:

    chi = Re sum_{m odd} sum_{j >= 0} a_{m,j} |w|^{2j} c_m^{(2j)}(x) w^m,     a_{m,j} = (-1)^j m! / (4^j j! (j+m)!),

(Delta = d_x^2 + 4 d_w d_wbar; the coefficient of w^m of chi is c_m/2.) c_1 = B_y - i B_z on l. "Stage": the jet c_m^{(j)} has
stage m + j (the order of the Taylor jet of chi at a point of l in which it first appears; M16's level).
For a real function f = sum f_{pq}(x) w^p wbar^q (f_{qp} = conj f_{pq}), the normal-harmonic components of its degree-n part are
the f_{pq} with p + q = n, p > q:  f_n = sum_j |w|^{2j} Re(2 f_{n-j,j} w^{n-2j}).  (Delta f)_{pq} = f_{pq}'' + 4(p+1)(q+1) f_{p+1,q+1}.

### 2.2 Gauge
E is invariant under rotations about l, chi -> chi/mu with u -> mu u, and dilations. Invariant line functions:

    lambda := c_1'/c_1,      gamma_m := c_m cbar_1^{(m-1)/2} / c_1^{(m+1)/2}   (m = 3, 5, ...).

Every coefficient of every quantity built from chi is a monomial c_1^P cbar_1^Q times a polynomial in the jets of lambda,
gamma_m and their conjugates (P - Q, P + Q fixed by the rotation charge and the degree in chi), so one may compute at a point
with c_1 = 1 using the covariant derivative d/dx + P lambda + Q lambdabar (`linesys.py`). Dilation weights: lambda^(j): j + 1,
gamma_m^(j): m - 1 + j; all line polynomials below are weighted homogeneous.

To avoid the imaginary unit put J := 2(F_w G_wb - F_wb G_w), V := 2(F_x G_wb - G_x F_wb), Lam(f) := f_x J - f_w V + f_wb Vbar.
Then i grad f.(grad F x grad G) = Lam(f), Om := Lam(chi) = i W, Th := Lam(H) = i T, D = -Lam(Om); u_x = J/Om, u_c := u_y + i u_z
= -V/Om. On l (c_1 = 1):  V00 = -(1/2)(lambda + lambdabar)(lambda^2 - 4 lambda lambdabar - 2 lambdabar^2 + lambda' + 2 lambdabar' - 24 gammabar_3),
Om00 = (1/4)(lambda + lambdabar)(3 lambda^2 - 3 lambdabar^2 - lambda' + lambdabar' + 24 gamma_3 - 24 gammabar_3).

### Proposition 2 (structure of the line system)
Let chi be sigma-odd and harmonic near a segment of l on which W != 0 and B != 0. T = 0 and D = 0 hold near the segment (as
formal series in (w, wbar) with coefficients analytic in x) if and only if the line functions satisfy:
 (i)  for n = 1, 3, 5, ...:  Th_{n,0} = 0, which reads  -(n+4)(n+3)(n+2)(n+1) V00 gamma_(n+4) + (jets of lower gamma's and of
      lambda, of stage <= n + 4) = 0; it contains gamma_(n+4) but not its conjugate. So gamma_5, gamma_7, ... are determined
      by (lambda, gamma_3), which is M24's Lemma S' in explicit form (V00 = -2 g k (a + i) != 0 iff W != 0, Lemma 3);
 (ii) the conditions  T^k_p := (Delta^k Th)_{p,0} = 0 (k >= 1) and D^k_p := (Delta^k D)_{p,0} = 0 (k >= 0), p odd.
The polynomial T^k_p (D^k_p) involves jets of stage <= p + 4 + k only and is linear in the jets of stage p + 4 + k (its
"nominal" stage, the stage of the Taylor coefficients of T from which it is formed, is p + 4 + 2k). D^0_n + (lambda +
lambdabar) T^0_n does not contain gamma_(n+4).
Proof. T = 0 iff all T_{pq} = 0 (p > q); by the formula for (Delta f)_{pq} and induction on q the differential ideal
generated by the T_{pq} equals the one generated by the (Delta^q T)_{p-q,0}; same for D. The explicit form of (i), the
linearity, the stages and the last statement are verified for all components of stage <= 9 (`tower.generators`, which asserts
the stage of every generator; `t27_pivots.py` for n = 1, 3, 5: pivots -120, -840, -3024 times V00). In general: the leading
part of T at normal degree n is 2 W (u0.grad_perp)(B0.grad_perp)^3 chi_(n+4) (M24, proof of Lemma S'), whose w^n component is
a multiple of c_(n+4) alone; and Delta lowers nothing: T is quasilinear of order 4 in chi with principal part
2 W u^i B^j B^k B^l d_ijkl chi, and on harmonic functions each application of Delta raises the order by one only.  QED

Sizes (terms, as polynomials over Q in the jets of lambda, gamma_m and conjugates): T^0_1 248, D^0_1 380, T^1_1 1136,
D^1_1 1874, T^0_3 1012, T^2_1 4357, T^1_3 4071, T^3_1 14746, T^2_3 14016, T^4_1 46413, D^4_1 83277 (`t18_gensizes.py 9`, 14 s).

Count. At normal level n (the degree-n parts of T and D) there are n real conditions on the four real functions
(Re, Im of lambda and gamma_3): n - 1 from T (its (n+1)/2 complex components minus the one used for gamma_(n+4)) and one from
D. (For D: given T = 0, B(div u) = 0, and div u is sigma-odd, so div u vanishes on the surface swept by the field lines
through l and only its jet in the direction e_perp remains: one real function per level. At level 1 this is Proposition 4, at
level 3 it is confirmed by Proposition 5: the two candidate conditions coincide.)

## 3. Real line functions

### Lemma 3 (dictionary)
At a point of l put b = |B0|, e_par = B0/b, e_perp = e_x x e_par. Define real functions on l by

    lambda = k + i h,       u0 = (e_par - a e_perp)/b,       W = 2 k g b^6,

i.e. k = b'/b = F'/(2F); h = e_perp-turning rate of B0 (B0' = b (k e_par - h e_perp)); a = -b u0.e_perp; in X27's normal form
(B0 = e_z, u0 = (0,a,1), Hess chi = [[0,h,k],[h,0,0],[k,0,0]]) these are the same k, h, a, and g is M22's g (grad G = g(e_y - a e_z)).
Then, with ' = d/dx,
 (a)  u_c c_1 = 1 - i a,   V00 = -2 g k (a + i),   Om00 = 2 i k g      (at c_1 = 1);
 (b)  24 gamma_3 = (-5k^2 - 3h^2 + 3k' - 2 g a) + i (2g - 6kh + h');
 (c)  d_y u_x = r = h - ka - a(2h^2 - k')/k - (1+a^2) g/(2k)   (M24's Lemma Phi),    d_x u_y = t = a' + h - ka,
      and the strain s := (r + t)/2 (b times the component S_u(e_x, -e_perp), the only component of the strain on l) is
            4 k s = 2 (k a)' + 4 k h - 4 (k^2 + h^2) a - (1 + a^2) g.                                        (E0)
Proof. (a), (b): Om00 and V00 of 2.2 with lambda = k + ih: Om00 = 2ik(3hk - h'/2 + 12 Im gamma_3) =: 2ikg defines g
consistently with Om = iW (imaginary part of (b)); V00 = -k Q with Q := lambda^2 - 4 lambda lambdabar - 2 lambdabar^2 +
lambda' + 2 lambdabar' - 24 gammabar_3, and -V00/Om00 = u_c on l (c_1 = 1) =: 1 - ia gives Q = 2g(a + i), i.e.
V00 = -2gk(a+i); the real part of Q = 2g(a+i) is the real part of (b), its imaginary part is again 2g.
(c): u_x = J/Om to first normal order, J_{10} = (g/2)(2k^2 a + 4h^2 a + a^2 g - 2kh - 2k'a + g) + i g k (ha + k)
(`t11_strain.py`), d_y(nf) = -d_z, and d_x(u_c) = d_x((1 - ia)/c_1).  QED
(Checked on an exact solution: Section 7.)

So the four real functions of Lemma S' can be taken to be (k, h, a, g), or (b, theta, a, g) with c_1 = b e^{i theta}; the
second jet (a,h,k,r,t) of X27 / X29 / M22 / M24 at a point is (a, h, k) together with r, t given by (c): it involves g, k', a'.
The three pointwise loci of M24 are: s = 0 (zero strain), g = 0 (W = 0, dG = 0 on l), h = 0 (umbilic).

## 4. The principal ODE

### Proposition 4 (level 1)
(a) E_1 := D^0_1 + (lambda + lambdabar) T^0_1 (free of gamma_5, 342 terms) equals i g (a real polynomial R1 of 42 terms in
    k, h, a, g and their derivatives), and R1 contains no jet of stage 5 except a'', linearly, with coefficient -2 k^2 g.
    So level 1 of the line system is: gamma_5 = (explicit), and ONE real ODE, which in terms of the strain reads

        2 k^2 g s' = S1,                                                                                      (E1)
        S1 = - 4k^2 s g' - 4 g k (a g + 4 a h k + 2h^2 - k^2 - k') s - k (1 + a^2)(g + 8hk) g' + 2 a k (g + 8hk) k''
             + 2k (2a^2 g k - 4 a g h - 24 a h^2 k + 10 a k^3 - 8 a k k' + g k + 8 h k^2) h' + S1_0(k, h, g, a, k'),

    S1_0 = - a^3 g^3 - 4a^3 g^2 hk - 6a^2 g^2 h^2 - 4a^2 g^2 k^2 + 4a^2 g^2 k' - 16a^2 g h^3 k - 4a^2 g h k^3 + 8a^2 g h k k'
           - a g^3 - 8a g h^4 + 14a g h^2 k^2 + 12a g h^2 k' - 6a g k^4 + 6a g k^2 k' - 4a g k'^2 + 64a h^3 k^3 + 24a h k^5
           - 56a h k^3 k' - 2g^2 h^2 + 2g^2 k' + 8g h^3 k + 24g h k^3 - 4g h k k' + 16h^4 k^2 - 44h^2 k^4 + 32h^2 k^2 k'
           - 20k^6 + 36k^4 k' - 16k^2 k'^2.
(b) (Zero strain.) Let U := c_1 (u_c)'' = -i a'' + 2 i lambda a' + (lambda^2 - lambda')(1 - i a), so that U = 0 on l iff u
    restricted to l is affine in x (M22 Proposition 2: iff S_u = O(rho^2), given s = 0). With a', a'' taken from (E0) at s = 0,

        S1|_(s = 0) = 2 k^2 (8kh + g) U_im - 4 k^2 (5k^2 + 4h^2 + g a - 4k') U_re          (identically in the jets).

    Hence on a line with s = 0 the principal ODE is the linear relation (8kh + g) U_im = 2 (5k^2 + 4h^2 + ga - 4k') U_re between
    the two components of u0''.
Proof. Exact polynomial identities: `t3_level1.py`, `t10_R1real.py`, `t12_R1s.py`, `t15_CaCb.py` (S1), `t28_show_S1.py`
(the collected form), `t25_identity_S1.py` ((b): 2 S1|_(s=0) = (8kh+g)(4k^2 U_im) - 4k(5k^2+4h^2+ga-4k')(2k U_re)).  QED

Remarks. 0. (Coordinate-free form of level 1; hand derivation.) For a sigma-even function Phi with u(Phi) = 0, the first
normal derivative of u(Phi) = 0 on l reads Hess_perp(Phi) u0 + Phi' d_perp u_x = 0 (grad Phi = Phi' e_x on l). With Phi = F
this defines d_perp u_x = -M u0, M := Hess_perp F / F' (M22 Proposition 2 (d)). With Phi = H it is the pair of real equations
T_{1,0} = 0 that determines gamma_5; with Phi = W it is D at level 1, whose e_par-component holds automatically (B(div u) = 0),
so that the principal ODE is  e_perp . (F' Hess_perp W - W' Hess_perp F) u0 = 0  on l.  (Machine check, exact: `t34_level1_geometric.py`:
after elimination of gamma_5 the vector (F' Hess_perp W - W' Hess_perp F) u0 has zero e_par-component and its e_perp-component
is a unit multiple of R1.)
1. (E1) is the only condition of stage <= 5 on (k, h, a, g): the complex equation E_1 = 0 is one real equation (the
other part is the automatic one of the Count above). 2. s = 0 is not preserved by (E1): S1|_(s=0) != 0 in general. 3. In
(b) the coefficient 8kh + g is a new pointwise guard on the zero-strain line: where it is non-zero, U_re = 0 implies U_im = 0.

## 5. Level 3: two determined derivatives and one hidden ODE

Eliminate gamma_5, gamma_5' with T^0_1 (pivot -120 V00) and a'', a''' with (E1). Write T11, D11 for the resulting real and
imaginary parts of T^1_1 = (Delta Th)_{1,0}, D^1_1 = (Delta D)_{1,0} (polynomials in k, h, g jets, a, s; about 1100 - 1500 terms).

### Proposition 5 (level 3)
(a) T11 contains, of the jets of stage 6 (k'''', h'''', g'''), only g''':  d(T11_re, T11_im)/dg''' = -8 s a (1+a^2) g k^4 (1, -a).
    D11 contains k'''' and g''':  d(D11_re, D11_im)/dk'''' = -32 (1+a^2) g h a k^4 (2a, 1 - a^2). h'''' does not occur.
(b) CA := (a T11_re + T11_im) / ((1+a^2) g) is a polynomial of 911 terms in (k,..,k''', h,..,h''', g, g', g'', a, s), linear in
    the jets of stage 5:
        dCA/dh''' = -32 (1+a^2) h a^2 k^5,
        dCA/dk''' = -8 a (1+a^2) k^3 (9k^3 a + 8kh^2 a + 2kga^2 + 8k^2 h - 8kk'a + 3hga),
        dCA/dg''  = 2 k^2 (48 terms).
(c) The k''''-free combination (a^2 - 1) D11_re + 2a D11_im, after elimination of g''' with T11_re, equals
    s a^2 (1+a^2)^2 g^2 k^4 CA (up to a constant): it gives NO second condition.
Consequently, where s a h g k != 0, level 3 of the line system is equivalent to

        g''' = Phi_g,        k'''' = Phi_k,        CA = 0                                                      (E2-E4)

with Phi_g, Phi_k rational (denominators 8 s a (1+a^2) g k^4 and 64 (1+a^2) g h a^2 k^4), and then h'''' follows from (CA)' = 0
(pivot -32(1+a^2) h a^2 k^5). On this branch the solutions of levels 1, 3 are the integral curves of a vector field on the
12-dimensional space with coordinates (k, k', k'', k''', h, h', h'', g, g', g'', a, s) (h''' eliminated by CA); 11-dimensional
after the dilation normalisation k = 1.
Proof. Exact polynomial identities over Q: `t13_stage6.py`, `t14_stage6b.py`, `t15_CaCb.py`, `t16_Cb.py`.  QED

Remark (umbilic line; exact over Q, `t31_umbilic_sym.py`, `t35_umbilic_det.py`). If h = 0 identically on l, the pivot of
k'''' vanishes and T11, D11 are four real equations linear in (g''', k''', g''). Their three g'''-free combinations are linear
in (k''', g'') and the 3x3 determinant of this system vanishes IDENTICALLY: level 3 has rank 3 there, it determines g''',
k''', g'' (pivot: a 96-term polynomial in (k, k', k'', g, g', a, s) times a^3 k^4) and gives no hidden ODE. So on an umbilic
line the solutions of levels 1, 3 are the integral curves of a vector field on the 7-dimensional space (k, k', k'', g, g', a, s),
and everything is decided by level 5 (one condition at nominal stage 8 and ten more at stage 9 on slices, after elimination
with guards; unit ideal).

The conditions of level 5, 7, ... (five, seven, ... real ODEs) become, after substitution of the determined derivatives,
rational functions on this phase space which must vanish along a solution together with all their derivatives along the
vector field. They are not written out; `pjet.py` evaluates them (Section 7).

## 6. The decision problem on the line, by branches

An analytic solution on a segment I of l with k not identically zero (F not constant on l) and a not identically zero (u x B
not identically zero on l) falls into exactly one of the following cases, each defined by identities ALONG THE LINE:

 G (generic): s, g, h not identically zero. At all points of a dense open subset s a h g k != 0; the jets there lie in the
     phase space of Section 5 and satisfy all higher conditions.
 U (umbilic line): h = 0 on I, s and g not identically zero.
 S (zero strain): s = 0 on I, g not identically zero. Claim to prove: U = 0 on I ((B) of M22 / M24).
 W: g = 0 on I (W = 0 on l). Here T = D = 0 no longer determine the witness from the 3-jet; M24's Lemma S and (R*) treat this
     case in the (chi, u) formulation; the chi-only line system degenerates (V00 = 0: no pivot for gamma_5) and was not used.
     What the chi-only system says there (hand computation, not machine-checked): G = G_3 + O(rho^5) on l, H = b d_par G_3 +
     O(rho^4), and the first non-trivial part of T is T_3 = F' b {G_3, d_par G_3} (Poisson bracket in the normal plane), so
     T_3 = 0 iff G_3 = c l^3 is the cube of a real linear form l. If c != 0 the kernel of l is the direction of u0 (u(G) = 0),
     so a is then determined by the jets of (k, h) of order <= 3 through the w^2 wbar coefficient of G, and gamma_5 by its w^3
     coefficient: the system closes on the two functions (k, h). If c = 0 on I one is in the situation of M24's Lemma S.

In case G the pointwise statement needed is

 (P_G): for all real (h, a, g, s) with s a h g != 0 (k = 1), the conditions on the remaining seven phase-space coordinates
        (k', k'', k''', h', h'', g', g'') coming from the jets of nominal stage <= 11 have no common real zero.

This is a 4-parameter family of 7-variable polynomial systems. It is X29's / M24's statement (P) restricted to second jets
with a h != 0 (the second jet (a,h,k,r,t) is (a, h, s) and one relation between g and k', Lemma 3 (c); W = 2kg is free in
(P) and is a parameter here), and it is all that case G needs: on a line of case G a point with s a h g k != 0 exists.
The stratum h = 0 of (P), which X29 could not decide pointwise, is needed only for lines of case U, where h = 0 holds with
all its derivatives; that is a much smaller problem (three parameters (a, g, s), unknowns k', k'', k''', g', g'').
Results: `result.md`.

Structure of case G beyond level 3 (CLAIM: exact mod p on slices, `slice.py`, `t22_rank.py`, `t29_level5_struct.py`). With
(h, a, g, s) fixed in F_p (k = 1) and h''' eliminated by CA, the unknowns are (k', k'', k''', h', h'', g', g''):
- nominal stage 9 (level 5): exactly 5 independent conditions (the engine returns 7 polynomials of F_p-linear rank 5), each of
  degree 2 in (k''', g'') with five linearly independent quadratic parts; the solution set over a generic parameter value
  is 2-dimensional (fixing two more jets leaves a zero-dimensional system, fixing three gives the unit ideal). So invariant
  jets with non-zero strain exist through nominal stage 9 over every generic second jet;
- nominal stage 10: 14 linearly independent conditions, unit ideal on every slice tested.
Caveat (parameters). A slice result says nothing about exceptional parameter values. A crude count: the 5 conditions of
stage 9 leave fibres of dimension 2 over the 4-dimensional parameter space; if stage 10 contributed only their 5 first
derivatives along the line, jets of stage 10 would survive over a parameter set of codimension 3, which would disappear
only at stage 11. The count is not reliable (at nominal stage 9 some level-5 equations still contain jets that are
determined only at stage 10, and the F_p-linear rank of the conditions grows by 9, not 5), so whether the parametric
stage-10 system is the unit ideal is open; (P_G) is therefore stated at nominal stage 11, as X29's (P), and runs with one or
two free parameters are evidence on lines and planes only.

### Theorem L (the line form of M24's Theorem 0; a proved implication)
Let (chi, u) be a real-analytic stellarator-symmetric solution of E on a connected open set N containing a segment I of l,
with B != 0 on I, F not constant on I, u x B not identically zero on I, and W not identically zero on I. Assume
 (P_G) as above;
 (U)   no real solution of the line system with h = 0 identically, s g a k != 0 at a point (three parameters);
 (S)   on a line with s = 0 identically and g != 0 at a point: U = 0 identically (M24's (B) where W != 0).
Then u is a Killing field on N.
Proof. k, a, g, s, h are real-analytic on I (g = W/(2kb^6) where k != 0, and W != 0 on a dense open subset of I, so the
u of Lemma 1 (b) is the given witness and Lemma 3 applies there); k, a, g are not identically zero. If s is not identically
zero: either h is not identically zero, and at a point with s a h g k != 0 the jets contradict (P_G); or h = 0 on I, which
contradicts (U). So s = 0 on I, U = 0 on I by (S), i.e. u restricted to I is affine and S_u = O(rho^2) on I (M22
Proposition 2), and M22's Corollary 3 gives the claim.  QED
(The case W = 0 on I is M24's case (3): Lemma S, Propositions R1, R2 and (R*). With M24's Lemmas K and N, Theorem L
gives M24's Theorem 1 with (P), (B) replaced by (P_G), (U), (S).)

## 7. Verification

1. `t2_validate.py` (sympy, exact rationals): for random polynomial c_1, c_3, c_5, c_7 the Taylor coefficients of W, T, D
   computed in Cartesian coordinates equal the line polynomials of `linesys.py` evaluated at the invariant jets (with the
   gauge factors c_1^P cbar_1^Q). Checks the expansion, the gauge-covariant derivative and the i-free formulas.
2. `t24_exact_check.py` (sympy, exact): on the axisymmetric stellarator-symmetric vacuum field chi = 2 atan2(y,x) + f(R,z),
   f a harmonic quintic polynomial odd in z, with Killing witness u = (-y, x, 0)/2: the function a of Lemma 3 equals the
   direction of the witness, s = 0, S1 = 0, CA = 0, U = 0, exactly.
3. `t9_killcheck.py`: the hidden generators computed with jets above the target stage set to zero ("killing", legitimate
   because the result does not involve them and the truncation commutes with the derivation up to truncation) equal the
   ones computed in the full jet ring (stage 7).
4. `pjet.py` (pointwise engine, arithmetic mod p with i in F_p, Taylor series in x instead of the derivation): on a slice
   its solution for a'' equals (E1) and its first condition is proportional to CA (`t20_pjet_test.py`). The two
   implementations share only the formulas of Section 2.
5. `t32_engine_on_exact.py` (mod p, power series in x): with the line jets of the exact solution of item 2 every Taylor
   coefficient of T and D vanishes at nominal stages 5..11 (normal levels 1, 3, 5, 7) once gamma_5, ..., gamma_11 are solved
   for, and in zero-strain mode all conditions of stages 7-9 vanish at the solution: the engine imposes no spurious equation.
6. `t33_strain_check.py` (sympy, exact): for a harmonic odd chi that is NOT a solution (random polynomial c_1, c_3) and
   u := grad F x grad G / W: W = 2kg b^6, u_c c_1 = 1 - ia and b S_u(e_x, e_perp) = -s on l, with s given by (E0): Lemma 3 with
   non-zero strain, including the sign conventions.
