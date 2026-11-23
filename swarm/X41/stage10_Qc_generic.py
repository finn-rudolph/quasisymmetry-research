# Last updated 2026-11-22 23:53 by X41 (Codex), structural assistant
"""Prepare/certify the remaining T,Qc stage10 cases over Q(r).

No solver is launched unless --generate-only is absent.  Local generation is
light; the actual jobs are proposed for the cluster.  All17 ORIGINAL stage10
offset rows are retained.  A is eliminated only using T=16q*A+tc, with q*z
explicitly inverted.  RS and JL are separate exhaustive necessary cases.
The certificate engine saves both ideal inclusions, all S-pairs, and, for a
unit ideal, a polynomial D(r) source identity with fresh-process replay.
"""
import gzip,hashlib,json,sys,subprocess
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
import scaled_generic_gb as engine

HERE=Path(__file__).resolve().parent

def load(name):
    return json.loads(gzip.decompress((HERE/'runs'/name).read_bytes()))

def model(case):
    srcname='scaled_offsets_full10.json.gz'
    src=load(srcname);assert src['names']==['U','V','W','A','B','r','z'] and len(src['rows'])==17
    param=load('stage10_T_parameter.json.gz');bg=load('stage10_background_probe.json.gz')
    bn=param['names'];assert bn==['A','B','r','z']
    bc=fmpq_mpoly_ctx.get(bn,ordering=Ordering.lex)
    oc=fmpq_mpoly_ctx.get(src['names'],ordering=Ordering.lex)
    names=['U','V','W','B','z','invqz']
    nc=fmpq_mpoly_ctx.get(names+['r'],ordering=Ordering.lex)
    def frombg(f):
        assert f.degrees()[0]==0
        return nc.from_dict({(0,0,0,m[1],m[3],0,m[2]):a for m,a in f.to_dict().items()})
    ta=frombg(parse(param['T_A_leading'],bc,bn));tc=frombg(parse(param['T_constant'],bc,bn))
    q=2*nc.gen(6)-3*nc.gen(4)+6;assert ta==16*q
    rows=[];labels=[];records=[]
    for i,row in enumerate(src['rows']):
        f=parse(row['polynomial'],oc,src['names']);degree=int(f.degrees()[3]);out=nc.constant(0)
        for a in range(degree+1):
            coeff=nc.from_dict({m[:3]+(m[4],m[6],0,m[5]):v for m,v in f.to_dict().items() if m[3]==a})
            out+=coeff*(-tc)**a*ta**(degree-a)
        rows.append(str(out));labels.append(['original_stage10',i,row.get('labels',row.get('label'))])
        records.append({'source_index':i,'A_degree':degree,'terms':len(out),'clearing':'(16*q)^'+str(degree)})
    curve=next(f for c in param['cases'] if c['pair']==['R','S'] for f,e in c['factors'] if f['term_count']==320)
    Qc=sum((parse(load(name)['polynomial'],bc,bn) for name in curve['sum_shards']),bc.constant(0))
    assert hashlib.sha256(str(Qc).encode()).hexdigest()==curve['sha256_polynomial']
    rows.append(str(frombg(Qc)));labels.append(['parameter_curve','Qc'])
    keys=['R','S'] if case=='RS' else ['J','L']
    for key in keys:
        rec=param['substitutions'][key]
        assert parse(rec['content'],bc,bn)==1
        rows.append(str(frombg(parse(rec['primitive'],bc,bn))));labels.append(['necessary_background',key])
    if case=='JL':
        # Retain L1 and L9; these are necessary also where the cofactor vanishes.
        for filename,key in [('scaled_offset_scalar.json.gz','L1'),('scaled_offset_scalar09.json.gz','L9')]:
            scalar=load(filename)
            f=parse(scalar['equations'][1]['primitive_linear'],bc,bn);degree=int(f.degrees()[0]);out=nc.constant(0)
            for a in range(degree+1):
                coeff=bc.from_dict({(0,m[1],m[2],m[3]):v for m,v in f.to_dict().items() if m[0]==a})
                out+=frombg(coeff)*(-tc)**a*ta**(degree-a)
            rows.append(str(out));labels.append(['necessary_background',key])
    rows.append(str(q*nc.gen(4)*nc.gen(5)-1));labels.append(['chart_guard','q*z inverse'])
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    data={'updated':stamp+' by X41 (Codex)','names':names+['r'],'case':case,
          'source_sha256':hashlib.sha256((HERE/'runs'/srcname).read_bytes()).hexdigest(),
          'source':srcname,'source_substitutions':records,'T_A_leading':str(ta),'T_constant':str(tc),
          'Qc_reference':curve,'rows':[{'polynomial':f,'label':lab} for f,lab in zip(rows,labels)],
          'chart':'T=Qc=0, q*z!=0, A=-Tconstant/(16q); full17 source, '+case+' necessary background case',
          'guard':'r*z*(r+8)*(r+16)*(r-2)*(r-8)*q != 0',
          'scaled_source_guards':[],
          'scope':'No candidate offset relations imposed. Parameter r remains transcendental. The q=0 stratum is handled separately by its cubic; Qc vertical components and roots of certificate D(r) require separate treatment.'}
    source=HERE/'runs'/('stage10_Qc_'+case+'_source.json.gz')
    packed=gzip.compress(json.dumps(data,separators=(',',':'),default=int).encode(),mtime=0)
    assert len(packed)<1900000;source.write_bytes(packed)
    print('PREPARED_SOURCE',case,'ROWS',len(rows),'TERMS',sum(len(parse(s,nc,names+['r'])) for s in rows),'BYTES',len(packed),flush=True)
    return source,data,names,rows,labels

def main():
    assert '--case' in sys.argv,'explicit --case RS or JL required'
    index=sys.argv.index('--case');case=sys.argv[index+1];assert case in ['RS','JL']
    del sys.argv[index:index+2]
    if '--tag' not in sys.argv:sys.argv+=['--tag','stage10_Qc_'+case+'_Q_cluster']
    def replacement_model_data(unused,smoke):
        assert not smoke,'use the frozen engine controls separately'
        return model(case)
    engine.model_data=replacement_model_data
    engine.ratio_case_table=lambda smoke:[
        {'case':'q=0','scope':'Separate cubic1515r^3-6408r^2+4484r+144=0; not discarded.'},
        {'case':'original guards','scope':'r=0,-8,-16,2,8 or h=0 use original-J reductions; z=0 has no finite h.'},
        {'case':'D(r)=0 or vertical Qc component','scope':'Further exceptional finite-ratio fibres remain after a generic unit certificate.'}]
    engine.main()

if __name__=='__main__':main()
