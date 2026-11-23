# Last updated 2026-11-22 22:46 by X41 (Codex), moving-family assistant
"""Exact weighted conversion of the global nine-element obstruction matrices."""
import gzip,hashlib,json,math,re,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse

HERE=Path(__file__).resolve().parent
WEIGHTS=[0,3,6,9,12,15,5,8,11]

def main():
    start=time.monotonic();source=HERE/'runs/candidate_obstruction_matrices.singcert';raw=source.read_bytes();text=raw.decode()
    old=fmpq_mpoly_ctx.get(['h','g'],ordering=Ordering.lex)
    ctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);r,z=ctx.gens()
    nums=[];dens=[];original=[];records=[];prime_denominators=set()
    def factors(integer):
        integer=abs(integer);out=[];d=2
        while d*d<=integer:
            if integer%d==0:
                out.append(d)
                while integer%d==0:integer//=d
            d+=1
        if integer>1:out.append(integer)
        return out
    for tag in ['M1','M2']:
        match=re.search(r'matrix '+tag+r'\[9\]\[9\]=(.*);',text);assert match
        cells=match.group(1).split(',');assert len(cells)==81
        N=[];D=[];orig=[]
        for k,s in enumerate(cells):
            a,b=s.split('/');a=parse(a.replace('(','').replace(')',''),old,['h','g']);b=parse(b.replace('(','').replace(')',''),old,['h','g'])
            dd={sum(m) for m in b.to_dict()};assert len(dd)==1;degree=next(iter(dd))
            i,j=divmod(k,9);weight=16+WEIGHTS[j]-WEIGHTS[i]
            dn=ctx.from_dict({(m[1],0):c for m,c in b.to_dict().items()})
            terms={}
            for m,c in a.to_dict().items():
                exponent=degree+weight-sum(m)
                assert exponent>=0 and exponent%2==0,(tag,i,j,m,degree,weight)
                key=(m[1],exponent//2);assert key not in terms;terms[key]=c
            nn=ctx.from_dict(terms)
            # Exact inverse weighting, before any normalization.
            recovered=old.from_dict({(degree+weight-2*m[1]-m[0],m[0]):c for m,c in nn.to_dict().items()})
            assert recovered==a
            scale=dn.leading_coefficient();nn/=scale;dn/=scale
            common=nn.gcd(dn);nn/=common;dn/=common
            scale=dn.leading_coefficient();nn/=scale;dn/=scale
            for value in nn.to_dict().values():prime_denominators.update(factors(int(value.q)))
            N.append(nn);D.append(dn);orig.append((a,b,weight))
        nums.append(N);dens.append(D);original.append(orig)
    clearers=[];scales=[];matrices=[[],[]];guard_factors=[]
    for i in range(9):
        common=ctx.constant(1)
        for e in range(2):
            for j in range(9):
                d=dens[e][9*i+j];common=common*d/common.gcd(d)
        unit,ff=common.factor()
        for f,e in ff:assert any(not divmod(f,q)[1] for q in [r,r+6,r-2])
        guard_factors.append({'unit':str(unit),'factors':[[str(f),int(e)] for f,e in ff]})
        values=[]
        for e in range(2):
            for j in range(9):
                k=9*i+j;values.append(nums[e][k]*(common/dens[e][k]))
        denominator=1
        for f in values:
            for c in f.to_dict().values():denominator=math.lcm(denominator,int(c.q))
        content=0
        for f in values:
            for c in f.to_dict().values():content=math.gcd(content,abs(int(c*denominator)))
        multiplier=fmpq(denominator,content)
        values=[f*multiplier for f in values]
        assert all(int(c.q)==1 for f in values for c in f.to_dict().values())
        for e in range(2):matrices[e].extend(values[9*e:9*e+9])
        clearers.append(str(common));scales.append(str(multiplier))
    for e in range(2):
        for k,(a,b,w) in enumerate(original[e]):
            for hv,gv in [(1,6),(2,10)]:
                rr=fmpq(gv,hv);zz=fmpq(1,hv*hv)
                evaluate=lambda f,x,y:sum((c*x**m[0]*y**m[1] for m,c in f.to_dict().items()),fmpq(0))
                lhs=evaluate(a,fmpq(hv),fmpq(gv))/evaluate(b,fmpq(hv),fmpq(gv))/fmpq(hv)**w
                rhs=evaluate(nums[e][k],rr,zz)/evaluate(dens[e][k],rr,zz)
                assert lhs==rhs
    for e in range(2):
        records.append({'name':['M1','M2'][e],
            'rational_entries':[[{'numerator':str(nums[e][9*i+j]),'denominator':str(dens[e][9*i+j])} for j in range(9)] for i in range(9)],
            'integer_matrix':[[str(matrices[e][9*i+j]) for j in range(9)] for i in range(9)],
            'entry_degree_maxima':[max(int(f.degrees()[j]) for f in matrices[e]) for j in range(2)],
            'terms':sum(len(f) for f in matrices[e])})
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','source':source.name,'source_sha256':hashlib.sha256(raw).hexdigest(),
         'names':['r','z'],'basis':['1','A','A^2','A^3','A^4','A^5','B','A*B','A^2*B'],
         'basis_weights':WEIGHTS,'obstruction_weight':16,'rational_denominator_primes':sorted(prime_denominators),
         'row_clearers':clearers,'row_rational_scales':scales,'row_clearer_factorizations':guard_factors,
         'matrices':records,'identity':'K_e[i,j]=row_rational_scales[i]*row_clearers[i]*h^(-16-basis_weight[j]+basis_weight[i])*M_e[i,j](h,r*h), with z=h^-2.',
         'checks':'Every numerator term inverse-weighted exactly; all denominators homogeneous and only r,r+6,r-2; all162 entries independently evaluated at h,g=(1,6),(2,10).',
         'scope':'Exact weighted polynomial matrices for the constructed family on z*r*(r+6)*(r-2)!=0. Matrix identities inherited from cited original certificate.'}
    packed=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(packed)<1900000
    dest=HERE/'runs/constructed_scaled_matrices.json.gz';dest.write_bytes(packed)
    print('SCALED_MATRICES',[(x['name'],x['entry_degree_maxima'],x['terms']) for x in records],'constant_denominator_primes',sorted(prime_denominators),flush=True)
    print('ROW_DENOMINATORS',guard_factors,'ROW_SCALES',scales,flush=True)
    print('DONE',len(packed),'bytes','seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'sha256',hashlib.sha256(packed).hexdigest(),flush=True)

if __name__=='__main__':main()
