#include "../neabi/placement_policy.h"
#include <assert.h>
#include <stdio.h>
int main(void){
 hp_request r={.cpu_work_us=200,.gpu_work_us=20,.transfer_us=300,.sync_us=20,.gpu_available=1};
 hp_decision d={0};
 assert(hp_choose(&r,&d)==0&&d.device==HP_CPU&&d.predicted_us==200);
 r.input_on_gpu=1;
 assert(hp_choose(&r,&d)==0&&d.device==HP_GPU&&d.predicted_us==40);
 r.gpu_available=0;
 assert(hp_choose(&r,&d)==0&&d.device==HP_CPU&&d.predicted_us==500);
 r.gpu_available=1;r.input_on_gpu=0;r.transfer_us=10;
 assert(hp_choose(&r,&d)==0&&d.device==HP_GPU&&d.predicted_us==50);
 r.cpu_work_us=UINT64_MAX;r.cpu_queue_us=1;
 assert(hp_choose(&r,&d)==-1);
 puts("HCCP placement: locality, transfer overhead, GPU fallback, overflow PASS");
 return 0;
}
