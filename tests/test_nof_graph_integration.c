#include "../neabi/nof_bytes.h"
#include "../neabi/graph_period.h"
#include <assert.h>
#include <stdio.h>
int main(void){
  nb_store store={0};
  uint8_t input[4]={2,4,6,8},received[4]={0};
  nof_handle object={0};
  assert(nb_create(&store,input,4,&object)==0);
  hc9_node nodes[2]={
    {1,{0},0,HC9_CPU,1,100,4},
    {2,{1},1,HC9_GPU,100,1,4}
  };
  hc9_plan plan={0};gp_graph period={0};
  assert(hc9_schedule(nodes,2,(hc9_costs){1000,1,1},&plan)==0);
  assert(gp_init(&period,nodes,&plan)==0);
  uint64_t cpu_token=0,gpu_token=0;
  assert(gp_start(&period,2,&gpu_token)==-1);
  assert(gp_start(&period,1,&cpu_token)==0);
  assert(gp_finish(&period,1,cpu_token,1)==0);
  assert(nb_move(&store,object,NOF_VRAM)==0);
  assert(nb_read(&store,object,NOF_VRAM,received,4)==4);
  for(int i=0;i<4;i++)assert(received[i]==input[i]);
  assert(gp_start(&period,2,&gpu_token)==0);
  assert(nof_pin(&store.meta,object,NOF_VRAM)==0);
  assert(nb_move(&store,object,NOF_RAM)==-1);
  assert(gp_finish(&period,2,gpu_token,1)==0);
  assert(nof_unpin(&store.meta,object)==0);
  assert(gp_completed(&period)==2);
  puts("NOF + HCCP: byte-backed dependent period passed (GPU emulated)");
  return 0;
}
