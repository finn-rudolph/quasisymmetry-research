# Last updated 2026-11-22 20:47 by X41 (Codex)
"""Simultaneous Newton lifting of the degree806 even RUR, with moving modulus.

No Groebner or characteristic-polynomial computation. Coordinates are
(t=g^2, X=a2/g, Y=a3/g, H=h/g). Each step is checked against all source rows.
"""
import argparse,hashlib,itertools,json,math,resource,subprocess,time,gzip
from fractions import Fraction
from pathlib import Path
from flint import fmpz_mod_poly_ctx
from qslib.msolve import parse_input
HERE=Path(__file__).resolve().parent

def read_checkpoint(path):
    data=json.loads(gzip.decompress(path.read_bytes()))
    if 'serialized_json_parts' not in data:return data
    raw=[]
    for part in data['serialized_json_parts']:
        payload=(path.parent/part['file']).read_bytes()
        assert hashlib.sha256(payload).hexdigest()==part['sha256']
        raw.append(gzip.decompress(payload))
    text=b''.join(raw);assert hashlib.sha256(text).hexdigest()==data['serialized_sha256']
    return json.loads(text)

def write_checkpoint(path,data):
    raw=(json.dumps(data,separators=(',',':'))+'\n').encode();payload=gzip.compress(raw,mtime=0)
    if len(payload)<1900000:path.write_bytes(payload);return
    parts=[]
    for i,begin in enumerate(range(0,len(raw),1500000)):
        part=path.with_name(path.name.removesuffix('.json.gz')+f'_part{i:03}.txt.gz')
        packed=gzip.compress(raw[begin:begin+1500000],mtime=0);assert len(packed)<1900000
        part.write_bytes(packed);parts.append({'file':part.name,'sha256':hashlib.sha256(packed).hexdigest()})
    manifest={'updated':data['updated'],'serialized_json_parts':parts,'serialized_sha256':hashlib.sha256(raw).hexdigest()}
    path.write_bytes(gzip.compress(json.dumps(manifest,separators=(',',':')).encode(),mtime=0))

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521)
    ap.add_argument('--precision',type=int,default=2);ap.add_argument('--resume')
    ap.add_argument('--rss-limit-kb',type=int,default=200000,help='0 disables the light-work check for a separately scheduled main/cluster run')
    args=ap.parse_args();p=args.prime;assert p in (65521,65519)
    assert args.precision>0 and args.precision&(args.precision-1)==0
    start=time.monotonic();stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    src=HERE/'cluster/inputs/regular11_p0.ms';inp=parse_input(src.read_text())
    assert inp.report.ok and inp.char==0
    even=[];parities=[]
    for f in inp.polys[:4]:
        out={};parity=sum(next(iter(f)))%2
        for m,c in f.items():
            assert m[0]==0 and sum(m)%2==parity
            key=(sum(m)//2,m[1],m[2],m[3]);assert key not in out
            co=Fraction(c);assert co.denominator%p;out[key]=co
        even.append(out);parities.append(parity)
    derivatives=[]
    for f in even:
        derivatives.append([{tuple(e-int(j==k) for j,e in enumerate(m)):co*m[k]
                              for m,co in f.items() if m[k]} for k in range(4)])
    allpolys=even+[f for row in derivatives for f in row]
    groups=[]
    for f in allpolys:
        by={}
        for m,co in f.items():by.setdefault(m[1:],{})[m[0]]=co
        groups.append(by)
    maxpowers=[max(m[j] for f in allpolys for m in f) for j in range(1,4)]
    keys=set(key for by in groups for key in by)
    def algebra(modulus,Pcoeff,coords):
        ctx=fmpz_mod_poly_ctx(modulus);P=ctx(Pcoeff);images=[ctx(cs) for cs in coords]
        one=ctx([1]);zero=ctx([]);powers=[]
        for value,degree in zip(images,maxpowers):
            powers.append([one])
            for i in range(degree):powers[-1].append(powers[-1][-1]*value%P)
        mon={}
        for key in keys:
            value=one
            for j,e in enumerate(key):
                if e:value=value*powers[j][e]%P
            mon[key]=value
        result=[]
        for by in groups:
            value=zero
            for key,coef in by.items():
                cs=[0]*(max(coef)+1)
                for i,co in coef.items():cs[i]=co.numerator*pow(co.denominator,-1,modulus)%modulus
                value+=ctx(cs)*mon[key]
            result.append(value%P)
        F=result[:4];J=[result[4+4*i:8+4*i] for i in range(4)]
        def det(matrix):
            n=len(matrix);ans=zero
            for perm in itertools.permutations(range(n)):
                value=one if sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n))%2==0 else -one
                for i,j in enumerate(perm):value=value*matrix[i][j]%P
                ans+=value
            return ans%P
        D=det(J)
        adj=[]
        for i in range(4):
            adj.append([])
            for j in range(4):
                minor=[[J[k][l] for l in range(4) if l!=i] for k in range(4) if k!=j]
                adj[-1].append(det(minor)*((-1)**(i+j)))
        return ctx,P,images,F,J,D,adj
    if args.resume:
        prevpath=HERE/'runs'/args.resume;record=read_checkpoint(prevpath)
        assert record['prime']==p and record['source_sha256']==hashlib.sha256(src.read_bytes()).hexdigest()
        k=record['precision'];Pcoeff=list(map(int,record['P_coefficients']));coords=[list(map(int,cs)) for cs in record['coordinates_X_Y_H']]
        invcoeff=list(map(int,record['jacobian_determinant_inverse']));history=record['steps']
    else:
        rur=json.loads((HERE/'runs'/f'modular_parameter_rur_p{p}.json').read_text())
        lift=json.loads((HERE/'runs'/f'modular_parameter_lifts_p{p}.json').read_text())
        k=1;Pcoeff=rur['P_coefficients'];coords=lift['coordinate_multipliers_of_g'][:3];history=[]
        ctx,P,images,F,J,D,adj=algebra(p,Pcoeff,coords)
        assert all(f==0 for f in F) and P.degree()==806 and P[0]!=0
        assert P.gcd(P.derivative())==ctx([1])
        gcd,inv,_=D.xgcd(P);assert gcd==ctx([1]);invcoeff=list(map(int,inv.coeffs()))
    assert k<=args.precision
    while k<args.precision:
        m=p**k;q=m*m
        ctx,P,images,F,J,D,adj=algebra(q,Pcoeff,coords);one=ctx([1])
        assert all(all(int(c)%m==0 for c in f.coeffs()) for f in F)
        inverse=ctx(invcoeff);inverse=inverse*(2-D*inverse)%P
        assert D*inverse%P==one
        delta=[]
        for row in adj:
            value=ctx([])
            for a,f in zip(row,F):value+=a*f
            value=-value*inverse%P
            assert all(int(c)%m==0 for c in value.coeffs())
            delta.append(value)
        # Check the Newton linear solve independently before changing coordinates.
        for i in range(4):
            value=F[i]
            for j in range(4):value+=J[i][j]*delta[j]
            assert value%P==0
        Pnew=P-(delta[0]*P.derivative()%P)
        newimages=[f+(df-delta[0]*f.derivative())%P for f,df in zip(images,delta[1:])]
        assert Pnew.degree()==806 and int(Pnew[806])==1
        newPcoeff=list(map(int,Pnew.coeffs()));newcoords=[list(map(int,f.coeffs())) for f in newimages]
        ctx2,P2,images2,F2,J2,D2,adj2=algebra(q,newPcoeff,newcoords)
        assert all(f==0 for f in F2)
        # Refresh at the NEW Jacobian and modulus; old inverse is only m-accurate.
        inverse=ctx2(list(map(int,inverse.coeffs())));inverse=inverse*(2-D2*inverse)%P2
        assert D2*inverse%P2==ctx2([1])
        k*=2;Pcoeff=newPcoeff;coords=newcoords;invcoeff=list(map(int,inverse.coeffs()))
        info={'precision':k,'modulus_bits':q.bit_length(),'source_remainders_zero':True,
              'newton_linear_solve_checked':True,'new_determinant_inverse_checked':True,
              'seconds':time.monotonic()-start,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss}
        history.append(info);print('LIFT',info,flush=True)
        output={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
          'prime':p,'precision':k,'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),
          'source_parities':parities,'P_coefficients':list(map(str,Pcoeff)),
          'coordinates_X_Y_H':[[str(c) for c in cs] for cs in coords],
          'jacobian_determinant_inverse':list(map(str,invcoeff)),'steps':history,
          'scope':'Exact p-adic RUR to stated precision; no characteristic-zero rational reconstruction or exhaustiveness asserted.'}
        dest=HERE/'runs'/f'rur_newton_p{p}_k{k}.json.gz';write_checkpoint(dest,output)
        assert not args.rss_limit_kb or info['rss_kb']<args.rss_limit_kb,'Light scope exceeded; retain exact checkpoint and schedule larger work separately'
    print('COMPLETE','precision',k,'seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
