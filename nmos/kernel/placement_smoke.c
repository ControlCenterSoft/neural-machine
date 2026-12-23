#include "../../neabi/placement_policy.h"
int nm_placement_smoke(void){
 hp_request r={.cpu_work_us=200,.gpu_work_us=20,.transfer_us=300,
               .sync_us=20,.gpu_available=1};
 hp_decision d={0};
 if(hp_choose(&r,&d)||d.device!=HP_CPU)return -1;
 r.input_on_gpu=1;
 if(hp_choose(&r,&d)||d.device!=HP_GPU)return -2;
 r.gpu_available=0;
 if(hp_choose(&r,&d)||d.device!=HP_CPU)return -3;
 return 0;
}
