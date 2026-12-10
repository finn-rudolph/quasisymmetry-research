"""X116 brief: run the M158 referee's fan driver (review/run_fan.py) with chart A's rows taken from the frozen data.

usage: run_fan_frozen.py CHART STAGES OUT.json   (as run_fan.py; CHART A, Ax0 or Az0 use engA_frozen)
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REV = os.path.abspath(os.path.join(HERE, '..', '..', 'M158', 'review'))
sys.path.insert(0, REV)
sys.path.insert(0, HERE)
import engA_frozen  # noqa: E402

sys.modules['engA'] = engA_frozen
import run_fan  # noqa: E402

if __name__ == '__main__':
    run_fan.main()
