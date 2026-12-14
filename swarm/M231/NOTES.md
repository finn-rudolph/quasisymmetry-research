STATUS 14:22 | now: bridge lemma bounded.md (3) | since last: check.sh PASS (13 depends only on movingLaw, constantState); open lemmas weakened to germ forms; vcheck.py and compare.py replays identical | next: invariants bridge, tests, result.md
# M231 notes

Route (X157/transverse steps 2-5, REVIEW §2 item 5):
- open lemma `moving_law`: on an open interval with G>0, DK≠0 and the six rows, (DK)^2 = F(K) with F affine or (x-r)^2(αx+β). [X157 step 2, algebraic/poles/bounded/fast/linear]
- open lemma `constant_state`: on an open interval with G>0, k constant and the rows, Dτ=0. [algebraic.md §Constant curvature]
- proved here (target): zero arcs (G≡0 ⇒ affine law 4CK-4), gluing by 4th K-derivative of (DK)^2, endpoint/simple-root argument (Grönwall via exp), periodic component, constant τ by density.
