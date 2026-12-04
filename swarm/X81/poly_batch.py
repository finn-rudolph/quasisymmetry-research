"""Batch the finite polynomial-family chart screens, reporting unfinished charts."""
import argparse
from polynomial_strain import main
ap=argparse.ArgumentParser()
ap.add_argument('--prime',type=int,default=40009)
ap.add_argument('--order',type=int,default=5)
ap.add_argument('--timeout',type=int,default=10)
ap.add_argument('--branch',nargs='+',default=['d0','delta0'])
ap.add_argument('--chart',nargs='+',default=['u','w'])
ap.add_argument('--angular',nargs='+',default=['nz','zero'])
args=ap.parse_args()
failed=[]
for branch in args.branch:
    for chart in args.chart:
        for angular in args.angular:
            label=(branch,chart,angular)
            print('CHART',*label,flush=True)
            try:
                main(argparse.Namespace(n=args.order,prime=args.prime,chart=chart,
                    branch=branch,angular=angular,inspect=False,timeout=args.timeout,basis=False))
            except SystemExit as exc:
                failed.append(label)
print('FAILED',failed,flush=True)
if failed:raise SystemExit(3)
