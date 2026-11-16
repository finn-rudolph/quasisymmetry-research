"""Run a lane's Python script with os.memfd_create available (the cluster's conda Python is built without it).
Usage: python -B swarm/ORCH/cluster/memfd_shim.py <script.py> [args...]"""
import ctypes, os, runpy, sys

if not hasattr(os, 'memfd_create'):
    _libc = ctypes.CDLL(None, use_errno=True)

    def memfd_create(name, flags=0):
        fd = _libc.memfd_create(name.encode() if isinstance(name, str) else name, ctypes.c_uint(flags))
        if fd < 0:
            err = ctypes.get_errno()
            raise OSError(err, os.strerror(err))
        return fd

    os.memfd_create = memfd_create
    if not hasattr(os, 'MFD_CLOEXEC'):
        os.MFD_CLOEXEC = 1

script = sys.argv[1]
sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(script)))
runpy.run_path(script, run_name='__main__')
