"""Gate37: prevent accepting a stale GPU benchmark result as a fresh run."""
from pathlib import Path
import os

def validate_new_output_path(path):
    p=Path(path)
    if p.exists() or p.is_symlink():
        raise FileExistsError('refusing existing or symlinked benchmark output')
    if not p.parent.is_dir() or p.parent.is_symlink():
        raise ValueError('output directory missing or symlinked')
    if p.name in ('','.','..'):
        raise ValueError('invalid output filename')
    return p

def validate_fresh_output(path,started_ns):
    p=Path(path)
    if p.is_symlink() or not p.is_file():
        raise ValueError('GPU output absent or symlinked')
    if type(started_ns) is not int or started_ns<0:
        raise ValueError('invalid start timestamp')
    stat=os.stat(p,follow_symlinks=False)
    if stat.st_mtime_ns<started_ns:
        raise ValueError('stale GPU output')
    return True
