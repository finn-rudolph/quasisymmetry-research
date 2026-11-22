# Last updated 2026-11-22 16:43 by X41 (Codex), parameter-input assistant
"""Factor EVERY recorded affine guard over Q; no sampling or GB computation."""
import gzip,hashlib,json,resource,subprocess
from pathlib import Path
from flint import fmpq,fmpq_mpoly_ctx,Ordering
from parameter_inputs import parse_terms

HERE=Path(__file__).resolve().parent


def main():
    ctx=fmpq_mpoly_ctx.get(['h0','g0'],ordering=Ordering.lex)
    h,g=ctx.gens();expected=[h,g,8*h+g,16*h+g,2*h-g,8*h-g]
    expected={str(f/f.leading_coefficient()) for f in expected}
    reports=[]
    for L in (10,11):
        path=HERE/'runs'/f'affine{L}.json.gz';raw=path.read_bytes()
        data=json.loads(gzip.decompress(raw));union=set();records=[]
        for source in data['guards']:
            terms={}
            for c,mon in parse_terms(source):
                assert set(mon)<={'h0','g0'}
                m=(mon.get('h0',0),mon.get('g0',0))
                terms[m]=terms.get(m,fmpq(0))+fmpq(c.numerator,c.denominator)
            f=ctx.from_dict(terms);assert f
            content,factors=f.factor();rebuild=ctx.constant(content);fs=[]
            for factor,e in factors:
                rebuild*=factor**e
                normalized=str(factor/factor.leading_coefficient())
                union.add(normalized);fs.append((normalized,int(e)))
            assert rebuild==f
            records.append({'guard':source,'content':str(content),'factors_monic':fs})
            if resource.getrusage(resource.RUSAGE_SELF).ru_maxrss>200000:
                raise RuntimeError('LIGHT RSS LIMIT exceeded; no further work')
        report={'L':L,'source_sha256':hashlib.sha256(raw).hexdigest(),'guard_count':len(records),
                'factor_union':sorted(union),'expected_union':sorted(expected),
                'unexpected_factors':sorted(union-expected),'expected_missing':sorted(expected-union),'records':records}
        reports.append(report)
        print('L',L,'GUARDS',len(records),'EXACT_FACTOR_UNION',sorted(union),
              'UNEXPECTED',sorted(union-expected),'MISSING',sorted(expected-union),flush=True)
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    target=HERE/'runs'/'affine_guard_audit.json'
    target.write_text(json.dumps({'updated':stamp+' by X41 (Codex)','reports':reports,
      'evidence':'Exact Q factorization with multiplication checks. Rational units ignored only over Q; no finite-prime specialization is inferred.'},indent=2)+'\n')
    print('MAXRSS_KB',resource.getrusage(resource.RUSAGE_SELF).ru_maxrss,'JSON_SHA256',hashlib.sha256(target.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':main()
