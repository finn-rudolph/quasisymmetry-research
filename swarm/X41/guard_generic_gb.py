# Last updated 2026-11-22 17:35 by X41 (Codex), independent assistant
"""Certified ORIGINAL normalized guard-line ideal over Q(tau).

The h=0 priority model has only four unknowns after tau-unit background
elimination. Other original lines use their exact original-J residual models.
Generic unit output is converted to D(tau)=I*C over a polynomial ring.
No actual model is run by generation. All runtime helpers fail closed on
Singular/FLINT fatal output and preserve large certificates in small chunks.
"""
import argparse,gzip,json,re,subprocess,time
from pathlib import Path
from flint import fmpq_poly
import affine_gb as cert
from scaled_generic_gb import univariate as r_univariate
from parameter_inputs import parse_terms

HERE=Path(__file__).resolve().parent;ROOT=HERE.parent.parent
LINES=('hzero','g_m16','g_m8','g_2','g_8')

def univariate(text):return r_univariate(re.sub(r'\btau\b','r',text))

def model_data(line,smoke):
    source=HERE/'runs'/('hzero_affine_probe.json.gz' if line=='hzero' else 'guard11_'+line+'.json.gz')
    d=json.loads(gzip.decompress(source.read_bytes()))
    original=HERE/'runs'/('guard11_'+line+'.json.gz');original_data=json.loads(gzip.decompress(original.read_bytes()))
    if line=='hzero':
        assert cert.sha(original)==d['source_sha256']
        polys=[row['polynomial'] for row in d['rows']];labels=[row['labels'] for row in d['rows']]
        proposed=[n for n in d['names'] if n!='tau']
    else:
        proposed=['u_'+n for n in original_data['active_remaining_normals']]+original_data['par'][1:]
        polys=[];labels=[]
        for row in d['residual']:
            # Source terms are already expanded; distribute each normal symbol.
            terms=[]
            for normal,value in row['r'].items():
                for c,mon in parse_terms(value):
                    if normal!='s0':mon={**mon,'u_'+normal:1}
                    terms.append(str(c)+''.join('*'+n+('^'+str(e) if e!=1 else '') for n,e in mon.items()))
            polys.append('+'.join(terms).replace('+-','-'));labels.append([[row['st'],row['lab']]])
    active=set()
    for poly in polys:
        for _,mon in parse_terms(poly):active.update(mon)
    names=[n for n in proposed if n in active]
    assert active<=set(names)|{'tau'}
    if smoke:
        names=['x','y'];polys=['x','x-tau+3'] if smoke=='unit' else ['x^2-tau']
        labels=['planted']*len(polys)
    meta={'original_reduction':cert.ref(original),'original_reduction_sha256':cert.sha(original),
        'original_J':original_data['source'],'original_J_sha256':original_data['source_sha256'],
        'parameterization':original_data['parameterization'],'normalization':'v_s0=1','guard':'tau!=0',
        'original_invisible_normal_columns':original_data['original_invisible_normal_columns'],
        'free_after_normal_elimination':original_data['free_after_elimination'],
        'omitted_unknowns':[n for n in proposed if n not in names],
        'free_directions':d.get('free_directions',[]),
        'normal_pivots':len(original_data['pivots']),'background_pivots':d.get('pivots',[]) if line=='hzero' else [],
        'equivalence':'Specialize original J11 first; only rational and tau-power units removed. No divided generic-chart specialization. Omitted/free coordinates remain available in reconstruction.'}
    return source,d,names,polys,labels,meta

def clear_unit(base,names,preamble,stamp,seconds):
    start=time.monotonic();den=Path(str(base)+'.Tdenominators.txt');D=fmpq_poly([1]);seen=set()
    for line in den.read_text().splitlines():
        if not line.startswith('TT['):continue
        s=line.split(' ',1)[1].strip()
        if s in seen:continue
        seen.add(s);f=univariate(s);assert f
        q,rem=divmod(D,D.gcd(f));assert not rem;D=q*f;D=D[D.degree()]**(-1)*D
        if time.monotonic()-start>seconds:raise TimeoutError('denominator accumulation budget')
    for s in seen:assert not divmod(D,univariate(s))[1]
    expression=str(D).replace('x','tau');Dpath=Path(str(base)+'.unit_D.json')
    Dpath.write_text(json.dumps({'updated':stamp+' by X41 (Codex)','polynomial':expression,
      'coefficients_ascending':list(map(str,D.coeffs())),'degree':int(D.degree()),
      'distinct_denominators':len(seen),'source_denominators_sha256':cert.sha(den)},indent=2)+'\n')
    G=Path(str(base)+'.G.sing');T=Path(str(base)+'.T.sing');U=Path(str(base)+'.U.sing')
    C=Path(str(base)+'.CT.sing');Cden=Path(str(base)+'.CTdenominators.txt')
    if C.exists() or Cden.exists():raise FileExistsError('stale unit conversion; use a fresh tag')
    field=preamble+[cert.CHECKS,cert.dump_procedures(stamp),
      'execute(read("'+cert.ref(G)+'"));ideal G=ideal(GM);',
      'execute(read("'+cert.ref(T)+'"));execute(read("'+cert.ref(U)+'"));checkCertificate(I,G,TT,UU);',
      'if(size(G)!=1 || G[1]!=1){ERROR("UNIT_EXPECTED");}']
    polynomial=['ring PolynomialRing=0,('+','.join(names+['tau'])+'),dp;ideal I;']
    polynomial += [s for s in preamble if s.startswith('execute(read(')]
    polynomial += ['execute(read("'+cert.ref(C)+'"));poly multiplier='+expression+';',
      'matrix E=matrix(I)*CT-matrix(ideal(multiplier));if(size(ideal(E))!=0){ERROR("POLYNOMIAL_UNIT_IDENTITY_FAILED");}',
      'print("POLYNOMIAL_UNIT_IDENTITY_OK");CT[1,1]=CT[1,1]+1;',
      'E=matrix(I)*CT-matrix(ideal(multiplier));if(size(ideal(E))==0){ERROR("POLYNOMIAL_FAULT_MISSED");}',
      'print("POLYNOMIAL_FAULT_REJECTED");print("CERTIFICATE_COMPLETE");quit;']
    conversion=field+['number multiplierD='+expression+';matrix CT=multiplierD*TT;',
      'saveMatrix(CT,"CT","'+cert.ref(C)+'");write("'+cert.ref(Cden)+'","Last updated '+stamp+' by X41 (Codex)");',
      'saveDenominators(CT,"CT","'+cert.ref(Cden)+'");']+polynomial
    script=Path(str(base)+'.unitconvert.sing');script.write_text('\n'.join(conversion)+'\n')
    verify=Path(str(base)+'.unitverify.sing');verify.write_text('\n'.join(field+polynomial)+'\n')
    log=Path(str(base)+'.unitconvert.txt');status=cert.run_child(script,log,max(1,int(seconds-time.monotonic()+start)))
    if status['completed']:
        for line in Cden.read_text().splitlines():
            if line.startswith('CT['):assert univariate(line.split(' ',1)[1]).degree()==0
        status['completed'] &= all(s in log.read_text() for s in ('POLYNOMIAL_UNIT_IDENTITY_OK','POLYNOMIAL_FAULT_REJECTED'))
    status.update(D_degree=int(D.degree()),D_sha256=cert.sha(Dpath))
    return status,[Dpath,C,Cden,script,verify,log],verify

def main():
    assert Path.cwd()==ROOT
    ap=argparse.ArgumentParser();ap.add_argument('--line',choices=LINES,default='hzero');ap.add_argument('--order',choices=('dp','lp'),default='dp')
    ap.add_argument('--seconds',type=int,default=172000);ap.add_argument('--tag',default='sigma11_hzero_Q')
    ap.add_argument('--generate-only',action='store_true');ap.add_argument('--smoke',choices=('unit','nonunit'))
    ap.add_argument('--replay',action='store_true');ap.add_argument('--verify-only',action='store_true')
    a=ap.parse_args();assert re.fullmatch(r'[A-Za-z0-9_]+',a.tag) and 1<=a.seconds<=172800
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/a.tag;manifest=Path(str(base)+'.manifest.json')
    if a.verify_only:
        meta=json.loads(manifest.read_text())
        for rec in meta['artifacts']:cert.restore(rec,base.parent)
        suffix='.unitverify.sing' if meta.get('unit_certificate',{}).get('completed') else '.verify.sing'
        log=Path(str(base)+'.replay.txt');status=cert.run_child(Path(str(base)+suffix),log,a.seconds)
        if suffix=='.unitverify.sing':status['completed'] &= 'POLYNOMIAL_UNIT_IDENTITY_OK' in log.read_text()
        meta['replay']=status;meta['updated']=stamp+' by X41 (Codex)'
        paths={r['name'] for r in meta['artifacts']}|{log.name};meta['artifacts']=[cert.pack(base.parent/p) for p in sorted(paths)]
        manifest.write_text(json.dumps(meta,indent=2)+'\n');raise SystemExit(0 if status['completed'] else 75)
    source,data,names,polys,labels,model=model_data(a.line,a.smoke)
    pieces=cert.input_parts(base,polys,stamp)
    preamble=['// Last updated '+stamp+' by X41 (Codex)','short=0;option(redSB);',
      'ring Base=(0,tau),('+','.join(names)+'),'+a.order+';ideal I;']+['execute(read("'+cert.ref(p)+'"));' for p in pieces]
    G=Path(str(base)+'.G.sing');T=Path(str(base)+'.T.sing');U=Path(str(base)+'.U.sing')
    den=Path(str(base)+'.denominators.txt');Tden=Path(str(base)+'.Tdenominators.txt');stairs=Path(str(base)+'.staircase.txt')
    outputs=[G,T,U,den,Tden,stairs]
    for p in outputs:
        if p.exists():raise FileExistsError('stale certificate artifact; choose a fresh tag: '+cert.ref(p))
    body=preamble+[cert.CHECKS,cert.dump_procedures(stamp),'print("INPUT_ROWS "+string(size(I)));matrix TT;',
      'print("LIFT_STARTED");ideal G=liftstd(I,TT);print("LIFT_FINISHED");',
      'int i,j;number lc;for(j=1;j<=size(G);j++){lc=leadcoef(G[j]);G[j]=G[j]/lc;for(i=1;i<=nrows(TT);i++){TT[i,j]=TT[i,j]/lc;}}',
      'attrib(G,"isSB",1);int isUnit=(size(G)==1 && G[1]==1);',
      'print("GENERIC_DIM "+string(dim(G))+" BASIS_SIZE "+string(size(G))+" VDIM "+string(vdim(G))+" UNIT "+string(isUnit));',
      'saveMatrix(matrix(G),"GM","'+cert.ref(G)+'");saveMatrix(TT,"TT","'+cert.ref(T)+'");',
      'matrix UU;if(isUnit){UU=matrix(I);}else{UU=lift(G,I);}saveMatrix(UU,"UU","'+cert.ref(U)+'");checkCertificate(I,G,TT,UU);',
      'write("'+cert.ref(den)+'","Last updated '+stamp+' by X41 (Codex)");write("'+cert.ref(Tden)+'","Last updated '+stamp+' by X41 (Codex)");',
      'saveDenominators(matrix(I),"I","'+cert.ref(den)+'");saveDenominators(matrix(G),"G","'+cert.ref(den)+'");',
      'saveDenominators(UU,"UU","'+cert.ref(den)+'");saveDenominators(TT,"TT","'+cert.ref(Tden)+'");',
      'if(dim(G)==0){write("'+cert.ref(stairs)+'",kbase(G));}print("CERTIFICATE_COMPLETE");quit;']
    script=Path(str(base)+'.sing');script.write_text('\n'.join(body)+'\n')
    verify=Path(str(base)+'.verify.sing');verify.write_text('\n'.join(preamble+[cert.CHECKS,
      'execute(read("'+cert.ref(G)+'"));ideal G=ideal(GM);execute(read("'+cert.ref(T)+'"));execute(read("'+cert.ref(U)+'"));',
      'checkCertificate(I,G,TT,UU);print("CERTIFICATE_COMPLETE");quit;'])+'\n')
    meta={'updated':stamp+' by X41 (Codex)','line':a.line,'smoke':a.smoke,'source':cert.ref(source),'source_sha256':cert.sha(source),
      'helper_sha256':cert.sha(HERE/'affine_gb.py'),'driver_sha256':cert.sha(script),'variables':names,'parameter_field':'Q(tau)',
      'order':a.order,'input_rows':len(polys),'row_labels':labels,'source_model':model,
      'scope':'Unconditional normalized original-J line existence. A checked generic unit certificate confines all tau!=0 solutions to D(tau)=0. It neither settles these finite fibres nor asserts full-rank equivalence when homogeneous free-tail kernels exist.',
      'escalation':'A timeout, memory limit, fatal log, missing identity or incomplete denominator clearing is NO ANSWER; retain and escalate.'}
    allpaths=pieces+[script,verify]
    print('PREPARED',cert.ref(base),'LINE',a.line,'ROWS',len(polys),'VARIABLES',names,'INPUT_CHUNKS',len(pieces),'SOURCE_SHA256',cert.sha(source),flush=True)
    if a.generate_only:
        meta['state']='generated';meta['artifacts']=[cert.pack(p) for p in allpaths];manifest.write_text(json.dumps(meta,indent=2)+'\n');return
    start=time.monotonic();log=Path(str(base)+'.solver.txt');status=cert.run_child(script,log,a.seconds);meta['run']=status;allpaths += [log]+outputs
    match=re.search(r'GENERIC_DIM (-?\d+) BASIS_SIZE (\d+) VDIM (-?\d+) UNIT ([01])',log.read_text())
    if match:meta['diagnosis']=dict(zip(('dimension','basis_size','vdim','unit'),map(int,match.groups())))
    if status['completed'] and meta['diagnosis']['unit']:
        remaining=int(a.seconds-time.monotonic()+start)
        try:
            if remaining<1:raise TimeoutError('budget exhausted before unit denominator clearing')
            meta['unit_certificate'],paths,unitverify=clear_unit(base,names,preamble,stamp,remaining);allpaths+=paths
            if meta['unit_certificate']['completed']:verify=unitverify
        except Exception as e:
            meta['unit_certificate']={'completed':False,'error':str(e)};allpaths+=list(base.parent.glob(base.name+'.unit*'))+list(base.parent.glob(base.name+'.CT*'))
    if status['completed'] and a.replay:
        remaining=int(a.seconds-time.monotonic()+start)
        if remaining>0:
            rlog=Path(str(base)+'.replay.txt');meta['replay']=cert.run_child(verify,rlog,remaining);allpaths.append(rlog)
            if meta.get('unit_certificate',{}).get('completed'):meta['replay']['completed'] &= 'POLYNOMIAL_UNIT_IDENTITY_OK' in rlog.read_text()
    if a.smoke and status['completed']:
        assert bool(meta['diagnosis']['unit'])==(a.smoke=='unit')
        if a.smoke=='nonunit':assert meta['diagnosis']['dimension']==1
    meta['updated']=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
    meta['artifacts']=[rec for p in sorted(set(allpaths)) if (rec:=cert.pack(p)) is not None]
    manifest.write_text(json.dumps(meta,indent=2)+'\n')
    complete=status['completed'] and (not meta.get('diagnosis',{}).get('unit') or meta.get('unit_certificate',{}).get('completed'))
    if a.replay:complete &= meta.get('replay',{}).get('completed',False)
    print('STATUS',complete,'DIAGNOSIS',meta.get('diagnosis'),'UNIT_CERTIFICATE',meta.get('unit_certificate'),'MANIFEST',cert.ref(manifest),flush=True)
    if not complete:raise SystemExit(75)

if __name__=='__main__':main()
