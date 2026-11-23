# Last updated 2026-11-22 20:12 by X41 (Codex), independent assistant
"""Bounded low-memory arithmetic replay process; never invokes a GB itself."""
import os,re,signal,subprocess,time
from pathlib import Path
from singular_log_audit import fatal_messages
ROOT=Path(__file__).resolve().parent.parent.parent

def run(script,log,marker,seconds=600,rss_limit=200000):
    start=time.monotonic();peak=0;reason=None;last=0
    with log.open('w') as out:
        child=subprocess.Popen(['Singular','-q',str(script.relative_to(ROOT))],stdout=out,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            while child.poll() is None:
                try:
                    status=(Path('/proc')/str(child.pid)/'status').read_text();rss=int(re.search(r'VmRSS:\s+(\d+)',status).group(1));peak=max(peak,rss)
                except (FileNotFoundError,AttributeError):pass
                elapsed=time.monotonic()-start
                if elapsed-last>=30:print('CHECKING',script.stem,'SECONDS',round(elapsed,1),'PEAK_RSS_KB',peak,'LOG_BYTES',log.stat().st_size,flush=True);last=elapsed
                if peak>rss_limit or elapsed>seconds:
                    reason='LIGHT_MEMORY_LIMIT' if peak>rss_limit else 'LIGHT_TIMEOUT';os.killpg(child.pid,signal.SIGTERM)
                    try:child.wait(timeout=5)
                    except subprocess.TimeoutExpired:os.killpg(child.pid,signal.SIGKILL);child.wait()
                    break
                time.sleep(.1)
        finally:
            if child.poll() is None:child.terminate();child.wait(timeout=5)
    text=log.read_text();fatal=fatal_messages(text);ok=child.returncode==0 and not reason and not fatal and marker in text
    print(text.rstrip(),flush=True)
    return {'passed':ok,'seconds':time.monotonic()-start,'peak_RSS_KB':peak,'limit_reason':reason,'fatal_log_messages':fatal}
