"""Verify local (regenerable) scratch against committed hashes and native-FLINT replay.
Use after replay.py. Exact polynomials or coefficientwise reduction mod p.
"""
from pathlib import Path
import json, random, hashlib
from time import monotonic
from flint import fmpq_mpoly, fmpq_mpoly_ctx
start=monotonic()
base=Path("swarm/M179")
folder=base/"scratch"
for line in (base/"scratch_sha256.txt").read_text().splitlines():
    sha,path=line.split()
    assert hashlib.sha256(Path(path).read_bytes()).hexdigest()==sha
print("all nine M179 scratch digests match scratch_sha256.txt")
profiles="b20 b11 b02 c30 c21 c12 c03 e40 e31 e22 e13 e04 g50 g41 g32 g23 g14 g05 j2 j4 I2 I4 I6 pp pp2 pp4".split()
S=["b20","b02","c30","c21","c03"]
x87=json.loads((folder/"review_fast_8.json").read_bytes())
names=x87["names"]
ctx=fmpq_mpoly_ctx.get(names)
def read(s):
    return fmpq_mpoly(s,ctx)
def check(label,prime=0,seed=0,keep=()):
    data=json.loads((folder/(label+".json")).read_bytes())
    d=data["depth"]
    rng=random.Random(seed)
    spec={key:rng.randrange(1,prime) for key in profiles} if prime else {}
    spec={k:v for k,v in spec.items() if k not in keep}
    def eq(expected,actual):
        a=read(expected)
        b=read(actual)
        if not prime:
            assert a==b
        else:
            diff=a.subs(spec)-b
            assert all(int(c.p)%prime==0 and int(c.q)%prime for c in diff.coeffs())
    assert d in (7,8)
    assert set(data["rows"])==set(x87["rows"])
    assert set(data["constraints"])==set(x87["constraints"])
    piv=[pair for pair in x87["pivots"] if int(pair[1][1:])<=d]
    assert piv==[pair for pair in data["pivots"] if int(pair[1][1:])<=d]
    for key in x87["constraints"]:
        eq(x87["constraints"][key],data["constraints"][key])
    for key in x87["rows"]:
        for j in range(d+1):
            eq(x87["rows"][key].get(str(j),"0"),data["rows"][key].get(str(j),"0"))
    for label0,key in piv:
        eq(x87["solved"][key],data["solved"][key])
    print(label, "prime,seed",prime,seed,"checks passed:",8*(d+1),"entries, 3 constraints,",len(piv),"solved jet values and ordered pivots")
check("review_fast_7")
check("exact_all")
for case in [("modp1",2147483647,1),("modp_2",1000000007,2),("modp_3",998244353,3),
             ("keep7",2147483647,7,S),("keep8",2147483647,11,S),("keep8b",1000000007,12,S)]:
    check(*case)
print("elapsed %.2fs"%(monotonic()-start))
