# Last updated 2026-11-22 21:38 by X41 (Codex), moving-family assistant
"""Complete degree19 closed-fibre control for a finite/proper Qc model.

The arithmetic result alone is modular. Its characteristic-zero force requires
the finite/proper argument over Z[r] localized at (p,r-rvalue).
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import nmod_poly,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=65521);ap.add_argument('--rvalue',type=int,default=6);args=ap.parse_args()
    start=time.monotonic();p=args.prime;rv=args.rvalue;names=['b','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    paths=[HERE/'runs'/s for s in ['scaled_offset_T_Qcurve.json.gz','scaled_offset_T_alternative.json.gz','scaled_offset_T_compact.json.gz','scaled_offsets_full.json.gz']]
    graph,alt,model,source=[json.loads(gzip.decompress(path.read_bytes())) for path in paths]
    zero=nmod_poly([],p);one=nmod_poly([1],p);z=nmod_poly([0,1],p);denominators=0
    def scalar(co):
        nonlocal denominators
        a,b=int(co.p),int(co.q);assert b%p;denominators+=1
        return (a%p)*pow(b%p,-1,p)%p
    def parameter(f):
        dd={}
        for m,co in f.to_dict().items():assert not m[0];dd[m[2]]=(dd.get(m[2],0)+scalar(co)*pow(rv,m[1],p))%p
        return nmod_poly([dd.get(i,0) for i in range(max(dd,default=-1)+1)],p)
    Qc=parse(graph['Qc'],c,names);Wraw=parameter(Qc);assert Wraw.degree()==Qc.degrees()[2]
    W=Wraw*pow(int(Wraw.leading_coefficient()),-1,p);inverses=[];cache={};traces=[]
    def red(f):return f%W
    def serial(f):return [int(a) for a in f.coeffs()]
    def ps(f):return [serial(a) for a in f]
    def inv(f,label):
        f=red(f);key=tuple(serial(f))
        if key in cache:return cache[key]
        g,s,t=f.xgcd(W)
        if g!=1:raise ArithmeticError('Nonunit '+label+'; split or choose another proper-model closed point, gcd degree '+str(g.degree()))
        quo,s=divmod(s,W);t+=quo*f;assert s*f+t*W==1
        inverses.append({'label':label,'element':serial(f),'inverse':serial(s),'bezout_W':serial(t)});cache[key]=s
        return s
    unit_checks=[]
    def unit(text,label):
        f=parameter(parse(text,c,names));ii=inv(f,label);unit_checks.append({'label':label,'rational_parameter_polynomial':text,'value':serial(red(f)),'inverse':serial(ii)});return red(f),ii
    for text,label in [('z','z'),('r','r'),('r+8','r+8'),('r+16','r+16'),('r-2','r-2'),('r-8','r-8'),('2*r-3*z+6','q'),
             (graph['C'],'graph_C'),(graph['linear_common'],'subresultant_common'),(graph['oldU_leading'],'oldU_leading'),(graph['P_leading'],'Lambda')]:unit(text,label)
    C=red(parameter(parse(graph['C'],c,names)));D=red(parameter(parse(graph['D'],c,names)));beta=red(-D*inv(C,'C'))
    def powers(a,n):
        out=[one]
        for _ in range(n):out.append(red(out[-1]*a))
        return out
    def evaluate(f):
        bp=powers(beta,max(int(f.degrees()[0]),0));zp=powers(z,max(int(f.degrees()[2]),0));ans=zero
        for m,co in f.to_dict().items():ans+=scalar(co)*pow(rv,m[1],p)*red(bp[m[0]]*zp[m[2]])
        return red(ans)
    assert not evaluate(parse(graph['P'],c,names)) and not evaluate(parse(graph['oldU_primitive'],c,names))
    direction=[evaluate(parse(s,c,names)) for s in alt['direction']]
    inv(direction[0],'alternative_direction_U');cross=evaluate(parse(alt['cross_common'],c,names));inv(cross,'alternative_cross_common')
    matrix=[[evaluate(parse(s,c,names)) for s in row['coefficients']] for row in alt['compact_matrix']]
    assert all(not red(sum((red(a*v) for a,v in zip(row,direction)),zero)) for row in matrix)
    ids=[row['id'] for row in alt['compact_matrix']];rows=[matrix[ids.index(s)] for s in ['row_2','row_23']]
    minor=red(rows[0][1]*rows[1][2]-rows[0][2]*rows[1][1]);inv(minor,'rank_two_VW_minor')
    assert minor==red(cross*direction[0])
    q=red(2*rv-3*z+6);iq=inv(q,'q');Ct=parameter(parse(model['C'],c,names));A=red(-Ct*iq*pow(16,-1,p));B=red(beta*iq*iq)
    old=fmpq_mpoly_ctx.get(source['names'],ordering=Ordering.lex)
    def original_row(index):
        rec=source['rows'][index];f=parse(rec['polynomial'],old,source['names']);maxpowers=list(map(int,f.degrees()))
        values=direction+[A,B,nmod_poly([rv],p),z];powersets=[powers(v,max(n,0)) for v,n in zip(values,maxpowers)];out=[zero]*(rec['offset_degree']+1)
        for m,co in f.to_dict().items():
            value=one
            for pp,e in zip(powersets,m):value=red(value*pp[e])
            out[sum(m[:3])]+=scalar(co)*value
        return [red(a) for a in out],rec
    def trim(a):
        while a and not a[-1]:a.pop()
        return a
    def add(a,b):return trim([red((a[i] if i<len(a) else zero)+(b[i] if i<len(b) else zero)) for i in range(max(len(a),len(b)))])
    def mul(a,b):
        if not a or not b:return []
        out=[zero]*(len(a)+len(b)-1)
        for i,x in enumerate(a):
            for j,y in enumerate(b):out[i+j]+=x*y
        return trim([red(a) for a in out])
    def scale(a,s):return trim([red(x*s) for x in a])
    def divide(a,b):
        a=list(a);out=[];ib=inv(b[-1],'Euclid_divisor_leading')
        while a and len(a)>=len(b):
            term=[zero]*(len(a)-len(b))+[red(a[-1]*ib)];out=add(out,term);a=add(a,[-x for x in mul(term,b)])
        return out,a
    def gcd(a,b,label):
        initial=[ps(a),ps(b)];quotients=[];scales=[]
        while b:
            quotient,rem=divide(a,b);assert add(mul(quotient,b),rem)==a
            s=inv(rem[-1],'Euclid_remainder_leading') if rem else one;quotients.append(ps(quotient));scales.append(serial(s));a,b=b,scale(rem,s)
        s=inv(a[-1],'Euclid_final_leading');g=scale(a,s)
        traces.append({'label':label,'initial':initial,'quotients':quotients,'remainder_scales':scales,'final_scale':serial(s),'gcd':ps(g)})
        return g
    originals=[];running=[];infinity=None
    for index in [0,4,7]:
        coefficients,rec=original_row(index);raw=ps(coefficients)
        if index==0:
            assert coefficients[0]==0;coefficients=coefficients[1:]
            infinity={'source_row':0,'divided_by_delta':True,'degree':len(coefficients)-1,'leading':serial(coefficients[-1]),
                'inverse':serial(inv(coefficients[-1],'row0_divdelta_infinity_leading'))}
        coefficients=trim(coefficients);originals.append({'index':index,'source_labels':rec['labels'],'original_offset_degree':rec['offset_degree'],
              'raw_coefficients':raw,'used_coefficients':ps(coefficients),'divided_by_delta':index==0})
        if coefficients:running=scale(coefficients,inv(coefficients[-1],'first_scalar_leading')) if not running else gcd(running,coefficients,'row'+str(index))
        print('ORIGINAL_ROW',index,'degree',len(coefficients)-1,'running_gcd_degree',len(running)-1,'seconds',round(time.monotonic()-start,3),flush=True)
    assert len(running)==1 and running[0]==1
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
       'source_sha256':{path.name:hashlib.sha256(path.read_bytes()).hexdigest() for path in paths},'prime':p,'rvalue':rv,
       'Qc_raw_specialization':serial(Wraw),'Qc_monic_specialization':serial(W),'rank':int(W.degree()),
       'parameter_unit_checks':unit_checks,'coefficient_inverses':inverses,'beta':serial(beta),'A':serial(A),'B':serial(B),
       'alternative_direction':ps(direction),'alternative_matrix':[[serial(a) for a in row] for row in matrix],
       'matrix_row_ids':ids,'alternative_rank_two_minor':serial(minor),'original_rows':originals,'euclidean_traces':traces,
       'scalar_gcd':ps(running),'projective_infinity_unit':infinity,'rational_denominator_audits':denominators,
       'status':'COMPLETE CLOSED FIBRE EMPTY, including projective delta infinity',
       'scope':'Modular arithmetic over every root of the degree19 algebra. Characteristic-zero generic-curve exclusion requires the accompanying finite/proper argument.'}
    print('OUTPUT',save_payload('scaled_offset_T_Qcurve_fibre_r'+str(rv)+'_p'+str(p),out),'seconds',time.monotonic()-start,
          'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
