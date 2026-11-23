# Last updated 2026-11-22 20:11 by X41 (Codex), moving-family assistant
"""Exact offset-zero coverage certificates, with parameter-torsionfree descent."""
import gzip,hashlib,json,subprocess,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,Ordering
from schur import parse_generic
HERE=Path(__file__).resolve().parent

def main():
    t=time.time();ap=HERE/'runs/hzero_affine_link.json';a=json.loads(ap.read_text())
    rp=HERE/'runs/hzero_link_reduce.json';r=json.loads(rp.read_text());names=r['names']
    ctx=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex);g,x,y=ctx.gens();zero,one=ctx.constant(0),ctx.constant(1)
    parse=lambda s:parse_generic(s,ctx,names)
    F,G=parse(a['candidate_targets']['F0']),parse(a['candidate_targets']['G0'])
    H1,H2=[parse(a['candidate_targets'][lab]) for lab in ['D[0,0,7]','D[6,0,1]']]
    P,U,V=[parse(r[k]) for k in ['P','U','V']];Q=[parse(v['polynomial']) for v in a['unique_residuals']]
    fg=r['necessary_FG']['G_identity'];assert Q[0]==-g*g*F
    assert parse(fg['left_multiplier'])*G==parse(fg['Q0_multiplier'])*Q[0]+parse(fg['Q1_multiplier'])*Q[1]
    for row in r['background_difference_certificates']:
        assert g*g*parse(row['difference_numerator'])==parse(row['F_multiplier'])*F+parse(row['G_multiplier'])*G
    normalizations=[]
    for index in [0,1,7,10]:
        for rowindex,row in enumerate(a['residual_rows']):
            if row['primitive']!=a['unique_residuals'][index]['polynomial']:continue
            scalar=parse(row['numerator'])/Q[index];assert scalar.is_constant() and scalar
            normalizations.append({'Q_index':index,'source_affine_row_index':rowindex,'labels':row['labels'],
                                   'Q':str(Q[index]),'substituted_numerator':row['numerator'],
                                   'rational_unit':str(scalar),'g_denominator_power':row['g_denominator_power'],
                                   'identity':'substituted source affine row = rational_unit/g^g_denominator_power * Q'})
    def coefficients(f,j):
        out={}
        for m,c in f.to_dict().items():
            mm=list(m);k=int(mm[j]);mm[j]=0;out.setdefault(k,{})[tuple(mm)]=c
        return {k:ctx.from_dict(v) for k,v in out.items()}
    lead=coefficients(P,1)[9];relations=[];c=g*g/1920
    for index,ca,cb in [(7,c,zero),(10,2*c,-c)]:
        K=Q[index]-ca*H1-cb*H2;cs=coefficients(K,2);dy=max(cs,default=0)
        raw=sum((co*(-V)**j*U**(dy-j) for j,co in cs.items()),zero)
        rest=raw;M=one;quot=zero
        while rest and rest.degrees()[1]>=9:
            degree=int(rest.degrees()[1]);lc=coefficients(rest,1)[degree]
            quot=lead*quot+lc*x**(degree-9);M=lead*M;rest=lead*rest-lc*x**(degree-9)*P
        assert not rest and M*raw==quot*P
        relations.append({'source_Q_index':index,'Q':str(Q[index]),'H1_multiplier':str(ca),'H2_multiplier':str(cb),
                          'difference':str(K),'graph_denominator_power':dy,'M':str(M),'P_quotient':str(quot),
                          'graph_identity':'M*U^dy*K(X,-V/U)=P_quotient*P; exact zero remainder',
                          'global_conclusion':'K belongs to(F0,G0) overQ[g,g^-1,X,Y] by finite-flat parameter-torsionfree descent.'})
        print('RELATION Q'+str(index),'=',ca,'*H1 +',cb,'*H2 moduloFG; graphidentity checked',flush=True)
    RU=P.resultant(U,'a2v');assert RU and not RU.degrees()[1] and not RU.degrees()[2]
    determinant=-c*c;assert determinant==-g**4/3686400
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    sourcepaths=[ap,rp,HERE/'runs/hzero_affine_probe.json.gz',HERE/'runs/candidate_forward_reduce.json',HERE/'runs/candidate_compare.json']
    out={'updated':stamp+' by X41 (Codex)','source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in sourcepaths},
         'names':names,'F0':str(F),'G0':str(G),'H1_new0':str(H1),'H2_new0':str(H2),'P0':str(P),'U0':str(U),'V0':str(V),
         'source_primitive_normalizations':normalizations,'necessary_FG':r['necessary_FG'],
         'background_difference_certificates':r['background_difference_certificates'],'source_to_new_relations':relations,
         'source_to_H_determinant':str(determinant),'parameter_graph_resultant':str(RU),'graph_resultant_nonzero':True,
         'hypotheses':'h0=0,g0!=0; original normalized affine system; S=8a2/g+g²−6,N=7−g²/2−8a2/g.',
         'conclusion':'Every such original solution necessarily satisfiesF0=G0=H1_new0=H2_new0=0, including graph-degenerate g values. Together with regular-family emptiness, no such offsetzero solution exists.',
         'descent_dependency':'A0=Q[g,g^-1,X,Y]/(F0,G0) is finite locallyfree rank9 by parameter_structure.md finite-flat theorem restricted to h0=0. Nonzero parameter resultant localization is injective onA0.',
         'elapsed_seconds':time.time()-t}
    dest=HERE/'runs/hzero_coverage.json';dest.write_text(json.dumps(out,separators=(',',':'))+'\n');assert dest.stat().st_size<2000000
    print('RESULTANT terms',len(RU),'g_degree',int(RU.degrees()[0]),'H determinant',determinant,flush=True)
    print('DONE bytes',dest.stat().st_size,'seconds',round(time.time()-t,3),flush=True)

if __name__=='__main__':main()
