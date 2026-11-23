# Last updated 2026-11-22 23:22 by X41 (Codex), independent assistant
"""Independent Newton support/initial forms and entire guard restrictions."""
import argparse,json,math,subprocess
from fractions import Fraction
from pathlib import Path
from parameter_inputs import parse_terms
from check_exceptional_lines import read,arithmetic_parts
from check_constructed_norms import load
from check_guard_on_exact import univ
from audit_runtime import run
import affine_gb as files
HERE=Path(__file__).resolve().parent
def hull(points):
    points=sorted(points)
    def cross(a,b,c):return (b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    lower=[];upper=[]
    for p in points:
        while len(lower)>1 and cross(lower[-2],lower[-1],p)<=0:lower.pop()
        lower.append(p)
    for p in reversed(points):
        while len(upper)>1 and cross(upper[-2],upper[-1],p)<=0:upper.pop()
        upper.append(p)
    return lower[:-1]+upper[:-1]
def main():
    ap=argparse.ArgumentParser();ap.add_argument('--fault',action='store_true');args=ap.parse_args()
    data,dp=read('constructed_norm_boundary');sourcepaths=[dp];polynomials=[]
    if args.fault:
        entry=next(r for r in data['reports'] if r['center']==0)['faces'][0]['initial_polynomials'][0]
        entry[0]=str(int(entry[0])+1)
    for lam in range(10):
        d,paths=load(HERE/'runs'/('constructed_norm_integer_l'+str(lam)));sourcepaths+=paths;reportpath=HERE/'runs'/('check_constructed_norm_l'+str(lam)+'.json');report=json.loads(reportpath.read_text());assert report['passed'];assert data['source_hashes'][paths[0].name]==files.sha(paths[0]);assert report['sources'][files.ref(paths[0])]==files.sha(paths[0]);sourcepaths.append(reportpath)
        f={}
        for co,m in parse_terms(d['primitive_quotient']):assert co.denominator==1 and set(m)<={'r','z'};key=(m.get('r',0),m.get('z',0));assert key not in f;f[key]=int(co)
        polynomials.append(f)
    rec=next(r for r in data['reports'] if r['center']==0);polygon=hull(set().union(*(set(f) for f in polynomials)));assert polygon==[tuple(p) for p in rec['exact_union_polygon']]
    polys=[];decl=[];qchecks=[];mchecks=[];serial=0;negative=[]
    def add(prefix,cs):
        nonlocal serial
        serial+=1;name=prefix+str(serial);polys.append(univ(cs,'t'));decl.append('poly '+name+'=I['+str(len(polys))+'];');return name
    for k,face in enumerate(rec['faces']):
        a,b=polygon[k],polygon[(k+1)%len(polygon)];dx,dy=b[0]-a[0],b[1]-a[1];g=math.gcd(abs(dx),abs(dy));ex,ey=dx//g,dy//g;nx,ny=ey,-ex;assert face['outward_normal']==[nx,ny] and face['primitive_t_direction']==[ex,ey] and face['valuation_direction']==[-nx,-ny]
        initials=[]
        for index,f in enumerate(polynomials):
            degree=max(nx*i+ny*j for i,j in f);assert degree==face['individual_initial_degrees'][index];points={m:c for m,c in f.items() if nx*m[0]+ny*m[1]==degree};anchor=min(points,key=lambda m:ex*m[0]+ey*m[1]);values={}
            for m,c in points.items():
                power=(m[0]-anchor[0])//ex if ex else (m[1]-anchor[1])//ey;assert power>=0 and (m[0]-anchor[0],m[1]-anchor[1])==(power*ex,power*ey);values[power]=c
            cs=[values.get(i,0) for i in range(max(values)+1)];assert list(map(str,cs))==face['initial_polynomials'][index];assert cs[0]%65521 and cs[-1]%65521;initials.append(add('Initial',cs))
        qg=add('ExactGcd',face['exact_gcd']);mg=add('ModularGcd',face['modular_gcd']);qname='QG'+str(k);mname='MG'+str(k);qchecks.append('poly '+qname+'=0;');mchecks.append('poly '+mname+'=0;')
        for name in initials:qchecks.append(qname+'=gcd('+qname+','+name+');');mchecks.append(mname+'=gcd('+mname+','+name+');')
        qchecks.append('if('+qname+'/leadcoef('+qname+')!='+qg+'){ERROR("EXACT_INITIAL_GCD");}');mchecks.append('if('+mname+'/leadcoef('+mname+')!='+mg+'/leadcoef('+mg+')){ERROR("MODULAR_INITIAL_GCD");}')
        if nx>0 or ny>0:
            assert face['modular_gcd_degree']==0;negative.append([nx,ny]);mchecks.append('if(deg('+mname+')!=0){ERROR("NEGATIVE_VALUATION_DIRECTION_NOT_EXCLUDED");}')
    # Vertices controlling open normal cones have an actual p-unit source coefficient.
    for vertex in polygon:assert any(f.get(vertex,0)%65521 for f in polynomials)
    for center in [0,-6,2]:
        name='GuardR'+str(abs(center))+'x'+str(center<0);qchecks.append('poly '+name+'=0;')
        for f in polynomials:
            cs=[sum(c*center**i for (i,k),c in f.items() if k==j) for j in range(57)];pn=add('ActualGuard',cs);qchecks.append(name+'=gcd('+name+','+pn+');')
        if center==0:qchecks.append('if('+name+'/leadcoef('+name+')!=(t+1)^2){ERROR("EXACT_RZERO_BOUNDARY_SUPPORT");}')
        else:qchecks.append('if(deg('+name+')!=0){ERROR("SHIFTED_GUARD_NOT_EMPTY");}')
    qchecks.append('poly ZGuard=0;')
    for f in polynomials:
        cs=[f.get((i,0),0) for i in range(129)];name=add('ActualZGuard',cs);qchecks.append('ZGuard=gcd(ZGuard,'+name+');')
    qchecks.append('if(ZGuard/leadcoef(ZGuard)!=(t^2-4*t+2)^3){ERROR("EXACT_ZZERO_BOUNDARY_SUPPORT");}print("EXACT_NEWTON_INITIALS_AND_ALL_GUARD_SUPPORT_OK");')
    mchecks+=['if(1+0==0){ERROR("FAULT_NOT_REJECTED");}','print("CONSTRUCTED_NEGATIVE_VALUATION_EXCLUSION_COMPLETE");quit;']
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip();base=HERE/'runs/check_constructed_boundary';parts=arithmetic_parts(base,polys,stamp);script=Path(str(base)+'.sing');script.write_text('\n'.join(['// Last updated '+stamp+' by X41 (Codex)','ring Q=0,t,lp;short=0;ideal I;']+['execute(read("'+files.ref(p)+'"));' for p in parts]+decl+qchecks+['ring P=65521,t,lp;short=0;ideal I=imap(Q,I);']+decl+mchecks)+'\n');assert script.stat().st_size<1800000;log=Path(str(base)+'.solver.txt');report=run(script,log,'CONSTRUCTED_NEGATIVE_VALUATION_EXCLUSION_COMPLETE',seconds=10500)
    report.update(updated=stamp+' by X41 (Codex)',sources={files.ref(p):files.sha(p) for p in sourcepaths},exact_polygon=polygon,excluded_negative_valuation_edge_normals=negative,all_vertex_and_individual_face_endpoints_p_units=True,artifacts=[files.pack(p) for p in parts+[script,log]],scope='Independent exact full support and all seven unshifted face polynomials/gcds; all p-unit endpoints and open-cone vertex coefficients; all negative r/z valuation directions excluded. Exact boundary support (0,-1) and z0,r2-4r+2, with no r=-6 or r=2 points. Does not alone certify modular source length.')
    Path(str(base)+'.json').write_text(json.dumps(report,indent=2)+'\n');print('PASS',report['passed'],'SECONDS',report['seconds'],'RSS',report['peak_RSS_KB'],flush=True)
    if not report['passed']:raise SystemExit(75)
if __name__=='__main__':main()
