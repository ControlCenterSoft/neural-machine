#include "../neabi/tensor_dual_period.h"
#include <assert.h>
#include <stdio.h>
static td_period period;
int main(void){
 int16_t result[2]={0};
 assert(td_init(&period)==0);
 assert(td_run(&period,result)==0);
 assert(result[0]==12&&result[1]==27);
 assert(period.cpu_published&&period.gpu_published);
 assert(period.queue.completions==3);
 assert(period.tensors.transfers>=1);
 puts("tensor_dual_period: dual lanes, real tensor outputs, join and NOF PASS (GPU emulated)");
 return 0;
}
