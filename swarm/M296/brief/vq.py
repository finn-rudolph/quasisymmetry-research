"""M296 brief first test: the V row Q=R20 in terms of F=1/K+K X^2 and G=p^2+Y^2.
Uses X157 vrows (X151 generators). Prints Q, then Q - c*(D^2 G) - ... reduction attempt:
which jets of p,Y occur, and whether the top part is the radial factor p P2 + Y T2."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path('swarm/X157').resolve()))
import vrows
r,F=vrows.source(top=3) if False else vrows.source()
Q=F['Q']
g=r.g
print('gens',list(g.keys())[:60])
print('Q terms',len(Q))
print('Q =',Q)
