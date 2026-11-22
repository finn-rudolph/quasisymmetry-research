# Last updated 2026-11-22 17:03 by X41 (Codex), parameter-input assistant
"""Certified ratio-generic Sigma11 computation over Q(r), no local main run.

Full model: unconditional scaled affine rows, unknowns S,R2,R3,A,B,z,invz.
Conditional model: scaled candidate rows, unknowns A,B,z,invz. Both include
z*invz-1. A generic unit answer is upgraded to a checked polynomial identity
D(r)=sum C_i(r,unknowns)*I_i, retaining a finite ratio-line container. This
neither settles roots of D nor discarded source guards. Frozen affine_gb.py
is imported only for certificate/checking/packing helpers and never edited.
"""
import argparse,gzip,json,re,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_poly
import affine_gb as cert
from parameter_inputs import parse_terms

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent


def univariate(text):
    """Parse Singular's expanded univariate denominator; reject other syntax."""
    s=text.strip()
    while s.startswith('(') and s.endswith(')'):
        depth=0;whole=True
        for i,c in enumerate(s):
            if c=='(':depth+=1
            elif c==')':depth-=1
            if depth==0 and i<len(s)-1:whole=False;break
        if not whole:break
        s=s[1:-1].strip()
    assert '(' not in s and ')' not in s,'nonexpanded denominator: '+s[:100]
    coefficients={}
    for c,mon in parse_terms(s):
        assert set(mon)<={'r'}
        k=mon.get('r',0);coefficients[k]=coefficients.get(k,fmpq(0))+fmpq(c.numerator,c.denominator)
    return fmpq_poly([coefficients.get(i,fmpq(0)) for i in range(max(coefficients,default=0)+1)])


def ratio_case_table(smoke):
    if smoke:return [{'case':'planted control','scope':'No original-jet interpretation.'}]
    return [
      {'case':'h=0','scope':'Outside ratio chart; original-J line reduction required; homogeneous free tail exists.'},
      {'case':'r=0','scope':'g=0, outside AX.'},
      *[{'case':'r='+str(c),'scope':'Original generic guard line g='+str(c)+'*h; use original-J line input.'} for c in (-16,-8,2,8)],
      {'case':'z=0','scope':'Removed by z*invz-1; no finite h with z=1/h^2.'},
      {'case':'D(r)=0','scope':'A unit certificate only gives a finite ratio-line container here; solve each root fibre separately.'},
      {'case':'real reconstruction','scope':'Requires z>0. Complex z!=0 has two square-root lifts; h,g simultaneous sign is quotiented.'}]


def model_data(model,smoke):
    source=HERE/'runs'/('scaled_affine11.json.gz' if model=='full' else 'scaled_conditional.json')
    raw=source.read_bytes();d=json.loads(gzip.decompress(raw) if source.suffix=='.gz' else raw)
    names=[n for n in d['names'] if n!='r']+['invz']
    expected=['S','R2','R3','A','B','z','invz'] if model=='full' else ['A','B','z','invz']
    assert names==expected
    key='polynomial' if model=='full' else 'poly'
    polys=[row[key] for row in d['rows']];labels=[row['labels'] for row in d['rows']]
    assert len(set(polys))==len(polys)
    polys.append('z*invz-1');labels.append([['guard','z_inverse']])
    if smoke:
        names=['x','z','invz']
        polys=['x','x-r+3','z*invz-1'] if smoke=='unit' else ['x^2-r','z*invz-1']
        labels=['planted']*len(polys)
    return source,d,names,polys,labels


def unit_postprocess(base,names,preamble,stamp,seconds):
    """Clear all certificate coefficient denominators, then check over Q[r,x]."""
    started=time.monotonic();denpath=Path(str(base)+'.Tdenominators.txt')
    D=fmpq_poly([1]);seen=set();count=0
    with denpath.open() as fh:
        for line in fh:
            if not line.startswith('TT['):continue
            text=line.split(' ',1)[1].strip()
            if text in seen:continue
            seen.add(text);den=univariate(text);assert den
            quotient,rem=divmod(D,D.gcd(den));assert not rem
            D=quotient*den;D=D/D[D.degree()];count+=1
            if time.monotonic()-started>seconds:raise TimeoutError('denominator accumulation exceeded remaining budget')
    assert D
    # A second pass checks every denominator divides the final multiplier.
    for text in seen:assert not divmod(D,univariate(text))[1]
    expression=str(D).replace('x','r')
    Dpath=Path(str(base)+'.unit_D.json')
    Dpath.write_text(json.dumps({'updated':stamp+' by X41 (Codex)','polynomial':expression,
      'coefficients_ascending':[str(c) for c in D.coeffs()],'degree':int(D.degree()),
      'distinct_denominators':count,'Tdenominators_sha256':cert.sha(denpath),
      'scope':'Candidate denominator-clearing polynomial; valid container only after polynomial identity check passes.'},indent=2)+'\n')
    print('UNIT_DENOMINATOR_DEGREE',D.degree(),'DISTINCT_DENOMINATORS',count,flush=True)
    Gpath=Path(str(base)+'.G.sing');Tpath=Path(str(base)+'.T.sing');Upath=Path(str(base)+'.U.sing')
    CTpath=Path(str(base)+'.CT.sing');CTden=Path(str(base)+'.CTdenominators.txt')
    if CTpath.exists() or CTden.exists():raise FileExistsError('choose fresh tag or remove only known stale conversion outputs')
    checks=preamble+[cert.CHECKS,cert.dump_procedures(stamp),
      'execute(read("'+cert.ref(Gpath)+'"));ideal G=ideal(GM);',
      'execute(read("'+cert.ref(Tpath)+'"));execute(read("'+cert.ref(Upath)+'"));',
      'checkCertificate(I,G,TT,UU);',
      'if(size(G)!=1 || G[1]!=1){ERROR("UNIT_EXPECTED");}']
    polynomial_preamble=['ring PolynomialRing=0,('+','.join(names+['r'])+'),dp;','ideal I;']
    polynomial_preamble+=[line for line in preamble if line.startswith('execute(read(')]
    polynomial_checks=polynomial_preamble+[
      'execute(read("'+cert.ref(CTpath)+'"));','poly multiplier='+expression+';',
      'matrix product=matrix(I)*CT-matrix(ideal(multiplier));',
      'if(size(ideal(product))!=0){ERROR("POLYNOMIAL_UNIT_IDENTITY_FAILED");}',
      'print("POLYNOMIAL_UNIT_IDENTITY_OK");',
      'CT[1,1]=CT[1,1]+1;product=matrix(I)*CT-matrix(ideal(multiplier));',
      'if(size(ideal(product))==0){ERROR("POLYNOMIAL_FAULT_MISSED");}',
      'print("POLYNOMIAL_FAULT_REJECTED");','print("CERTIFICATE_COMPLETE");','quit;']
    conversion=checks+['number unitD='+expression+';matrix CT=unitD*TT;',
      'saveMatrix(CT,"CT","'+cert.ref(CTpath)+'");',
      'write("'+cert.ref(CTden)+'","Last updated '+stamp+' by X41 (Codex)");',
      'saveDenominators(CT,"CT","'+cert.ref(CTden)+'");']+polynomial_checks
    convert=Path(str(base)+'.unitconvert.sing');convert.write_text('\n'.join(conversion)+'\n')
    verify=Path(str(base)+'.unitverify.sing');verify.write_text('\n'.join(checks+polynomial_checks)+'\n')
    log=Path(str(base)+'.unitconvert.txt')
    remaining=max(1,int(seconds-(time.monotonic()-started)))
    status=cert.run_child(convert,log,remaining)
    # Polynomial-ring parsing must never silently implement nonexact division.
    # Independently require every CT coefficient denominator to be rational.
    if status['completed']:
        for line in CTden.read_text().splitlines():
            if line.startswith('CT['):assert univariate(line.split(' ',1)[1]).degree()==0
        raw=log.read_text()
        status['completed'] &= 'POLYNOMIAL_UNIT_IDENTITY_OK' in raw and 'POLYNOMIAL_FAULT_REJECTED' in raw
    status['D_degree']=int(D.degree());status['D_sha256']=cert.sha(Dpath)
    return status,[Dpath,CTpath,CTden,convert,verify,log],verify


def main():
    assert Path.cwd()==ROOT,'run from repository root'
    ap=argparse.ArgumentParser();ap.add_argument('--model',choices=('full','conditional'),default='full')
    ap.add_argument('--order',default='dp');ap.add_argument('--seconds',type=int,default=172000)
    ap.add_argument('--tag',default='sigma11_ratio_full_Q');ap.add_argument('--generate-only',action='store_true')
    ap.add_argument('--smoke',choices=('unit','nonunit'));ap.add_argument('--replay',action='store_true')
    ap.add_argument('--verify-only',action='store_true')
    a=ap.parse_args();assert re.fullmatch(r'[A-Za-z0-9_]+',a.tag)
    assert 1<=a.seconds<=172800 and re.fullmatch(r'(dp|lp|wp\([1-9][0-9]*(,[1-9][0-9]*)*\))',a.order)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    base=HERE/'runs'/a.tag;manifest=Path(str(base)+'.manifest.json')
    if a.verify_only:
        meta=json.loads(manifest.read_text())
        for rec in meta['artifacts']:cert.restore(rec,base.parent)
        suffix='.unitverify.sing' if meta.get('unit_certificate',{}).get('completed') else '.verify.sing'
        log=Path(str(base)+'.replay.txt');status=cert.run_child(Path(str(base)+suffix),log,a.seconds)
        if suffix=='.unitverify.sing':status['completed'] &= 'POLYNOMIAL_UNIT_IDENTITY_OK' in log.read_text()
        meta['replay']=status;meta['updated']=stamp+' by X41 (Codex)'
        paths={r['name'] for r in meta['artifacts']}|{log.name}
        meta['artifacts']=[cert.pack(base.parent/p) for p in sorted(paths)]
        manifest.write_text(json.dumps(meta,indent=2)+'\n');raise SystemExit(0 if status['completed'] else 75)
    source,data,names,polys,labels=model_data(a.model,a.smoke)
    if a.order.startswith('wp('):assert len(a.order[3:-1].split(','))==len(names)
    for p in polys:
        for c,mon in parse_terms(p):assert set(mon)<=set(names)|{'r'}
    r=fmpq_poly([0,1]);delta=r*(r+8)*(r+16)*(r-2)*(r-8)
    guard_records=[]
    if a.model=='full' and not a.smoke:
        for row in data['scaled_source_guards']:
            f=univariate(row['scaled']);assert f
            while f.degree()>0:
                common=f.gcd(delta);assert common.degree()>0,'new source guard factor'
                f,rem=divmod(f,common);assert not rem
            guard_records.append(row)
    pieces=cert.input_parts(base,polys,stamp)
    preamble=['// Last updated '+stamp+' by X41 (Codex)','short=0;option(redSB);',
      'ring Base=(0,r),('+','.join(names)+'),'+a.order+';','ideal I;']
    preamble+=['execute(read("'+cert.ref(p)+'"));' for p in pieces]
    Gpath=Path(str(base)+'.G.sing');Tpath=Path(str(base)+'.T.sing');Upath=Path(str(base)+'.U.sing')
    den=Path(str(base)+'.denominators.txt');Tden=Path(str(base)+'.Tdenominators.txt');stairs=Path(str(base)+'.staircase.txt')
    outputs=[Gpath,Tpath,Upath,den,Tden,stairs]
    for p in outputs:
        if p.exists():raise FileExistsError('stale certificate artifact: '+cert.ref(p))
    body=preamble+[cert.CHECKS,cert.dump_procedures(stamp),
      'print("INPUT_ROWS "+string(size(I)));matrix TT;',
      'print("LIFT_STARTED");ideal G=liftstd(I,TT);print("LIFT_FINISHED");',
      'int i,j;number lc;for(j=1;j<=size(G);j++){lc=leadcoef(G[j]);G[j]=G[j]/lc;for(i=1;i<=nrows(TT);i++){TT[i,j]=TT[i,j]/lc;}}',
      'attrib(G,"isSB",1);int isUnit=(size(G)==1 && G[1]==1);',
      'print("GENERIC_DIM "+string(dim(G))+" BASIS_SIZE "+string(size(G))+" VDIM "+string(vdim(G))+" UNIT "+string(isUnit));',
      'saveMatrix(matrix(G),"GM","'+cert.ref(Gpath)+'");saveMatrix(TT,"TT","'+cert.ref(Tpath)+'");',
      'matrix UU;if(isUnit){UU=matrix(I);}else{print("REVERSE_LIFT_STARTED");UU=lift(G,I);print("REVERSE_LIFT_FINISHED");}',
      'saveMatrix(UU,"UU","'+cert.ref(Upath)+'");checkCertificate(I,G,TT,UU);',
      'write("'+cert.ref(den)+'","Last updated '+stamp+' by X41 (Codex)");',
      'write("'+cert.ref(Tden)+'","Last updated '+stamp+' by X41 (Codex)");',
      'saveDenominators(matrix(I),"I","'+cert.ref(den)+'");saveDenominators(matrix(G),"G","'+cert.ref(den)+'");',
      'saveDenominators(UU,"UU","'+cert.ref(den)+'");saveDenominators(TT,"TT","'+cert.ref(Tden)+'");',
      'if(dim(G)==0){write("'+cert.ref(stairs)+'",kbase(G));}',
      'print("CERTIFICATE_COMPLETE");quit;']
    driver=Path(str(base)+'.sing');driver.write_text('\n'.join(body)+'\n')
    replay=preamble+[cert.CHECKS,'execute(read("'+cert.ref(Gpath)+'"));ideal G=ideal(GM);',
      'execute(read("'+cert.ref(Tpath)+'"));execute(read("'+cert.ref(Upath)+'"));',
      'checkCertificate(I,G,TT,UU);print("CERTIFICATE_COMPLETE");quit;']
    verify=Path(str(base)+'.verify.sing');verify.write_text('\n'.join(replay)+'\n')
    meta={'updated':stamp+' by X41 (Codex)','model':a.model,'smoke':a.smoke,'source':cert.ref(source),
      'source_sha256':cert.sha(source),'frozen_helper_sha256':cert.sha(HERE/'affine_gb.py'),
      'driver_sha256':cert.sha(driver),'variables':names,'parameter_field':'Q(r)','order':a.order,
      'input_rows':len(polys),'row_labels':labels,'source_chart':data['chart'],'source_guard':data['guard'],
      'scaled_source_guards':guard_records,'case_table':ratio_case_table(a.smoke),
      'scope':'Full model imposes no low-normal candidates. Conditional model remains conditional. A checked generic unit certificate bounds ratio values by D(r)=0, plus all separate guard cases; it does not make Gamma11 a finite set of parameter pairs.',
      'escalation':'No conclusion from timeout/memory: preserve artifacts and extend resources or reformulate.'}
    print('PREPARED',cert.ref(base),'MODEL',a.model,'ROWS',len(polys),'VARIABLES',names,
      'INPUT_CHUNKS',len(pieces),'SOURCE_SHA256',meta['source_sha256'],'DRIVER_SHA256',meta['driver_sha256'],flush=True)
    allpaths=pieces+[driver,verify]
    if a.generate_only:
        meta['state']='generated';meta['artifacts']=[cert.pack(p) for p in allpaths]
        manifest.write_text(json.dumps(meta,indent=2)+'\n');return
    started=time.monotonic();log=Path(str(base)+'.solver.txt');status=cert.run_child(driver,log,a.seconds)
    meta['run']=status;allpaths+=[log]+outputs
    raw=log.read_text();match=re.search(r'GENERIC_DIM (-?\d+) BASIS_SIZE (\d+) VDIM (-?\d+) UNIT ([01])',raw)
    if match:meta['diagnosis']=dict(zip(('dimension','basis_size','vdim','unit'),map(int,match.groups())))
    if status['completed'] and meta['diagnosis']['unit']:
        remaining=int(a.seconds-(time.monotonic()-started))
        if remaining>1:
            try:
                unit_status,paths,unit_verifier=unit_postprocess(base,names,preamble,stamp,remaining)
                meta['unit_certificate']=unit_status;allpaths+=paths
                if unit_status['completed']:verify=unit_verifier
            except Exception as error:
                meta['unit_certificate']={'completed':False,'error':str(error)}
                allpaths+=list(base.parent.glob(base.name+'.unit*'))+list(base.parent.glob(base.name+'.CT*'))
                print('UNIT_POSTPROCESS_INCOMPLETE',type(error).__name__,str(error),flush=True)
        else:meta['unit_certificate']={'completed':False,'reason':'time budget exhausted before denominator clearing'}
    if status['completed'] and a.replay:
        remaining=int(a.seconds-(time.monotonic()-started))
        if remaining>0:
            rlog=Path(str(base)+'.replay.txt');meta['replay']=cert.run_child(verify,rlog,remaining);allpaths.append(rlog)
            if meta.get('unit_certificate',{}).get('completed'):
                meta['replay']['completed'] &= 'POLYNOMIAL_UNIT_IDENTITY_OK' in rlog.read_text()
    if a.smoke and status['completed']:
        expected_unit=a.smoke=='unit';assert bool(meta['diagnosis']['unit'])==expected_unit
        if not expected_unit:assert meta['diagnosis']['dimension']==1
    meta['updated']=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)'
    meta['artifacts']=[record for p in sorted(set(allpaths)) if (record:=cert.pack(p)) is not None]
    manifest.write_text(json.dumps(meta,indent=2)+'\n')
    complete=status['completed'] and (not meta.get('diagnosis',{}).get('unit') or meta.get('unit_certificate',{}).get('completed'))
    if a.replay:complete &= meta.get('replay',{}).get('completed',False)
    print('STATUS',complete,'DIAGNOSIS',meta.get('diagnosis'),'UNIT_CERTIFICATE',meta.get('unit_certificate'),
          'MANIFEST',cert.ref(manifest),flush=True)
    if not complete:raise SystemExit(75)


if __name__=='__main__':main()
