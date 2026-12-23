#include "../neabi/incremental_exec.h"
#include <assert.h>
#include <math.h>
#include <stdio.h>
int main(void) {
  nex_node nodes[4]={0};
  nodes[0].id=4;nodes[0].kind=NEX_ADD;nodes[0].input_a=2;nodes[0].input_b=3;
  nodes[1].id=3;nodes[1].kind=NEX_LINEAR;nodes[1].input_a=1;
  nodes[1].rows=1;nodes[1].cols=2;nodes[1].weights[0]=1;nodes[1].weights[1]=1;
  nodes[2].id=2;nodes[2].kind=NEX_LINEAR;nodes[2].input_a=1;
  nodes[2].rows=1;nodes[2].cols=2;nodes[2].weights[0]=2;nodes[2].weights[1]=-1;
  nodes[3].id=1;nodes[3].kind=NEX_INPUT;
  hc9_node schedule[4]={
    {4,{2,3},2,HC9_CPU,1,100,4},
    {3,{1},1,HC9_GPU,100,1,4},
    {2,{1},1,HC9_CPU,1,100,4},
    {1,{0},0,HC9_CPU,1,100,8}
  };
  hc9_costs costs={1000,1,0};
  float x[2]={1,2};
  ie_result out={0};
  assert(ie_run(nodes,schedule,4,costs,x,2,&out)==0);
  assert(out.operations==4 && out.result.count==4);
  for(size_t i=0;i<4;i++)assert(out.execution_count[i]==1);
  int found=0;
  for(size_t i=0;i<out.result.count;i++)
    if(out.result.values[i].id==4) {
      assert(fabsf(out.result.values[i].values[0]-3.0f)<1e-6f);
      found=1;
    }
  assert(found);
  schedule[0].ndeps=1;
  assert(ie_run(nodes,schedule,4,costs,x,2,&out)==-4);
  puts("incremental_exec: integration checks passed");
  return 0;
}
