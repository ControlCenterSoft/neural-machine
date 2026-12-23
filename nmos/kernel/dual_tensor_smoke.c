#include "../../neabi/tensor_dual_period.h"
static td_period period;
int nm_dual_tensor_smoke(void){
 int16_t result[2]={0};
 if(td_init(&period))return -1;
 if(td_run(&period,result))return -2;
 return result[0]==12&&result[1]==27&&period.queue.completions==3?0:-3;
}
