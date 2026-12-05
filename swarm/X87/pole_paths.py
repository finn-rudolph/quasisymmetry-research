"""Generated full-speed inputs live in the lane's scratch or the job output directory."""
import os
from pathlib import Path
from euler_rows import SCRATCH as DEFAULT

SCRATCH=Path(os.environ.get("X87_POLE_SCRATCH",str(DEFAULT)))
