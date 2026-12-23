#include "../../neabi/period_queue.h"
static pq_runtime runtime;
static hc9_node nodes[3]={
 {1,{0},0,HC9_CPU,1,100,1},
 {2,{0},0,HC9_GPU,100,1,1},
 {3,{1,2},2,HC9_CPU,1,100,1}
};
static hc9_plan plan={
 .events={{1,HC9_CPU,0,1},{2,HC9_GPU,0,1},{3,HC9_CPU,1,2}},
 .count=3,.makespan=2
};
int nm_queue_smoke(void){
 pq_ticket a={0},b={0},c={0};
 if(pq_init(&runtime,nodes,&plan))return -1;
 if(pq_submit(&runtime,1,&a)||pq_submit(&runtime,2,&b))return -2;
 if(!runtime.cpu.active||!runtime.gpu.active)return -3;
 if(pq_submit(&runtime,3,&c)==0)return -4;
 if(pq_complete(&runtime,&a,1))return -5;
 if(pq_submit(&runtime,3,&c)==0)return -6;
 if(pq_complete(&runtime,&b,1))return -7;
 if(pq_submit(&runtime,3,&c)||pq_complete(&runtime,&c,1))return -8;
 return pq_done(&runtime)==3?0:-9;
}
