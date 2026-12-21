"""Constant core shift, four periods and a rounder meridian.

MALLOC_ARENA_MAX=2 SW_MEM_GB=2 SW_THREADS=1 SW_ULIMIT=1 swarm/sw run X335 swarm/X335/offset_example.py --level stable
"""
import argparse
import sys
import time
from compare_shear import run as compare
from offset import OffsetGraph
from sheared_example import generate, ShearedExample

L,DELTA,A,C,M,AMPLITUDE=1/8,1/48,1.,16.,4,96
LAST=.90*DELTA
SAMPLES=(-.110,-.090,-.061,-.028,-.020,-.0175,-.015,-.013,-.009,-.005,0.,
         .003,.006,.009,.012,.014,.016,.018,LAST)
LEVELS={
    'trial': (6,10,1.9,24,8,184,68,84,.64),
    'stable': (8,12,1.63,30,11,232,82,132,.60),
    'compare': (9,15,1.55,40,15,240,78,140,.58),
}

def reference(nt):
    return OffsetGraph(delta=DELTA,a=A,c=C,n=nt,ntheta=256,modes=64).solve(DELTA*1.12)


class OffsetExample(ShearedExample):
    def __init__(self,level='stable',force=False):
        print(f"Offset example, delta={DELTA}, a={A}, c={C}, A_b={AMPLITUDE}, m={M}",flush=True)
        file=generate(level,force,reference,DELTA,AMPLITUDE*DELTA**3,
                      M,LEVELS,'data_offset_')
        self.load(file,reference)
        print(f"Core I^2 shift {self.ref.offset:.15f}",flush=True)
        if self.vlast.min()<=LAST:
            print("Requested flux torus extends beyond the calculation")
            sys.exit(3)


if __name__=="__main__":
    parser=argparse.ArgumentParser()
    parser.add_argument('--level',default='stable',choices=LEVELS)
    parser.add_argument('--fresh',action='store_true')
    group=parser.add_mutually_exclusive_group()
    group.add_argument('--check',action='store_true')
    group.add_argument('--compare',action='store_true')
    args=parser.parse_args()
    start=time.monotonic()
    if args.compare:
        compare(OffsetExample,SAMPLES,LAST,na=48,nt=320)
    else:
        e=OffsetExample(args.level,force=args.fresh or not args.check)
        if args.check:
            from check_volume import check_samples
            check_samples(e.time_grid(384),48,20,SAMPLES,L)
    print(f"Completed in {time.monotonic()-start:.1f} s")

