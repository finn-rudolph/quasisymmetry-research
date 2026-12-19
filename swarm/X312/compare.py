"""Internal cross-check. The two programs share no reconstruction code."""
from contextlib import redirect_stdout
import io
import traceback
from curl import Disk
from conic import Branch


def test(a):
    s = Disk(a)
    s.prepare()
    b = Branch(a)
    with redirect_stdout(io.StringIO()):
        b.lower()
        b.add(5)

    def convert(z):
        d = [0]*len(s.names)
        idx = [s.names.get(n) for n in b.names]
        out = {}
        for mon,c in z.to_dict().items():
            for j,h in zip(idx,mon):
                if j is None:
                    assert not h
                else:
                    d[j] = h
            out[tuple(d)] = c
        return s.ctx.from_dict(out)

    def lift(n, j, l):
        diff = j-l
        assert diff % 2 == 0
        t = s.K if diff >= 0 else s.g["Ki"]
        return convert(n)*t**(abs(diff)//2)*(s.om*s.B)**l

    def before(n,j,l=0):
        return convert(b.raw.get((n,j,l), b.Z))

    for m in (2,3,4,5):
        s.step(m)
        if m < 5:
            for p,z in zip(s.V[m], b.geo.V[m]):
                ref = s.O
                for d in range(m+1):
                    for (_,j,l), f in b.collect("X", b.r.coeff(z,m-d,d)).items():
                        ref += lift(f,j,l)*s.u**(m-d)*s.v**d
                assert s.reduce(ref-p) == 0, (a,m, "shape")
    for nm,row in s.data.items():
        ref = sum((lift(f,j,l) for (h,j,l), f in b.raw.items() if h == nm), s.O)
        assert s.reduce(ref-row) == 0, (a,nm,"row")
    print("Both shape recurrences and six lower rows match at speed",a,flush=True)
    A, o = s.A, s.om
    if a == 1:
        ref = {"H":before("Q5",-4),
               "L":s.reduce(before("Q5",0)-2*o*before("C52",0)
                    +4*A*o*before("C52",2)/3 - 4*A*o**2*before("C53",1,1)
                    +8*(3*A**2+1)*o*before("C52",4)/3)}
    else:
        ref = {"B":s.reduce(before("C52",4)-(5*A*A+1)*before("C52",8))}
    assert ref == s.projections(), (a, "projection")
    print("All projected coefficients before any lower pivots agree:",[(k,len(v)) for k,v in ref.items()])


if __name__ == "__main__":
    try:
        if not __debug__:
            raise RuntimeError("Run with assertions enabled")
        test(1)
        test(2)
        print("PASS. Internal comparison using K,B and k,w respectively.")
    except Exception:
        traceback.print_exc()
        raise SystemExit(3)
