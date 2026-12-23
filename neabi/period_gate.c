#include "period_gate.h"
#include <limits.h>
static pg_task *find(pg_period *p,uint32_t id){
  if(!p||!id)return 0;
  for(size_t i=0;i<p->count;i++)if(p->tasks[i].id==id)return &p->tasks[i];
  return 0;
}
static nof_tier tier(hc9_device d){return d==HC9_CPU?NOF_RAM:NOF_VRAM;}
int pg_add(pg_period *p,uint32_t id,hc9_device device,
           const nof_handle *inputs,size_t count){
  if(!p||!id||find(p,id)||p->count>=HC9_MAX_NODES||
     count>HC9_MAX_DEPS||(count&&!inputs)||
     (device!=HC9_CPU&&device!=HC9_GPU))return -1;
  pg_task *t=&p->tasks[p->count++];
  *t=(pg_task){.id=id,.device=device,.input_count=(uint8_t)count,.state=PG_WAIT};
  for(size_t i=0;i<count;i++)t->inputs[i]=inputs[i];
  return 0;
}
int pg_ready(pg_period *p,nof_space *s,uint32_t id){
  pg_task *t=find(p,id);
  if(!t||!s||t->state==PG_DONE||t->state==PG_RUNNING)return -1;
  for(size_t i=0;i<t->input_count;i++){
    nof_entry e;
    if(nof_query(s,t->inputs[i],&e))return -1;
    if(e.status!=NOF_READY||e.tier!=tier(t->device))return 0;
  }
  t->state=PG_READY;return 1;
}
int pg_start(pg_period *p,nof_space *s,uint32_t id,uint64_t *token){
  pg_task *t=find(p,id);
  if(!t||!s||!token||pg_ready(p,s,id)!=1||p->next_token==UINT64_MAX)return -1;
  size_t i=0;
  for(;i<t->input_count;i++)if(nof_pin(s,t->inputs[i],tier(t->device)))break;
  if(i<t->input_count){
    while(i) {--i;nof_unpin(s,t->inputs[i]);}
    return -1;
  }
  t->state=PG_RUNNING;t->completion_token=++p->next_token;
  *token=t->completion_token;return 0;
}
int pg_finish(pg_period *p,nof_space *s,uint32_t id,uint64_t token){
  pg_task *t=find(p,id);
  if(!t||!s||t->state!=PG_RUNNING||!token||token!=t->completion_token)return -1;
  for(size_t i=0;i<t->input_count;i++)
    if(nof_unpin(s,t->inputs[i]))return -1;
  t->state=PG_DONE;t->completion_token=0;return 0;
}
