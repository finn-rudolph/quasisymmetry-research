# Last updated 2026-11-22 21:14 by X41 (Codex), moving-family assistant
"""Exact20x20 T-branch Macaulay pencils from factored coefficient references.

The20x20 selections use all P/row0 multiples and, respectively, row4 or7.
No full bivariate determinant is expanded. RSS interruptions are scheduling only.
"""
import argparse,gzip,hashlib,json,math,multiprocessing,resource,subprocess,time,traceback
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,fmpq_poly,fmpz_poly,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
HERE=Path(__file__).resolve().parent

def build():
    paths=[HERE/'runs/scaled_offset_T_compact.json.gz']+[HERE/'runs'/f'scaled_offset_T_reduced_row{j}.json.gz' for j in [0,4,7]]
    data=[json.loads(gzip.decompress(p.read_bytes())) for p in paths];names=data[0]['names']
    c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);pc=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex)
    def parameter(f):return pc.from_dict({m[1:]:co for m,co in f.to_dict().items()})
    one=pc.constant(1);generators=[];entry=[]
    def append(label,coeffs,drop):
        terms={}
        for j,(f,factor) in enumerate(coeffs):
            groups={}
            for mon,co in f.to_dict().items():groups.setdefault(int(mon[0]),{})[mon[1:]]=co
            for b,raw in groups.items():
                assert j-drop>=0;terms[(b,j-drop)]=len(entry);entry.append((pc.from_dict(raw),factor))
        generators.append({'label':label,'terms':terms})
    append('P',[(parse(data[0]['P'],c,names),one)],0)
    for source,row in zip(data[1:],[0,4,7]):
        values=[(parse(v['multiplier'],c,names),parse(v['remainder'],c,names)) for v in source['coefficients']]
        largest=max((M for M,R in values),key=lambda f:f.total_degree())
        append('row'+str(row),[(R,parameter(largest/M)) for M,R in values],1 if row==0 else 0)
    columns=sorted([(b,d) for b in range(5) for d in range(4)],key=lambda ex:(sum(ex),ex[1],ex[0]))
    descriptors=[];matrix=[]
    for gi,gen in enumerate(generators):
        maxb=max(ex[0] for ex in gen['terms']);maxd=max(ex[1] for ex in gen['terms'])
        for bi in range(5-maxb):
            for di in range(4-maxd):
                descriptors.append({'generator':gi,'multiplier':[bi,di]})
                matrix.append([gen['terms'].get((b-bi,d-di),-1) for b,d in columns])
    assert [sum(v['generator']==i for v in descriptors) for i in range(4)]==[8,9,3,3]
    selections={4:[i for i,v in enumerate(descriptors) if v['generator'] in [0,1,2]],
                7:[i for i,v in enumerate(descriptors) if v['generator'] in [0,1,3]]}
    assert all(len(v)==20 for v in selections.values())
    return paths,data[0],entry,generators,columns,descriptors,matrix,selections

def assignment_dual(weights):
    n=len(weights);u=[0]*(n+1);v=[0]*(n+1);p=[0]*(n+1);way=[0]*(n+1)
    for i in range(1,n+1):
        p[0]=i;j0=0;minv=[10**12]*(n+1);used=[False]*(n+1)
        while True:
            used[j0]=True;i0=p[j0];delta=10**12;j1=0
            for j in range(1,n+1):
                if not used[j]:
                    cur=-weights[i0-1][j-1]-u[i0]-v[j]
                    if cur<minv[j]:minv[j]=cur;way[j]=j0
                    if minv[j]<delta:delta=minv[j];j1=j
            for j in range(n+1):
                if used[j]:u[p[j]]+=delta;v[j]-=delta
                else:minv[j]-=delta
            j0=j1
            if p[j0]==0:break
        while True:
            j1=way[j0];p[j0]=p[j1];j0=j1
            if not j0:break
    match=[0]*n
    for j in range(1,n+1):match[p[j]-1]=j-1
    ur=[-x for x in u[1:]];vc=[-x for x in v[1:]]
    assert all(ur[i]+vc[j]>=weights[i][j] for i in range(n) for j in range(n))
    bound=sum(ur)+sum(vc);assert bound==sum(weights[i][match[i]] for i in range(n))
    return ur,vc,bound

def determinant(matrix):
    M=[row[:] for row in matrix];n=len(M);previous=fmpz_poly([1]);sign=1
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
                numerator=pivot*M[i][j]-M[i][k]*M[k][j];value,remainder=divmod(numerator,previous);assert not remainder;M[i][j]=value
        for i in range(k+1,n):M[i][k]=fmpz_poly([])
        previous=pivot
        print('BAREISS',k,'pivot_degree',pivot.degree(),'rss',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    return sign*M[-1][-1]

def worker(fixed,value,queue):
    start=time.monotonic();tag=f'scaled_offset_T_pencil_{fixed}{value}'
    try:
        paths,model,entries,generators,columns,descriptors,indices,selections=build();fixed_index=['r','z'].index(fixed);free=1-fixed_index
        def evaluate(f):
            coeff={}
            for mon,co in f.to_dict().items():coeff[int(mon[free])]=coeff.get(int(mon[free]),fmpq(0))+co*value**mon[fixed_index]
            return fmpq_poly([coeff.get(i,0) for i in range(max(coeff,default=-1)+1)])
        evaluated=[evaluate(a)*evaluate(b) for a,b in entries]
        degrees=[int(a.degrees()[free]+b.degrees()[free]) for a,b in entries]
        denominators=[]
        for gen in generators:
            denominator=1
            for ei in gen['terms'].values():
                for co in evaluated[ei].coeffs():denominator=math.lcm(denominator,int(co.q))
            denominators.append(denominator)
        def integer_entry(ei,gi):
            if ei<0:return fmpz_poly([])
            f=evaluated[ei]*denominators[gi];assert all(co.q==1 for co in f.coeffs());return fmpz_poly([int(co.p) for co in f.coeffs()])
        matrix=[[integer_entry(ei,desc['generator']) for ei in row] for row,desc in zip(indices,descriptors)]
        records=[];dets=[]
        for target,selected in selections.items():
            weights=[[degrees[ei] if ei>=0 else -100000 for ei in indices[i]] for i in selected]
            ur,vc,bound=assignment_dual(weights);print('START_PENCIL row',target,'global_bound',bound,'seconds',round(time.monotonic()-start,3),flush=True)
            det=determinant([matrix[i] for i in selected]);assert det
            dets.append(det);record={'target_row':target,'selected_rows':selected,'degree':int(det.degree()),'global_degree_upper_bound':bound,
                'bound_attained':int(det.degree())==bound,'row_dual_weights':ur,'column_dual_weights':vc,
                'integer_row_denominators':[str(denominators[descriptors[i]['generator']]) for i in selected],
                'coefficients_ascending':list(map(str,det.coeffs()))}
            records.append(record)
            artifact=save_payload(tag+'_row'+str(target),{'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
                 'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},'fixed':fixed,'value':value,'columns':columns,
                 'row_descriptors':descriptors,'pencil':record,'scope':'Exact pencil only; global degree bound and attainment explicitly separate.'})
            print('PENCIL_COMPLETE',target,'degree',det.degree(),'bound',bound,'artifact',artifact,flush=True)
        common=dets[0].gcd(dets[1]);pc=fmpq_mpoly_ctx.get(['r','z'],ordering=Ordering.lex);r,z=pc.gens()
        lambda_poly=parse(model['P_leading_coefficient'],pc,['r','z']);guard=z*r*(r+8)*(r+16)*(r-2)*(r-8)*(2*r-3*z+6)*lambda_poly
        univar=evaluate(guard);den=1
        for co in univar.coeffs():den=math.lcm(den,int(co.q))
        guard_int=fmpz_poly([int((co*den).p) for co in univar.coeffs()]);primitive=common/common.content();removed=fmpz_poly([1])
        while True:
            g=primitive.gcd(guard_int)
            if g.degree()<=0:break
            primitive=primitive/g;removed*=g
        stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
        out={'updated':stamp+' by X41 (Codex)','source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths},
             'fixed':fixed,'value':value,'columns':columns,'row_descriptors':descriptors,'pencils':records,
             'gcd_coefficients_ascending':list(map(str,common.coeffs())),'removed_known_guard_coefficients':list(map(str,removed.coeffs())),
             'remaining_gcd_coefficients':list(map(str,primitive.coeffs())),
             'scope':'Exact pencil determinants; only old parameter guards,q,Lambda stripped. Global common-factor exclusion needs attained global degree bounds; vertical factors require separate exact treatment.'}
        artifact=save_payload(tag,out);queue.put({'updated':out['updated'],'status':'completed','artifact':artifact,'degrees':[int(f.degree()) for f in dets],
              'remaining_gcd_degree':int(primitive.degree()),'seconds':time.monotonic()-start,'rss_kb':resource.getrusage(resource.RUSAGE_SELF).ru_maxrss})
        print('GCD_REMAINING degree',primitive.degree(),'seconds',round(time.monotonic()-start,3),flush=True)
    except BaseException as exc:traceback.print_exc();queue.put({'status':'error','error':repr(exc),'seconds':time.monotonic()-start})

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--fixed',choices=['r','z'],required=True);ap.add_argument('--value',type=int,required=True)
    ap.add_argument('--rss-mb',type=int,default=200);ap.add_argument('--seconds',type=int,default=840);args=ap.parse_args()
    ctx=multiprocessing.get_context('fork');queue=ctx.Queue();proc=ctx.Process(target=worker,args=(args.fixed,args.value,queue));start=time.monotonic();proc.start();peak=0;reason=None;last=0
    while proc.is_alive():
        elapsed=time.monotonic()-start
        try:rss=int(next(v for v in (Path('/proc')/str(proc.pid)/'status').read_text().splitlines() if v.startswith('VmRSS:')).split()[1]);peak=max(peak,rss)
        except (FileNotFoundError,StopIteration):rss=0
        if rss>args.rss_mb*1024:reason='light RSS scheduling bound crossed'
        if elapsed>args.seconds:reason='scheduled local runtime budget reached'
        if reason:
            proc.terminate();proc.join(3)
            if proc.is_alive():proc.kill();proc.join()
            break
        if elapsed-last>=15:print('MONITOR',round(elapsed,1),'rss_kb',rss,flush=True);last=elapsed
        time.sleep(.05)
    proc.join();result=queue.get(timeout=2) if not queue.empty() else {'status':'resource_interruption' if reason else 'worker_failed','reason':reason,'exitcode':proc.exitcode}
    result.update({'monitor_peak_rss_kb':peak,'monitor_seconds':time.monotonic()-start,'scope':'Any scheduling interruption is not a mathematical result.'})
    result.setdefault('updated',subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)')
    (HERE/'runs'/f'scaled_offset_T_pencil_{args.fixed}{args.value}.status.json').write_text(json.dumps(result,separators=(',',':'))+'\n')
    print('FINAL_STATUS',json.dumps(result,separators=(',',':')),flush=True)
    if result['status']!='completed':raise SystemExit(3)

if __name__=='__main__':main()
