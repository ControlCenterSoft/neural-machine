#include "../neabi/neabi.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
  ne_plan p;
  ne_node graph[]={ {1,{0},0,2,20,NE_CPU|NE_GPU}, {2,{0},0,20,2,NE_CPU|NE_GPU}, {3,{1,2},2,3,3,NE_CPU|NE_GPU} };
  assert(ne_schedule(graph,3,1,&p)==0);
  assert(p.count==3 && p.makespan==6);
  assert(p.events[0].device==NE_CPU && p.events[1].device==NE_GPU);
  ne_memory m={7,1,NE_CPU,4096};
  assert(ne_memory_handoff(&m,NE_CPU,NE_GPU,1)==0);
  assert(m.version==2 && m.owner==NE_GPU);
  assert(ne_memory_handoff(&m,NE_CPU,NE_GPU,1)!=0);
  ne_node cyclic[]={ {1,{2},1,1,1,NE_CPU}, {2,{1},1,1,1,NE_GPU} };
  assert(ne_schedule(cyclic,2,1,&p)==-4);
  ne_node missing[]={ {1,{999},1,1,1,NE_CPU} };
  assert(ne_schedule(missing,1,1,&p)==-2);
  puts("NE-ABI: all assertions passed"); return 0;
}
