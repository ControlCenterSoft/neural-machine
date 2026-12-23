#include "../neabi/period_dataflow.h"
#include <assert.h>
#include <stdio.h>
static pd_period p;
int main(void){
  hc9_node nodes[3]={
    {1,{0},0,HC9_CPU,1,100,1},
    {2,{0},0,HC9_GPU,100,1,1},
    {3,{1,2},2,HC9_CPU,1,100,1}
  };
  hc9_plan plan={0};
  assert(hc9_schedule(nodes,3,(hc9_costs){1000,1,1},&plan)==0);
  assert(pd_init(&p,nodes,&plan)==0);
  uint8_t v=0;
  uint32_t deps[2]={1,2};
  assert(pd_execute(&p,3,deps,2,1,&v)!=0);
  assert(pd_execute(&p,1,0,0,3,&v)==0 && v==3);
  assert(pd_execute(&p,2,0,0,4,&v)==0 && v==4);
  assert(pd_execute(&p,3,deps,2,1,&v)==0 && v==8);
  assert(pd_read(&p,3,&v)==0 && v==8);
  assert(p.copies==1);
  assert(gp_completed(&p.graph)==3);
  assert(pd_execute(&p,3,deps,2,1,&v)!=0);
  puts("period_dataflow: byte-backed CPU/GPU-labelled graph PASS");
  return 0;
}
