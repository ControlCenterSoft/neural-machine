#include "../neabi/device_backend.h"
#include <assert.h>
#include <stdio.h>
static tp_context ctx;
static db_cpu_backend backend;
int main(void){
 int16_t m[4]={1,2,3,4},v[2]={2,3},result[2]={0};
 tp_tensor matrix={0},vector={0},out={0};
 db_ticket ticket={0},stale={0};db_state state=DB_EMPTY;
 assert(tp_create(&ctx,m,2,2,NOF_RAM,&matrix)==0);
 assert(tp_create(&ctx,v,2,1,NOF_RAM,&vector)==0);
 assert(db_cpu_submit(&backend,&ctx,matrix,vector,&ticket)==0);
 assert(db_cpu_poll(&backend,ticket,&state)==0&&state==DB_SUBMITTED);
 assert(db_cpu_collect(&backend,ticket,&out)==-1);
 assert(db_cpu_execute(&backend)==0);
 assert(db_cpu_poll(&backend,ticket,&state)==0&&state==DB_DONE);
 stale=ticket;stale.serial++;
 assert(db_cpu_collect(&backend,stale,&out)==-1);
 assert(db_cpu_collect(&backend,ticket,&out)==0);
 assert(tp_read(&ctx,&out,result,2)==0);
 assert(result[0]==8&&result[1]==18);
 assert(db_cpu_collect(&backend,ticket,&out)==-1);
 stale.serial=1;
 assert(db_cpu_submit(&backend,&ctx,matrix,vector,&ticket)==0);
 assert(db_cpu_poll(&backend,stale,&state)==-1);
 puts("device_backend: submit, poll, compute, collect, stale ticket PASS");
 return 0;
}
