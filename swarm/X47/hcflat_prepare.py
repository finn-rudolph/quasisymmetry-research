# Last updated 2026-11-27 06:32 by X47
"""Regenerate the exact simple-root order-four coefficient ideal from the rational core."""
import argparse
from hashlib import sha256
from pathlib import Path
import pickle
from edgeforms import build
from hchart import transform
from hregular import main as coefficients

def run(args):
    ns,R,rows=build(args.core)
    rows=transform(R,rows)
    data=[{tuple(map(int,m)):(int(c.p),int(c.q)) for m,c in f.terms()} for f in rows]
    args.out.mkdir(parents=True,exist_ok=True)
    chart=args.out/'hchart.pkl'
    chart.write_bytes(pickle.dumps((ns,data)))
    path=args.out/'coefficients.pkl'
    coefficients(chart,path)
    print('exact coefficient input sha256',sha256(path.read_bytes()).hexdigest(),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('core');p.add_argument('out',type=Path)
    run(p.parse_args())
