# M281 brief notes

**Closest earlier work.**
- X167 ([REVIEW](../X167/REVIEW.md), fact 5a842a33): smooth filling with a sheared QA interval, $dp\ne0$. The interval
  lies in the rotational part of the field; rotation is lost outward, with infinite-order contact, across a band of
  constant rational transform, and the exterior is not QS. This answers Question 2.a as posed (the field is
  nonaxisymmetric on $U$), but on the shell it is an exact tokamak.
- X148 ([REVIEW](../X148/REVIEW.md), d4dd018b, 62767bfd, 7b714b57): one isolated QA or QH pressure torus, zero shear;
  perturbative rigidity of accumulating QS leaves near one EPT sheet.
- M180 ([REVIEW](../M180/REVIEW.md), [smooth.md](../M180/smooth.md)): analytic shells are rotational; the smooth
  standalone shell is its Problem S, stated and left open. d38432cd (X186 REVIEW) asks the same for a collar without
  a symmetric leaf.
- X314 (running): two QS tori in an *analytic* filling. Different class: analytic shells are already rigid, and X314
  asks about isolated tori.

**What is new.** The requirement (U2), that the field have no symmetry on the shell itself. It is not in
Questions 2.a–2.b, and it is the property all known smooth shells lack. With (U3) the question is Problem S with
pressure, posed in a filling, together with the matching existence question. No lane has attacked it directly.
X167's continuation theorems and X186 continue a known rotation; none produces one.

**Reading of "practically useful" (for the orchestrator to check with the user).** QS of one helicity with varying
strength on every torus of a shell (U1); no Killing field commuting with $\mathbf B$ on any open part of the shell
(U2); $dp\ne0$ on the shell (U3). Nothing is asked of the core or the exterior, and analyticity is not required.
Not included, though designers care about them: QH rather than QA, nonzero shear, transform coming from shaping rather
than current, shell thickness, and closeness to symmetry. Any shell with (U1)–(U3) would be new. Force-free shells are
a fallback, and vacuum fillings are excluded by ff4c5d30.

**First test (an argument; no computation, nothing to run).** I asked whether any known example or mechanism already
gives (U2).
- X167: no. The REVIEW says that the inner subsolid is an angular filling and rotates. By 22ddbfcd, a QS interval
  that agrees with a rotation on one open subshell agrees with it throughout. Flat departure therefore happens
  outside the QS interval, so a useful shell beyond it would be a new non-rotational QS shell, which is the open
  problem itself.
- X148: no. Its examples are single tori, and isolation is proved.
- Literature: no exact nonsymmetric QS field on an open set is known in any regularity.

So the question is open, and it is exactly Problem S with $dp\ne0$. The known exclusions place a counterexample
outside four settings:
- analytic fields, and smooth fields analytic from the core into the shell;
- QS reaching the axis;
- a vacuum enclosed solid;
- a rotational neighbour across a joining torus on which $\Omega(N,B,[N,B])$ has no zero, or across isodynamic tori.

I ran no computation because, for the existence question, no cheap computation decides anything. A formal count
about one X148 torus is the cheapest real test, but it needs the lane's setup of the normal expansion with pressure.

**Likely failure point.** By the heuristic count, a local construction needs one more free function of two
variables on every torus. Without analyticity or a seed rotation, no known tool forces a rotation from shell data.
M180, X77, X82 and M139 stopped there for shells with no link to an elliptic core (5c4e1065 and 2f603818 are partial).
A full answer in four hours is unlikely.

**Recommendation.** Launch with the narrowed problem, outside the round's aim, as the user asked. It is the version
of 2.a that matters for stellarator design, and the current "yes for smooth fields" in OPEN_QUESTIONS is easily read
as more than it is. Realistic deliverables are listed in order of cost:
- the small-amplitude rigidity theorem, which would settle the practical question for weakly 3D designs;
- an exact local obstruction at some normal order about a concrete QS pressure torus;
- the analytic-standalone-shell theorem, which would settle it for every design given by convergent Fourier series.

The brief changes the problem as given in three ways:
- "practically useful" is made precise as (U1)–(U3);
- the analytic class is set aside, since it is already rigid by da88e81d;
- a local collar without an axis is accepted as a first construction step, because filling a smooth collar to an
  axis is a separate, X167-type problem.

**Outside the task.** OPEN_QUESTIONS 2.a and 2.b say "Yes for smooth fields" on the strength of X167. It would help to
add that the field is axisymmetric on the whole shell, and to list the non-rotational shell (U2) as the open
part.
