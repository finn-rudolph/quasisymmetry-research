# Last updated 2026-11-22 16:55 by X41 (Codex), parameter-input assistant
"""Independent Singular polynomial checks for the conditional degree theorem.

No GB, resultant command, or reuse of the flint elimination routines. Derive
coefficients by differentiation, use a four-by-four determinant, and check all
stored stage11 cleared graph identities and scalar-unit claims directly.
"""
import hashlib,json,os,signal,subprocess,time
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parent.parent


def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()


def main():
    qp=HERE/'runs'/'quadratic_elimination.json';gp=HERE/'runs'/'graph_stage11.json'
    cp=HERE/'runs'/'candidate_presentation.json'
    q=json.loads(qp.read_text());graph=json.loads(gp.read_text());candidate=json.loads(cp.read_text())
    assert q['source_sha256']==digest(cp)
    assert graph['source_quadratic_sha256']==digest(qp)
    assert graph['source_presentation_sha256']==digest(cp)
    assert all(graph[k]==q[k] for k in ('P','U','V'))
    assert {r['poly'] for r in candidate['residual'] if r['stage']<=9 and r['poly']!='0'}=={q['F']}
    assert {r['poly'] for r in candidate['residual'] if r['stage']<=10 and r['poly']!='0'}=={q['F'],q['G']}
    assert {r['label'] for r in candidate['residual'] if r['stage']==11 and r['poly']!='0'}=={
      label for row in graph['residuals'] for label in row['labels']}
    rows={r['label']:r for r in candidate['residual']}
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    lines=['// Last updated '+stamp+' by X41 (Codex)','short=0;',
      'ring R=0,(h0,g0,a2v,a3v),dp;',r'''
proc checkZero(poly pp,string label)
{
  if(pp!=0){ERROR("IDENTITY_FAILED "+label);}
}
proc coefficientXY(poly pp,int xi,int yi)
{
  int i;number factorial=1;
  for(i=1;i<=xi;i++){pp=diff(pp,a2v);factorial=factorial*i;}
  for(i=1;i<=yi;i++){pp=diff(pp,a3v);factorial=factorial*i;}
  return(subst(subst(pp,a2v,0),a3v,0)/factorial);
}
proc coefficientY(poly pp,int yi)
{
  int i;number factorial=1;
  for(i=1;i<=yi;i++){pp=diff(pp,a3v);factorial=factorial*i;}
  return(subst(pp,a3v,0)/factorial);
}
proc chartUnit(poly pp)
{
  if(pp==0){ERROR("ZERO_CHART_MULTIPLIER");}
  ideal dd=h0,g0,g0+8*h0,g0+16*h0,g0-2*h0,g0-8*h0,g0+6*h0;
  int i;poly quot;
  for(i=1;i<=size(dd);i++){
    while(1){
      quot=pp/dd[i];
      if(quot*dd[i]!=pp){break;}
      pp=quot;
    }
  }
  if(deg(pp)!=0){ERROR("NONUNIT_MULTIPLIER_FACTOR");}
}
''']
    for nm,key in [('F','F'),('G','G'),('P','P'),('storedResultant','resultant'),('U','U'),('V','V')]:
        lines.append('poly '+nm+'='+q[key]+';')
    lines+=['poly aa=coefficientY(F,2);poly bb=coefficientY(F,1);poly cc=coefficientY(F,0);',
      'poly ee=coefficientY(G,2);poly ff=coefficientY(G,1);poly ll=coefficientY(G,0);',
      'checkZero(F-aa*a3v^2-bb*a3v-cc,"F_Y_COEFFICIENTS");',
      'checkZero(G-ee*a3v^2-ff*a3v-ll,"G_Y_COEFFICIENTS");']
    for nm,source,k in [('aa','F_y_coefficients','2'),('bb','F_y_coefficients','1'),('cc','F_y_coefficients','0'),
                        ('ee','G_y_coefficients','2'),('ff','G_y_coefficients','1'),('ll','G_y_coefficients','0')]:
        lines.append('checkZero('+nm+'-('+q[source][k]+'),"STORED_'+nm+'");')
    lines+=['poly ftop;poly gtop;int i,j;',
      'for(i=0;i<=3;i++){for(j=0;j<=2;j++){if(i+j>=3){ftop=ftop+coefficientXY(F,i,j)*a2v^i*a3v^j;}}}',
      'for(i=0;i<=4;i++){for(j=0;j<=2;j++){if(i+j>=4){gtop=gtop+coefficientXY(G,i,j)*a2v^i*a3v^j;}}}',
      'checkZero(diff(diff(diff(diff(F,a2v),a2v),a2v),a2v),"F_X_DEGREE_BOUND");',
      'checkZero(diff(diff(diff(diff(diff(G,a2v),a2v),a2v),a2v),a2v),"G_X_DEGREE_BOUND");',
      'poly alpha=49152*h0^2-88576*h0*g0+30464*g0^2-16384;',
      'checkZero(ftop-a2v^2*(alpha*a2v-24576*a3v),"F_BACKGROUND_TOP_FORM");',
      'checkZero(aa+4608*(6*h0+g0),"F_Y2_INFINITY_COEFFICIENT");',
      'checkZero(gtop-614400*g0^2*a2v^4,"G_BACKGROUND_TOP_FORM");',
      'checkZero(coefficientXY(G,1,2)-221184*(2*h0-g0),"G_XY2_INFINITY_COEFFICIENT");',
      'print("INFINITY_COEFFICIENTS_OK");',
      'matrix SYL[4][4]=aa,bb,cc,0,0,aa,bb,cc,ee,ff,ll,0,0,ee,ff,ll;',
      'poly determinant=det(SYL);',
      'checkZero(determinant-storedResultant,"STORED_RESULTANT");',
      'checkZero(determinant-2654208*g0^2*P,"SYLVESTER_FACTOR_IDENTITY");',
      'checkZero(U-(aa*ff-ee*bb),"U_SUBRESULTANT");',
      'checkZero(V-(aa*ll-ee*cc),"V_SUBRESULTANT");',
      'checkZero(aa*G-ee*F-U*a3v-V,"GRAPH_LINEAR_IDENTITY");',
      'checkZero(aa*V^2-bb*V*U+cc*U^2-aa*determinant,"F_GRAPH_IDENTITY");',
      'checkZero(ee*V^2-ff*V*U+ll*U^2-ee*determinant,"G_GRAPH_IDENTITY");',
      'poly bezoutL=aa*U*a3v-aa*V+bb*U;',
      'checkZero(aa*determinant-(U^2+ee*bezoutL)*F+aa*bezoutL*G,"EXPLICIT_RESULTANT_MEMBERSHIP");',
      'print("SYLVESTER_AND_GRAPH_IDENTITIES_OK");',
      'checkZero(diff(P,a3v),"P_Y_INDEPENDENCE");',
      'poly deriv=P;number fact=1;',
      'for(i=1;i<=9;i++){deriv=diff(deriv,a2v);fact=fact*i;}',
      'checkZero(diff(deriv,a2v),"P_X_DEGREE_BOUND");',
      'checkZero(deriv/fact-30923764531200*(2*h0-g0),"P_LEADING");',
      'print("NONIC_LEADING_COEFFICIENT_OK");',
      'SYL[3,3]=SYL[3,3]+a2v^4;SYL[4,4]=SYL[4,4]+a2v^4;',
      'if(det(SYL)==determinant){ERROR("FAULT_INJECTION_MISSED");}',
      'print("FAULT_INJECTION_REJECTED");',
      'poly rowpoly,raw,reconstructedRow,stageMul,stageQuot,stageFactor,stageRem;int dy,k;']
    for index,entry in enumerate(graph['residuals']):
        labels=entry['labels'];f=rows[labels[0]]['poly']
        assert all(rows[label]['stage']==11 and rows[label]['poly']==f for label in labels)
        lines+=['rowpoly='+f+';','dy='+str(entry['a3_denominator_power'])+';',
          'raw=0;reconstructedRow=0;for(k=0;k<=dy;k++){raw=raw+coefficientY(rowpoly,k)*(-V)^k*U^(dy-k);reconstructedRow=reconstructedRow+coefficientY(rowpoly,k)*a3v^k;}',
          'checkZero(rowpoly-reconstructedRow,"GRAPH_Y_COEFFICIENTS");',
          'stageMul='+entry['M']+';','stageQuot='+entry['Q']+';','stageFactor='+entry['S']+';','stageRem='+entry['remainder']+';',
          'chartUnit(stageMul);chartUnit(stageFactor);',
          'checkZero(stageMul*raw-stageQuot*P-stageFactor*stageRem,"STAGE11_'+str(index)+'");',
          'print("STAGE11_IDENTITY_OK '+str(index)+'");']
    lines+=['print("ALL_CONDITIONAL_CHECKS_PASSED");','quit;']
    script=HERE/'runs'/'check_conditional_singular.sing';script.write_text('\n'.join(lines)+'\n')
    assert script.stat().st_size<1900000
    logfile=HERE/'runs'/'check_conditional_singular.solver.txt';start=time.monotonic();peak=0;reason=None
    with logfile.open('w') as out:
        child=subprocess.Popen(['Singular','-q',str(script.relative_to(ROOT))],stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
        while child.poll() is None:
            status=Path('/proc')/str(child.pid)/'status'
            try:
                for line in status.read_text().splitlines():
                    if line.startswith('VmRSS:'):peak=max(peak,int(line.split()[1]))
            except FileNotFoundError:pass
            if peak>200000 or time.monotonic()-start>120:
                reason='LIGHT_RSS_LIMIT' if peak>200000 else 'LIGHT_TIME_LIMIT'
                os.killpg(child.pid,signal.SIGTERM)
                try:child.wait(timeout=5)
                except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
                break
            time.sleep(.05)
    log=logfile.read_text();ok=child.returncode==0 and 'ALL_CONDITIONAL_CHECKS_PASSED' in log and not any(s.lstrip().startswith('?') for s in log.splitlines())
    print(log.rstrip(),flush=True)
    report={'updated':stamp+' by X41 (Codex)','sources':{str(p.relative_to(ROOT)):digest(p) for p in (qp,gp,cp)},
      'script_sha256':digest(script),'solver_log_sha256':digest(logfile),'script_bytes':script.stat().st_size,
      'passed':ok,'returncode':child.returncode,'limit_reason':reason,'peak_rss_sample_kb':peak,
      'elapsed_seconds':time.monotonic()-start,'stage11_identities':len(graph['residuals']),
      'scope':'Exact independent-engine polynomial identities, no GB. Verifies conditional degree coefficients, Sylvester determinant, graph equations, stage11 cleared remainders, and multiplier units. Does not prove low-normal necessity or recompute the larger P/U graph resultant.'}
    target=HERE/'runs'/'check_conditional_singular.json';target.write_text(json.dumps(report,indent=2)+'\n')
    print('RESULT',ok,'SECONDS',round(report['elapsed_seconds'],3),'PEAK_RSS_SAMPLE_KB',peak,'JSON_SHA256',digest(target),flush=True)
    if not ok:raise SystemExit(1)


if __name__=='__main__':main()
