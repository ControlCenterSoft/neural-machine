"""Deterministic capacity-aware expert residency simulator. NOT GPU transfer."""
from collections import OrderedDict
from dataclasses import dataclass

@dataclass(frozen=True)
class Tier:
    capacity_mb: int
    bandwidth_mb_s: float

class Residency:
    def __init__(self, experts_mb, vram=Tier(12000,12000), ram=Tier(220000,40000), nvme=Tier(1800000,3500)):
        if any(s<=0 for s in experts_mb.values()): raise ValueError('expert sizes must be positive')
        if min(vram.capacity_mb,ram.capacity_mb,nvme.capacity_mb)<0: raise ValueError('negative capacity')
        if min(vram.bandwidth_mb_s,ram.bandwidth_mb_s,nvme.bandwidth_mb_s)<=0: raise ValueError('invalid bandwidth')
        self.sizes=dict(experts_mb);self.vram=vram;self.ram=ram;self.nvme=nvme
        self.hot=OrderedDict();self.warm=OrderedDict();self.bytes_nvme=0;self.bytes_pcie=0;self.evictions=0;self.transfer_seconds=0.;self.hits=0
    def _used(self,cache):return sum(self.sizes[k] for k in cache)
    def _put(self,cache,capacity,key):
        if self.sizes[key]>capacity:return False
        cache.pop(key,None)
        while self._used(cache)+self.sizes[key]>capacity:
            cache.popitem(last=False);self.evictions+=1
        cache[key]=None
        return True
    def activate(self,key):
        if key not in self.sizes:raise KeyError(key)
        size=self.sizes[key]
        if key in self.hot:
            self.hot.move_to_end(key);self.hits+=1;return 'vram'
        if key not in self.warm:
            self.bytes_nvme+=size
            self.transfer_seconds+=size/self.nvme.bandwidth_mb_s
            self._put(self.warm,self.ram.capacity_mb,key)
            source='nvme'
        else:
            self.warm.move_to_end(key);source='ram'
        self.bytes_pcie+=size
        self.transfer_seconds+=size/self.vram.bandwidth_mb_s
        self._put(self.hot,self.vram.capacity_mb,key)
        return source
    def sequence(self,keys):return [self.activate(k) for k in keys]
    def report(self):return {'nvme_mb':self.bytes_nvme,'pcie_mb':self.bytes_pcie,'evictions':self.evictions,'vram_hits':self.hits,'transfer_seconds_serial_lower_bound':self.transfer_seconds,'vram_resident':list(self.hot),'ram_resident':list(self.warm)}

def workload(task_experts,tokens_per_task,mode):
    if mode=='task':return [e for task in task_experts for e in task]
    if mode=='token':return [e for task in task_experts for _ in range(tokens_per_task) for e in task]
    raise ValueError('mode')
