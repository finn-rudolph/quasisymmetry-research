"""Compare the full output of every replay with its checked-in transcript."""
from hashlib import sha256
from pathlib import Path
import re
import sys


def compare(group, names):
    root = Path(__file__).resolve().parent
    other = root / 'scratch' / 'replay' / group
    failed = []
    for name in names:
        expected, actual = [(p / (name+'.txt')).read_bytes() for p in (root,other)]
        if name in ('check_mixed','shift_v'):
            # P_matrix prints its elapsed seconds before these diagnostics.
            pattern = rb'(?m)^\d+\.\d+ (?=shape |mod matrix |basis |pivots |solve start |solution size |den bits |coefficient check |full product )'
            expected, actual = (re.sub(pattern,b'',v) for v in (expected,actual))
        if name=='secondary':
            # Keep the Singular verdict, script digest and actual output.
            # Only its run time and peak memory vary between invocations.
            pattern=rb'(?m)^Singular True  \d+\.\d+ \d+ (?=[0-9a-f]{64}$)'
            expected, actual = (re.sub(pattern,b'Singular True ',v) for v in (expected,actual))
        if expected != actual:
            failed.append(name)
            print('Transcript mismatch',name)
        else:
            print('match',name,sha256(actual).hexdigest())
    if failed:
        print('Inspect replay differences in', *failed)
        raise SystemExit(3)
    print('All',len(names),group,'transcripts agree after removing run times and peak memory.')


if __name__ == '__main__':
    compare(sys.argv[1],sys.argv[2:])
