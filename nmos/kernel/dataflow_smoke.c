#include "../../neabi/period_dataflow.h"
static pd_period period;
static hc9_node nodes[3]={
 {1,{0},0,HC9_CPU,1,100,1},
 {2,{0},0,HC9_GPU,100,1,1},
 {3,{1,2},2,HC9_CPU,1,100,1}
};
static hc9_plan plan={
 .events={{1,HC9_CPU,0,1},{2,HC9_GPU,0,1},{3,HC9_CPU,1,2}},
 .count=3,.makespan=2
};
int nm_dataflow_smoke(void){
 uint8_t value=0;
 uint32_t deps[2]={1,2};
 if(pd_init(&period,nodes,&plan))return -1;
 if(pd_execute(&period,3,deps,2,1,&value)==0)return -2;
 if(pd_execute(&period,1,0,0,3,&value)||value!=3)return -3;
 if(pd_execute(&period,2,0,0,4,&value)||value!=4)return -4;
 if(pd_execute(&period,3,deps,2,1,&value)||value!=8)return -5;
 if(pd_read(&period,3,&value)||value!=8)return -6;
 return period.copies==1 && gp_completed(&period.graph)==3?0:-7;
}
