"""Neural Machine: transparent analytical bandwidth feasibility model.
No hardware measurements, no claims of LLM quality.
Run: python3 -m unittest -v tests.test_bandwidth_budget
"""
from dataclasses import dataclass
from math import inf

@dataclass(frozen=True)
class Hardware:
    vram_gb: float = 22
    ram_gb: float = 256
    nvme_gb: float = 2000
    effective_vram_gbs: float = 185
    effective_pcie_gbs: float = 12
    effective_ram_gbs: float = 40
    effective_nvme_gbs: float = 3.5

def optimistic_ceiling_tps(active_gb, nvme_gb_per_token=0.0, pcie_gb_per_token=0.0, ram_gb_per_token=0.0, hw=Hardware()):
    """Optimistic upper bound with PERFECT overlap, ignoring compute and overhead."""
    values = (active_gb, nvme_gb_per_token, pcie_gb_per_token, ram_gb_per_token)
    if any(v < 0 for v in values): raise ValueError("negative bytes")
    speeds=(hw.effective_vram_gbs, hw.effective_nvme_gbs, hw.effective_pcie_gbs, hw.effective_ram_gbs)
    if any(v <= 0 for v in speeds): raise ValueError("nonpositive bandwidth")
    critical=max(v/s for v,s in zip(values,speeds))
    return inf if critical==0 else 1/critical

def maximum_bytes_per_token(target_tps, hw=Hardware()):
    if target_tps<=0: raise ValueError("target must be positive")
    return {"vram_gb":hw.effective_vram_gbs/target_tps,
            "ram_gb":hw.effective_ram_gbs/target_tps,
            "pcie_gb":hw.effective_pcie_gbs/target_tps,
            "nvme_gb":hw.effective_nvme_gbs/target_tps}

def available_weight_vram(hw=Hardware(), reserve_gb=4.0):
    if not 0<=reserve_gb<=hw.vram_gb: raise ValueError("invalid reserve")
    return hw.vram_gb-reserve_gb

def feasible_capacity(core_gb, warm_experts_gb, cold_gb, hw=Hardware(), reserve_gb=4):
    if min(core_gb,warm_experts_gb,cold_gb)<0: raise ValueError("negative capacity")
    return (core_gb<=available_weight_vram(hw,reserve_gb)
            and warm_experts_gb<=hw.ram_gb
            and cold_gb<=hw.nvme_gb)

if __name__=="__main__":
    for target in (15,20,30):
        print(target,maximum_bytes_per_token(target))
