import json
from residency import Residency,Tier,workload
def run():
    experts={f'e{i}':2048 for i in range(100)}
    tasks=[[f'e{(i*4+j)%100}' for j in range(4)] for i in range(10)]
    result={}
    for mode in ('task','token'):
        sim=Residency(experts,Tier(12288,12000),Tier(225280,40000),Tier(1800000,3500))
        events=workload(tasks,128,mode);sim.sequence(events)
        result[mode]={'expert_activation_calls':len(events),**sim.report()}
    return {'note':'synthetic expert-residency simulation, no actual CUDA, CPU, NVMe or LLM benchmark','experts':100,'expert_mb':2048,'tasks':10,'tokens_per_task':128,'vram_expert_budget_mb':12288,'ram_budget_mb':225280,'assumed_nvme_mb_s':3500,'assumed_host_to_gpu_mb_s':12000,'results':result}
if __name__=='__main__':print(json.dumps(run(),indent=2))
