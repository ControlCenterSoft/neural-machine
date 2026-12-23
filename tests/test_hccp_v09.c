#include "../neabi/hccp_v09.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
  hc9_costs c={1000,2,1};
  hc9_node nodes[]={
    {1,{0},0,HC9_CPU,4,50,4000},
    {2,{0},0,HC9_GPU,50,3,2000},
    {3,{1,2},2,HC9_CPU,2,50,1000}
  };
  hc9_plan p={0};
  assert(hc9_schedule(nodes,3,c,&p)==0);
  assert(p.count==3 && p.makespan==10);
  assert(p.events[0].id==2 && p.events[0].finish==4);
  assert(p.events[1].id==1 && p.events[1].finish==4);
  assert(p.events[2].id==3 && p.events[2].start==8);
  nodes[2].deps[1]=999;
  assert(hc9_schedule(nodes,3,c,&p)==-2);
  nodes[2].deps[1]=2;
  nodes[2].deps[0]=2;
  assert(hc9_schedule(nodes,3,c,&p)==-2);
  nodes[2].deps[0]=1;
  hc9_node cycle[]={{1,{2},1,HC9_CPU,1,1,0},{2,{1},1,HC9_GPU,1,1,0}};
  assert(hc9_schedule(cycle,2,c,&p)==-4);
  assert(hc9_schedule(nodes,3,(hc9_costs){0,0,0},&p)==-1);
  puts("HCCP v0.9: 5 test scenarios passed");
  return 0;
}
