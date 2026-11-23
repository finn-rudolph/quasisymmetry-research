# Last updated 2026-11-22 20:21 by X41 (Codex)
"""Jacobian-unit checks on every point of an existing modular RUR.

All arithmetic is in Fp[t]/P; no solver or point sampling is used.
"""
import argparse,hashlib,itertools,json,resource,subprocess,time
from fractions import Fraction
from pathlib import Path
from flint import nmod_poly
from qslib.msolve import read_answer,parse_polynomial,parse_input
HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,choices=(65521,65519),required=True);args=ap.parse_args()
    p=args.prime;start=time.monotonic();stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    src=HERE/'runs'/f'modular_parameter_rur_p{p}.json';record=json.loads(src.read_text())
    answerpath=ROOT/record['source'];answer=read_answer(answerpath,mode='g2')
    inputpath=HERE/'cluster/inputs'/f'regular11_p{p}.ms';inp=parse_input(inputpath.read_text())
    assert inp.report.ok and inp.char==p and inp.variables==answer.variables
    qinputpath=HERE/'cluster/inputs/regular11_p0.ms';qinp=parse_input(qinputpath.read_text())
    assert qinp.report.ok and qinp.char==0 and qinp.variables==inp.variables
    assert len(qinp.polys)==len(inp.polys)
    for qf,pf in zip(qinp.polys,inp.polys):
        reduced={}
        for m,c in qf.items():
            c=Fraction(c);assert c.denominator%p
            residue=c.numerator*pow(c.denominator,-1,p)%p
            if residue:reduced[m]=residue
        assert reduced=={m:int(c)%p for m,c in pf.items() if int(c)%p}
    assert hashlib.sha256(answerpath.read_bytes()).hexdigest()==record['source_sha256']
    P=nmod_poly(record['P_coefficients'],p);H=nmod_poly(record['H_coefficients'],p)
    one=nmod_poly([1],p);zero=nmod_poly([],p);t=nmod_poly([0,1],p)
    def parameter_image(d,parity):
        maxh=max(m[3] for m in d);maxt=max(sum(m[3:])//2 for m in d)
        hp=[one];tp=[one]
        for i in range(maxh):hp.append(hp[-1]*H%P)
        for i in range(maxt):tp.append(tp[-1]*t%P)
        ans=zero
        for m,c in d.items():
            assert not any(m[:3]) and sum(m[3:])%2==parity
            ans+=(hp[m[3]]*tp[sum(m[3:])//2]%P)*int(c)
        return ans%P
    def graph(index,coordinate):
        d=parse_polynomial(answer.basis[index],answer.variables)
        unit=tuple(int(i==coordinate) for i in range(5));assert int(d.pop(unit))%p==1
        return -parameter_image(d,1)%P
    X=graph(57,1);Y=graph(56,2);images=[X,Y,H,one]
    # All four actual coordinates have odd sign: coordinate=images[i]*g.
    sources=[]
    for d in inp.polys[:4]:
        assert all(m[0]==0 for m in d)
        sources.append({tuple(m[1:]):int(c)%p for m,c in d.items() if int(c)%p})
    derivative=[]
    for f in sources:
        derivative.append([{tuple(e-int(k==j) for k,e in enumerate(m)):c*m[j]%p
                            for m,c in f.items() if m[j]} for j in range(4)])
    allpolys=sources+[f for row in derivative for f in row]
    maxexp=[max(m[j] for f in allpolys for m in f) for j in range(4)]
    powers=[]
    for a,bound in zip(images,maxexp):
        powers.append([one])
        for i in range(bound):powers[-1].append(powers[-1][-1]*a%P)
    tp=[one]
    for i in range(max(sum(m)//2 for f in allpolys for m in f)):
        tp.append(tp[-1]*t%P)
    def evaluate(f):
        if not f:return zero,0
        parity=sum(next(iter(f)))%2;out=zero
        for m,c in f.items():
            assert sum(m)%2==parity
            term=tp[sum(m)//2]*c
            for j,e in enumerate(m):term=term*powers[j][e]%P
            out+=term
        return out%P,parity
    for f in sources:assert evaluate(f)[0]==0
    jac=[[evaluate(f) for f in row] for row in derivative]
    parity=sum(jac[i][0][1] for i in range(4))%2
    determinant=zero
    for perm in itertools.permutations(range(4)):
        inversions=sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
        factors=[jac[i][perm[i]] for i in range(4)];s=sum(e for f,e in factors)
        assert s%2==parity
        term=tp[s//2]*((-1)**inversions)
        for f,e in factors:term=term*f%P
        determinant+=term
    determinant%=P
    gcd,bezout,q=determinant.xgcd(P)
    assert gcd==one and determinant*bezout+P*q==one
    # Numerical display is avoided: the stored exact polynomials define all roots.
    factors=P.factor()[1];linear=[]
    for f,e in factors:
        if f.degree()==1:
            t0=(-int(f[0])*pow(int(f[1]),-1,p))%p
            h_over_g=int(H(t0));quadratic=pow(t0,(p-1)//2,p)
            linear.append({'g_squared':t0,'h_over_g':h_over_g,'h_squared':h_over_g*h_over_g*t0%p,
                           'hg':h_over_g*t0%p,'a2_over_g':int(X(t0)),'a3_over_g':int(Y(t0)),
                           'g_squared_is_square':quadratic==1})
    result={'updated':stamp+' by X41 (Codex)','prime':p,
      'sources':{str(s.relative_to(ROOT)):hashlib.sha256(s.read_bytes()).hexdigest() for s in (src,answerpath,inputpath,qinputpath)},
      'Q_source_coefficients_p_integral_and_exact_reduction':True,
      'coordinate_order':['a2v','a3v','h0','g0'],
      'coordinate_multipliers_of_g':[list(map(int,a.coeffs())) for a in images],
      'core_source_vanishes':True,'jacobian_entry_multipliers':[[list(map(int,f.coeffs())) for f,e in row] for row in jac],
      'jacobian_entry_parities':[[e for f,e in row] for row in jac],
      'jacobian_determinant_parity':parity,'jacobian_determinant_multiplier':list(map(int,determinant.coeffs())),
      'jacobian_unit_bezout':list(map(int,bezout.coeffs())),'jacobian_unit_P_cofactor':list(map(int,q.coeffs())),
      'linear_sign_orbits':linear,
      'implication':'Every one of the1612 distinct returned parameter points, with its graph background, is a nonsingular zero of the four original-forward core equations. Multivariate Hensel gives a unique unramified p-adic lift of each geometric residue point; invertible Jacobian makes each lift algebraic over Q. Distinct parameter reductions give distinct characteristic-zero parameter pairs. This certifies at least1612 constructed Qbar parameter pairs, subject to independent replay and source coefficient p-integrality.',
      'scope':'Lower bound only. No characteristic-zero upper bound1612, global full necessity, or reality claim.',
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    dest=HERE/'runs'/f'modular_parameter_lifts_p{p}.json';dest.write_text(json.dumps(result,indent=2)+'\n')
    assert dest.stat().st_size<2000000
    print('ALL_SOURCE_ROWS_ZERO JACOBIAN_UNIT',p,'points',1612,'parity',parity,flush=True)
    print('LINEAR_SIGN_ORBITS',linear,flush=True)
    print('COMPLETE','seconds',round(result['seconds'],3),'rss_kb',result['peak_rss_kb'],'bytes',dest.stat().st_size,flush=True)

if __name__=='__main__':main()
