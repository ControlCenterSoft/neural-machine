#include "../neabi/period_objects.h"
#include <assert.h>
#include <stdio.h>
int main(void){
  nof_space space={0};nof_handle a,b,c;size_t moves=0;
  assert(nof_create(&space,NOF_RAM,8,&a)==0);
  assert(nof_create(&space,NOF_VRAM,4,&b)==0);
  assert(nof_create(&space,NOF_RAM,4,&c)==0);
  hc9_node nodes[3]={
    {1,{0},0,HC9_CPU,1,100,8},
    {2,{1},1,HC9_GPU,100,1,4},
    {3,{1,2},2,HC9_CPU,1,100,4}
  };
  hc9_plan plan={0};
  assert(hc9_schedule(nodes,3,(hc9_costs){1000,1,0},&plan)==0);
  po_binding bindings[3]={{1,a},{2,b},{3,c}};
  assert(po_validate_period(&space,nodes,3,&plan,bindings,&moves)==0);
  assert(moves==3);
  nof_entry e;
  assert(nof_query(&space,b,&e)==0 && e.tier==NOF_RAM);
  bindings[1].object.version=99;
  assert(po_validate_period(&space,nodes,3,&plan,bindings,&moves)==-2);
  puts("period_objects: dependency and residency checks passed");
  return 0;
}
