#include "placement_policy.h"
#include <stdint.h>
static int add(uint64_t a,uint64_t b,uint64_t *out){
  if(UINT64_MAX-a<b)return -1;
  *out=a+b;return 0;
}
int hp_choose(const hp_request *r,hp_decision *out){
  if(!r||!out||r->input_on_gpu>1||r->gpu_available>1)return -1;
  uint64_t cpu=0,gpu=0;
  if(add(r->cpu_work_us,r->cpu_queue_us,&cpu))return -1;
  if(r->input_on_gpu&&add(cpu,r->transfer_us,&cpu))return -1;
  if(!r->gpu_available){
    out->device=HP_CPU;out->predicted_us=cpu;out->alternative_us=UINT64_MAX;return 0;
  }
  if(add(r->gpu_work_us,r->gpu_queue_us,&gpu)||
     add(gpu,r->sync_us,&gpu))return -1;
  if(!r->input_on_gpu&&add(gpu,r->transfer_us,&gpu))return -1;
  if(gpu<cpu){
    out->device=HP_GPU;out->predicted_us=gpu;out->alternative_us=cpu;
  }else{
    out->device=HP_CPU;out->predicted_us=cpu;out->alternative_us=gpu;
  }
  return 0;
}
