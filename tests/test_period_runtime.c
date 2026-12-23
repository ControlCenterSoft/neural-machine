#include "../neabi/period_runtime.h"
#include <assert.h>
#include <math.h>
#include <stdio.h>
int main(void) {
  nex_node nodes[4]={0};
  nodes[0].id=1;nodes[0].kind=NEX_INPUT;
  nodes[1].id=2;nodes[1].kind=NEX_LINEAR;nodes[1].input_a=1;
  nodes[1].rows=1;nodes[1].cols=2;nodes[1].weights[0]=2;nodes[1].weights[1]=-1;
  nodes[2].id=3;nodes[2].kind=NEX_LINEAR;nodes[2].input_a=1;
  nodes[2].rows=1;nodes[2].cols=2;nodes[2].weights[0]=1;nodes[2].weights[1]=1;
  nodes[3].id=4;nodes[3].kind=NEX_ADD;nodes[3].input_a=2;nodes[3].input_b=3;
  hc9_node schedule[4]={
    {1,{0},0,HC9_CPU,1,100,8},
    {2,{1},1,HC9_CPU,1,100,4},
    {3,{1},1,HC9_GPU,100,1,4},
    {4,{2,3},2,HC9_CPU,1,100,4}
  };
  hc9_costs costs={1000,1,0};
  float x[2]={1,2};
  pr_result out={0};
  assert(pr_run(nodes,schedule,4,costs,x,2,&out)==0);
  assert(out.result.count==4);
  assert(fabsf(out.result.values[3].values[0]-3.0f)<1e-6f);
  assert(out.simulated_transfers==2);
  assert(out.memory.count==4);
  schedule[3].ndeps=1;
  assert(pr_run(nodes,schedule,4,costs,x,2,&out)==-4);
  puts("period_runtime: integration checks passed");
  return 0;
}
