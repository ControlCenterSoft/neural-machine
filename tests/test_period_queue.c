#include "../neabi/period_queue.h"
#include <assert.h>
#include <stdio.h>
static pq_runtime r;
int main(void){
 hc9_node nodes[3]={
  {1,{0},0,HC9_CPU,1,100,1},
  {2,{0},0,HC9_GPU,100,1,1},
  {3,{1,2},2,HC9_CPU,1,100,1}
 };
 hc9_plan plan={.events={{1,HC9_CPU,0,1},{2,HC9_GPU,0,1},{3,HC9_CPU,1,2}},.count=3,.makespan=2};
 pq_ticket a={0},b={0},join={0},fake={0};
 assert(pq_init(&r,nodes,&plan)==0);
 assert(pq_submit(&r,3,&join)==-1);
 assert(pq_submit(&r,1,&a)==0);
 assert(pq_submit(&r,2,&b)==0);
 assert(r.cpu.active&&r.gpu.active);
 assert(pq_submit(&r,3,&join)==-1);
 fake=a;fake.token++;
 assert(pq_complete(&r,&fake,1)==-1);
 assert(pq_complete(&r,&a,1)==0);
 assert(pq_submit(&r,3,&join)==-1);
 assert(pq_complete(&r,&b,0)==0);
 assert(pq_submit(&r,3,&join)==-1);
 assert(pq_submit(&r,2,&b)==0);
 assert(pq_complete(&r,&b,1)==0);
 assert(pq_submit(&r,3,&join)==0);
 assert(pq_complete(&r,&join,1)==0);
 assert(pq_done(&r)==3&&r.failures==1&&r.completions==4);
 assert(pq_complete(&r,&join,1)==-1);
 puts("period_queue: concurrent logical lanes, token rejection, retry and join PASS");
 return 0;
}
