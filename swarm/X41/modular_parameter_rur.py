# Last updated 2026-11-22 20:18 by X41 (Codex)
"""Finite-field sign-quotient coordinates of an already returned plane basis.

No Groebner calculation. Sparse normal forms construct multiplication by g^2;
one finite-field linear solve finds its relation and hg. Direct polynomial
substitution subsequently certifies the presentation independently of that solve.
"""
import argparse, functools, hashlib, json, resource, subprocess, time
from pathlib import Path
from flint import nmod_mat, nmod_poly
from qslib.msolve import read_answer, parse_polynomial

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--prime', type=int, choices=(65521,65519), required=True)
    a = ap.parse_args(); p = a.prime; start = time.monotonic()
    stamp = subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    src = ROOT/'rounds/R10/cluster_out/X41_sigma11_regular_plane'/f'regular11_p{p}.answer.txt'
    answer = read_answer(src,mode='g2')
    assert answer.ok and answer.char == p and answer.eliminated == 3
    names = answer.variables; assert names == ('zinv','a2v','a3v','h0','g0')
    order = lambda m: (sum(m),-m[1])
    polys=[]; rules=[]
    for text in answer.basis[:56]:
        d = parse_polynomial(text,names)
        assert all(not any(m[:3]) for m in d)
        d = {tuple(m[3:]):int(c)%p for m,c in d.items() if int(c)%p}
        lm = max(d,key=order); assert d[lm] == 1
        assert all(sum(m)%2 == sum(lm)%2 for m in d)
        polys.append(d)
        rules.append((lm,{m:-c%p for m,c in d.items() if m != lm}))
    def divisible(m,lm): return all(x>=y for x,y in zip(m,lm))
    maxh=min(m[0] for m,_ in rules if m[1]==0)
    maxg=min(m[1] for m,_ in rules if m[0]==0)
    basis=sorted([(i,j) for i in range(maxh) for j in range(maxg)
                  if not any(divisible((i,j),lm) for lm,_ in rules)],key=order)
    assert len(basis)==1612
    even=[m for m in basis if sum(m)%2==0]
    assert len(even)==806
    ix={m:i for i,m in enumerate(even)}; n=len(even)
    @functools.lru_cache(maxsize=None)
    def normal(m):
        if m in ix: return {ix[m]:1}
        for lm,tail in rules:
            if divisible(m,lm):
                shift=(m[0]-lm[0],m[1]-lm[1]); out={}
                for e,c in tail.items():
                    target=(e[0]+shift[0],e[1]+shift[1])
                    assert order(target)<order(m)
                    for j,b in normal(target).items():out[j]=(out.get(j,0)+c*b)%p
                return {j:c for j,c in out.items() if c}
        raise AssertionError(('not a standard even monomial',m))
    dense=[0]*(n*n)
    for j,m in enumerate(even):
        for i,c in normal((m[0],m[1]+2)).items():dense[i*n+j]=c
    M=nmod_mat(n,n,dense,p)
    del dense
    print('MULTIPLICATION',n,'normal_forms',normal.cache_info().currsize,
          'seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    v=nmod_mat(n,1,[int(m==(0,0)) for m in even],p)
    columns=[]
    for k in range(n):
        columns.append([int(v[i,0]) for i in range(n)])
        v=M*v
        if k%200==199:print('KRYLOV',k+1,'seconds',round(time.monotonic()-start,3),flush=True)
    K=nmod_mat(n,n,[columns[j][i] for i in range(n) for j in range(n)],p)
    del columns
    rhs=nmod_mat(n,2,[x for i,m in enumerate(even) for x in (int(v[i,0]),int(m==(1,1)))],p)
    print('SOLVE_BEGIN','seconds',round(time.monotonic()-start,3),flush=True)
    solution=K.solve(rhs)
    assert K*solution == rhs
    P=nmod_poly([(-int(solution[i,0]))%p for i in range(n)]+[1],p)
    W=nmod_poly([int(solution[i,1]) for i in range(n)],p)
    t=nmod_poly([0,1],p); one=nmod_poly([1],p)
    gcd,inv,_=t.xgcd(P); assert gcd==one
    H=(W*inv)%P
    # h=H(t)*g, g^2=t. Every basis polynomial has a fixed sign parity.
    hp=[one];tp=[one]
    for k in range(max(max(m[0] for m in f) for f in polys)):
        hp.append(hp[-1]*H%P)
    for k in range(max(max(sum(m)//2 for m in f) for f in polys)):
        tp.append(tp[-1]*t%P)
    def image(f):
        acc=nmod_poly([],p)
        for (i,j),c in f.items():acc+=(hp[i]*tp[(i+j)//2]%P)*c
        return acc%P
    for i,f in enumerate(polys):
        assert image(f)==0,('basis relation',i)
    assert image({(0,0):1})!=0
    squarefree=P.gcd(P.derivative())==one
    assert squarefree and P[0]!=0
    print('DIRECT_PRESENTATION_CHECK_ALL_56_PASSED','degree',P.degree(),'squarefree',squarefree,flush=True)
    factors=P.factor()
    degrees=sorted((int(f.degree()),int(e)) for f,e in factors[1])
    assert sum(d*e for d,e in degrees)==n
    print('FACTOR_DEGREES',degrees,'seconds',round(time.monotonic()-start,3),flush=True)
    record={'updated':stamp+' by X41 (Codex)','prime':p,
      'source':str(src.relative_to(ROOT)),'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
      'quotient_length':1612,'even_length':806,'P_coefficients':list(map(int,P.coeffs())),
      'W_coefficients':list(map(int,W.coeffs())),'H_coefficients':list(map(int,H.coeffs())),
      'presentation':'Fp[t,g]/(P(t),g^2-t); h=H(t)*g; hg=W(t)',
      'factor_degrees':degrees,'P_squarefree':squarefree,'P_constant_nonzero':True,
      'all_56_parameter_relations_vanish':True,'fault_constant_one_rejected':True,
      'proof':'Substitution gives a surjective map from the returned parameter algebra to this length1612 algebra, since t=g^2. Equal verified dimensions make it an isomorphism. Squarefree P and invertible2g make the target reduced.',
      'scope':'Exact finite-field presentation of RETURNED basis only; reverse source membership and characteristic-zero lifting remain separate.',
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
    dest=HERE/'runs'/f'modular_parameter_rur_p{p}.json'
    dest.write_text(json.dumps(record,indent=2)+'\n')
    print('COMPLETE',dest,'bytes',dest.stat().st_size,'rss_kb',record['peak_rss_kb'],flush=True)

if __name__=='__main__': main()
