# Last updated 2026-11-22 17:16 by X41 (Codex)
"""Light exact specialization, real-root and arithmetic Galois controls.
No GB. All counts concern the constructed conditional finite-flat family.
"""
import hashlib,json,os,resource,subprocess,time
os.environ['SYMPY_GROUND_TYPES']='python'
from pathlib import Path
from fractions import Fraction
from flint import fmpq,fmpq_poly,nmod_poly
import sympy as sp
from shape_check import parsed,poly_coeffs,coefficients
HERE=Path(__file__).resolve().parent

def spec(terms,h,g):
    out={}
    for c,m in terms:
        assert set(m)<= {'h0','g0','a2v'}
        k=m.get('a2v',0)
        out[k]=out.get(k,fmpq(0))+c*h**m.get('h0',0)*g**m.get('g0',0)
    return poly_coeffs(out)

def real_count(f):
    chain=[f,f.derivative()]
    while chain[-1]:
        r=-(chain[-2]%chain[-1])
        if not r:break
        # Positive scaling controls coefficient size and preserves Sturm signs.
        r=r/abs(r[r.degree()]);chain.append(r)
    variations=[]
    for plus in (False,True):
        signs=[]
        for q in chain:
            s=1 if q[q.degree()]>0 else -1
            if not plus and q.degree()%2:s=-s
            signs.append(s)
        variations.append(sum(a!=b for a,b in zip(signs,signs[1:])))
    return variations[0]-variations[1]

def main():
    start=time.time();src=HERE/'runs'/'quadratic_elimination.json'
    data=json.loads(src.read_text());P=parsed(data['P']);U=parsed(data['U'])
    moving=json.loads((HERE/'runs'/'moving_family.json').read_text())
    pairs=[('1','6'),('1','19')]+[(q['h'],q['g']) for q in moving['results']]
    rows=[]
    for hs,gs in pairs:
        h,g=fmpq(hs),fmpq(gs);f=spec(P,h,g);u=spec(U,h,g)
        assert f.degree()==9 and f.gcd(u).degree()==0
        sf=f.gcd(f.derivative()).degree()==0
        assert sf
        row={'h':hs,'g':gs,'degree':9,'graph_unit':True,'squarefree':True,
             'real_count_sturm':real_count(f),'elliptic':g*(g-4*h)>0}
        if (hs,gs) in [('1','5'),('1','6'),('1','3')]:
            t=sp.Symbol('t');sfpoly=sp.Poly.from_list(
                [sp.Rational(str(c)) for c in reversed(f.coeffs())],t)
            independent=int(sfpoly.count_roots(-sp.oo,sp.oo))
            assert independent==row['real_count_sturm']
            disc=sp.discriminant(sfpoly)
            row['independent_real_count']=independent
            row['discriminant_sign']=int(sp.sign(disc))
            assert row['discriminant_sign']==(-1)**((9-independent)//2)
        if (hs,gs)==('1','6'):
            fac=f.factor();row['Q_factor_degrees']=[[q.degree(),int(e)] for q,e in fac[1]]
            independent_factors=sp.factor_list(sfpoly)[1]
            assert [(q.degree(),int(e)) for q,e in independent_factors]==[(9,1)]
            row['coefficients']=coefficients(f)
            assert row['Q_factor_degrees']==[[9,1]]
            modular=[]
            for p in (65521,65519):
                values=[]
                for c in f.coeffs():
                    q=Fraction(str(c));assert q.denominator%p
                    values.append((q.numerator*pow(q.denominator,-1,p))%p)
                fp=nmod_poly(values,p);assert fp.degree()==9
                assert fp.gcd(fp.derivative()).degree()==0
                cf,fs=fp.factor();prod=nmod_poly([int(cf)],p)
                for ff,e in fs:prod*=ff**int(e)
                assert prod==fp
                modular.append({'p':p,'factors':[[str(q),int(e)] for q,e in fs],
                                'degrees':sorted(q.degree() for q,e in fs for _ in range(int(e)))})
                independent_modular=sp.factor_list(sfpoly,modulus=p)[1]
                assert sorted(q.degree() for q,e in independent_modular for _ in range(int(e)))==modular[-1]['degrees']
            row['modular']=modular
            assert modular[0]['degrees']==[1,1,1,1,2,3]
            assert modular[1]['degrees']==[2,2,5]
        rows.append(row)
        print('PAIR',hs,gs,'real',row['real_count_sturm'],'elliptic',row['elliptic'],
              'seconds',round(time.time()-start,3),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
         'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'rows':rows,
         'scope':'Exact root counts and factor tests for conditional nonic; full necessity remains separate.'}
    dest=HERE/'runs'/'nonic_motion.json';dest.write_text(json.dumps(out,indent=2)+'\n')
    print('DONE',len(rows),'seconds',round(time.time()-start,3),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
if __name__=='__main__':main()
