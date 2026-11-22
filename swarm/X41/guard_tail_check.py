# Last updated 2026-11-22 16:48 by X41 (Codex), parameter-input assistant
"""Direct original-coefficient check of the h0=0 homogeneous free tail."""
import gzip,hashlib,json,resource,subprocess
from fractions import Fraction
from pathlib import Path

HERE=Path(__file__).resolve().parent


def main():
    path=HERE/'prior'/'runs'/'J_L11.json.gz';raw=path.read_bytes();d=json.loads(gzip.decompress(raw))
    hindex=d['names'].index('h0');checked=0;fault_nonzero=[]
    for stage,label,row in d['rows']:
        sums=[{},{}]
        for column,multipliers in [('ni8',(1,1)),('s7v',(-8,-7))]:
            for mon,c in row.get(column,{}).items():
                powers=tuple(map(int,mon.split(',')))
                if powers[hindex]:continue
                for target,multiplier in zip(sums,multipliers):
                    target[powers]=target.get(powers,Fraction(0))+multiplier*Fraction(c)
        assert not any(sums[0].values()),('tail identity failed',stage,label)
        if any(sums[1].values()):fault_nonzero.append((stage,label))
        checked+=1
    assert fault_nonzero,'fault injection must be detected'
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    record={'updated':stamp+' by X41 (Codex)','source_sha256':hashlib.sha256(raw).hexdigest(),
      'specialization':'h0=0, g0 and all a2..a8 arbitrary','vector':{'s7v':'-8','ni8':'1','all_other_columns':'0'},
      'rows_checked':checked,'all_products_zero':True,'fault_s7_minus7_nonzero_rows':fault_nonzero,
      'scope':'Exact homogeneous J11 kernel, v_s0=0; proves full column-rank failure at h0=0 but says nothing by itself about existence of a normalized v_s0=1 solution.'}
    target=HERE/'runs'/'guard_tail_check.json';target.write_text(json.dumps(record,indent=2)+'\n')
    print('EXACT_TAIL_IDENTITY h0=0 s7v=-8 ni8=1 all_other=0 ROWS',checked,
          'FAULT_NONZERO_ROWS',len(fault_nonzero),'MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,flush=True)
    print('SOURCE_SHA256',record['source_sha256'],'JSON_SHA256',hashlib.sha256(target.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':main()
