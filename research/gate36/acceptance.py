"""Fail-closed acceptance for GPU benchmark JSON artifacts."""
import json
import math
from pathlib import Path

def verify_gpu_artifact(path):
    p = Path(path)
    if p.is_symlink() or not p.is_file():
        raise ValueError('missing or symlinked GPU result')
    if p.stat().st_size > 1_000_000:
        raise ValueError('oversized GPU result')
    data = json.loads(p.read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError('invalid GPU result')
    if data.get('status') != 'measured' or data.get('gpu_measured') is not True:
        raise ValueError('GPU measurement not performed')
    if not isinstance(data.get('gpu_name'), str) or not data['gpu_name'].strip():
        raise ValueError('missing GPU identity')
    for key in ('host_to_device', 'device_to_host'):
        section = data.get(key)
        if not isinstance(section, dict):
            raise ValueError('missing transfer measurement')
        for field in ('median_ms', 'effective_gib_s'):
            val = section.get(field)
            if type(val) not in (int, float) or not math.isfinite(val) or val <= 0:
                raise ValueError('invalid transfer measurement')
    return {'accepted': True, 'gpu_name': data['gpu_name']}
