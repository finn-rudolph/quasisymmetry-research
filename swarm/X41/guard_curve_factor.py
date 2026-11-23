# Last updated 2026-11-22 20:49 by X41 (Codex), structural assistant
"""Exact comparison of guard-line A resultants with the newly identified universal linear T."""
import gzip,json,subprocess
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from affine_reduce import parse
H=Path(__file__).resolve().parent;c=fmpq_mpoly_ctx.get(['A','B','z'],ordering=Ordering.lex);A,B,z=c.gens();records=[]
for line,r in [('g_m16',-16),('g_m8',-8),('g_2',2),('g_8',8)]:
    d=json.loads(gzip.decompress((H/'runs'/('guard_rank_elim_'+line+'.json.gz')).read_bytes()))
    Q=parse(d['common_gcd'],c,['A','B','z'])
    T=(32*r-48*z+96)*A-497*r**3-30*r*r*z+2076*r*r+27*r*z*z+112*r*z-1656*r-60*z*z-16*z+224
    quotient,remainder=divmod(Q,T**3);matches=not remainder and quotient.is_constant() and bool(quotient)
    unit,fac=Q.factor();assert len(fac)==1 and fac[0][1]==3 and fac[0][0].degrees()[0]==1
    z0=fmpq(2*r+6,3);constant=sum((co*z0**m[2] for m,co in T.to_dict().items() if m[0]==0),fmpq(0))
    L=fac[0][0];ld=L.derivative(0).to_dict();actual_z0=-ld[(0,0,0)]/ld[(0,0,1)]
    actual_constant=sum((co*actual_z0**m[2] for m,co in L.to_dict().items() if m[0]==0),fmpq(0))
    records.append({'line':line,'ratio':r,'Q':str(Q),'T':str(T),'matches_universal_T':matches,
                    'linear_factor':str(fac[0][0]),'Q_over_T_cubed':str(quotient) if matches else None,
                    'actual_A_leading_zero_z':str(actual_z0),'actual_factor_on_A_leading_zero':str(actual_constant),
                    'universal_A_leading_zero_z':str(z0),'universal_T_on_A_leading_zero':str(constant)})
    print('EXACT',line,'universalTmatch',matches,'linear factor',fac[0][0],'; T at z=',z0,'is',constant,flush=True)
out={'updated':subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip(),'records':records,
     'scope':'Set-theoretically every dominating rank-drop component annihilates its recorded linear_factor. This agrees with universal T except at r=2. The triple resultant multiplicity is not three distinct A roots.'}
(H/'runs/guard_curve_factor.json').write_text(json.dumps(out,indent=2)+'\n')
