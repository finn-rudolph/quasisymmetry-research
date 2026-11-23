# Last updated 2026-11-22 21:23 by X41 (Codex), moving-family assistant
"""Light exact divisibility certificates for the two T-branch pencil determinants.

No determinant in two parameter variables is expanded. This file never modifies
the frozen direct-resultant target or its registered cluster driver.
"""
import gzip,hashlib,json,resource,subprocess,time
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,fmpq_poly,fmpz_poly,Ordering
from affine_reduce import parse
from scaled_offset_T_norms import save_payload
from scaled_offset_T_pencil import build,assignment_dual
from scaled_offset_T_actualnorm import load_target
HERE=Path(__file__).resolve().parent

def main():
    start=time.monotonic();names=['b','r','z'];c=fmpq_mpoly_ctx.get(names,ordering=Ordering.lex)
    b,r,z=c.gens();zero,one=c.constant(0),c.constant(1)
    paths=[HERE/'runs'/s for s in ['scaled_offset_T_compact.json.gz','scaled_offset_T_alternative.json.gz',
             'scaled_offset_T_compact_row0.json.gz','scaled_offset_T_norm_factors.json.gz']]
    model,alternative,f0,norms=[json.loads(gzip.decompress(p.read_bytes())) for p in paths]
    P=parse(model['P'],c,names);direction=[parse(s,c,names) for s in model['direction']]
    alt=[parse(s,c,names) for s in alternative['direction']]
    prop=[]
    for i in [1,2]:
        numerator=direction[i]*alt[0]-direction[0]*alt[i];quotient,remainder=divmod(numerator,P);assert not remainder
        prop.append({'component':i,'P_quotient':str(quotient)})
    print('PROPORTIONALITY_EXACT',len(prop),flush=True)
    norm_records={rec['target']:rec for rec in norms['factorizations']}
    Qcurve=next(parse(s,c,names) for s,e in norm_records['J']['factors'] if len(parse(s,c,names))==320)
    Rcurve=next(parse(s,c,names) for s,e in norm_records['J']['factors'] if len(parse(s,c,names))==1299)
    norm_old=P.resultant(direction[0],'b');norm_alt=P.resultant(alt[0],'b')
    old_q_power=0;rest=norm_old
    while True:
        quotient,remainder=divmod(rest,Qcurve)
        if remainder:break
        old_q_power+=1;rest=quotient
    assert old_q_power==1 and norm_alt.gcd(Qcurve).total_degree()==0
    L=parse(f0['delta_coefficients'][1],c,names);Q=parse(f0['delta_coefficients'][2],c,names)
    scalar,factors=Q.factor();J=next(f for f,e in factors if len(f)==399)
    V=next(f for f,e in factors if len(f)==133);tops=[]
    for row in [4,7]:
        path=HERE/'runs'/f'scaled_offset_T_compact_row{row}.json.gz';paths.append(path)
        source=json.loads(gzip.decompress(path.read_bytes()));g3=parse(source['delta_coefficients'][3],c,names)
        quotient,remainder=divmod(g3,J);assert not remainder
        tops.append({'row':row,'g3_over_J':str(quotient)})
    target,artifact=load_target('scaled_offset_T_actualnorm4_target');S=parse(target['norm_target'],c,names);divisions=[]
    for label,factor in [('J',J),('V',V)]:
        power=0
        while True:
            quotient,remainder=divmod(S,factor)
            if remainder:break
            power+=1;S=quotient
        divisions.append({'factor':label,'power':power})
    print('FROZEN_TARGET_DIVISIONS',divisions,'remaining_terms',len(S),'degrees',S.degrees(),flush=True)
    divided_artifact=save_payload('scaled_offset_T_actualnorm4_divided_target',{
       'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()+' by X41 (Codex)',
       'names':names,'source_artifact':artifact,'divisions':divisions,'J':str(J),'V':str(V),'target':str(S),
       'identity':'The frozen norm_target equals this target times the recorded powers of J and V.',
       'scope':'Equivalent necessary equation only at roots where the divided factors are units; no norm is computed here.'})
    pp,mm,entries,gens,cols,desc,matrix,selections=build();pc=entries[0][0].context();rr,zz=pc.gens()
    lam=parse(mm['P_leading_coefficient'],pc,['r','z'])
    guardfactors=[('r',rr),('z',zz),('r+8',rr+8),('r+16',rr+16),('r-2',rr-2),('r-8',rr-8),('q',2*rr-3*zz+6),('Lambda',lam)]
    valuations=[]
    for label,factor in guardfactors:
        vals=[]
        for a,d in entries:
            v=0
            for piece in [a,d]:
                while piece:
                    quo,rem=divmod(piece,factor)
                    if rem:break
                    v+=1;piece=quo
            vals.append(v)
        bounds=[]
        for row,selected in selections.items():
            weights=[[-vals[ei] if ei>=0 else -100000 for ei in matrix[i]] for i in selected]
            u,v,bound=assignment_dual(weights)
            bounds.append({'row':row,'divisibility_power':-bound,'row_dual':u,'column_dual':v})
        valuations.append({'factor':label,'polynomial':str(factor),'entry_valuations':vals,'bounds':bounds})
        print('PARAMETER_VALUATION',label,[(rec['row'],rec['divisibility_power']) for rec in bounds],flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    out={'updated':stamp+' by X41 (Codex)','names':names,
      'source_sha256':{p.name:hashlib.sha256(p.read_bytes()).hexdigest() for p in paths+pp},
      'direction_proportionality':prop,'norm_old_U':str(norm_old),'norm_alternative_U':str(norm_alt),
      'Qcurve':str(Qcurve),'Rcurve':str(Rcurve),'Qcurve_power_in_old_U_norm':old_q_power,
      'gcd_Qcurve_alternative_U_norm':str(norm_alt.gcd(Qcurve)),
      'J':str(J),'top_scalar_divisions':tops,'divided_target':divided_artifact,
      'parameter_factor_divisibility':valuations,
      'scope':'Exact identities and assignment lower bounds. Geometric interpretation and degree argument are in the accompanying proof note.'}
    artifact=save_payload('scaled_offset_T_pencil_cert',out)
    print('CERTIFICATE',artifact,'seconds',time.monotonic()-start,'rss_kb',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)

if __name__=='__main__':main()
