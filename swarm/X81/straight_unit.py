import argparse
from straight_shear import make
from macaulay import unit
ap=argparse.ArgumentParser()
ap.add_argument('--order',type=int,default=12)
ap.add_argument('--degree',type=int,default=18)
ap.add_argument('--start',type=int,default=10)
a=ap.parse_args()
names,rows=make(a.order)
if not unit(rows,(1,1,2),a.degree,start=a.start):
    print('No certificate at this cutoff')
    raise SystemExit(3)
