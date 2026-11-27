# Last updated 2026-11-27 06:22 by X47
"""Calibrate order-four flatness on z fibres of the simple-root open, with s still symbolic."""
import argparse
from flint import fmpq
from qslib import msolve, singular
from structure import polynomials

P=65521

def data(path,z0):
    _,R,rows=polynomials(path)
    x,z,s,a=R.gens()
    fs=[f.subs({'z':z0}) for f in rows]
    E=fs[0]
    q=E.derivative(0)
    b=E-x*q
    assert not b.degrees()[0] and not q.degrees()[0] and q
    def strip(f,guards):
        for g in guards:
            while f and not f%g:f=f/g
        return f
    out=[]
    pivot=strip(q,[s])
    for f in fs[1:]:
        D=int(f.degrees()[0])
        result=R.constant(0)
        for j in range(D+1):
            component=R.from_dict({(0,)+m[1:]:u for m,u in f.terms() if m[0]==j})
            result+=component*(-b)**j*q**(D-j)
        result=strip(result,[s,pivot])
        if result:out.append(result)
    return out,s*pivot

def run(a):
    for z0 in a.z:
        assert all(int(q.p)%P and int(q.q)%P for q in [z0,8*z0-1,24*z0-1,32*z0-1])
        rows,guard=data(a.coefficients,z0)
        names=['s','a','iv']
        sc=[singular.ring(0,names,name='RQQ'),singular.ideal(rows),
            'ideal J=I,iv*('+singular.poly(guard)+')-1;',
            'option(redSB);ideal B=std(J);',singular.emit('size_Q','size(B)'),singular.emit('len_Q','vdim(B)'),
            'int i;for(i=1;i<=size(B);i++){B[i]=B[i]/leadcoef(B[i]);}',
            singular.emit('Qbasis','string(B)')]
        ans=singular.run('\n'.join(sc),timeout=a.seconds,max_rss_gb=2.5,cores='4-7')
        print('z',z0,'exact Q',ans.summary(),{k:v for k,v in ans.values.items() if k!='Qbasis'} if ans.ok else ans.reason,flush=True)
        if not ans.ok:continue
        qs=[msolve.parse_polynomial(f,names) for f in ans.values['Qbasis'].split(',') if f!='0']
        bad=sum(c.denominator%P==0 for f in qs for c in f.values())
        if bad:
            print('z',z0,'p-nonintegral coefficients in Q basis',bad,flush=True)
            continue
        r=[singular.ring(P,names),singular.ideal(rows,char=P),
            'ideal J=I,iv*('+singular.poly(guard,char=P)+')-1; option(redSB);ideal B=std(J);',
            singular.ideal(qs,char=P,name='QB',variables=names),
            'attrib(QB,"isSB",1);',
            singular.emit('size_p','size(B)'),singular.emit('len_p','vdim(B)'),
            singular.emit('same','size(reduce(QB,B))==0 && size(reduce(B,QB))==0')]
        ans=singular.run('\n'.join(r),timeout=30,max_rss_gb=2.5,cores='4-7')
        print('z',z0,'at p',ans.summary(),ans.values if ans.ok else (ans.reason,ans.output[-500:]),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('coefficients');p.add_argument('--z',nargs='+',type=fmpq,default=[fmpq(13)])
    p.add_argument('--seconds',type=int,default=65);run(p.parse_args())
