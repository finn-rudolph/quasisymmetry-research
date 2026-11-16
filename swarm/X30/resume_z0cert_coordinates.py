"""Exact smaller Z0 bivariate coordinates; source projections remain necessary.

Set a=x*(y-1), permitted by the existing y-1 guard. Strip only guard
factors, record all substitutions, and inspect exact projection-boundary gcds.
No unit-ideal or characteristic-zero exclusion is inferred here.
"""
import argparse,gzip,json,math,time
from pathlib import Path
from flint import fmpq_mpoly_ctx,fmpq_mpoly
ap=argparse.ArgumentParser(); ap.add_argument('--boundaries',action='store_true'); ap.add_argument('--scale-y',action='store_true'); ap.add_argument('--tags',default='012,013,014,023,015'); ap.add_argument('--export-tag',default=''); args=ap.parse_args()
base=Path('swarm/X30/runs'); start=time.time()
prefix='resume_z0cert_scaled' if args.scale_y else 'resume_z0cert_transformed'
C=fmpq_mpoly_ctx.get(['y','x'],ordering='lex'); y,x=C.gens()
D=fmpq_mpoly_ctx.get(['y','a'],ordering='lex'); Y,a=D.gens()
tags=args.tags.split(','); transformed={}; records={}
rhs=D.constant(1) if args.scale_y else Y
guards=[a,Y,Y-1,a*(Y-2)+rhs,a*(Y-4)+rhs,-a*(Y+2)+rhs]
for tag in tags:
    old=json.load(gzip.open(base/('cert_z0_minor_'+tag+'.json.gz'),'rt')); f=fmpq_mpoly(old['resultant'],C)
    deg=int(f.degrees()[1]); g=D.constant(0); powers=[(Y-1)**k for k in range(deg+1)]
    for m,c in zip(f.monoms(),f.coeffs()):
        mm=(int(m[0])+(int(m[1]) if args.scale_y else 0),int(m[1]))
        g+=D.from_dict({mm:c})*powers[deg-int(m[1])]
    raw=g; removed=[]
    for unit in guards:
        k=0
        while g:
            q,r=divmod(g,unit)
            if r: break
            g=q;k+=1
        removed.append(k)
    den=math.lcm(*(int(c.denominator) for c in g.coeffs())); content=math.gcd(*(abs(int(c*den)) for c in g.coeffs()))
    multiplier=D.constant(den)/D.constant(content);g*=multiplier
    restored=g/multiplier
    for unit,k in zip(guards,removed): restored*=unit**k
    assert restored==raw
    rec={'tag':tag,'source':'cert_z0_minor_'+tag+'.json.gz','clear_y_minus_one':deg,'removed_guards':removed,
         'multiplier':str(multiplier),'resultant':str(g),'old_degrees':list(map(int,f.degrees())),
         'new_degrees':list(map(int,g.degrees())),'terms':len(g)}
    (base/(prefix+'_'+tag+'.json.gz')).write_bytes(gzip.compress(json.dumps(rec).encode(),mtime=0))
    records[tag]={k:v for k,v in rec.items() if k!='resultant'};transformed[tag]=g
    print('TRANSFORM',tag,rec['old_degrees'],rec['new_degrees'],'removed',removed,'seconds',time.time()-start,flush=True)

# Relation R_old(y)=(y-1)^e R_new(y), provided only y-1 factors were stripped.
for tag in tags[1:]:
    f,g=records['012'],records[tag];m=f['old_degrees'][1];n=g['old_degrees'][1]
    if all(f['removed_guards'][i]==g['removed_guards'][i]==0 for i in [0,3,4,5]):
        exponent=n*f['removed_guards'][2]+m*g['removed_guards'][2]-m*n
        yexp=n*f['removed_guards'][1]+m*g['removed_guards'][1]-(m*n if args.scale_y else 0)
        print('RESULTANT_TRANSFORM',tag,'exact_y1_power',exponent,'exact_y_power',yexp,flush=True)
        records[tag]['resultant_y1_power']=exponent
        records[tag]['resultant_y_power']=yexp

if args.boundaries:
    boundary={}
    # These are precisely a=0, G1=0, G2=0, G3=0; homogeneous substitution
    # never inverts a potentially vanishing boundary denominator.
    for label,N,L in [('a0',D.constant(0),D.constant(1)),('G1',-rhs,Y-2),('G2',-rhs,Y-4),('G3',rhs,Y+2)]:
        common=None;rows={}
        for tag,f in transformed.items():
            deg=int(f.degrees()[1]);z=D.constant(0)
            for m,c in zip(f.monoms(),f.coeffs()):z+=c*Y**int(m[0])*N**int(m[1])*L**(deg-int(m[1]))
            assert all(m[1]==0 for m in z.monoms())
            rows[tag]=str(z);common=z if common is None else common.gcd(z)
        boundary[label]={'numerator':str(N),'denominator':str(L),'common':str(common),'factorization':str(common.factor()),'rows':rows}
        print('BOUNDARY_GCD',label,'degree',common.degrees(),str(common.factor()),flush=True)
    data=gzip.compress(json.dumps(boundary).encode(),mtime=0);assert len(data)<1900000
    (base/(prefix+'_boundaries.json.gz')).write_bytes(data)
names='sat,y,a';guard=D.constant(1)
for f in guards:guard*=f
text=names+'\n0\n'+',\n'.join(str(f) for f in transformed.values())+',\nsat*('+str(guard)+')-1\n'
# msolve needs expanded saturation; lift monomials literally to avoid parentheses.
terms=[]
for m,c in zip(guard.monoms(),guard.coeffs()):
    term=str(c)+'*sat'
    if m[0]:term+='*y^'+str(int(m[0]))
    if m[1]:term+='*a^'+str(int(m[1]))
    terms.append(term)
text=names+'\n0\n'+',\n'.join(str(f) for f in transformed.values())+',\n'+'+'.join(terms).replace('+-','-')+'-1\n'
assert len(text)<1900000;(base/(prefix+args.export_tag+'.ms')).write_text(text)
(base/(prefix+args.export_tag+'.json')).write_text(json.dumps({'records':records,'guard':str(guard),'seconds':time.time()-start,
    'coordinate':'a=x*(y-1)/y' if args.scale_y else 'a=x*(y-1)'},indent=2))
print('SAVED_TRANSFORM',len(text),'seconds',time.time()-start,flush=True)
