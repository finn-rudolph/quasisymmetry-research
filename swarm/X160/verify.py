"""Run the X160 rational checks, one at a time. Optional byte comparison."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import sys
import traceback


def main():
    if not __debug__:
        raise RuntimeError('The verifiers require Python assertions.')
    import critical
    import structure
    import classify
    import certificate
    import fast
    import audit
    compare='--compare' in sys.argv[1:]
    for module,fn in [(critical,critical.verify),(structure,structure.demo),
                      (classify,classify.run),(certificate,certificate.run),
                      (fast,fast.run),(audit,audit.run)]:
        path=Path(__file__).with_name(module.__name__+'.txt')
        assert Path(module.__file__).with_suffix('.txt').resolve()==path.resolve()
        print('Running',module.__name__,flush=True)
        buf=StringIO()
        try:
            with redirect_stdout(buf):
                fn()
            if compare and buf.getvalue()!=path.read_text():
                raise RuntimeError('Transcript differs from '+path.name)
        except (Exception,SystemExit):
            print(buf.getvalue())
            raise
        print('Passed',module.__name__,'and matched '+path.name if compare else '',flush=True)
    print('All six X160 checks passed.')


if __name__=='__main__':
    try:
        main()
    except (Exception,SystemExit):
        traceback.print_exc()
        sys.exit(3)
