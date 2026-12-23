#include "../neabi/hccp.h"
#include <assert.h>
#include <math.h>
#include <stdio.h>
int main(void) {
  hccp_task tasks[]={{1,HCCP_CPU,0,9,0},{2,HCCP_GPU,0,4,0},{3,HCCP_CPU,2,2,3}};
  hccp_period p={0};
  assert(hccp_plan(tasks,3,&p)==0);
  assert(p.count==3 && p.period_ticks==11);
  assert(p.events[0].id==2 && p.events[0].finish==4);
  assert(p.events[1].id==1 && p.events[1].finish==9);
  assert(p.events[2].id==3 && p.events[2].start==9);
  hccp_buffer b={5,7,HCCP_CPU,2.0f};
  assert(hccp_handoff(&b,HCCP_CPU,HCCP_GPU,7)==0);
  assert(b.version==8 && b.owner==HCCP_GPU);
  assert(hccp_handoff(&b,HCCP_CPU,HCCP_GPU,7)!=0);
  float result=0;
  assert(hccp_merge(2.0f,4.0f,0.25f,&result)==0);
  assert(fabsf(result-3.5f)<0.00001f);
  assert(hccp_merge(2,4,1.1f,&result)!=0);
  hccp_task cycle[]={{1,HCCP_CPU,2,1,0},{2,HCCP_GPU,1,1,0}};
  assert(hccp_plan(cycle,2,&p)==-4);
  hccp_task missing[]={{1,HCCP_CPU,3,1,0}};
  assert(hccp_plan(missing,1,&p)==-2);
  puts("HCCP tests passed");return 0;
}
