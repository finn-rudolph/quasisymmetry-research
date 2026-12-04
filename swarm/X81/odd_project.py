"""Elimination of asymmetric cubic data on unrestricted diagonal Hessians."""
import argparse
from itertools import combinations
from odd_spectrum import system
from pure_resultant import clean,norm,necessary_res
from higher import setup
from qslib import singular

def shape(n,p):
    pol,units=system(n,p);ctx=pol[0][-1].context()
    h,s,ell,g,t,x=ctx.gens();units=units+[(4*g+1)*x-1]
    for i,row in [(0,(4,'even',1)),(4,(4,'even',0))]:
        f=next(f for m,k,y,f in pol if (m,k,y)==row)
        den=f.derivative(i);num=ctx.gen(i)*den-f
        assert den and not num.derivative(i) and clean(den,units,p).is_constant()
        print('pivot',row,'coefficient',den.factor(),flush=True)
        def sub(f):
            degree=int(f.degrees()[i]);grp=[{} for _ in range(degree+1)]
            for e,c in f.terms():grp[e[i]][e[:i]+(0,)+e[i+1:]]=c
            return clean(sum((ctx.from_dict(a)*num**j*den**(degree-j) for j,a in enumerate(grp) if a),ctx.constant(0)),units,p)
        pol=[(m,k,y,z) for m,k,y,f in pol if (z:=sub(f))]
    names=['ell','g','x','s'];raw,vs=setup(names,p);ring=vs[0].context()
    pol=[(m,k,y,ring.from_dict({(e[2],e[3],e[5],e[1]):c for e,c in f.terms()})) for m,k,y,f in pol]
    return names,pol,[vs[0],vs[1],vs[2],vs[2]-1,(4*vs[1]+1)*vs[2]-1]

if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--n',type=int,default=6);ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--solve',action='store_true');ap.add_argument('--generic',action='store_true')
    a=ap.parse_args();names,pol,units=shape(a.n,a.prime);ell,g,x,s=pol[0][-1].context().gens()
    for m,k,y,f in pol:
        print(m,k,y,'degrees',f.degrees(),flush=True)
        if f.degrees()[3]==1:print('s coefficient',f.derivative(3).factor(),flush=True)
    if a.solve:
        guard=ell*g*x*(x-1)*((4*g+1)*x-1)
        code=singular.ring(a.prime,names)+'\n'+singular.ideal([f for _,_,_,f in pol],char=a.prime)+'\nideal G=std(I);\n'
        code+=singular.emit('guard','reduce(('+singular.poly(guard)+')^12,G)')
        rr=singular.run(code,timeout=35,max_rss_gb=1.35)
        if not rr.ok or rr.values.get('guard')!='0':
            print('UNFINISHED',rr.summary());raise SystemExit(3)
        print('zero guard remainder',rr.summary(),flush=True)
    if a.generic:
        ctx=ell.context();gs=None;attain=False
        for (m,k,y,f),(z,t,b,q) in combinations(pol,2):
            E=clean(necessary_res(f,q,3),units,a.prime)
            if not E:continue
            spec=E.compose(ctx.constant(2),ctx.constant(3),x,s)
            print('X degrees universal/special',E.degrees()[2],spec.degrees()[2],flush=True)
            if spec:
                attain|=E.degrees()[2]==spec.degrees()[2]
                gs=spec if gs is None else norm(gs.gcd(spec),a.prime)
                if attain and gs.is_constant():break
        if not attain or gs is None or not gs.is_constant():
            print('UNFINISHED generic');raise SystemExit(3)
        print('generic unit with all exponents',flush=True)
    print('PASS')
