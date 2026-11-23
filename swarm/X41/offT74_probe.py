# Last updated 2026-11-22 22:18 by X41 (Codex), moving-family assistant
"""Complete modular finite-algebra diagnostic of the remaining r=6 degree74 factor."""
import gzip,hashlib,itertools,json,resource,subprocess,time
from pathlib import Path
from flint import nmod_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();p=65521;rv=6;paths=[HERE/'runs'/s for s in ['scaled_offset_bfree_full_resultant_compare.json',
             'scaled_offset_bmodule_support.json.gz','scaled_offset_bfree_full_minors.json.gz','scaled_offset_module_cubic.json.gz']]
    factor=json.loads(paths[0].read_text());support,new,matrixdata=[json.loads(gzip.decompress(path.read_bytes())) for path in paths[1:]]
    f=next(co for co,e in factor['factors'] if len(co)==75);Wraw=nmod_poly([int(x)%p for x in f],p);assert Wraw.degree()==74
    W=Wraw*pow(int(Wraw.leading_coefficient()),-1,p);zero=nmod_poly([],p);one=nmod_poly([1],p);z=nmod_poly([0,1],p)
    inverses=[];cache={};traces=[];audits=0;out={}
    def serial(a):return [int(x) for x in a.coeffs()]
    def ps(a):return [serial(v) for v in a]
    def red(a):return a%W
    def scalar(co):
        nonlocal audits
        assert int(co.q)%p;audits+=1;return int(co.p)%p*pow(int(co.q)%p,-1,p)%p
    def inv(a,label):
        a=red(a);key=tuple(serial(a))
        if key in cache:return cache[key]
        g,s,t=a.xgcd(W)
        if g!=1:raise ArithmeticError('Finite algebra split required for '+label+'; gcd degree '+str(g.degree()))
        quo,s=divmod(s,W);t+=quo*a;assert s*a+t*W==1
        cache[key]=s;inverses.append({'label':label,'element':serial(a),'inverse':serial(s),'bezout_W':serial(t)});return s
    def trim(a):
        while a and not a[-1]:a.pop()
        return a
    def add(a,b):return trim([red((a[i] if i<len(a) else zero)+(b[i] if i<len(b) else zero)) for i in range(max(len(a),len(b)))])
    def mul(a,b):
        if not a or not b:return []
        result=[zero]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):result[i+j]+=x*y
        return trim([red(v) for v in result])
    def neg(a):return [-x for x in a]
    def scale(a,s):return trim([red(v*s) for v in a])
    def divide(a,b):
        a=list(a);q=[];ib=inv(b[-1],'Euclid divisor')
        while a and len(a)>=len(b):
            term=[zero]*(len(a)-len(b))+[red(a[-1]*ib)];q=add(q,term);a=add(a,neg(mul(term,b)))
        return q,a
    def gcd(a,b,label):
        initial=[ps(a),ps(b)];qs=[];scales=[]
        while b:
            q,r=divide(a,b);assert add(mul(q,b),r)==a;s=inv(r[-1],'Euclid remainder') if r else one
            qs.append(ps(q));scales.append(serial(s));a,b=b,scale(r,s)
        s=inv(a[-1],'Euclid final');g=scale(a,s);traces.append({'label':label,'initial':initial,'quotients':qs,'remainder_scales':scales,'final_scale':serial(s),'gcd':ps(g)})
        return g
    def powers(a,n):
        out=[one]
        for _ in range(n):out.append(red(out[-1]*a))
        return out
    names=support['names'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);common=parse(support['gcd'],c,names)
    polys=[parse(rec['determinant'],c,names)/common for rec in support['determinants']]
    polys+=[parse(rec['determinant'],c,names) for rec in new['determinants'][1:]]
    def Acoeff(f):
        result=[zero]*(int(f.degrees()[0])+1)
        for m,co in f.to_dict().items():result[m[0]]+=scalar(co)*pow(rv,m[1],p)*z**m[2]
        return trim([red(v) for v in result])
    base=[Acoeff(f) for f in polys];Ag=[]
    def save(status):
        out.update({'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
          'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest() for path in paths},'prime':p,'rvalue':rv,
          'W':serial(W),'coefficient_inverses':inverses,'euclidean_traces':traces,'rational_denominator_audits':audits,
          'status':status,'scope':'FIXED-r MODULAR finite-algebra diagnostic only. No characteristic-zero curve assertion without a global finite/proper model.'})
        print('OUTPUT',save_payload('offT74_probe',out),'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    try:
        for i,f in enumerate(base):
            if not f:continue
            Ag=scale(f,inv(f[-1],'first A')) if not Ag else gcd(Ag,f,'A'+str(i));print('A_GCD',i,len(Ag)-1,flush=True)
            if len(Ag)==1:out['A_cofactors']=list(map(ps,base));out['A_gcd']=ps(Ag);save('EMPTY: all A cofactors have unit gcd');return
        out['A_cofactors']=list(map(ps,base));out['A_gcd']=ps(Ag)
        if len(Ag)!=2:save('A extension degree '+str(len(Ag)-1)+' needs a larger coefficient algebra');return
        A0=-Ag[0];out['A0']=serial(A0)
        def parameter_at_A(text):
            f=parse(text,c,names);aa=powers(A0,max(int(f.degrees()[0]),0));ans=zero
            for m,co in f.to_dict().items():ans+=scalar(co)*pow(rv,m[1],p)*red(aa[m[0]]*z**m[2])
            return red(ans)
        for text,label in [('z','z'),('7*r+z-24','H'),('32*A*r-48*A*z+96*A-497*r^3-30*r^2*z+2076*r^2+27*r*z^2+112*r*z-1656*r-60*z^2-16*z+224','T')]:
            value=parameter_at_A(text);out[label]=serial(value);print('GUARD',label,'zero',not value,flush=True)
            inv(value,label)
        mn=matrixdata['names'];mc=fmpq_mpoly_ctx.get(mn,ordering=Ordering.lex)
        def Bcoeff(f):
            aa=powers(A0,max(int(f.degrees()[0]),0));result=[zero]*(int(f.degrees()[1])+1)
            for m,co in f.to_dict().items():result[m[1]]+=scalar(co)*pow(rv,m[2],p)*red(aa[m[0]]*z**m[3])
            return trim([red(v) for v in result])
        matrix=[[Bcoeff(parse(text,mc,mn)) for text in rec['coefficients']] for rec in matrixdata['linear_consequences']]
        out['matrix_B_polynomials']=[[ps(v) for v in row] for row in matrix];out['matrix_row_ids']=[rec['id'] for rec in matrixdata['linear_consequences']]
        Bg=[];used=[]
        for indices in itertools.combinations(range(len(matrix)),3):
            a,b,v=[matrix[i] for i in indices]
            det=add(add(mul(a[0],add(mul(b[1],v[2]),neg(mul(b[2],v[1])))),neg(mul(a[1],add(mul(b[0],v[2]),neg(mul(b[2],v[0])))))),mul(a[2],add(mul(b[0],v[1]),neg(mul(b[1],v[0])))))
            if not det:continue
            used.append({'indices':indices,'polynomial':ps(det)});Bg=scale(det,inv(det[-1],'first B')) if not Bg else gcd(Bg,det,'B'+str(indices))
            print('B_GCD',indices,len(Bg)-1,'seconds',round(time.monotonic()-start,3),flush=True)
            if len(Bg)==1:break
        out['B_minors_used']=used;out['B_gcd']=ps(Bg)
        save('EMPTY: full original matrix minors have unit B gcd' if len(Bg)==1 else 'SURVIVING original rankdrop B degree '+str(len(Bg)-1))
    except Exception as exc:out['error']=str(exc);save('UNRESOLVED: '+str(exc));raise

if __name__=='__main__':main()
