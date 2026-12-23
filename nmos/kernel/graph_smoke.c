#include "../../neabi/graph_period.h"
#include <stdint.h>
static gp_graph graph;
static hc9_node nodes[3]={
  {1,{0},0,HC9_CPU,2,100,4},
  {2,{0},0,HC9_GPU,100,2,4},
  {3,{1,2},2,HC9_CPU,2,100,4}
};
static hc9_plan plan={
  .events={{1,HC9_CPU,0,2},{2,HC9_GPU,0,2},{3,HC9_CPU,2,4}},
  .count=3,.makespan=4
};
int nm_graph_smoke(void){
  uint64_t cpu=0,gpu=0,join=0;
  gp_state state=GP_BLOCKED;
  if(gp_init(&graph,nodes,&plan))return -1;
  if(gp_start(&graph,3,&join)==0)return -2;
  if(gp_start(&graph,1,&cpu))return -3;
  if(gp_start(&graph,2,&gpu))return -4;
  if(gp_finish(&graph,1,cpu,1))return -5;
  if(gp_state_of(&graph,3,&state)||state!=GP_BLOCKED)return -6;
  if(gp_finish(&graph,2,gpu,1))return -7;
  if(gp_state_of(&graph,3,&state)||state!=GP_ELIGIBLE)return -8;
  if(gp_start(&graph,3,&join))return -9;
  if(gp_finish(&graph,3,join,1))return -10;
  return gp_completed(&graph)==3?0:-11;
}
