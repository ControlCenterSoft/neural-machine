#include "device_backend.h"
#include <stdint.h>
int db_cpu_submit(db_cpu_backend *b,tp_context *ctx,tp_tensor m,tp_tensor v,db_ticket *t){
 if(!b||!ctx||!t||!m.object.id||!v.object.id||b->ticket.state==DB_SUBMITTED||
    b->ticket.state==DB_DONE||b->next_serial==UINT64_MAX)return -1;
 b->ctx=ctx;b->matrix=m;b->vector=v;b->output=(tp_tensor){0};
 b->has_output=0;
 b->ticket=(db_ticket){++b->next_serial,DB_SUBMITTED,0};
 *t=b->ticket;return 0;
}
int db_cpu_execute(db_cpu_backend *b){
 if(!b||b->ticket.state!=DB_SUBMITTED||!b->ctx)return -1;
 int rc=tp_matvec(b->ctx,&b->matrix,&b->vector,NOF_RAM,&b->output);
 b->ticket.status=rc;
 b->ticket.state=rc==0?DB_DONE:DB_FAILED;
 b->has_output=rc==0;
 return rc;
}
int db_cpu_poll(const db_cpu_backend *b,db_ticket t,db_state *state){
 if(!b||!state||!t.serial||t.serial!=b->ticket.serial)return -1;
 *state=b->ticket.state;return 0;
}
int db_cpu_collect(db_cpu_backend *b,db_ticket t,tp_tensor *out){
 if(!b||!out||!t.serial||t.serial!=b->ticket.serial||
    b->ticket.state!=DB_DONE||!b->has_output)return -1;
 *out=b->output;b->ticket.state=DB_EMPTY;b->has_output=0;
 return 0;
}
