# M290 brief notes

**Closest earlier work.**
- No lane has treated sums of QS fields.
- M275 had the question as a side question ([lane/result.md §11](../M275/lane/result.md)). It covered only
  data-preserving maps ("I did not study sums of fields"). Its referee accepted §11 and noted "no sum rule".
- The vacuum counterexample in OPEN_QUESTIONS §4 is the only computation on sums.
- The tools come from elsewhere: L4 Lemma 1 (the invariant test $T$), M139/X80/M143 (strain criteria; flat QS vacuum
  tubes are Killing, `d1f7594a`) and X162/X186 (QS throughout a solid torus forces a rotation, `fc0f10e6`).
- M277 and M278 classify near-axis jets. Their families bear on Question 4 only as context: affine fibres over
  lower-order data, and the bilinear obstruction $j_2H_2=0$ from (R4). Making the jet level the main line would
  repeat their classification work, so the brief leaves it as context.

**What is new.**
- (A) **The shared-symmetry lemma.** QS of a sum with a shared $\mathbf u$ is the bilinear condition
  $h_{\mathbf u}(\mathbf B_1,\mathbf B_2)=0$, and $h_{\mathbf u}$ is trace-free. Pointwise linear algebra then gives
  two things. If $\mathbf B_1,\mathbf B_2,\mathbf u$ span $\mathbb R^3$, then $h_{\mathbf u}=0$. Otherwise
  $\mathbf B_2\in\mathrm{span}(\mathbf B_1,\mathbf u)$.
- My sketch of the classification: $\mathbf B'=a(\psi)\mathbf B+\beta(\psi)\mathbf u/|\mathbf u|^2$; force balance
  with $\nabla p\ne0$ makes $a$ constant. In the axisymmetric case, with $\mathbf u=p'\mathbf K$ not Killing, this
  becomes "same $\psi$, toroidal-field shift $F^2\mapsto F^2+c$". That is consistent with Grad–Shafranov.
- I did not find this lemma in the graph. It is short. The lane should prove it carefully, with force balance and the
  Boozer form, not just restate it.
- (B) The question of different symmetry fields, posed inside the linear classes, where force balance of a sum is
  automatic. The first test shows that the vacuum counterexample extends to linear Beltrami fields.

**First test.** Script [brief/beltrami_sum.py](brief/beltrami_sum.py), output [brief/beltrami_sum.txt](brief/beltrami_sum.txt);
sympy and mpmath at 30 digits, about 2 min on cores 18-19.
- Setup: the Lundquist background plus $\tfrac15$ times Chandrasekhar–Kendall modes, all with $\lambda=1$.
- Controls passed: $\operatorname{curl}\mathbf B-\mathbf B\sim10^{-31}$, and the single mode $(1,\tfrac12)$ gives $T=0$
  exactly at three points.
- Both sums, $(1,\tfrac12)+(1,-\tfrac12)$ and $(1,\tfrac12)+(2,\tfrac13)$, give $T\ne0$, with $|T|/\max|\nabla|^3$ between
  $4\cdot10^{-4}$ and $5\cdot10^{-2}$. So they are not weakly QS near those points.
- This is evidence for the target theorem of (B), not a proof.
- Side finding for the brief: `d1f7594a` needs $W\ne0$ on the axis. The vacuum example has $W=0$ there, because
  $dF=O(r^3)$. So the vacuum half of (B) does not follow from `d1f7594a` directly.

**Likely failure point.**
- (A) should go through. Its risk is the bookkeeping of force balance and of the Boozer form with closed lines.
- (B) in general is the hard part. $T$ is of high degree in the amplitudes. The leading small-amplitude term can
  vanish identically: for the opposite-pitch vacuum example the $\varepsilon^3$ term is
  $8\,d\varphi_z\wedge d\varphi_{zz}\wedge d\varphi_{zzz}$, and with $|k_1|=|k_2|$ it is $0$. So equal $|k|$ needs
  the next order or exact finite-amplitude arguments.
- Expect a theorem for generic pitches, plus a separate argument or an exception list for equal $|k|$ and for
  coincident mode lines.

**Recommendation.** Launch.
- It answers Question 4 with a negative structure theorem and a sharp scope, which is the version most likely to give
  a theorem in 4 h.
- It does not serve the round's formalization aim. The user asked for it as a structural question, and the brief says
  so.
- It also says where an exotic operation could still live: nonlinear classes with pressure, single QS tori, and
  non-Killing pairs on open tubes.
- Changes against the question as given:
  - The general "what structure" question is narrowed to sums, in two settings where they can be decided.
  - Tori are reduced to the axisymmetric case by `fc0f10e6`.
  - The jet-level families of M277 and M278 are kept as context only, to avoid repeating their work.
