"""Regenerate and check the rational obstructions to stage 10 at h=g=s=1."""
import os
import re
import subprocess
import sys
from contextlib import ExitStack
from tempfile import NamedTemporaryFile


def run_singular(arguments):
    program = subprocess.check_output([sys.executable, 'alg_jets.py', *arguments], text=True)
    output = subprocess.run(['Singular', '-q'], input=program, capture_output=True, text=True, check=True)
    if re.search(r'^\s*\?', output.stdout, re.MULTILINE) or output.stderr:
        raise RuntimeError(output.stderr + output.stdout)
    return output.stdout


with ExitStack() as stack:
    def temporary_name():
        temp = NamedTemporaryFile(dir='.', prefix='.ax-', delete=False)
        temp.close()
        stack.callback(os.unlink, temp.name)
        return temp.name

    sample = ['--h', '1', '--g', '1', '--s', '1', '--gb', '--manual']
    direct = run_singular(['8', *sample, '--check'])
    assert direct.split('Direct T,D check\n')[-1].split() == list('02101100100')
    print('Direct stage-8 determinant and normal-form checks passed.', flush=True)
    remainders = temporary_name()
    run_singular(['10', *sample, '--save-remainders', remainders])
    subprocess.run([sys.executable, '-B', 'alg_real.py', remainders], check=True)
    matrix = temporary_name()
    subprocess.run([sys.executable, 'alg_macaulay.py', remainders, '2',
                    '--matrix', '18', '--output', matrix], check=True)
    executable = temporary_name()
    subprocess.run(['cc', '-O2', '-Wall', 'alg_linear.c', '-lflint', '-o', executable], check=True)
    subprocess.run([executable, matrix], check=True)
