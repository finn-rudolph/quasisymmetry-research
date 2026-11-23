# Last updated 2026-11-22 21:08 by X41 (Codex), structural assistant
"""Explicit rational z-containers for original guard lines, with every parameter divisor retained."""
import argparse,gzip,json,time,subprocess,resource,itertools,hashlib
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--line',choices=['g_m16','g_m8','g_2','g_8'],required=True)
ap.add_argument('--stage',choices=['core','zero','plane','all'],default='core');args=ap.parse_args();line=args.line;start=time.time()
def load(s):return json.loads(gzip.decompress((H/'runs'/s).read_bytes()))
ctx3=fmpq_mpoly_ctx.get(['A','B','z'],ordering=Ordering.lex);A3,B3,z3=ctx3.gens()
c=fmpq_mpoly_ctx.get(['B','z'],ordering=Ordering.lex);B,z=c.gens();zero=c.constant(0);one=c.constant(1)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'line':line,'stage':args.stage,
     'names':['B','z'],'guard':'z!=0','parameter_factors':[]}
def monitor(label):
    rss=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
    print(label,'seconds',round(time.time()-start,3),'rss',rss,flush=True)
    if rss>200000:raise RuntimeError('Light RSS boundary; saved completed work, no conclusion from interrupted step')
def addfactor(label,f):
    assert f and f.degrees()[0]==0
    f=f/f.leading_coefficient();out['parameter_factors'].append({'label':label,'polynomial':str(f),'degree':int(f.degrees()[1])})
    return f
def save(status):
    out['status']=status;raw=(json.dumps(out,separators=(',',':'),default=int)+'\n').encode();packed=gzip.compress(raw,mtime=0)
    tag='guard_explicit_'+line+'_'+args.stage
    if len(packed)>=1900000:
        pieces=[]
        for i,k in enumerate(range(0,len(raw),1600000)):
            name=tag+'_part'+str(i).zfill(3)+'.txt.gz';part=gzip.compress(raw[k:k+1600000],mtime=0)
            assert len(part)<1900000;(H/'runs'/name).write_bytes(part);pieces.append({'file':name,'sha256':hashlib.sha256(part).hexdigest()})
        packed=gzip.compress(json.dumps({'serialized_json_parts':pieces,'serialized_sha256':hashlib.sha256(raw).hexdigest()}).encode(),mtime=0)
    (H/'runs'/(tag+'.json.gz')).write_bytes(packed);monitor('SAVED '+status)
def coefficient(f,k):
    return c.from_dict({(0,m[1]):co for m,co in f.to_dict().items() if m[0]==k})
def content_vec(vec):
    ans=None
    for f in vec:
        for k in range(max(f.degrees()[0],-1)+1):
            q=coefficient(f,k)
            if q:ans=q if ans is None else ans.gcd(q)
    return ans if ans is not None else one
def normalize(vec,label):
    g=content_vec(vec);assert g.degrees()[0]==0 and g
    divided=[v/g for v in vec]
    scalar=next((v.leading_coefficient() for v in divided if v),1);divided=[v/scalar for v in divided]
    assert all(g*scalar*v==raw for v,raw in zip(divided,vec))
    addfactor(label,g)
    return divided,g*c.constant(scalar)
def det(M):
    ans=zero;n=len(M)
    for perm in itertools.permutations(range(n)):
        value=c.constant((-1)**sum(perm[i]>perm[j] for i in range(n) for j in range(i+1,n)))
        for i,j in enumerate(perm):value*=M[i][j]
        ans+=value
    return ans
try:
    el=load('guard_rank_elim_'+line+'.json.gz')
    if args.stage in ['core','all']:
        cover=load('guard_function_cover_'+line+'.json.gz');probe=load('guard_function_'+line+'_p65521.json.gz')
        src=load('guard_offsets_'+line+'.json.gz');mat=load('guard_module_'+line+'_d3_rank'+('_subset' if line=='g_2' else '')+'.json.gz')
        T=parse(cover['A_support'],ctx3,['A','B','z']);d3=T.derivative(0);c3=T-d3*A3
        D=c.from_dict({(0,m[2]):co for m,co in d3.to_dict().items()});C=c.from_dict({(0,m[2]):co for m,co in c3.to_dict().items()})
        addfactor('A leading coefficient',D)
        def clear_A(f,power=None):
            power=max(f.degrees()[0],0) if power is None else power;ans=zero
            for m,co in f.to_dict().items():ans+=co*(-C)**m[0]*D**(power-m[0])*B**m[1]*z**m[2]
            return ans
        cover_source=parse(el['necessary_polynomials'][cover['B_cover_source_index']]['polynomial'],ctx3,['A','B','z'])
        Praw=clear_A(cover_source);[P],Punit=normalize([Praw],'B-cover parameter content');degree=P.degrees()[0]
        assert degree==3
        leading=coefficient(P,degree);addfactor('B-cover leading coefficient',leading)
        out['A_support']=str(T);out['A_denominator']=str(D);out['A_constant']=str(C)
        out['B_cover']={'source_index':cover['B_cover_source_index'],'A_clearing_power':int(cover_source.degrees()[0]),
                        'raw':str(Praw),'normalizing_factor':str(Punit),'polynomial':str(P),'leading':str(leading)}
        def reduce_vector(vec,label):
            rems=[];powers=[];quotients=[]
            for raw in vec:
                f=raw;k=0
                while f and f.degrees()[0]>=degree:
                    deg=f.degrees()[0];f=leading*f-coefficient(f,deg)*B**(deg-degree)*P;k+=1
                q,r=divmod(leading**k*raw-f,P);assert not r
                rems.append(f);powers.append(k);quotients.append(q)
            power=max(powers,default=0)
            aligned=[f*leading**(power-k) for f,k in zip(rems,powers)]
            normalized,unit=normalize(aligned,label+' parameter content')
            cert={'common_leading_power':power,'normalizing_factor':str(unit),'remainders':list(map(str,normalized)),
                  'quotients':[str(q*leading**(power-k)) for q,k in zip(quotients,powers)]}
            assert all(leading**power*raw-unit*rem==P*parse(q,c,['B','z']) for raw,rem,q in zip(vec,normalized,cert['quotients']))
            return normalized,cert
        n=len(src['normal_names']);permutation=list(range(len(mat['linear_rows'])));chosen=[]
        for op in probe['row_operations']:
            a,b=op['rank_row'],op['pivot_row'];permutation[a],permutation[b]=permutation[b],permutation[a];chosen.append(permutation[a])
        assert len(chosen)==n-1
        M=[];mrecords=[]
        for rowid in chosen:
            pp=[parse(s,ctx3,['A','B','z']) for s in mat['linear_rows'][rowid]['coefficients']];power=max(f.degrees()[0] for f in pp)
            row=[clear_A(f,power) for f in pp];M.append(row);mrecords.append({'row_index':rowid,'A_clearing_power':int(power),'coefficients':list(map(str,row))})
        w=[(-1)**j*det([[row[k] for k in range(n) if k!=j] for row in M]) for j in range(n)]
        assert all(sum((a*b for a,b in zip(row,w)),zero)==0 for row in M)
        wred,wcert=reduce_vector(w,'kernel vector');free=probe['free_offset'];pivot_norm=P.resultant(wred[free],'B')
        assert pivot_norm and pivot_norm.degrees()[0]==0;addfactor('kernel pivot norm',pivot_norm)
        out['kernel']={'selected_rows':mrecords,'raw_cofactors':list(map(str,w)),'reduction':wcert,
                       'free_offset':free,'pivot_norm':str(pivot_norm)}
        monitor('KERNEL norm degree '+str(pivot_norm.degrees()[1]))
        candidates=[r['index'] for r in probe['original_rows'] if r['original_offset_degree']==2 and len(r['polynomial'])==3]
        assert len(candidates)>=2;pair=candidates[:2];old=fmpq_mpoly_ctx.get(src['names'],ordering=Ordering.lex);quads=[];qrecords=[]
        for idx in pair:
            f=parse(src['rows'][idx]['polynomial'],old,src['names']);assert all(sum(m[:n]) in [1,2] for m in f.to_dict())
            power=max(m[n] for m in f.to_dict());vv=[zero,zero]
            for m,co in f.to_dict().items():
                value=co*(-C)**m[n]*D**(power-m[n])*B**m[n+1]*z**m[n+2]
                for wj,k in zip(wred,m[:n]):value*=wj**k
                vv[sum(m[:n])-1]+=value
            qq,cert=reduce_vector(vv,'original row '+str(idx));quads.append(qq)
            qrecords.append({'source_index':idx,'A_clearing_power':int(power),'raw_delta_linear_quadratic':list(map(str,vv)),'reduction':cert})
            monitor('QUAD '+str(idx)+' terms '+str([len(p) for p in qq]))
        rawH=quads[0][0]*quads[1][1]-quads[1][0]*quads[0][1]
        [HH],hcert=reduce_vector([rawH],'nonzero-offset compatibility')
        norm=P.resultant(HH,'B');assert norm and norm.degrees()[0]==0
        addfactor('nonzero-offset compatibility norm',norm)
        out['scalar_rows']=qrecords;out['compatibility']={'raw':str(rawH),'reduction':hcert,'norm':str(norm),
            'reason':'On the nonzero-offset branch delta!=0, divide each quadratic original row by delta. Their linear delta resultant is H.'}
        monitor('CORE COMPATIBILITY norm degree '+str(norm.degrees()[1]));save('CORE COMPLETE; plane exceptions still required for an all-z container')
    if args.stage in ['zero','plane','all']:
        def plane_resultant(first,second,label):
            R=first.resultant(second,'A');assert R and R.degrees()[0:2]==(0,0)
            rr=c.from_dict({(0,m[2]):co for m,co in R.to_dict().items()});addfactor(label,rr)
            monitor(label+' degree '+str(rr.degrees()[1]));return str(R)
        zero_data=load('guard_zero_offsets_'+line+'.json.gz');ZZ=[parse(r['polynomial'],ctx3,['A','B','z']) for r in zero_data['B_resultants']]
        assert len(ZZ)>=2
        zcombo=None
        for k in range(1,9):
            candidate=sum((k**i*f for i,f in enumerate(ZZ[1:])),ctx3.constant(0))
            if ZZ[0].gcd(candidate).degrees()[0]==0:zcombo=candidate;break
        assert zcombo is not None
        out['zero_offset_plane']={'source_first':0,'combination_base':k,'second':str(zcombo),'resultant':plane_resultant(ZZ[0],zcombo,'zero-offset plane resultant')}
        if args.stage=='zero':
            save('ZERO-OFFSET CONTAINER COMPLETE');raise SystemExit()
        plane=[parse(r['polynomial'],ctx3,['A','B','z']) for r in el['B_resultants']];common=parse(el['common_gcd'],ctx3,['A','B','z'])
        quotient=[f/common for f in plane];assert all(common*q==f for f,q in zip(plane,quotient))
        combo=None
        for k in range(1,9):
            candidate=sum((k**i*f for i,f in enumerate(quotient[1:])),ctx3.constant(0))
            if quotient[0].gcd(candidate).degrees()[0]==0:combo=candidate;break
        assert combo is not None
        out['off_support_plane']={'common':str(common),'quotients':list(map(str,quotient)),'combination_base':k,
                                   'second':str(combo),'resultant':plane_resultant(quotient[0],combo,'off-support plane resultant')}
        save('PLANE COMPLETE' if args.stage=='plane' else 'ALL COMPLETE: product of all listed nonzero factors is an explicit parameter container')
except Exception as exc:
    out['error']=str(exc);save('UNRESOLVED: '+str(exc));raise
