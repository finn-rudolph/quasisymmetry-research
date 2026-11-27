Last updated 2026-11-27 14:44 by X49

Reproduction for the continuation. All commands run from the repository
root through swarm/sw on lane X49, cores 4–7. Initial systems are at
65521. The raw and exact core hashes agree with the first turn.

Guarded top-down projections:
  for L in 7 6 5 4; do swarm/sw run X49 swarm/X49/partial49.py "$L"; done
  for L in 7 6 5; do swarm/sw run X49 swarm/X49/projface49.py "$L"; done
  swarm/sw run X49 swarm/X49/projcontrol49.py
The vertical P_6 rank with s fixed is reproduced independently by the
P_6 kernel targets within projctrl.txt. To reproduce the vertical-only
Singular log run:
  swarm/sw run X49 swarm/X49/projface49.py 6 --vertical

Finite P_6 charts (run shape generation before their checks):
  for B in z0 z8; do
    swarm/sw run X49 swarm/X49/six49.py "$B"
    swarm/sw run X49 swarm/X49/six49.py "$B" --q
    swarm/sw run X49 swarm/X49/sixrank49.py "$B"
  done
  swarm/sw run X49 swarm/X49/sixrank49.py z0 --q
  swarm/sw run X49 swarm/X49/z8taylor49.py
  swarm/sw run X49 swarm/X49/z8elim49.py --test
  swarm/sw run X49 swarm/X49/z8elim49.py --last
  swarm/sw run X49 swarm/X49/z8graph49.py

Earlier pole chains:
  swarm/sw run X49 swarm/X49/k4pole49.py --link
  swarm/sw run X49 swarm/X49/k4pole49.py --h-link
  swarm/sw run X49 swarm/X49/lowprobe49.py
  swarm/sw run X49 swarm/X49/simul49.py
  swarm/sw run X49 swarm/X49/rawtop49.py 4
  swarm/sw run X49 swarm/X49/rawtop49.py 5

Bounded-core k3v0 pole:
  swarm/sw run X49 swarm/X49/qpath49.py
  swarm/sw run X49 swarm/X47/hscorner.py swarm/X47/scratch/coreq.pkl > swarm/X49/scratch/rerun_hscorner.txt
  swarm/sw run X49 swarm/X47/hszfan.py swarm/X47/scratch/coreq.pkl --centre 0 --centre 1/8 > swarm/X49/scratch/rerun_hszfan.txt
  swarm/sw run X49 swarm/X47/hsover.py swarm/X47/scratch/coreq.pkl > swarm/X49/scratch/rerun_hsover.txt
  swarm/sw run X49 swarm/X49/qfans49.py
  swarm/sw run X49 swarm/X49/qwall49.py swarm/X47/scratch/coreq.pkl
  swarm/sw run X49 swarm/X49/qwall2_49.py swarm/X47/scratch/coreq.pkl

Jet infinity:
  swarm/sw run X49 swarm/X49/corepole49.py swarm/X47/scratch/coreq.pkl k3v3 --control
  swarm/sw run X49 swarm/X49/corepole49.py swarm/X47/scratch/coreq.pkl k3v1
  swarm/sw run X49 swarm/X49/corepole49.py swarm/X47/scratch/coreq.pkl k4v4
  swarm/sw run X49 swarm/X49/cornerinf49.py swarm/X47/scratch/coreq.pkl > swarm/X49/scratch/corner_inf.txt
  swarm/sw run X49 swarm/X49/cornerrefine49.py swarm/X47/scratch/coreq.pkl swarm/X49/scratch/corner_inf.txt

SHA-256 of source and regenerable inputs, outputs and reruns:
a8059a6b1d83d555eacfe6dc128e232d4e9ae52a12696d9dbbd06b6cdd8a411e  swarm/X47/scratch/coreq.pkl
d38c6313d9757b87d397920bf98d892ff77ded88e2b71b7f17fe90c71afb1c3c  swarm/X49/scratch/rawq49.pkl
6060e5691459aa5131dc4afcb46420166f73bcbe8d5ebdfeef4cfd99ece652cd  swarm/X49/scratch/partial4.pkl
d11131b32041013187d65937356597b4d1702e79d92999190444e6eb2550f171  swarm/X49/scratch/partial5.pkl
b1edf3eec3f1c96b10a9b3f38d6cb2b656696ac90671d50ada2130d1dc8ba717  swarm/X49/scratch/partial6.pkl
f69a3dc0629e049d98182a4d00055c0428e6072a9099ce8cecc20bf6d62ba3ed  swarm/X49/scratch/partial7.pkl
79a5d3682091be2ee85d0e72ad4c501f1ac713e8ab9a498b9bf677ddb89f8db6  swarm/X49/scratch/six_z0_0_lex.txt
b78c7534b1cc2ea113a998585b1aaa729596d63b2e18a6bc4a80c592fcb4a6e8  swarm/X49/scratch/six_z0_65521_lex.txt
991f5dfbe144c1d07b208d40f0c626060c2c0d4877f93046be05aaacb2e98bc9  swarm/X49/scratch/six_z8_0_lex.txt
8106ab301ff123448557b74ec5b26dd6c97dd3909aa2c771018dadb1de557389  swarm/X49/scratch/six_z8_65521_lex.txt
7d8e4a52c3940fd6d4250b2323419eefb9e029816f9a89774ac4bc75d3d0595a  swarm/X49/scratch/z8wall_elim.ms
738383ae81445e2dce486d8d272c4b84c10a598393e8ada26655f36d7a004332  swarm/X49/scratch/z8wall_elim.ms.out
7769baa684943db7ed0a987468008bcd7609c35bb80522ff308a651b3146dfd2  swarm/X49/scratch/rerun_hscorner.txt
a2629860d02e1ca8fc93c4c2fe930ac2e476031687f750beae8dac04240fbeac  swarm/X49/scratch/rerun_hszfan.txt
782e5285165c4dfd40b5694887c141efd96d4534222c721e021d3c7eb1681741  swarm/X49/scratch/rerun_hsover.txt
7769baa684943db7ed0a987468008bcd7609c35bb80522ff308a651b3146dfd2  swarm/X47/hscorner.txt
a2629860d02e1ca8fc93c4c2fe930ac2e476031687f750beae8dac04240fbeac  swarm/X47/hszfan.txt
782e5285165c4dfd40b5694887c141efd96d4534222c721e021d3c7eb1681741  swarm/X47/hsover.txt
8b74c8622d0cfc98fdcb62ced1b3c75e2c43c7f12b2a85185f74f56d67f02ef5  swarm/X49/scratch/corner_inf.txt
