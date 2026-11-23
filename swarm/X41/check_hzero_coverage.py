# Last updated 2026-11-22 20:16 by X41 (Codex), independent assistant
"""Independent exact source/graph replay for full h=0 offset-zero coverage."""
import gzip,json,re,subprocess
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import arithmetic_parts,expanded
from audit_runtime import run
import affine_gb as files

HERE=Path(__file__).resolve().parent
def main():
    source=HERE/'runs'/'hzero_coverage.json';d=json.loads(source.read_text())
    for name,digest in d['source_sha256'].items():assert files.sha(HERE/'runs'/name)==digest
    ap=HERE/'runs'/'hzero_affine_probe.json.gz';aff=json.loads(gzip.decompress(ap.read_bytes()))
    link=json.loads((HERE/'runs'/'hzero_affine_link.json').read_text());assert link['source_sha256']==files.sha(ap)
    qp=HERE/'runs'/'quadratic_elimination.json';q=json.loads(qp.read_text())
    fp=HERE/'runs'/'candidate_forward_reduce.json';f=json.loads(fp.read_text())
    polys=[];decl=[];checks=[]
    def add(name,text):polys.append(expanded(text));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    def check(expression,label):checks.append('if('+expression+'!=0){ERROR("'+label+'");}')
    for name,key in [('FF','F0'),('GG','G0'),('HH1','H1_new0'),('HH2','H2_new0'),('PP','P0'),('UU','U0'),('VV','V0'),('GraphResultant','parameter_graph_resultant')]:add(name,d[key])
    for name,key in [('FF','F'),('GG','G'),('PP','P'),('UU','U'),('VV','V'),('ResultantContent','resultant_parameter_content')]:
        add('Source'+name,q[key])
        if name!='ResultantContent':check('subst(Source'+name+',h0,0)-'+name,'ORIGINAL_HZERO_'+name)
    for i,row in enumerate(f['nonzero_remainders'],1):
        assert row['label']==('D[0,0,7]' if i==1 else 'D[6,0,1]');add('SourceH'+str(i),row['H'])
        check('subst(SourceH'+str(i)+',h0,0)-HH'+str(i),'NEW_FORWARD_SOURCE_H'+str(i))
    add('CoeffF2',q['F_y_coefficients']['2']);add('CoeffG2',q['G_y_coefficients']['2'])
    check('subst(CoeffF2,h0,0)*GG-subst(CoeffG2,h0,0)*FF-UU*a3v-VV','QUADRATIC_GRAPH_RELATION')
    check('resultant(FF,GG,a3v)-subst(SourceResultantContent,h0,0)*PP','NONIC_RESULTANT_IDENTITY')
    for k in (0,1,7,10):add('Q'+str(k),link['unique_residuals'][k]['polynomial'])
    checked_indices=[]
    for k,rec in enumerate(d['source_primitive_normalizations']):
        i=rec['source_affine_row_index'];checked_indices.append(i);assert aff['rows'][i]['labels']==rec['labels']
        assert rec['Q']==link['unique_residuals'][rec['Q_index']]['polynomial']
        add('Affine'+str(k),re.sub(r'\btau\b','g0',aff['rows'][i]['polynomial']));add('Substituted'+str(k),rec['substituted_numerator'])
        check('g0^'+str(rec['g_denominator_power'])+'*subst(subst(Affine'+str(k)+',S,Shat),N,Nhat)-Substituted'+str(k),'SOURCE_SUBSTITUTION_'+str(i))
        check('Substituted'+str(k)+'-('+rec['rational_unit']+')*Q'+str(rec['Q_index']),'SOURCE_PRIMITIVE_NORMALIZATION_'+str(i))
        terms=parse_terms(rec['rational_unit']);assert len(terms)==1 and not terms[0][1] and terms[0][0]
    check('Q0+g0^2*FF','NECESSARY_F')
    fg=d['necessary_FG']['G_identity']
    for name,key in [('Gmult','left_multiplier'),('Q0mult','Q0_multiplier'),('Q1mult','Q1_multiplier')]:add(name,fg[key])
    check('Gmult*GG-Q0mult*Q0-Q1mult*Q1','NECESSARY_G')
    for i,rec in enumerate(d['background_difference_certificates']):
        for name,key in [('Diff','difference_numerator'),('AF','F_multiplier'),('AG','G_multiplier')]:add(name+str(i),rec[key])
        check('g0^2*Diff'+str(i)+'-AF'+str(i)+'*FF-AG'+str(i)+'*GG','BACKGROUND_DIFFERENCE_'+rec['variable'])
    for i,rec in enumerate(d['source_to_new_relations']):
        assert rec['source_Q_index'] in (7,10)
        for name,key in [('K','difference'),('H1mult','H1_multiplier'),('H2mult','H2_multiplier'),('Multiplier','M'),('Quotient','P_quotient')]:add(name+str(i),rec[key])
        check('K'+str(i)+'-Q'+str(rec['source_Q_index'])+'+H1mult'+str(i)+'*HH1+H2mult'+str(i)+'*HH2','TARGET_DIFFERENCE_'+str(i))
        terms=parse_terms(rec['M']);assert len(terms)==1 and terms[0][0] and set(terms[0][1])<={'g0'}
        groups={}
        for co,mon in parse_terms(rec['difference']):
            dy=mon.pop('a3v',0);groups.setdefault(dy,[]).append(str(co)+''.join('*'+name+'^'+str(ex) for name,ex in mon.items()))
        power=rec['graph_denominator_power'];assert max(groups)==power
        graph=[];rebuild=[]
        for dy,terms in sorted(groups.items()):
            name=add('Coef'+str(i)+'_'+str(dy),'+'.join(terms).replace('+-','-'))
            graph.append(name+'*(-VV)^'+str(dy)+'*UU^'+str(power-dy));rebuild.append(name+'*a3v^'+str(dy))
        check('K'+str(i)+'-('+ '+'.join(rebuild)+')','COEFFICIENT_COLLECTION_'+str(i))
        check('Multiplier'+str(i)+'*('+ '+'.join(graph)+')-Quotient'+str(i)+'*PP','GRAPH_MEMBERSHIP_'+str(i))
    add('Hdet',d['source_to_H_determinant'])
    check('H1mult0*H2mult1-H2mult0*H1mult1-Hdet','H_MATRIX_DETERMINANT')
    check('Hdet+(1/3686400)*g0^4','H_MATRIX_UNIT')
    check('resultant(PP,UU,a2v)-GraphResultant','PARAMETER_GRAPH_RESULTANT')
    checks += ['if(GraphResultant==0 || deg(GraphResultant)!=0){ERROR("NONZERO_BASE_RESULTANT_FAILED");}',
      'if(H1mult0*H2mult1-H2mult0*H1mult1-Hdet+1==0){ERROR("FAULT_INJECTION_MISSED");}',
      'print("SOURCE_FG_BACKGROUND_GRAPH_RELATIONS_AND_UNIT_DETERMINANT_OK");',
      'print("FULL_HZERO_COVERAGE_CERTIFICATE_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs'/'check_hzero_coverage';chunks=arithmetic_parts(base,polys,stamp)
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;ring R=(0,g0),(h0,S,N,a2v,a3v,b8),lp;ideal I;']
    lines+=['execute(read("'+files.ref(path)+'"));' for path in chunks]+decl
    lines+=['poly Shat=(8/g0)*a2v+g0^2-6;poly Nhat=7-(1/2)*g0^2-(8/g0)*a2v;']+checks
    script=Path(str(base)+'.sing');script.write_text('\n'.join(lines)+'\n');log=Path(str(base)+'.solver.txt');report=run(script,log,'FULL_HZERO_COVERAGE_CERTIFICATE_COMPLETE',seconds=120)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in [source,ap,qp,fp]},source_affine_row_indices=checked_indices,
      scope='Exact necessary equations and graph identities from unconditional original37 rows at offsetzero. Descent across the nonzero base resultant uses the independently audited finite-flat rank9 theorem; no background denominator is assumed invertible globally.',
      artifacts=[files.pack(path) for path in chunks+[script,log]])
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASSED',report['passed'],'SECONDS',round(report['seconds'],3),'PEAK_RSS_KB',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)

if __name__=='__main__':main()
