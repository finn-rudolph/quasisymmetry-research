# Last updated 2026-11-27 00:27 by X47
"""The g=z=0 chart outside the sheet, and a linear-x elimination on z != 0."""
import sys
from edgeforms import build
from functools import reduce
from qslib import singular
from flint import fmpq

def output(label,rows,variables,guard):
    sc=[singular.ring(65521,variables+['iv']),singular.ideal(rows,char=65521),
        'ideal S=I,iv*('+guard+')-1;ideal B=std(S);',singular.emit('dim','dim(B)'),singular.emit('size','size(B)')]
    ans=singular.run('\n'.join(sc),timeout=70,max_rss_gb=2.6,cores='4-7')
    print(label,ans.summary(),ans.values if ans.ok else ans.reason,flush=True)
    return ans

def run(path):
    names,R,fs=build(path)
    x,z,w,h,s,g=R.gens();W=w-h**3*s
    narrow=[f.subs({'g':0,'z':0})/W for f in fs]
    row=narrow[7]/(h**4*s)
    lc=row.derivative('w')
    assert lc.is_constant()
    root=-(row-lc*w)/lc
    ns=[f.compose(x,z,root,h,s,g) for f in narrow]
    print('z=0,W != 0: exact w',root,'pivot constant',lc,flush=True)
    check=output('off sheet z=0 over hs units',ns,['x','h','s'],'h*s*('+singular.poly(root-h**3*s,char=65521)+')')
    if not check.ok:raise SystemExit(3)
    rows=[f.subs({'g':0}) for f in fs]
    c=rows[7]
    print('z != 0: row 7 w leading coefficient',c.derivative('w').derivative('w').factor(),flush=True)
    # The fixed h,s,g=0 specialization has at most one power of x in every row.
    A=[f.derivative('x') for f in rows];B=[f-a*x for a,f in zip(A,rows)]
    assert all(not f.degrees()[0] for f in A+B if f)
    cf=[c.subs({'w':0}),c.derivative('w').subs({'w':0}),c.derivative('w').derivative('w')/2]
    disc=cf[1]**2-4*cf[2]*cf[0]
    def factors(f):
        return [(str(q) if len(q)<30 else (len(q),tuple(map(int,q.degrees()))),e) for q,e in f.factor()[1]]
    print('quadratic discriminant',factors(disc),flush=True)
    divisor=reduce(lambda j,k:j.gcd(k),A)
    print('common x coefficient factor',factors(divisor),flush=True)
    A=[f/divisor if f else f for f in A]
    def strip(f):
        mon=f.term_content().monoms()[0]
        e=tuple(d if i in (1,3,4) else 0 for i,d in enumerate(mon))
        q=f/R.from_dict({e:1})
        lc=q.leading_coefficient()
        assert int(lc.p)%65521 and int(lc.q)%65521
        return q/lc
    small=[strip(c)]
    for i in range(len(A)):
        if i==7:continue
        for j in (5,6,0):
            if j>=i and i in (0,5,6):continue
            d=A[i]*B[j]-A[j]*B[i]
            if d:
                q=strip(d);small.append(q)
    small=list({str(f):f for f in small}.values())
    print('z != 0 common x minors',len(small),'smallest lengths',sorted(map(len,small))[:6],flush=True)
    print('smallest factorizations', [[(str(q) if len(q)<10 else (len(q),q.degrees()),e) for q,e in f.factor()[1]] for f in sorted(small,key=len)[:5]],flush=True)
if __name__=='__main__':run(sys.argv[1])
