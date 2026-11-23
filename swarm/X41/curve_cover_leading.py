# Last updated 2026-11-22 22:04 by X41 (Codex)
"""Certify monic finite A-covers without expanding their bivariate resultant."""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_poly,nmod_mpoly_ctx,nmod_poly,Ordering
from affine_reduce import parse
from scaled_offset_T_pencil import assignment_dual
from rur_newton import read_checkpoint,write_checkpoint
HERE=Path(__file__).resolve().parent
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--curve',choices=('r3','H'),required=True);a=ap.parse_args();start=time.monotonic()
    p=65521;t0=1 if a.curve=='r3' else 6
    src=HERE/'runs'/f'exceptional_rank_curve_{a.curve}.json.gz';d=read_checkpoint(src)
    names=['A','B','t'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    f,g=[parse(s,c,names) for s in (d['K'],d['necessary_polynomials'][0]['polynomial'])]
    nc=nmod_mpoly_ctx.get(['A','B'],modulus=p,ordering=Ordering.lex)
    def special(h):
        dd={}
        for m,co in h.to_dict().items():
            assert int(co.denominator)%p
            value=int(co.numerator)*pow(int(co.denominator),-1,p)*pow(t0,int(m[2]),p)%p
            key=tuple(map(int,m[:2]));dd[key]=(dd.get(key,0)+value)%p
        return nc.from_dict(dd)
    fs,gs=special(f),special(g);Rs=fs.resultant(gs,'B');assert Rs
    normalization_units=[]
    for v in d['necessary_polynomials']:
        unit=parse(v['removed_unit'],c,names);value=special(unit)
        assert value and all(all(int(e)==0 for e in ex) for ex in value.to_dict())
        normalization_units.append({'unit':str(unit),'closed_value':str(value)})
    shortsrc=HERE/'runs/scaled_offset_short.json.gz';sd=json.loads(gzip.decompress(shortsrc.read_bytes()))
    oldnames=['A','B','r','z'];old=fmpq_mpoly_ctx.get(oldnames,ordering=Ordering.lex);raw=parse(sd['K'],old,oldnames)
    A,B,t=c.gens();rr,zz=(c.constant(3),t) if a.curve=='r3' else (t,24-7*t)
    rawK=c.constant(0)
    for ex,co in raw.to_dict().items():rawK+=co*A**int(ex[0])*B**int(ex[1])*rr**int(ex[2])*zz**int(ex[3])
    ku,rem=divmod(rawK,f);assert not rem
    value=special(ku);assert value and all(all(int(e)==0 for e in ex) for ex in value.to_dict())
    normalization_units.append({'K_normalization_unit':str(ku),'closed_value':str(value)})
    assert Rs.degrees()[1]==0
    rd={int(m[0]):int(co) for m,co in Rs.to_dict().items()};Rclosed=nmod_poly([rd.get(i,0) for i in range(max(rd)+1)],p)
    m,n=int(f.degrees()[1]),int(g.degrees()[1]);size=m+n
    def coeffs(h,degree):
        entries=[]
        for j in range(degree,-1,-1):
            by={}
            for ex,co in h.to_dict().items():
                if int(ex[1])!=j:continue
                ia,it=int(ex[0]),int(ex[2]);by.setdefault(ia,{})[it]=co
            entries.append({ia:fmpq_poly([cs.get(k,0) for k in range(max(cs)+1)]) for ia,cs in by.items()})
        return entries
    fc,gc=coeffs(f,m),coeffs(g,n)
    matrix=[]
    for row in range(n):matrix.append([{}]*row+fc+[{}]*(n-1-row))
    for row in range(m):matrix.append([{}]*row+gc+[{}]*(m-1-row))
    weights=[[max(entry,default=-1000000) for entry in row] for row in matrix]
    u,v,bound=assignment_dual(weights);drop=bound-int(Rclosed.degree());assert drop>=0
    print('BOUND',bound,'CLOSED_DEGREE',Rclosed.degree(),'DROP_TO_CERTIFY',drop,'size',size,flush=True)
    entries=[]
    for i,row in enumerate(matrix):
        out=[]
        for j,poly in enumerate(row):
            dd={u[i]+v[j]-e:q for e,q in poly.items()};assert all(k>=0 for k in dd)
            out.append({k:q for k,q in dd.items() if k<=drop})
        entries.append(out)
    zero=fmpq_poly([]);one=fmpq_poly([1]);states={0:{0:one}}
    for i in range(size):
        new={}
        for mask,poly in states.items():
            for j,entry in enumerate(entries[i]):
                if mask>>j&1 or not entry:continue
                sign=-1 if (mask>>(j+1)).bit_count()%2 else 1
                dest=new.setdefault(mask|(1<<j),{})
                for e,x in poly.items():
                    for k,y in entry.items():
                        if e+k<=drop:dest[e+k]=dest.get(e+k,zero)+sign*x*y
        states={mask:{k:q for k,q in pol.items() if q} for mask,pol in new.items()}
        print('DP_ROW',i+1,'states',len(states),'coeffs',sum(len(v) for v in states.values()),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
        assert resource.getrusage(resource.RUSAGE_SELF).ru_maxrss<200000,'Light scheduling scope exceeded; continuation required, no inference'
    final=states[(1<<size)-1];assert all(not final.get(k,zero) for k in range(drop))
    lead=final.get(drop,zero);assert lead
    leadval=lead(t0);residue=int(leadval.numerator)*pow(int(leadval.denominator),-1,p)%p
    assert residue==int(Rclosed[Rclosed.degree()])
    kb=int(f.degrees()[1]);ls={int(ex[0]):int(co) for ex,co in fs.to_dict().items() if int(ex[1])==kb}
    L=nmod_poly([ls.get(i,0) for i in range(max(ls)+1)],p)
    common,ib,ic=L.xgcd(Rclosed)
    print('B_LEADING_GCD_DEGREE',common.degree(),'R_DEGREE',Rclosed.degree(),flush=True)
    leading_chain=[];leadgcd=Rclosed
    for index,text in enumerate([d['K']]+[v['polynomial'] for v in d['necessary_polynomials']]):
        pp=parse(text,c,names);degree=int(pp.degrees()[1]);ss=special(pp)
        cs={int(ex[0]):int(co) for ex,co in ss.to_dict().items() if int(ex[1])==degree}
        ll=nmod_poly([cs.get(i,0) for i in range(max(cs,default=-1)+1)],p)
        gg,bb,cc=leadgcd.xgcd(ll)
        leading_chain.append({'source_index':index,'full_B_degree':degree,'leading':list(map(int,ll.coeffs())),
          'previous_gcd':list(map(int,leadgcd.coeffs())),'gcd_cofactor':list(map(int,bb.coeffs())),
          'leading_cofactor':list(map(int,cc.coeffs())),'new_gcd':list(map(int,gg.coeffs()))})
        leadgcd=gg
        if leadgcd.degree()==0:break
    print('ALL_B_LEADING_GCD_DEGREE',leadgcd.degree(),flush=True)
    out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
      'source_sha256':hashlib.sha256(src.read_bytes()).hexdigest(),'curve':a.curve,'prime':p,'closed_parameter':t0,
      'source_polynomial_indices':['K',0],'B_degrees':[m,n],'row_weights':u,'column_weights':v,
      'normalization_units':normalization_units,'shortK_source_sha256':hashlib.sha256(shortsrc.read_bytes()).hexdigest(),
      'assignment_bound':bound,'vanishing_reversed_coefficients':drop,'resultant_A_degree':int(Rclosed.degree()),
      'resultant_leading_coefficient_in_t':list(map(str,lead.coeffs())),'closed_resultant':list(map(int,Rclosed.coeffs())),
      'B_leading_closed':list(map(int,L.coeffs())),'B_leading_gcd':list(map(int,common.coeffs())),
      'B_leading_bezout':list(map(int,ib.coeffs())),'B_leading_resultant_cofactor':list(map(int,ic.coeffs())),
      'all_B_leading_unit_trace':leading_chain,'all_B_leading_gcd_degree':int(leadgcd.degree()),
      'seconds':time.monotonic()-start,'peak_rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,
      'scope':'Exact implicit resultant degree/leading certificate. Finite A cover over localO follows from unit leading coefficient. B integrality requires the recorded gcd to be1 or a refined A quotient.'}
    write_checkpoint(HERE/'runs'/f'curve_cover_leading_{a.curve}.json.gz',out)
    print('COMPLETE','seconds',round(out['seconds'],3),'rss',out['peak_rss_kb'],flush=True)
if __name__=='__main__':main()
