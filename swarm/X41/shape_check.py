# Last updated 2026-11-22 15:43 by X41 (Codex), shape-check assistant
"""Check nine shape-parametrised resonances directly in the saved original J.

All quotient arithmetic is exact in Q[T]/P(T), with reduction after every
polynomial multiplication. The shape is a proposed construction: this checker
does not infer completeness from a solver's basis or compare ideal inclusions.
Stage11 all-a7 exclusion uses exact affine residuals A(T)*a7+B(T), and gcd of
P with their 2x2 minors; it does not infer all tails from a7=0 samples.

Usage: SW_TIMEOUT=180 swarm/sw run X41 swarm/X41/shape_check.py
Outputs: runs/shape_1_6.json; no other solver is run.
"""
import gzip, hashlib, itertools, json, re, subprocess, time
from fractions import Fraction
from pathlib import Path
from flint import fmpq, fmpq_poly
import sympy as sp

HERE=Path(__file__).resolve().parent
NORMAL=['s1v','nr2','nr3']
TOKEN=re.compile(r'([+-]?)([^+-]+)')


def parsed(text):
    source=text.strip().replace(' ','').replace('\n','')
    tokens=TOKEN.findall(source)
    assert ''.join(s+b for s,b in tokens)==source
    out=[]
    for sign,body in tokens:
        c=Fraction(-1 if sign=='-' else 1); powers={}
        for f in body.split('*'):
            if '^' in f:n,e=f.split('^');e=int(e)
            else:n,e=f,1
            if re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*',n):powers[n]=powers.get(n,0)+e
            else:
                assert e==1;c*=Fraction(n)
        if c:out.append((fmpq(c.numerator,c.denominator),powers))
    return out


def poly_coeffs(d):
    return fmpq_poly([d.get(i,fmpq(0)) for i in range(max(d,default=-1)+1)])


def coefficients(f):
    return [str(c) for c in f.coeffs()] or ['0']


class Evaluator:
    def __init__(self,P,values):
        self.P=P;self.values=values
        self.zero=fmpq_poly([]);self.one=fmpq_poly([1])
        self.powers={};self.monomials={};self.expressions={}
    def mul(self,a,b):return (a*b)%self.P
    def power(self,n,e):
        key=n,e
        if key not in self.powers:
            if e==0:self.powers[key]=self.one
            elif e==1:self.powers[key]=self.values[n]
            else:self.powers[key]=self.mul(self.power(n,e//2),self.power(n,e-e//2))
        return self.powers[key]
    def monomial(self,key):
        if key not in self.monomials:
            p=self.one
            for n,e in key:p=self.mul(p,self.power(n,e))
            self.monomials[key]=p
        return self.monomials[key]
    def terms(self,terms,keep_y=False):
        # First combine all h,g powers into scalar coefficients. This avoids
        # re-evaluating the same a-monomial hundreds of times in long rows.
        grouped={}
        for c,powers in terms:
            scalar=c;mon=[];y=0
            for n,e in powers.items():
                if n=='h0':scalar*=fmpq(1)**e
                elif n=='g0':scalar*=fmpq(6)**e
                elif n=='a7v' and keep_y:y=e
                elif n=='a8v':
                    assert not keep_y or e==0, 'a8 occurs in purported reduced stage11 row'
                    scalar*=0
                else:mon.append((n,e))
            key=y,tuple(sorted(mon))
            grouped[key]=grouped.get(key,fmpq(0))+scalar
        outputs={}
        for (y,mon),c in grouped.items():
            if c:outputs[y]=outputs.get(y,self.zero)+self.monomial(mon)*c
        return outputs if keep_y else outputs.get(0,self.zero)
    def expression(self,text,keep_y=False):
        key=text,keep_y
        if key not in self.expressions:self.expressions[key]=self.terms(parsed(text),keep_y)
        return self.expressions[key]
    def json_coefficient(self,terms,names):
        return self.terms([(fmpq(c),{n:e for n,e in zip(names,map(int,mon.split(','))) if e})
                           for mon,c in terms.items()])


def main():
    started=time.time()
    paths={'shape':HERE/'runs'/'small_L10_p0_h1_g6.lex.txt',
           'reduced':HERE/'runs'/'reduced_L11.json.gz',
           'J10':HERE/'prior'/'runs'/'J_L10.json.gz',
           'J11':HERE/'prior'/'runs'/'J_L11.json.gz'}
    hashes={name:hashlib.sha256(p.read_bytes()).hexdigest() for name,p in paths.items()}
    print('INPUT HASHES',hashes,flush=True)
    raw=[x.strip() for x in paths['shape'].read_text().strip().split(',') if x.strip()]
    assert len(raw)==8,('expected degree9 shape with seven coordinate equations',len(raw))
    shape={};P=None
    for expression in raw:
        terms=parsed(expression)
        other={n for c,mon in terms for n in mon if n!='a6v'}
        if not other:
            assert P is None
            d={}
            for c,mon in terms:
                e=mon.get('a6v',0);d[e]=d.get(e,fmpq(0))+c
            P=poly_coeffs(d)
        else:
            assert len(other)==1,other
            variable=next(iter(other));C=fmpq(0);d={}
            for c,mon in terms:
                if variable in mon:
                    assert mon=={variable:1};C+=c
                else:
                    e=mon.get('a6v',0);d[e]=d.get(e,fmpq(0))+c
            assert C
            shape[variable]=-poly_coeffs(d)/C
    assert P is not None and P.degree()==9
    P=P/P[P.degree()]
    shape['a6v']=fmpq_poly([0,1])
    shape={k:v%P for k,v in shape.items()}
    assert set(shape)=={'vs1','vr2','vr3','a2v','a3v','a4v','a5v','a6v'}
    squarefree=P.gcd(P.derivative()).degree()==0
    assert squarefree,'shape polynomial not squarefree'
    print('SHAPE degree',P.degree(),'squarefree',squarefree,flush=True)
    T=sp.Symbol('T')
    SP=sp.Poly.from_list([sp.Rational(str(c)) for c in reversed(P.coeffs())],gens=T)
    factorization=sp.factor_list(SP)[1]
    print('Q factor degrees/multiplicities',[(f.degree(),m) for f,m in factorization],flush=True)
    sturm=SP.sturm()
    def variation_at_infinity(positive):
        signs=[]
        for f in sturm:
            sign=sp.sign(f.LC())
            if not positive and f.degree()%2:sign=-sign
            if sign:signs.append(int(sign))
        return sum(a!=b for a,b in zip(signs,signs[1:]))
    realcount=variation_at_infinity(False)-variation_at_infinity(True)
    intervals=sp.polys.polytools.intervals(SP,eps=sp.Rational(1,10**6))
    assert realcount==sum(m for interval,m in intervals)
    print('EXACT REAL ROOT COUNT by Sturm',realcount,flush=True)
    print('real a6 isolating intervals (decimal display; exact endpoints saved)',
          [(float(a),float(b),int(m)) for (a,b),m in intervals],flush=True)
    values={k:v for k,v in shape.items() if k.startswith('a')}
    values.update({'a7v':fmpq_poly([]),'a8v':fmpq_poly([])})
    E=Evaluator(P,values)
    reduced=json.loads(gzip.decompress(paths['reduced'].read_bytes()))
    for guard in reduced['guards']:
        c=E.expression(guard)
        assert c.degree()==0 and c,('vanishing old guard',guard)
    v={'s0':E.one,'s1v':shape['vs1'],'nr2':shape['vr2'],'nr3':shape['vr3']}
    # Reconstruct all high normal coordinates. Each pivot depends on h,g only,
    # so no hidden inversion in Q[T]/P and no lost algebraic root is possible.
    for normal,row in reversed(reduced['pivots']):
        pivot=E.expression(row['r'][normal])
        assert pivot.degree()==0 and pivot
        rhs=E.zero
        for n,text in row['r'].items():
            if n==normal:continue
            assert n in v,('back substitution missing',normal,n)
            rhs+=E.mul(E.expression(text),v[n])
        v[normal]=-rhs/pivot[0]
    print('reconstructed normal coordinates',len(v),'seconds',round(time.time()-started,2),flush=True)
    results={};fixed11_gcd=P;fixed11_rows=[]
    for stage in (10,11):
        data=json.loads(gzip.decompress(paths['J'+str(stage)].read_bytes()))
        failures=[]
        for st,label,row in data['rows']:
            value=E.zero
            for normal,poly in row.items():
                value+=E.mul(E.json_coefficient(poly,data['names']),v[normal])
            assert value.degree()<P.degree() or not value
            if stage==10:
                assert not value,('ORIGINAL J10 row failed',st,label)
            elif value:
                assert st==11,('earlier source row fails in J11',st,label)
                fixed11_rows.append({'stage':st,'label':label,'poly':coefficients(value)})
                fixed11_gcd=fixed11_gcd.gcd(value)
                failures.append(label)
        results['J'+str(stage)]={'rows':len(data['rows']),'nonzero_rows':failures}
        print('ORIGINAL J'+str(stage),'rows',len(data['rows']),'nonzero',len(failures),
              'seconds',round(time.time()-started,2),flush=True)
    assert fixed11_gcd.degree()==0
    print('fixed a7=a8=0 stage11 residual gcd degree',fixed11_gcd.degree(),flush=True)
    affine=[]
    for row in reduced['residual']:
        if row['st']!=11:continue
        value={}
        for normal,text in row['r'].items():
            assert normal in ['s0']+NORMAL
            for y,coeff in E.expression(text,keep_y=True).items():
                value[y]=value.get(y,E.zero)+E.mul(coeff,v[normal])
        value={y:f for y,f in value.items() if f}
        assert all(y<=1 for y in value),('non-affine a7 row',row['lab'],list(value))
        affine.append((row['lab'],value.get(1,E.zero),value.get(0,E.zero)))
    gcd=P;witness=[]
    for i,(lab,A,B) in enumerate(affine):
        if not A and B:
            old=gcd.degree();gcd=gcd.gcd(B)
            if gcd.degree()<old:witness.append({'kind':'constant','i':i,'label':lab,'poly':coefficients(B),'gcd_degree':gcd.degree()})
            if gcd.degree()==0:break
    if gcd.degree()>0:
        for i,j in itertools.combinations(range(len(affine)),2):
            _,A,B=affine[i];_,C,D=affine[j]
            minor=E.mul(A,D)-E.mul(C,B)
            if not minor:continue
            old=gcd.degree();gcd=gcd.gcd(minor)
            if gcd.degree()<old:witness.append({'kind':'minor','i':i,'j':j,'poly':coefficients(minor),'gcd_degree':gcd.degree()})
            if gcd.degree()==0:break
    all_tail_exclusion=gcd.degree()==0
    print('ALL a7 affine stage11 test: rows',len(affine),'gcd degree',gcd.degree(),
          'EXCLUDED' if all_tail_exclusion else 'UNRESOLVED',flush=True)
    print('tail witnesses',[(w['kind'],w.get('label',(w['i'],w.get('j'))),w['gcd_degree']) for w in witness],flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    output={'updated':stamp+' by X41 (Codex)','h':'1','g':'6','hashes':hashes,
            'polynomial':coefficients(P),'variables':{n:coefficients(f) for n,f in shape.items()},
            'normal':{n:coefficients(f) for n,f in v.items()},'normal_tail_values':{'a7v':'0','a8v':'0'},
            'squarefree':squarefree,'factor_degrees':[(f.degree(),m) for f,m in factorization],
            'real_root_count':realcount,'real_intervals':[[str(a),str(b),int(m)] for (a,b),m in intervals],
            'source_checks':results,'stage11_fixed_tail_residuals':fixed11_rows,
            'stage11_affine_rows':[{'label':lab,'A':coefficients(A),'B':coefficients(B)} for lab,A,B in affine],
            'stage11_all_a7_excluded':all_tail_exclusion,'stage11_witnesses':witness,
            'claim_scope':'Nine constructed exact distinct stage10 resonances. Completeness is not inferred from the shape basis.'}
    out=HERE/'runs'/'shape_1_6.json'
    out.write_text(json.dumps(output,separators=(',',':'))+'\n')
    print('OUTPUT',out,'bytes',out.stat().st_size,'sha256',hashlib.sha256(out.read_bytes()).hexdigest(),flush=True)
    assert out.stat().st_size<2000000
    print('DONE seconds',round(time.time()-started,2),flush=True)

if __name__=='__main__':main()
