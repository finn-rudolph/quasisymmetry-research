"""Small, coarse samples of the review lane, including the observer. No PID namespace sharing needed."""
from pathlib import Path
import sys
import time

scope = Path('/sys/fs/cgroup' + Path('/proc/self/cgroup').read_text().strip().split('::')[1])
timing = Path(sys.argv[1])  # GNU time writes exit= on completion
assert int((scope / 'memory.max').read_text()) == 5 * 2**30


def stats(file):
    return {k: int(v) for k, v in map(str.split, (scope / file).read_text().splitlines())}


def sample():
    mem = stats('memory.stat')
    print(f'{time.time():.3f}', stats('cpu.stat')['usage_usec'], int((scope / 'memory.current').read_text()),
          *(mem[k] for k in ('anon', 'file', 'pgmajfault', 'workingset_refault_file')),
          (scope / 'io.pressure').read_text().splitlines()[0].split('total=')[1], flush=True)


print('epoch cpu_us current_B anon_B file_B majflt refault_file io_some_us')
until = time.monotonic() + int(sys.argv[2])
while time.monotonic() < until:
    sample()
    if 'exit=' in timing.read_text():
        break
    time.sleep(1)
else:
    sys.exit(3)
