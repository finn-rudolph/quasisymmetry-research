# Last updated 2026-11-22 17:44 by X41 (Codex), moving-family assistant
"""Regularize the last h-pole by the natural free-tail coordinate b8."""
import hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic
HERE=Path(__file__).resolve().parent

def main():
    t=time.time();source=HERE/'runs/candidate_hcancel.json';d=json.loads(source.read_text())
    names=['h0','g0','a2v','a3v','b8'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    h,g,x,y,b=ctx.gens();zero,one=ctx.constant(0),ctx.constant(1)
    parse=lambda s:parse_generic(s.replace('a8v','b8'),ctx,names)
    def norm(n,d):
        if not n:return zero,one
        z=n.gcd(d);n=n/z;d=d/z;c=d.leading_coefficient();return n/c,d/c
    q=json.loads((HERE/'runs/quadratic_elimination.json').read_text());F,G=[parse(q[k]) for k in ['F','G']]
    ath0=lambda f:f.compose(zero,g,x,y,b)
    F0,G0=ath0(F),ath0(G)
    def plus(a,c):return norm(a[0]*c[1]+c[0]*a[1],a[1]*c[1])
    def times(a,c):return norm(a[0]*c[0],a[1]*c[1])
    def coefficients(f):
        ds={}
        for m,co in f.to_dict().items():
            assert not m[0] and not m[4]
            key=(m[2],m[3]);mm=list(m);mm[2]=mm[3]=0
            ds.setdefault(key,{})[tuple(mm)]=co
        return {k:ctx.from_dict(v) for k,v in ds.items()}
    def representation(N):
        fm=[one,x,y,x*x,x*y,y*y];gm=[one,x,y]
        basis=[m*F0 for m in fm]+[m*G0 for m in gm]
        cols=[coefficients(f) for f in basis];rhs=coefficients(N)
        mons=sorted(set(rhs).union(*(set(c) for c in cols)),reverse=True)
        rows=[[(c.get(m,zero),one) for c in cols]+[(rhs.get(m,zero),one)] for m in mons]
        at=0;pivots=[]
        for j in range(len(basis)):
            options=[(len(rows[k][j][0]),k) for k in range(at,len(rows)) if rows[k][j][0]]
            if not options:continue
            k=min(options)[1];rows[k],rows[at]=rows[at],rows[k]
            n,d=rows[at][j];rows[at]=[times(v,(d,n)) for v in rows[at]]
            for k in range(len(rows)):
                if k!=at and rows[k][j][0]:
                    nn,dd=rows[k][j];rows[k]=[plus(v,times((-nn,dd),w)) for v,w in zip(rows[k],rows[at])]
            pivots.append(j);at+=1
        assert not any(all(not v[0] for v in r[:-1]) and r[-1][0] for r in rows),'N0 not in small FG span'
        sol=[zero]*len(basis)
        for i,j in enumerate(pivots):sol[j]=rows[i][-1][0]/rows[i][-1][1]
        A=sum((c*m for c,m in zip(sol[:6],fm)),zero);B=sum((c*m for c,m in zip(sol[6:],gm)),zero)
        assert N==A*F0+B*G0
        return A,B
    N=parse(d['normal_maps']['s7v']['numerator']).compose(zero,g,x,y,b)
    c=N.derivative(4);assert c==-4*g**7
    pn,pd=norm(-(N-c*b),c);assert pn.degrees()[4]==0
    an=pn+h*b*pd;ad=pd
    maps={};tail_derivatives={};corrections=[]
    for name,row in d['normal_maps'].items():
        n,den=parse(row['numerator']),parse(row['denominator'])
        if n.degrees()[4]>0:
            assert n.degrees()[4]==1;co=n.derivative(4);raw=(n-co*b)*ad+co*an;rawden=den*ad
        else:raw,rawden=n,den
        nn,dd=norm(raw,rawden);assert raw*dd==nn*rawden
        if dd.degrees()[0]>0:
            A,B=representation(ath0(nn));corrected=nn-A*F-B*G
            assert not ath0(corrected)
            corrections.append({'variable':name,'before_numerator':str(nn),'before_denominator':str(dd),'F_multiplier':str(A),'G_multiplier':str(B)})
            nn,dd=norm(corrected,dd)
        assert dd.degrees()[0]==0 and not any(dd.degrees()[2:]),('unexpected pole',name,str(dd))
        maps[name]={'numerator':str(nn),'denominator':str(dd)}
        if nn.degrees()[4]>0:tail_derivatives[name]=str(nn.derivative(4)/dd)
        print('REGULAR',name,'terms',len(nn),'den',str(dd),flush=True)
    assert tail_derivatives=={'s7v':'-4','ni8':'1/2'}
    bg={name:{'numerator':str(parse(v['numerator'])),'denominator':str(parse(v['denominator']))} for name,v in d['background_maps'].items()}
    bg['a8v']={'numerator':str(an),'denominator':str(ad)}
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(source.read_bytes()).hexdigest(),'names':names,
         'background_maps':bg,'normal_maps':maps,'tail_shift':{'Psi_numerator':str(pn),'Psi_denominator':str(pd),'map':'a8=Psi(g,a2,a3)+h*b8'},
         'tail_normal_derivatives':tail_derivatives,
         'final_FG_corrections':corrections,
         'scope':'Maps have onlyg denominators. Equivalent tail parameterization for h!=0; at h=0 fixes a8=Psi and lets b8 parametrize the genuine normal tail. High-normal corrections are moduloF,G. Original-J forward check remains necessary.',
         'elapsed_seconds':time.time()-t}
    dest=HERE/'runs/candidate_regular.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<2000000
    print('DONE',dest.name,'bytes',dest.stat().st_size,'seconds',round(time.time()-t,3),'tail',tail_derivatives,flush=True)

if __name__=='__main__':main()
