# Last updated 2026-11-22 23:05 by X41 (Codex), moving-family assistant
"""Checkpointed exact integer interpolation of ten norm determinants.

Only9x9 determinants over Z[z]; no multivariate determinant or GB. The complete
proved assignment rectangle r<=183,z<=56 is used. Files are bounded chunks.
"""
import argparse,gzip,hashlib,json,math,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_poly,fmpz_poly,fmpq_mpoly_ctx,nmod_mpoly_ctx,Ordering
from affine_reduce import parse

HERE=Path(__file__).resolve().parent

def stamp():return subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'

def save(stem,obj):
    raw=(json.dumps(obj,separators=(',',':'))+'\n').encode();packed=gzip.compress(raw,mtime=0)
    parts=[]
    for i,offset in enumerate(range(0,len(packed),1200000)):
        part=stem.with_name(stem.name+f'.part{i:03d}');blob=packed[offset:offset+1200000];part.write_bytes(blob)
        parts.append({'file':part.name,'bytes':len(blob),'sha256':hashlib.sha256(blob).hexdigest()})
    manifest={'updated':stamp(),'format':'concatenated gzip JSON parts','parts':parts,'raw_sha256':hashlib.sha256(raw).hexdigest(),
              'compressed_sha256':hashlib.sha256(packed).hexdigest(),'raw_bytes':len(raw),'compressed_bytes':len(packed)}
    target=stem.with_name(stem.name+'.manifest.json');target.write_text(json.dumps(manifest,indent=2)+'\n');return manifest

def load(stem):
    manifest=json.loads(stem.with_name(stem.name+'.manifest.json').read_text());blobs=[]
    for item in manifest['parts']:
        blob=stem.with_name(item['file']).read_bytes();assert len(blob)==item['bytes'] and hashlib.sha256(blob).hexdigest()==item['sha256'];blobs.append(blob)
    packed=b''.join(blobs);assert hashlib.sha256(packed).hexdigest()==manifest['compressed_sha256'];raw=gzip.decompress(packed)
    assert hashlib.sha256(raw).hexdigest()==manifest['raw_sha256'];return json.loads(raw)

def determinant(matrix):
    M=[row[:] for row in matrix];n=len(M);prev=fmpz_poly([1]);sign=1
    for k in range(n-1):
        candidates=[(int(M[i][j].degree()),i,j) for i in range(k,n) for j in range(k,n) if M[i][j]]
        if not candidates:return fmpz_poly([])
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
        for i in range(k+1,n):M[i][k]=fmpz_poly([])
        prev=pivot
    return sign*M[-1][-1]

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--first',type=int,default=0);ap.add_argument('--last',type=int,default=9)
    ap.add_argument('--seconds',type=int,default=10600);ap.add_argument('--rss-kb',type=int,default=200000);args=ap.parse_args()
    assert 0<=args.first<=args.last<=9;start=time.monotonic()
    source=HERE/'runs/constructed_matrix_content.json.gz';raw=source.read_bytes();data=json.loads(gzip.decompress(raw));sourcehash=hashlib.sha256(raw).hexdigest()
    ctx=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);r,z=ctx.gens()
    matrices=[[[parse(s,ctx,['r','z']) for s in row] for row in item['integer_matrix']] for item in data['matrices']]
    bounds=data['degree_bounds_after'];rb,zb=[item['bound'] for item in bounds];assert (rb,zb)==(183,56)
    for variable,record in enumerate(bounds):
        assert sum(record['row_weights'])+sum(record['column_weights'])==record['bound']
        for M in matrices:
            for i,row in enumerate(M):
                for j,f in enumerate(row):
                    assert all(m[variable]<=record['row_weights'][i]+record['column_weights'][j] and int(c.q)==1 for m,c in f.to_dict().items())
    modular=json.loads(gzip.decompress((HERE/'runs/constructed_norm_probe_p65521.json.gz').read_bytes()));assert modular['source_sha256']==sourcehash
    p=modular['prime'];modctx=nmod_mpoly_ctx.get(['r','z'],p,ordering=Ordering.lex)
    modcoeffs=[modctx.from_dict({m:int(c.p)%p for m,c in parse(s,ctx,['r','z']).to_dict().items()}) for s in modular['coefficients_lambda_ascending']]
    reports=[]
    for lam in range(args.first,args.last+1):
        started=time.monotonic();stem=HERE/'runs'/f'constructed_norm_integer_l{lam}';sample_stem=HERE/'runs'/f'constructed_norm_integer_samples_l{lam}'
        if stem.with_name(stem.name+'.manifest.json').exists():
            done=load(stem);assert done['source_sha256']==sourcehash and done['lambda']==lam and done['completed'];reports.append(done['summary']);print('REUSE_COMPLETE',lam,flush=True);continue
        M=[[matrices[0][i][j]+lam*matrices[1][i][j] for j in range(9)] for i in range(9)]
        terms=[[[((int(m[0]),int(m[1])),int(c.p)) for m,c in f.to_dict().items()] for f in row] for row in M]
        def pencil(value):
            out=[];powers=[value**i for i in range(40)]
            for row in terms:
                target=[]
                for cell in row:
                    cs={}
                    for (i,j),c in cell:cs[j]=cs.get(j,0)+c*powers[i]
                    target.append(fmpz_poly([cs.get(j,0) for j in range(max(cs,default=-1)+1)]))
                out.append(target)
            return determinant(out)
        samples=[]
        if sample_stem.with_name(sample_stem.name+'.manifest.json').exists():
            previous=load(sample_stem);assert previous['source_sha256']==sourcehash and previous['lambda']==lam;samples=previous['samples']
        interpolants=[fmpq_poly([]) for j in range(zb+1)];basis=fmpz_poly([1])
        for t in range(rb+1):
            value=20+t
            if t<len(samples):assert samples[t]['r']==value;det=fmpz_poly([int(c) for c in samples[t]['coefficients']])
            else:
                det=pencil(value);samples.append({'r':value,'coefficients':list(map(str,det.coeffs()))})
            assert det.degree()<=zb
            denominator=basis(value);assert denominator
            rational_basis=fmpq_poly(basis)
            for j in range(zb+1):
                correction=(fmpq(det[j])-interpolants[j](value))/denominator
                if correction:interpolants[j]+=correction*rational_basis
            basis*=fmpz_poly([-value,1])
            if t%16==15 or t==rb:
                save(sample_stem,{'updated':stamp(),'source_sha256':sourcehash,'lambda':lam,'samples':samples})
                print('EXACT_NORM',lam,'sample',t+1,'of',rb+1,'seconds',round(time.monotonic()-started,2),'total_seconds',round(time.monotonic()-start,2),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
                if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>args.rss_kb:raise RuntimeError('Checkpointed light RSS scheduling limit; no mathematical conclusion')
                if time.monotonic()-start>args.seconds:raise RuntimeError('Checkpointed scheduling deadline; no mathematical conclusion')
        for f in interpolants:assert all(int(c.q)==1 for c in f.coeffs())
        full=ctx.from_dict({(i,j):c for j,f in enumerate(interpolants) for i,c in enumerate(f.coeffs()) if c})
        actual=modctx.from_dict({m:int(c.p)%p for m,c in full.to_dict().items()})
        expected=sum((f*pow(lam,i,p) for i,f in enumerate(modcoeffs)),modctx.constant(0));assert actual==expected
        controls=[]
        for value in [1,6,1234]:
            expected=pencil(value);cs=[f(value) for f in interpolants];assert all(int(c.q)==1 for c in cs)
            got=fmpz_poly([int(c.p) for c in cs]);assert expected==got
            controls.append({'r':value,'coefficients':list(map(str,got.coeffs()))})
        quotient=full;factors=[]
        for guard in [r,r+6,r-2]:
            exponent=0
            while True:
                q,rem=divmod(quotient,guard)
                if rem:break
                quotient=q;exponent+=1
            factors.append({'guard':str(guard),'exponent':exponent})
        content=0
        for c in quotient.to_dict().values():assert int(c.q)==1;content=math.gcd(content,abs(int(c.p)))
        primitive=quotient/content;recovered=primitive*content
        for item in factors:recovered*=parse(item['guard'],ctx,['r','z'])**item['exponent']
        assert recovered==full
        summary={'lambda':lam,'raw_degrees':list(map(int,full.degrees())),'raw_terms':len(full),
                 'guard_factors':factors,'primitive_degrees':list(map(int,primitive.degrees())),'primitive_terms':len(primitive),
                 'constant_content_digits':len(str(content)),'seconds':round(time.monotonic()-started,3)}
        output={'updated':stamp(),'source_sha256':sourcehash,'lambda':lam,'completed':True,'summary':summary,
            'r_assignment_bound':rb,'z_assignment_bound':zb,'raw_determinant':str(full),'constant_content':str(content),
            'guard_factors':factors,'primitive_quotient':str(primitive),'extra_exact_controls':controls,
            'modular_full_polynomial_check_prime':p,'sample_manifest':sample_stem.name+'.manifest.json',
            'identity':'raw_determinant=constant_content*primitive_quotient*product(guard^exponent); exact polynomial check passed.',
            'scope':'Exact determinant at this integerlambda from184 exact Z[z] pencils and rigorousrdegree bound183; no GB, no total parameter count.'}
        manifest=save(stem,output);reports.append(summary);print('LAMBDA_COMPLETE',summary,'saved_compressed_bytes',manifest['compressed_bytes'],flush=True)
    (HERE/'runs/constructed_norm_integer_summary.json').write_text(json.dumps({'updated':stamp(),'source_sha256':sourcehash,'reports':reports,'seconds':time.monotonic()-start},indent=2)+'\n')
    print('ALL_REQUESTED_COMPLETE','seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
