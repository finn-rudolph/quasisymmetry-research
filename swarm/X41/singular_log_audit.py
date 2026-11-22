# Last updated 2026-11-22 17:25 by X41 (Codex)
"""Fail closed on Singular's signal recovery, even after exit0/success markers."""
import json,subprocess
from pathlib import Path
H=Path(__file__).resolve().parent
FATAL=('flint exception','unable to allocate memory','segment fault','segmentation fault',
       'bus error','trying to restart','singular : signal','out of memory',
       'cannot allocate memory','aborted (core dumped)','killed')

def fatal_messages(raw):
    return [line.strip() for line in raw.splitlines()
            if line.lstrip().startswith('?') or any(word in line.lower() for word in FATAL)]

if __name__=='__main__':
    assert not fatal_messages('FORWARD_IDENTITY_OK\nFAULT_INJECTION_REJECTED\nCERTIFICATE_COMPLETE\n')
    for marker in FATAL:
        assert fatal_messages(marker+'\nCOMPLETED_GENERIC_GB\nCERTIFICATE_COMPLETE\n')
    assert fatal_messages('   ? reverse identity failed\nCERTIFICATE_COMPLETE\n')
    base=H/'runs'/'generic10Q_dp'
    raw=Path(str(base)+'.solver.txt').read_text();fatal=fatal_messages(raw)
    assert fatal and 'Unable to allocate memory' in raw
    path=Path(str(base)+'.status.json');status=json.loads(path.read_text())
    stamp=subprocess.check_output(['date','+%Y-%m-%d %H:%M'],text=True).strip()
    status.update(updated=stamp+' by X41 (Codex)',completed=False,local_limit=True,
                  original_runner_misclassified_completed=True,fatal_log_messages=fatal,
                  audit='Singular recovered after allocation failure and continued with emptyG; every generated basis artifact is INVALID. No mathematical result.',
                  escalation='Equivalent five-variable exact certificate run with SW_MEM_GB6/SW_TIMEOUT10800; cluster request sigma10_affine_Q remains pending.')
    path.write_text(json.dumps(status,indent=2)+'\n')
    print('PLANTED_FATAL_AND_PASS_CONTROLS_OK')
    print('OLD_RUN_INVALIDATED',status['elapsed'],'seconds',fatal)
