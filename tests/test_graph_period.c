#include "../neabi/graph_period.h"
#include <assert.h>
#include <stdio.h>
int main(void){
  hc9_node nodes[4]={
    {1,{0},0,HC9_CPU,2,100,8},
    {2,{0},0,HC9_GPU,100,2,8},
    {3,{1,2},2,HC9_CPU,3,100,8},
    {4,{1},1,HC9_GPU,100,3,8}
  };
  hc9_plan plan={0};gp_graph g={0};gp_state st;uint64_t c=0,v=0,w=0;
  assert(hc9_schedule(nodes,4,(hc9_costs){1000,1,1},&plan)==0);
  assert(gp_init(&g,nodes,&plan)==0);
  assert(gp_state_of(&g,3,&st)==0&&st==GP_BLOCKED);
  assert(gp_start(&g,3,&w)==-1);
  assert(gp_start(&g,1,&c)==0);
  assert(gp_start(&g,2,&v)==0);
  assert(gp_finish(&g,1,c+1,1)==-1);
  assert(gp_finish(&g,1,c,1)==0);
  assert(gp_state_of(&g,3,&st)==0&&st==GP_BLOCKED);
  assert(gp_finish(&g,2,v,1)==0);
  assert(gp_state_of(&g,3,&st)==0&&st==GP_ELIGIBLE);
  assert(gp_start(&g,3,&w)==0);
  assert(gp_start(&g,4,&v)==0);
  assert(gp_finish(&g,3,w,0)==0);
  assert(gp_state_of(&g,3,&st)==0&&st==GP_ELIGIBLE);
  assert(gp_start(&g,3,&w)==0);
  assert(gp_finish(&g,3,w,1)==0);
  assert(gp_finish(&g,4,v,1)==0);
  assert(gp_completed(&g)==4);
  puts("graph_period: event-driven CPU/GPU scheduling passed");
  return 0;
}
