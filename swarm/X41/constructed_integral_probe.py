# Last updated 2026-11-22 22:40 by X41 (Codex), moving-family assistant
"""Finite-field determinant diagnostic for an integral parameter cover.

No inference from a modular factor to characteristic zero. Every determinant
is reconstructed under an exact assignment degree bound and checked at extra
points. All Python execution must use swarm/sw run X41.
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,nmod_poly,nmod_mpoly_ctx,Ordering
from affine_reduce import parse
from macaulay_degree import dual

HERE=Path(__file__).resolve().parent

def determinant(matrix,p):
    M=[row[:] for row in matrix];n=len(M);prev=nmod_poly([1],p);sign=1
    for k in range(n-1):
        candidates=[(int(M[i][j].degree()),i,j) for i in range(k,n) for j in range(k,n) if M[i][j]]
        if not candidates:return nmod_poly([],p)
        _,i,j=min(candidates)
        if i!=k:M[k],M[i]=M[i],M[k];sign=-sign
        if j!=k:
            for row in M:row[k],row[j]=row[j],row[k]
            sign=-sign
        pivot=M[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                value,remainder=divmod(pivot*M[i][j]-M[i][k]*M[k][j],prev)
                assert not remainder
                M[i][j]=value
        for i in range(k+1,n):M[i][k]=nmod_poly([],p)
        prev=pivot
    return sign*M[-1][-1]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--indices',default='0,1');ap.add_argument('--seconds',type=int,default=10600)
    args=ap.parse_args();p=args.prime;start=time.monotonic()
    source=HERE/'runs/conditional_macaulay.json.gz';raw=source.read_bytes();data=json.loads(gzip.decompress(raw))
    qctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);ctx=nmod_mpoly_ctx.get(['r','z'],p,ordering=Ordering.lex)
    rr,zz=ctx.gens();records=[]
    for index in map(int,args.indices.split(',')):
        item=data['certificates'][0]['selections'][index]
        matrix=[[parse(s,qctx,['r','z']) for s in row] for row in item['matrix']]
        weights=[[int(f.degrees()[0]) if f else -100000 for f in row] for row in matrix]
        u,v=dual(weights);bound=sum(u)+sum(v)
        terms=[[[((int(m[0]),int(m[1])),int(c.p)%p*pow(int(c.q),-1,p)%p) for m,c in f.to_dict().items()] for f in row] for row in matrix]
        def pencil(value):
            out=[]
            for row in terms:
                target=[]
                for cell in row:
                    cs={}
                    for (i,j),c in cell:cs[j]=(cs.get(j,0)+c*pow(value,i,p))%p
                    target.append(nmod_poly([cs.get(j,0) for j in range(max(cs,default=-1)+1)],p))
                out.append(target)
            return determinant(out,p)
        samples=[];coeffs=[];basis=nmod_poly([1],p)
        for t in range(bound+1):
            value=20+t;det=pencil(value);samples.append({'r':value,'coefficients':[int(c) for c in det.coeffs()]})
            while len(coeffs)<=det.degree():coeffs.append(nmod_poly([],p))
            scale=pow(int(basis(value)),-1,p)
            for j in range(len(coeffs)):
                correction=(int(det[j])-int(coeffs[j](value)))*scale%p
                if correction:coeffs[j]+=correction*basis
            basis*=nmod_poly([-value,1],p)
            if t%16==0:
                print('INTERPOLATE',index,t,'of',bound,'seconds',round(time.monotonic()-start,2),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
            if time.monotonic()-start>args.seconds:raise RuntimeError('Scheduling deadline; no mathematical conclusion')
            if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light scheduling RSS scope exceeded; no mathematical conclusion')
        f=ctx.from_dict({(i,j):int(c) for j,co in enumerate(coeffs) for i,c in enumerate(co.coeffs()) if c})
        controls=[]
        for value in [1,6,1234]:
            expected=pencil(value);actual=nmod_poly([int(co(value)) for co in coeffs],p);assert actual==expected
            controls.append({'r':value,'coefficients':[int(c) for c in expected.coeffs()]})
        content=None
        for co in coeffs:
            if co:content=co if content is None else content.gcd(co)
        factors=[{'factor':str(fa),'exponent':int(e)} for fa,e in content.factor()[1]]
        cf=ctx.from_dict({(i,0):int(c) for i,c in enumerate(content.coeffs()) if c})
        primitive,remainder=divmod(f,cf);assert not remainder
        record={'index':index,'variant':item['variant'],'r_assignment_bound':bound,'row_weights':u,'column_weights':v,
                'degrees':list(map(int,f.degrees())),'determinant':str(f),'r_content':str(cf),'r_content_factors':factors,
                'primitive':str(primitive),'primitive_degrees':list(map(int,primitive.degrees())),
                'interpolation_values':samples,'extra_controls':controls}
        records.append(record)
        print('DETERMINANT',index,'degrees',record['degrees'],'content',factors,'primitive_degrees',record['primitive_degrees'],flush=True)
        stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
        out={'updated':stamp+' by X41 (Codex)','prime':p,'source_sha256':hashlib.sha256(raw).hexdigest(),'records':records,
             'scope':'Exact finite-field determinant diagnostic. No characteristic-zero divisibility or completeness inferred.'}
        dest=HERE/'runs'/f'constructed_integral_probe_p{p}.json.gz'
        dest.write_bytes(gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0))
    print('DONE seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
