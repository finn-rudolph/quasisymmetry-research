# Last updated 2026-11-22 23:44 by X41 (Codex), moving-family assistant
"""Exact small-field T census through the cubic algebra and ALL44 source rows.

Pointwise saturation retains every extension-field background on the stated
old-kernel/forcedscalar chart. This is modular discovery, never a Q conclusion.
"""
import argparse,gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,nmod_poly,Ordering
from affine_reduce import parse

HERE=Path(__file__).resolve().parent

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--prime',type=int,default=37);ap.add_argument('--point',nargs=2,type=int)
    ap.add_argument('--seconds',type=int,default=10600);a=ap.parse_args();p=a.prime;assert p>3;start=time.monotonic()
    paths=[HERE/'runs'/s for s in ['scaled_offsets_full.json.gz','scaled_offset_T_compact.json.gz','scaled_offset_T_compact_row0.json.gz']]
    source,model,row0=[json.loads(gzip.decompress(x.read_bytes())) for x in paths]
    qctx=fmpq_mpoly_ctx.get(model['names'],ordering=Ordering.lex);sctx=fmpq_mpoly_ctx.get(source['names'],ordering=Ordering.lex)
    def modular_terms(text,ctx,names):
        d=parse(text,ctx,names).to_dict();assert all(int(c.q)%p for c in d.values()),'Bad coefficient prime'
        return [(tuple(map(int,m)),int(c.p)*pow(int(c.q),-1,p)%p) for m,c in d.items()]
    polys={k:modular_terms(model[k],qctx,model['names']) for k in ['P','C','P_leading_coefficient']}
    polys['L']=modular_terms(row0['delta_coefficients'][1],qctx,model['names']);polys['Q']=modular_terms(row0['delta_coefficients'][2],qctx,model['names'])
    for i,text in enumerate(model['direction']):polys['pi'+str(i)]=modular_terms(text,qctx,model['names'])
    rows=[modular_terms(row['polynomial'],sctx,source['names']) for row in source['rows']];assert len(rows)==44
    maxpowers=[max(m[i] for row in rows for m,c in row) for i in range(7)]
    points=[tuple(a.point)] if a.point else [(r,z) for r in range(p) for z in range(p)]
    counts={'total':0,'parameter_guard':0,'q_zero':0,'Lambda_zero':0,'scalar_kernel_chart_empty':0,'first_constant_row_empty':0,'second_constant_row_empty':0,'later_row_empty':0,'hits':0}
    hits=[];controls=[];one=nmod_poly([1],p);zero=nmod_poly([],p);beta=nmod_poly([0,1],p)
    order=[4,7,1,9,5,6]+[i for i in range(44) if i not in [4,7,1,9,5,6]]
    for rv,zv in points:
        counts['total']+=1
        if not (zv*rv*(rv+8)*(rv+16)*(rv-2)*(rv-8))%p:counts['parameter_guard']+=1;continue
        q=(2*rv-3*zv+6)%p
        if not q:counts['q_zero']+=1;continue
        rp=[pow(rv,k,p) for k in range(60)];zp=[pow(zv,k,p) for k in range(60)]
        def evpoly(terms):
            cs={}
            for (i,j,k),c in terms:cs[i]=(cs.get(i,0)+c*rp[j]*zp[k])%p
            return nmod_poly([cs.get(i,0) for i in range(max(cs,default=-1)+1)],p)
        P=evpoly(polys['P']);Lambda=evpoly(polys['P_leading_coefficient']);assert Lambda.degree()<=0
        if not Lambda:counts['Lambda_zero']+=1;continue
        assert P.degree()==3 and P[3]==Lambda[0];P*=pow(int(P[3]),-1,p)
        L,Q=evpoly(polys['L']),evpoly(polys['Q']);pi=[evpoly(polys['pi'+str(i)]) for i in range(3)]
        # Cubic length<=3: cubing each forbidden factor removes its full primary
        # support. This handles nonrational and repeated background roots too.
        forbidden=(Q*L*pi[0])%P;bad=P.gcd(forbidden**3);Pgood,rem=divmod(P,bad);assert not rem
        if Pgood.degree()<=0:counts['scalar_kernel_chart_empty']+=1;continue
        Pgood*=pow(int(Pgood[Pgood.degree()]),-1,p)
        g,invQ,unused=Q.xgcd(Pgood);assert g.degree()==0 and g
        invQ*=pow(int(g[0]),-1,p);assert (Q*invQ)%Pgood==one
        delta=(-L*invQ)%Pgood;offsets=[delta*vv%Pgood for vv in pi]
        assert (Q*delta+L)%Pgood==zero
        Av=-int(evpoly(polys['C'])[0])*pow(16*q,-1,p)%p;Bv=beta*pow(q*q,-1,p)%Pgood
        base=[offsets[0],offsets[1],offsets[2],Bv];power_tables=[]
        for value,index in zip(base,[0,1,2,4]):
            table=[one]
            for k in range(maxpowers[index]):table.append(table[-1]*value%Pgood)
            power_tables.append(table)
        Ap=[pow(Av,k,p) for k in range(maxpowers[3]+1)];cache={};values={}
        def evrow(index):
            if index in values:return values[index]
            result=zero
            for (u,v,w,aa,bb,rr,zz),c in rows[index]:
                key=(u,v,w,bb)
                if key not in cache:
                    value=one
                    for table,e in zip(power_tables,key):
                        if e:value=value*table[e]%Pgood
                    cache[key]=value
                scalar=c*Ap[aa]*rp[rr]*zp[zz]%p
                if scalar:result+=cache[key]*scalar
            values[index]=result%Pgood;return values[index]
        assert not evrow(0),'Original row0 does not match forcedscalar chart'
        common=Pgood
        for step,index in enumerate(order):
            common=common.gcd(evrow(index))
            if common.degree()==0:
                counts['first_constant_row_empty' if step==0 else 'second_constant_row_empty' if step==1 else 'later_row_empty']+=1;break
        else:
            for index in range(44):assert not evrow(index)%common
            squarefree=common//common.gcd(common.derivative());unit,factors=squarefree.factor()
            record={'r':rv,'z':zv,'background_gcd_coefficients':list(map(int,common.coeffs())),
                    'squarefree_degree':int(squarefree.degree()),'factors':[[list(map(int,f.coeffs())),int(e)] for f,e in factors],
                    'Pgood':list(map(int,Pgood.coeffs())),'A':Av,'B_map':list(map(int,Bv.coeffs())),
                    'delta_map':list(map(int,delta.coeffs())),'offset_maps':[list(map(int,f.coeffs())) for f in offsets],
                    'all44_zero_mod_common_gcd':True}
            hits.append(record);counts['hits']+=1;print('T_MODULAR_HIT',p,record,flush=True)
        if a.point or len(controls)<3:controls.append({'r':rv,'z':zv,'Pgood':list(map(int,Pgood.coeffs())),'row4':list(map(int,evrow(4).coeffs())),'row7':list(map(int,evrow(7).coeffs()))})
        if counts['total']%200==0:print('CENSUS',p,counts['total'],'of',len(points),'hits',len(hits),'seconds',round(time.monotonic()-start,2),flush=True)
        if time.monotonic()-start>a.seconds:raise RuntimeError('Scheduling time interruption; no mathematical conclusion')
        if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:raise RuntimeError('Light scheduling RSS limit; no mathematical conclusion')
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();out={'updated':stamp+' by X41 (Codex)','prime':p,'counts':counts,'hits':hits,'controls':controls,
        'source_hashes':{x.name:hashlib.sha256(x.read_bytes()).hexdigest() for x in paths},'point':a.point,
        'chart':'Originalparameter guard*z*q*Lambda!=0; actualcubic root satisfiesQ*L*pi_U!=0; root-specific bad factors removed by exactgcd, not whole-parameter Norm saturation.',
        'scope':'Exact finite-field census for rational(r,z), ALLextension-fieldcubic backgrounds andALL44originalrows onstatedchart. No characteristic-zero inference; omittedparameter/scalar/kernelcharts remain open.'}
    tag=f'T_rank3_modular_p{p}'+('_point' if a.point else '');dest=HERE/'runs'/f'{tag}.json.gz';packed=gzip.compress((json.dumps(out,separators=(',',':'))+'\n').encode(),mtime=0);assert len(packed)<1900000;dest.write_bytes(packed)
    print('DONE',p,counts,'seconds',round(time.monotonic()-start,3),'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
