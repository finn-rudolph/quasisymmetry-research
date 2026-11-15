"""Extend the saved modular lifts with deterministic large primes."""
import argparse
from sympy import nextprime
from modular_bezout import recover

ap=argparse.ArgumentParser()
ap.add_argument('model')
ap.add_argument('--tag',required=True)
ap.add_argument('--count',type=int,default=80)
ap.add_argument('--seconds',type=int,default=300)
args=ap.parse_args()
primes=[32003,32009,65521,65537,1000000007,1000000009]
p=primes[-1]
for i in range(args.count):
    p=int(nextprime(p));primes.append(p)
recover(args.model,args.tag,primes,60,args.seconds,2,False)
