# Periodic solutions of the level-5 near-axis system of a quasisymmetric vacuum field

*Motivation (one sentence, not part of the statement):* $t$ and $q$ below are the inverse squared curvature and the
normal quadrupole of the magnetic axis of an exactly quasisymmetric vacuum magnetic field, written in arclength; they
are periodic when the axis is closed, and the statement says that periodicity then forces them to be constant when
the axis is elliptic ($h_F<0$).

Everything is real-analytic. The polynomials too long to print are in the file `rows_q.txt` (Singular syntax; the
plain-Python loader `qform.py` reads it); the equivalent chart form is in `field.txt` and `rows_chart.txt`.

**Constants.** Fourteen real numbers $\omega\neq0$, $h_F<0$, and $h_{FF},h_{FFF},h_{FFFF},\omega_F,\omega_G,
\ell_{FF},\ell_{FG},\ell_{GG},m_{FFF},m_{FFG},m_{FGG},m_{GGG}$ (in the files `hF hFF hFFF hFFFF omF omG lFF lFG lGG
mFFF mFFG mFGG mGGG`). Put $\delta=-2i\omega$ (`dl`).

**Unknowns.** A period $L>0$ and real-analytic $L$-periodic functions $t\colon\mathbb R\to(0,\infty)$ and
$q\colon\mathbb R\to\mathbb C$. A prime is $d/ds$.

**Derived functions.** $\sigma=\delta t+2(q-\bar q)$, which is purely imaginary;
$$
a=q+\bar q-\tfrac12\delta t-\frac{t'}{2t},\qquad q_0=q,\qquad q_{j+1}=q_j'-\sigma q_j\quad(j\ge0),
$$
and $\bar q_j$ is the complex conjugate of $q_j$ (so $\bar q_{j+1}=\bar q_j'+\sigma\bar q_j$). In the files $q_j$ is
`qj`, $\bar q_j$ is `qbj`, and $t^{-1}$ is `ti`.

**The system (S).**
1. $a'=h_F-a^2-2\delta\,t\,q$.
2. The ten polynomials `C3`, `W11`, `R0_Xi`, `R1_W12`, `R2_W21`, `R3_H04`, `R4_H13`, `R5_H22`, `R6_H31`, `R7_H40` of
   `rows_q.txt`, evaluated at $t,t^{-1},a,q_0,\dots,q_6,\bar q_0,\dots,\bar q_6$, $\delta$ and the constants, vanish
   identically on $\mathbb R$.

**Statement (P).** Every solution $(L,t,q)$ of (S) is constant: $t$ and $q$ are constant functions.

**The chart form (equivalent where $q\neq0$).** On an interval where $q\neq0$ put
$$
P=(t,c,d,a,u,v,\eta)=\Bigl(t,\ q,\ \bar q,\ a,\ \frac{q_1}{q},\ \frac{\bar q_1}{\bar q},\
\frac12\Bigl(\frac{q_2}{q}-\frac{\bar q_2}{\bar q}\Bigr)\Bigr).
$$
There, (S) holds if and only if $P'=D(P)$ and $R_0(P)=\dots=R_7(P)=0$, where $D$ is the vector field on
$\{tcd\neq0\}\subset\mathbb C^7$ given in `field.txt` (`D_t, D_c, D_d, D_a, D_u, D_v, D_e`, with $e=\eta$), and
$R_0,\dots,R_7$ are the polynomials `R0_Xi`, ..., `R7_H40` of `rows_chart.txt` (Laurent in $t,c,d$; `ti ci di` are the
inverses). The first four components are
$Dt=t(2(c+d-a)-\delta t)$, $Dc=c(u+\sigma)$, $Dd=d(v-\sigma)$, $Da=h_F-a^2-2\delta tc$, with $\sigma=\delta t+2(c-d)$.
For real data $d=\bar c$, $v=\bar u$, $\bar\eta=-\eta$, and $\bar a=a+\delta t$.
