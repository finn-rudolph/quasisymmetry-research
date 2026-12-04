"""Eliminate new profiles from the compatible eigenstrain on a straight-isotropic axis.
Cover u(0)!=0, then u(0)=0,w(0)!=0, with l=lambda/d either zero or nonzero.
"""
from axis_strain import straight,setup
from collections import defaultdict
import argparse
from fractions import Fraction as Q
from qslib import singular

def specialize(n,ch,p):
    chart='u' if ch.startswith('u') else 'w'
    nz=ch.endswith('+')
    old,prepared=straight(n,p,chart)
    grouped=defaultdict(dict)
    for j,r,b,eq in prepared:grouped[j][r,b]=eq
    # Coordinates on each chart, with v the normalized pressure at the magnetic axis.
    names={'u+':['g','h','v'],'u0':['g','t'],'w+':['g','l','s'],'w0':['g','v','s']}[ch]
    cast,gens=setup(names,p)
    x=dict(zip(names,gens))
    z=cast(0);one=cast(1)
    g=x['g']
    if ch=='u+':
        v=x['v'];h=x['h'];L=h*(v-cast(Q(1,2)))-v-cast(Q(1,2))
    if ch=='u0':v=cast(Q(-1,2))
    if ch=='w+':v=cast(Q(1,2))
    if ch=='w0':v=x['v']
    guard=g*v
    if ch=='u+':guard*=L
    if ch=='w+':guard*=x['l']
    lookup={'g':g,'v0':v,'ratio':(x.get('t',z) if chart=='u' else z),'l':x.get('l',z)}
    if chart=='w':lookup['s1']=x['s']
    def ev(f):
        if not f:return z
        arr=f.to_dict()
        if ch=='u+':
            powers=[m[1]-m[2] for m in arr]
            lower=min(powers[0]%2,min(powers)) # constant units in profile pivot rows are preserved
            assert all((i-lower)%2==0 for i in powers)
        out=z
        for m,c in arr.items():
            rt=cast(int(c) if p else Q(str(c)))*g**m[0]
            if ch=='u+':
                rt*=h**m[2]*L**((m[1]-m[2]-lower)//2)
            else:
                rt*=lookup['l']**m[1]*lookup['ratio']**m[2]
            for i,d in enumerate(m[3:],3):
                if d:rt*=lookup[old[i]]**d
            out+=rt
        return out
    defects=[]
    for j in range(1,n+1):
        rows=grouped[j]
        fresh=old[j+2]
        if j>=2 and fresh not in lookup:
            if chart=='u':
                key={2:(3,1),4:(3,3),5:(4,4),6:(3,5)}.get(j)
                if j==3:
                    rl=rows[4,0]-rows[3,2]*rows[3,2].context().gen(1)
                elif key:rl=rows[key]
                else:
                    rl=next(r for r in rows.values() if r.derivative(fresh).is_constant() and r.derivative(fresh))
            else:
                rl=next(r for r in rows.values() if r.derivative(fresh).is_constant() and r.derivative(fresh))
            pivot=rl.derivative(fresh)
            assert pivot and pivot.is_constant()
            lookup[fresh]=z
            # even parity, with a nonzero constant in the fresh coefficient, implies no division by l
            val=ev(rl)/(-cast(int(pivot.leading_coefficient()) if p else Q(str(pivot.leading_coefficient()))))
            lookup[fresh]=val
        for (rr,b),f in rows.items():
            value=ev(f)
            if value:
                defects.append(value)
        print('j',j,'nonzero',len(defects),'largest support',max((len(vv) for vv in defects),default=0),flush=True)
    return names,defects,guard

def main(a):
    names,rows,guard=specialize(a.n,a.chart,a.prime)
    txt=singular.ring(a.prime,names)+'\n'+singular.ideal(rows,variables=names,char=a.prime)+'\n'
    txt+='ideal G=std(I);\n'+singular.emit('guard','reduce(('+singular.poly(guard)+')^8,G)')+'\n'
    if a.basis:txt+=singular.emit('basis','G')+'\n'
    out=singular.run(txt,timeout=a.timeout,max_rss_gb=1.5)
    if not out.ok:
        print(out.reason,out.errors[:300]);raise SystemExit(3)
    print(out.values,flush=True)
    if out.values['guard']!='0':
        print('no exclusion with this guard power');raise SystemExit(3)
    print('PASS')
if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('chart',choices=['u+','u0','w+','w0'])
    ap.add_argument('n',type=int)
    ap.add_argument('--prime',type=int,default=0)
    ap.add_argument('--timeout',type=int,default=40)
    ap.add_argument('--basis',action='store_true')
    main(ap.parse_args())
