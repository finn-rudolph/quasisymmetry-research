# Last updated 2026-11-23 00:05 by X41 (Codex), moving-family assistant
"""Exact compact matrix circuit for ALL original stage11 rows on the T chart.

No determinant expansion or solver. All matrix denominators are explicit:
Lambda, q and det(MQ); the original parameter guard is retained separately.
"""
import gzip,hashlib,json,resource,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
from constructed_norm_integer import save,stamp

HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic()
    paths=[HERE/'runs'/s for s in ['scaled_offsets_full.json.gz','scaled_offset_T_compact.json.gz','scaled_offset_T_compact_row0.json.gz','scaled_offset_T_norm_J.json.gz','scaled_offset_T_norm_V.json.gz']]
    source,model,row0,nj,nv=[json.loads(gzip.decompress(p.read_bytes())) for p in paths]
    names=model['names'];ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);b,r,z=ctx.gens()
    q=parse(model['q'],ctx,names);pi0=parse(model['direction'][0],ctx,names)
    J=parse(nj['target'],ctx,names);V=parse(nv['target'],ctx,names)
    Q=parse(row0['delta_coefficients'][2],ctx,names)
    assert 3*pi0==8*r*q*V
    assert 10261168128*Q==q*pi0*J
    old=fmpq_mpoly_ctx.get(source['names'],ordering=Ordering.lex)
    rows=[]
    for i,row in enumerate(source['rows']):
        f=parse(row['polynomial'],old,source['names']);terms=f.to_dict()
        du=int(max(sum(m[:3]) for m in terms));da=int(max(m[3] for m in terms));db=int(max(m[4] for m in terms))
        circuit=[]
        for m,c in terms.items():
            u,v,w,a,bb,rr,zz=map(int,m)
            # Coefficient, then powers of X0,X1,X2,MB,(-CT),d,(16q),q,r,z.
            ex=[u,v,w,bb,a,du-u-v-w,da-a,2*(db-bb),rr,zz]
            assert min(ex)>=0
            circuit.append([str(c),ex])
        rows.append({'index':i,'labels':row['labels'],'source_terms':len(terms),
                     'clearing_exponents':{'detMQ':du,'16q':da,'q':2*db},
                     'matrix_terms':circuit})
    assert len(rows)==44
    result={'updated':stamp(),'source_hashes':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
        'core_manifest_sha256':hashlib.sha256((HERE/'runs/T_rank3_core.manifest.json').read_bytes()).hexdigest(),
        'model_names':names,'source_names':source['names'],'q':str(q),
        'verified_exact_identities':['3*pi_U=8*r*q*V133','10261168128*Q=q*pi_U*J399'],
        'matrix_nodes':{'identity':'I3','MB':'multiplication(beta) in Q(r,z)[beta]/(P/Lambda)',
            'ML':'multiplication(L)','MQ':'multiplication(Q)',
            'MPi':'multiplication(pi_i), i=0,1,2','d':'det(MQ)=Res_beta(P,Q)/Lambda^5',
            'X_i':'-adj(MQ)*ML*MPi','A':'-CT/(16q)','B':'MB/q^2',
            'offset_i':'X_i/d'},
        'term_variable_order':['X0','X1','X2','MB','-CT','d','16q','q','r','z'],
        'rows':rows,'pencil':'det(sum(t^i*C_i,i=0..43))',
        'pencil_degree_bound':129,'exact_Q_evaluations':list(range(130)),
        'chart':'z*r*(r+8)*(r+16)*(r-2)*(r-8)*q*Lambda*Res_beta(P,Q)!=0',
        'nonzero_offset':'No NormL guard. ALL44 rows exclude delta=0 by constructed_background_uniqueness.md; pi_U is automatically unit from the two exact identities.',
        'complements':['original parameter guards','q=0','Lambda=0','Res_beta(P,Q)=0, including harmless other-sheet zeros'],
        'scope':'Exact unevaluated arithmetic circuit and equivalence theorem on its stated chart. No claim that its 130 determinant values have been expanded or solved.'}
    save(HERE/'runs/T_rank3_circuit',result)
    print('PASS exact pi/Q identities; ALL44 integer-exponent matrix circuits;',len(rows),'rows;',sum(x['source_terms'] for x in rows),'terms;',round(time.monotonic()-start,3),'seconds;',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'KB',flush=True)

if __name__=='__main__':main()
