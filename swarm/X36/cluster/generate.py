"""Standalone clean-checkout generators; use swarm/sw run X36 locally."""
import argparse
import sys
from pathlib import Path

sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from line_model import main

ap=argparse.ArgumentParser()
ap.add_argument('--case',choices=['basic','generic','alpha','full','Rgeneric'],default='basic')
ap.add_argument('--stage',type=int,default=10)
ap.add_argument('--prime',type=int,default=32003)
args=ap.parse_args()
assert args.stage>=3
configs={
    'basic':('1,0,1,0,0,0,0',''),
    'generic':('1,2,1,1,2,7,3',''),
    'alpha':('1,0,1,0,0,0,0','alpha'),
    'full':('1,0,1,0,0,0,0','alpha,delta,d,c1,r'),
    'Rgeneric':('1,2,1,1,2,1,3',''),
}
pars,free=configs[args.case]
sys.argv=['line_model.py','--stage',str(args.stage),'--prime',str(args.prime),
          '--pars',pars,'--tag','cluster_'+args.case,'--compat-final','--cap','1000000000']
if args.case=='Rgeneric':sys.argv+=['--mode','R','--guards','pressure,flux,strain']
else:sys.argv+=['--zero-param','--guards','pressure']
if free:sys.argv+=['--free',free]
main()
