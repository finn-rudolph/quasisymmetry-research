"""Verify the two-fold syzygy killing both axial intersections, from raw rows."""
import argparse
import ast
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
from math import gcd, lcm
from pathlib import Path
import sympy as s

from critical_second import Two
from qslib import singular

HERE=Path(__file__).resolve().parent
ROWS=('H30','W30','W31','H40','H41','H42')
PROFILE=((),(('omF',1),),(('hF',1),('omG',1)),(('hF',1),),(('hFF',1),))
DEFICIT=(0,0,1,2,2)


def normalized(f,m,profile,weight=None):
    """Write the specified profile coefficient in Q(r)[U,V,z,X] at c=1."""
    coeff=defaultdict(Fraction)
    weights=set()
    for e,q in f.terms():
        pars=tuple((k,v) for k,v in zip(m.r.names()[8:],e[8:]) if v)
        assert pars in PROFILE
        if pars!=profile:continue
        weights.add(e[0]-e[1]+e[2]-e[3]+e[4]-e[7])
        coeff[e[2]-e[3],e[4],e[5],e[6],e[7]]+=Fraction(int(q.numerator),int(q.denominator))
    if not coeff:return '0',weight
    assert len(weights)==1
    w=next(iter(weights))
    assert weight is None or weight==w,(w,weight)
    terms=[]
    for ex,v in coeff.items():
        prod=[f'({v})']
        for k,n in zip(('r','X','U','V','z'),ex):
            if n:prod.append(f'(1/{k}^{-n})' if n<0 else f'{k}^{n}')
        terms.append('*'.join(prod))
    return '+'.join(terms),int(w)


def read_vector(path,cols):
    lines=path.read_text().splitlines()
    assert list(ROWS)==ast.literal_eval(lines[0].removeprefix('Rows '))
    entries={}
    for ln in lines[1:]:
        _,i,j,eq=ln.split(' ',3)
        if int(j) in cols:entries[int(i),cols.index(int(j))+1]=eq
    assert set(j for i,j in entries)==set(range(1,len(cols)+1))
    return entries


def relations(m,rows,entries,nn):
    p0=[];p1=[[] for _ in PROFILE];ws=[]
    for p,q,h in rows.values():
        pp,w=normalized(p,m,())
        ws.append(w);p0.append(pp)
        for j,pr in enumerate(PROFILE):
            expr,_=normalized(q,m,pr,w+2-DEFICIT[j])
            p1[j].append(expr)
    body='ring B=(0,r),(U,V,z,X),dp; short=0; ideal P='+','.join(p0)+';\n'
    body+=f'matrix Cvec[{len(ROWS)}][{nn}];\n'
    for (i,j),eq in entries.items():body+=f'Cvec[{i},{j}]={eq};\n'
    body+='ideal verifyall=ideal(matrix(P)*Cvec);\n'+singular.emit('leading','size(verifyall)')+'\n'
    for j,vals in enumerate(p1):
        body+=f'ideal Q{j}='+','.join(vals)+f'; matrix F{j}=matrix(Q{j})*Cvec; matrix H{j}=lift(module(matrix(P)),module(F{j}));\n'
        body+=f'ideal test{j}=ideal(matrix(P)*H{j}-F{j});\n'+singular.emit('lift'+str(j),'size(test'+str(j)+')')+'\n'
    for b,coords in [('axial',['(1+r)/(8*r)','0','(1+r)/(64*r^2)','-6*r']),('reflected',['0','(1+r)/8','0','-6'])]:
        body+='ring C'+b+'=(0,r),(y),dp; short=0; map ev=B,'+','.join(coords)+'; int i,j;\n'
        for key in ['Cvec',*[f'H{j}' for j in range(len(PROFILE))]]:
            body+=f'matrix M{key}=ev({key}); for(i=1;i<=nrows(M{key});i++){{for(j=1;j<=ncols(M{key});j++){{if(M{key}[i,j]!=0){{print("VAL {b} {key} "+string(i)+" "+string(j)+" "+string(M{key}[i,j]));}}}}}}\n'
    out=singular.run(body,timeout=30,max_rss_gb=1)
    print(out.summary(),flush=True)
    if not out.ok:print(out.error_lines[:8]);raise SystemExit(3)
    assert all(out.values[k]=='0' for k in ['leading',*[f'lift{j}' for j in range(len(PROFILE))]])
    print('checked full polynomial identities',out.values,flush=True)
    coeffs={};r=s.Symbol('r')
    for ln in out.output.splitlines():
        if ln.startswith('VAL '):
            _,b,k,i,j,v=ln.split(' ',5)
            coeffs[b,k,int(i)-1,int(j)-1]=s.sympify(v.replace('^','**'),locals={'r':r})
    return ws,coeffs


def independent_weight_zero(branch,m,rows,ws,coefficients,ncols):
    c,ic,d,id_,x,U,V,Z,b=m.r.gens()[:9]
    sub=list(m.r.gens())
    if branch=='axial':sub[4:8]=[-6*d,(c+d)*id_/8,m.zero,(c+d)*id_**2/64]
    else:sub[4:8]=[-6*c,m.zero,(c+d)*ic/8,m.zero]
    names=m.r.names()[8:]
    r=s.Symbol('r')
    def group(f,w,pr=()):
        shift=[dict(pr).get(k,0) for k in names]
        out=defaultdict(list)
        for e,q in f.terms():
            if int(e[0]-e[1]+e[2]-e[3])!=w:continue
            key=tuple((k,int(n)+j) for k,n,j in zip(names,e[8:],shift) if n+j)
            out[key].append(s.Rational(int(q.numerator),int(q.denominator))*r**int(e[2]-e[3]))
        return {k:s.Add(*v) for k,v in out.items()}
    layers={}
    for i,(pp,q,h) in enumerate(rows.values()):
        q=m.red(q.compose(*sub));h=m.red(h.compose(*sub))
        for j,pr in enumerate(PROFILE):layers[f'H{j}',i]=-1,group(q,ws[i]+2+DEFICIT[j],pr)
        layers['Cvec',i]=1,group(h,ws[i]+4)
    results=[]
    for j in range(ncols):
        result=defaultdict(list)
        for (k,i),(sgn,val) in layers.items():
            factor=sgn*coefficients.get((branch,k,i,j),0)
            if not factor:continue
            for ex,y in val.items():result[ex].append(factor*y)
        result={k:s.cancel(s.Add(*v)) for k,v in result.items()}
        result={k:v for k,v in result.items() if v!=0}
        if not result:
            print(branch,'column',j+1,'zero weight-zero defect',flush=True);results.append([]);continue
        of=(('omF',1),); lf=(('lFF',1),); hg=(('hF',1),('lGG',1)); ho=(('hF',1),('omG',2))
        assert set(result)<=set([(),of,lf,hg,ho]),result.keys()
        assert result.get(lf,0)==result.get(hg,0)==result.get(ho,0)
        vv=[result.get(k,s.Integer(0)) for k in (lf,of,())]
        den=s.lcm([s.denom(v) for v in vv]); polys=[s.Poly(s.cancel(v*den),r,domain=s.QQ) for v in vv]
        gd=polys[0].gcd(polys[1]).gcd(polys[2]); polys=[x.exquo(gd) for x in polys]
        basis=[]
        for ep in range(max(x.degree() for x in polys)+1):
            v=[x.nth(ep) for x in polys]; den=lcm(*(int(t.q) for t in v)); v=[int(t*den) for t in v]
            div=gcd(*v)
            if not div:continue
            v=[t//div for t in v]
            if next(t for t in v if t)<0:v=[-t for t in v]
            basis.append(tuple(v))
        rank=s.Matrix(basis).rank()
        print(branch,'column',j+1,'primitive coefficient triples [Y,omF,1]',basis,'rank',rank,flush=True)
        results.append(basis)
    return results


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--vectors',type=Path,default=HERE/'critical_axis_vector.txt')
    ap.add_argument('--columns',type=int,nargs='+',default=[1])
    args=ap.parse_args()
    print('vector',args.vectors.name,'sha256',sha256(args.vectors.read_bytes()).hexdigest(),flush=True)
    m=Two(); rows=m.second(ROWS)
    entries=read_vector(args.vectors,args.columns); ws,co=relations(m,rows,entries,len(args.columns))
    for branch in ['axial','reflected']:
        allb=independent_weight_zero(branch,m,rows,ws,co,len(args.columns))
        assert s.Matrix([row for basis in allb for row in basis]).rank()==3
    print('Both residue systems force [Y,omF,1] = [0,0,0].',flush=True)


if __name__=='__main__':main()
