# Last updated 2026-11-22 21:42 by X41 (Codex), moving-family assistant
"""Rank-eight complete closed-fibre model on Lambda=0; no GB or sampling of roots."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import nmod_poly,nmod_mat,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521);ap.add_argument('--rvalue',type=int,default=6);args=ap.parse_args()
    start=time.monotonic();p=args.prime;rv=args.rvalue;names=['b','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    paths=[HERE/'runs'/s for s in ['scaled_offset_T_compact.json.gz','scaled_offset_T_alternative.json.gz','scaled_offsets_full.json.gz']]
    model,alt,source=[json.loads(gzip.decompress(path.read_bytes())) for path in paths]
    zero=nmod_poly([],p);one=nmod_poly([1],p);z=nmod_poly([0,1],p);audits=0;ground_units=[]
    def scalar(co):
        nonlocal audits
        a,b=int(co.p),int(co.q);assert b%p;audits+=1;return (a%p)*pow(b%p,-1,p)%p
    def parameter(f):
        dd={}
        for m,co in f.to_dict().items():assert not m[0];dd[m[2]]=(dd.get(m[2],0)+scalar(co)*pow(rv,m[1],p))%p
        return nmod_poly([dd.get(i,0) for i in range(max(dd,default=-1)+1)],p)
    Lambda=parse(model['P_leading_coefficient'],c,names);Wraw=parameter(Lambda);assert Wraw.degree()==Lambda.degrees()[2]==4
    W=Wraw*pow(int(Wraw.leading_coefficient()),-1,p)
    def red(a):return a%W
    def gs(a):return [int(x) for x in a.coeffs()]
    def gi(a,label):
        a=red(a);g,s,t=a.xgcd(W)
        if g!=1:raise ArithmeticError('Ground nonunit '+label+'; retain and split boundary')
        quo,s=divmod(s,W);t+=quo*a;assert s*a+t*W==1
        ground_units.append({'label':label,'element':gs(a),'inverse':gs(s),'bezout_W':gs(t)});return s
    P=parse(model['P'],c,names);coeff=[]
    for j in range(4):coeff.append(red(parameter(c.from_dict({(0,m[1],m[2]):co for m,co in P.to_dict().items() if m[0]==j}))))
    assert not coeff[3];leading_inv=gi(coeff[2],'P_quadratic_leading');cover=[red(coeff[j]*leading_inv) for j in [0,1]]+[one]
    Z=[zero,zero];O=[one,zero];beta=[zero,one];rank=8;units=[];cache={}
    def iszero(a):return not a[0] and not a[1]
    def add(a,b):return [red(a[0]+b[0]),red(a[1]+b[1])]
    def neg(a):return [-a[0],-a[1]]
    def mul(a,b):
        top=red(a[1]*b[1]);return [red(a[0]*b[0]-top*cover[0]),red(a[0]*b[1]+a[1]*b[0]-top*cover[1])]
    def ser(a):return [gs(x) for x in a]
    def flat(a):return [int(a[j][i]) for j in range(2) for i in range(4)]
    def unflat(v):return [nmod_poly(v[0:4],p),nmod_poly(v[4:8],p)]
    basis=[unflat([int(j==i) for j in range(rank)]) for i in range(rank)]
    def inverse(a,label,required=True):
        key=tuple(flat(a))
        if key in cache:return cache[key]
        columns=[flat(mul(a,v)) for v in basis];matrix=nmod_mat([[columns[j][i] for j in range(rank)] for i in range(rank)],p)
        if int(matrix.det())==0:
            if required:raise ArithmeticError('Extension nonunit '+label+'; retain/split finite cover')
            return None
        im=matrix.inv();out=unflat([int(im[i,0]) for i in range(rank)]);assert mul(a,out)==O
        units.append({'label':label,'element':ser(a),'inverse':ser(out)});cache[key]=out;return out
    def ground(a):return [red(a),zero]
    def powers(a,n):
        out=[O]
        for _ in range(n):out.append(mul(out[-1],a))
        return out
    zz=ground(z);rr=ground(nmod_poly([rv],p))
    def evaluate(f):
        sets=[powers(beta,max(int(f.degrees()[0]),0)),powers(rr,max(int(f.degrees()[1]),0)),powers(zz,max(int(f.degrees()[2]),0))];out=Z
        for m,co in f.to_dict().items():
            v=ground(nmod_poly([scalar(co)],p))
            for pp,k in zip(sets,m):v=mul(v,pp[k])
            out=add(out,v)
        return out
    parameter_units=[]
    for text in ['z','r','r+8','r+16','r-2','r-8','2*r-3*z+6']:
        v=evaluate(parse(text,c,names));iv=inverse(v,'chart_'+text);parameter_units.append({'polynomial':text,'value':ser(v),'inverse':ser(iv)})
    assert iszero(evaluate(P))
    matrix=[[evaluate(parse(s,c,names)) for s in row['coefficients']] for row in alt['compact_matrix']]
    work=[[a[:] for a in row] for row in matrix];operations=[];pivots=[];rk=0
    for col in range(3):
        selected=None;iv=None
        for i in range(rk,len(work)):
            if iszero(work[i][col]):continue
            trial=inverse(work[i][col],'matrix_pivot',required=False)
            if trial is not None:selected=i;iv=trial;break
        if selected is None:
            assert all(iszero(work[i][col]) for i in range(rk,len(work))),'Nonunit-only column; must split finite algebra'
            continue
        work[rk],work[selected]=work[selected],work[rk];work[rk]=[mul(a,iv) for a in work[rk]];elim=[]
        for i in range(len(work)):
            if i==rk or iszero(work[i][col]):continue
            factor=work[i][col];work[i]=[add(a,neg(mul(factor,b))) for a,b in zip(work[i],work[rk])];elim.append({'row':i,'factor':ser(factor)})
        operations.append({'rank_row':rk,'selected_row':selected,'column':col,'inverse':ser(iv),'eliminations':elim});pivots.append(col);rk+=1
    print('MATRIX_RANK',rk,'seconds',round(time.monotonic()-start,3),flush=True)
    assert rk==2,'Full-rank or another rank case must be documented separately'
    free=next(i for i in range(3) if i not in pivots);direction=[Z[:] for _ in range(3)];direction[free]=O
    for i,col in enumerate(pivots):direction[col]=neg(work[i][free])
    for row in matrix:
        ans=Z
        for a,v in zip(row,direction):ans=add(ans,mul(a,v))
        assert iszero(ans)
    q=evaluate(parse('2*r-3*z+6',c,names));iq=inverse(q,'q');Ct=evaluate(parse(model['C'],c,names));A=mul(neg(Ct),mul(iq,ground(nmod_poly([pow(16,-1,p)],p))));B=mul(beta,mul(iq,iq))
    old=fmpq_mpoly_ctx.get(source['names'],ordering=Ordering.lex)
    def rowpoly(index):
        rec=source['rows'][index];f=parse(rec['polynomial'],old,source['names']);values=direction+[A,B,rr,zz]
        sets=[powers(v,max(int(n),0)) for v,n in zip(values,f.degrees())];out=[Z[:] for _ in range(rec['offset_degree']+1)]
        for m,co in f.to_dict().items():
            v=ground(nmod_poly([scalar(co)],p))
            for pp,k in zip(sets,m):v=mul(v,pp[k])
            j=sum(m[:3]);out[j]=add(out[j],v)
        return out,rec
    def trim(a):
        while a and iszero(a[-1]):a.pop()
        return a
    def plus(a,b):return trim([add(a[i] if i<len(a) else Z,b[i] if i<len(b) else Z) for i in range(max(len(a),len(b)))])
    def times(a,b):
        if not a or not b:return []
        out=[Z[:] for _ in range(len(a)+len(b)-1)]
        for i,x in enumerate(a):
            for j,y in enumerate(b):out[i+j]=add(out[i+j],mul(x,y))
        return trim(out)
    def scale(a,s):return trim([mul(v,s) for v in a])
    def ps(a):return [ser(v) for v in a]
    def divide(a,b):
        a=list(a);out=[];ib=inverse(b[-1],'scalar_Euclid_divisor')
        while a and len(a)>=len(b):
            term=[Z[:] for _ in range(len(a)-len(b))]+[mul(a[-1],ib)];out=plus(out,term);a=plus(a,[neg(v) for v in times(term,b)])
        return out,a
    traces=[]
    def gcd(a,b,label):
        initial=[ps(a),ps(b)];quotients=[];scales=[]
        while b:
            quo,rem=divide(a,b);assert plus(times(quo,b),rem)==a
            s=inverse(rem[-1],'scalar_Euclid_remainder') if rem else O;quotients.append(ps(quo));scales.append(ser(s));a,b=b,scale(rem,s)
        s=inverse(a[-1],'scalar_Euclid_final');g=scale(a,s);traces.append({'label':label,'initial':initial,'quotients':quotients,
              'remainder_scales':scales,'final_scale':ser(s),'gcd':ps(g)});return g
    running=[];originals=[];infinity=None
    for index in [0,4,7]:
        coefficients,rec=rowpoly(index);raw=ps(coefficients)
        if index==0:
            assert iszero(coefficients[0]);coefficients=coefficients[1:];iv=inverse(coefficients[-1],'infinity_leading')
            infinity={'source_row':0,'divided_by_delta':True,'degree':len(coefficients)-1,'leading':ser(coefficients[-1]),'inverse':ser(iv)}
        coefficients=trim(coefficients);originals.append({'index':index,'labels':rec['labels'],'offset_degree':rec['offset_degree'],
             'raw_coefficients':raw,'used_coefficients':ps(coefficients),'divided_by_delta':index==0})
        if coefficients:running=scale(coefficients,inverse(coefficients[-1],'scalar_first')) if not running else gcd(running,coefficients,'row'+str(index))
        print('ORIGINAL_ROW',index,'degree',len(coefficients)-1,'gcd_degree',len(running)-1,'seconds',round(time.monotonic()-start,3),flush=True)
    assert len(running)==1 and running[0]==O
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
       'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest() for path in paths},'prime':p,'rvalue':rv,
       'Lambda':str(Lambda),'Lambda_specialization':gs(Wraw),'Lambda_monic_specialization':gs(W),
       'P_coefficients_specialized':[gs(v) for v in coeff],'P_quadratic_monic_cover':[gs(v) for v in cover],
       'finite_algebra_basis':'z^i*beta^j, i=0..3,j=0..1; j-major order','finite_algebra_rank':rank,
       'ground_unit_witnesses':ground_units,'coefficient_unit_witnesses':units,'parameter_unit_checks':parameter_units,
       'matrix_row_ids':[row['id'] for row in alt['compact_matrix']],'matrix':[[ser(a) for a in row] for row in matrix],
       'matrix_row_operations':operations,'rref':[[ser(a) for a in row] for row in work],'rank':rk,'free_offset':free,
       'direction':ps(direction),'A':ser(A),'B':ser(B),'original_rows':originals,'euclidean_traces':traces,'scalar_gcd':ps(running),
       'projective_infinity_unit':infinity,'rational_denominator_audits':audits,
       'status':'COMPLETE RANK-EIGHT CLOSED FIBRE EMPTY INCLUDING PROJECTIVE DELTA INFINITY',
       'scope':'Modular finite-model certificate; characteristic-zero generic Lambda-curve exclusion additionally requires its finite/proper proof.'}
    print('OUTPUT',save_payload('scaled_offset_T_Lambda_fibre_r'+str(rv)+'_p'+str(p),out),'seconds',time.monotonic()-start,
          'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
