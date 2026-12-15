"""Fallback monitor for a dedicated lane scope. Finish after GNU time logs or 3000 s."""
import sys
import time
from pathlib import Path
from observe import data, process_dir


root = Path('/sys/fs/cgroup' + Path('/proc/self/cgroup').read_text().strip().split('::')[1])
deadline = time.monotonic() + 3000
print('sec,epoch,cpu_usec,current,peak,anon,file,file_mapped,pgmajfault,refault,steal,io,memory,cpu_wait,avail')
while 'exit=' not in Path('lean-pressure/scratch/X230/stock.time').read_text():
    if len(sys.argv) > 1 and not process_dir(sys.argv[1]).exists():
        break
    if time.monotonic() > deadline:
        print('observer timed out')
        raise SystemExit(3)
    mem = data(root / 'memory.stat')
    print(f"{time.clock_gettime(time.CLOCK_BOOTTIME):.3f}", f"{time.time():.3f}",
          data(root / 'cpu.stat')['usage_usec'],
          *(int((root / ('memory.'+key)).read_text()) for key in ('current','peak')),
          *(mem[key] for key in ('anon','file','file_mapped','pgmajfault','workingset_refault_file','pgsteal')),
          *((root / (key+'.pressure')).read_text().splitlines()[0].split('total=')[1]
            for key in ('io','memory','cpu')), data(Path('/proc/meminfo'))['MemAvailable'],
          sep=',', flush=True)
    time.sleep(.3)
