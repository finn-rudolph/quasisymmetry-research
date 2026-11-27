Last updated 2026-11-27 12:30 by X49

Run each command from the repository root through swarm/sw run X49.
Restore the exact core if necessary using swarm/M107/prior/coreq107.py
as documented in X49/prior/README.txt. The exact core and raw export
cache hashes are included below. All logs concern p=65521 unless
marked as rational.

A_face.txt, A_rank.txt, A_graph.txt, A_high.txt, A_lower.txt:
  swarm/sw run X49 swarm/X49/raw49.py --rebuild
  swarm/sw run X49 swarm/X49/symbol49.py face
  swarm/sw run X49 swarm/X49/symbol49.py jac
  swarm/sw run X49 swarm/X49/corner49.py --order 2
  swarm/sw run X49 swarm/X49/high49.py
  swarm/sw run X49 swarm/X49/lower49.py

B_geometry.txt, B_gamma.txt, B_multipliers.txt:
  swarm/sw run X49 swarm/X49/rankone49.py geometry
  swarm/sw run X49 swarm/X49/gamma49.py
  swarm/sw run X49 swarm/X49/mult49.py

B_zprojection.txt, B_zoffQ.txt, B_zfinite.txt, B_zQ*.txt:
  swarm/sw run X49 swarm/X47/greduce.py swarm/X47/scratch/coreq.pkl swarm/X49/scratch/greduce.ms
  swarm/sw run X49 swarm/X49/zsplit49.py --off-q swarm/X49/scratch/greduce.ms
  swarm/sw run X49 swarm/X49/zfinite49.py
  swarm/sw run X49 swarm/X49/zsplit49.py
  swarm/sw run X49 swarm/X49/zsplit49.py --wall

B_zfull.txt is an unreduced control. B_zdimensions.txt counts independent
variable sets of the exact leading ideals before contraction. B_Q_hfactors.txt
factors the two univariate h projections:
  swarm/sw run X49 swarm/X49/zunit49.py swarm/X49/scratch/greduce.ms.out --f4 --timeout 100

B4 fan reruns, using the same exact core in each case:
  swarm/sw run X49 swarm/X47/faces.py swarm/X47/scratch/coreq.pkl > swarm/X49/scratch/faces.txt
  swarm/sw run X49 swarm/X47/triple.py swarm/X47/scratch/coreq.pkl > swarm/X49/scratch/triple.txt
  swarm/sw run X49 swarm/X47/mixed.py swarm/X47/scratch/coreq.pkl > swarm/X49/scratch/mixed.txt

SHA-256, including the matching archived fan outputs:
a8059a6b1d83d555eacfe6dc128e232d4e9ae52a12696d9dbbd06b6cdd8a411e  swarm/X47/scratch/coreq.pkl
d38c6313d9757b87d397920bf98d892ff77ded88e2b71b7f17fe90c71afb1c3c  swarm/X49/scratch/rawq49.pkl
b8d4236198ecf595d2b7cee0f0dd24eba48b17ae4a30fcd8d67bc9476bdc85f2  swarm/X49/scratch/faces.txt
146bf8c3d3f68b3b6660e9108150e3806a4e2139d24ebd4190b9e71b13a22bbd  swarm/X49/scratch/triple.txt
5f6d8d1a27563d65560958607f3c13b5589db547fd23e882b5d748d9360a8c03  swarm/X49/scratch/mixed.txt
b8d4236198ecf595d2b7cee0f0dd24eba48b17ae4a30fcd8d67bc9476bdc85f2  swarm/X47/faces.txt
146bf8c3d3f68b3b6660e9108150e3806a4e2139d24ebd4190b9e71b13a22bbd  swarm/X47/triple.txt
5f6d8d1a27563d65560958607f3c13b5589db547fd23e882b5d748d9360a8c03  swarm/X47/mixed.txt
b79dc3c14e772598ad73fddb0a5aaa235624a45be995e14e0b463a858dcb4d57  swarm/X49/scratch/greduce.ms
6a294c3bce60994a21daea5a7e4b8db12dd98a6b6ec2755b61a0037dc85e5263  swarm/X49/scratch/greduce.ms.out
488df0e54219aa68e4e94e2334804c21aaa7329a59395822b8f49581e655deda  swarm/X49/scratch/ZUNIT-offQ.ms
904fd4576767de8eb053f9428d6ef2ebb319286039d0dccc956ab7054deeec27  swarm/X49/scratch/ZUNIT-offQ.ms.out
4be3f3a6ebf647cbb87ae337ab7e8f6929f6eecb350fc10965c590a2322019f1  swarm/X49/scratch/ZUNIT-offQ-lex.txt
ada00d4b03e235162683afe8ce883f685ab40dc2971b94fe0e4af1aa850279e0  swarm/X49/scratch/ZUNIT-full.ms
60f1d63acd4691c2ddc5565df40106c20d1d4c1f8614cf22406b253ae1379c0f  swarm/X49/scratch/ZUNIT-full.ms.out
