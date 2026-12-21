"""Time wC proof terms with the same matching protocol as bench.py."""
from pathlib import Path
import re
import subprocess
import sys
import bench

base = '2df7ddd7e6916ed4586db056f5026955ad5a0a98'
order = [['N'], ['M', 'Q'], ['Elimination'], ['C', 'Derivatives']]


def cases(cache, package, from_git=False):
    """For reanalysis, pass two revisions and from_git=True."""
    tasks, chunks = {}, []
    for i, group in enumerate(order):
        chunk = []
        for j, suffix in enumerate(group):
            name = 'EndForce'+suffix
            path = 'QS/Data/Transverse'+name+'.lean'
            def read(arg):
                if from_git:
                    return subprocess.check_output(
                        ['git','show',arg+':lean-pressure/'+path],text=True)
                return (arg/path).read_text()
            old, new = read(cache), read(package)
            bare = re.sub(r'(f\.wC \(\(-?\d+(?:/\d+)?) : ℝ\)',r'\1)',new)
            bare = re.sub(r'\^\((\d+) : ℕ\)',r'^\1',bare)
            assert old == bare and new != old, name
            tasks[name+'-orig'] = (path, old)
            tasks[name+'-typed'] = (path, new)
            if suffix == 'N':
                tasks['header'] = (path, old.split('/-!')[0])
            pair = [name+'-orig',name+'-typed']
            chunk.extend(pair if (i+j)%2==1 else pair[::-1])
        chunks.append(chunk)
    return tasks,chunks


if __name__ == '__main__':
    cache, package, out = sys.argv[1:4]
    small = '--small' in sys.argv
    plan = cases(cache,package,True) if small else cases(Path(cache),Path(package))
    bench.run(Path('lean-pressure' if small else cache).resolve(),Path(out).resolve(),small,plan)
