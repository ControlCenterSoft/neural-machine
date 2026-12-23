#define _POSIX_C_SOURCE 200809L
#include "../neabi/tensor_period.h"
#include "../neabi/period_queue.h"
#include <pthread.h>
#include <stdatomic.h>
#include <assert.h>
#include <stdio.h>
typedef struct {
 tp_context ctx;
 tp_tensor matrix,vector,output;
 int16_t values[2];
 int rc;
} worker;
static worker cpu,gpu;
static pq_runtime queue;
static atomic_int arrived;
static atomic_int release_workers;
static void *run(void *arg){
 worker *w=(worker *)arg;
 atomic_fetch_add(&arrived,1);
 while(!atomic_load(&release_workers)){}
 w->rc=tp_matvec(&w->ctx,&w->matrix,&w->vector,NOF_RAM,&w->output);
 if(!w->rc)w->rc=tp_read(&w->ctx,&w->output,w->values,2);
 return 0;
}
int main(void){
 const int16_t a[4]={1,2,3,4},b[4]={2,0,0,3},v[2]={2,3};
 hc9_node nodes[3]={
  {1,{0},0,HC9_CPU,1,100,2},
  {2,{0},0,HC9_GPU,100,1,2},
  {3,{1,2},2,HC9_CPU,1,100,2}
 };
 hc9_plan plan={
  .events={{1,HC9_CPU,0,1},{2,HC9_GPU,0,1},{3,HC9_CPU,1,2}},
  .count=3,.makespan=2
 };
 pq_ticket ct={0},gt={0},jt={0};
 pthread_t t1,t2;
 assert(tp_create(&cpu.ctx,a,2,2,NOF_RAM,&cpu.matrix)==0);
 assert(tp_create(&cpu.ctx,v,2,1,NOF_RAM,&cpu.vector)==0);
 assert(tp_create(&gpu.ctx,b,2,2,NOF_RAM,&gpu.matrix)==0);
 assert(tp_create(&gpu.ctx,v,2,1,NOF_RAM,&gpu.vector)==0);
 assert(pq_init(&queue,nodes,&plan)==0);
 assert(pq_submit(&queue,1,&ct)==0);
 assert(pq_submit(&queue,2,&gt)==0);
 assert(pq_submit(&queue,3,&jt)==-1);
 assert(pthread_create(&t1,0,run,&cpu)==0);
 assert(pthread_create(&t2,0,run,&gpu)==0);
 while(atomic_load(&arrived)!=2){}
 assert(queue.cpu.active&&queue.gpu.active);
 atomic_store(&release_workers,1);
 assert(pthread_join(t1,0)==0&&pthread_join(t2,0)==0);
 assert(cpu.rc==0&&gpu.rc==0);
 assert(pq_complete(&queue,&ct,1)==0);
 assert(pq_submit(&queue,3,&jt)==-1);
 assert(pq_complete(&queue,&gt,1)==0);
 assert(pq_submit(&queue,3,&jt)==0);
 int16_t result[2]={
  (int16_t)(cpu.values[0]+gpu.values[0]),
  (int16_t)(cpu.values[1]+gpu.values[1])
 };
 assert(result[0]==12&&result[1]==27);
 assert(pq_complete(&queue,&jt,1)==0&&pq_done(&queue)==3);
 puts("parallel_tensor_host: 2 concurrent CPU threads, NOF tensors, HCCP join PASS");
 return 0;
}
