#include "period_dataflow.h"
static int index_of(const pd_period *p,uint32_t id){
  if(!p)return -1;
  for(size_t i=0;i<p->count;i++)if(p->ids[i]==id)return (int)i;
  return -1;
}
int pd_init(pd_period *p,const hc9_node *nodes,const hc9_plan *plan){
  if(!p||!nodes||!plan||!plan->count||plan->count>NB_SLOTS)return -1;
  if(gp_init(&p->graph,nodes,plan))return -1;
  p->count=plan->count;p->copies=0;
  p->integrity.count=0;
  for(size_t i=0;i<p->count;i++){
    p->ids[i]=plan->events[i].id;
    p->outputs[i]=(nof_handle){0,0};
  }
  return 0;
}
int pd_execute(pd_period *p,uint32_t id,const uint32_t *deps,
               size_t n,uint8_t input,uint8_t *produced){
  if(!p||!produced||n>HC9_MAX_DEPS||(n&&!deps))return -1;
  int idx=index_of(p,id);
  if(idx<0||p->outputs[idx].id)return -1;
  gp_node *node=0;
  for(size_t i=0;i<p->graph.count;i++)
    if(p->graph.nodes[i].id==id)node=&p->graph.nodes[i];
  if(!node||node->ndeps!=n)return -1;
  for(size_t j=0;j<n;j++)if(node->deps[j]!=deps[j])return -1;
  /* Refuse work before modifying residency when output capacity is exhausted. */
  if(p->store.count>=NB_SLOTS || p->store.meta.count>=NOF_CAP ||
     p->integrity.count>=NB_SLOTS)return -6;
  gp_state state;
  if(gp_state_of(&p->graph,id,&state)||state!=GP_ELIGIBLE)return -5;
  nof_tier tier=node->device==HC9_CPU?NOF_RAM:NOF_VRAM;
  uint8_t sum=input;
  /* Validate all inputs and arithmetic before any transfer side effect. */
  for(size_t j=0;j<n;j++){
    int src=index_of(p,deps[j]);
    if(src<0||!p->outputs[src].id)return -2;
    if(ni_verify(&p->integrity,&p->store,p->outputs[src]))return -3;
    nof_entry e;
    if(nof_query(&p->store.meta,p->outputs[src],&e))return -3;
    uint8_t value=0;
    if(nb_read(&p->store,p->outputs[src],e.tier,&value,1)!=1)return -3;
    if((unsigned)sum+value>255u)return -4;
    sum=(uint8_t)(sum+value);
  }
  for(size_t j=0;j<n;j++){
    int src=index_of(p,deps[j]);
    if(src<0||!p->outputs[src].id)return -2;
    nof_entry e;
    if(nof_query(&p->store.meta,p->outputs[src],&e))return -2;
    if(ni_verify(&p->integrity,&p->store,p->outputs[src]))return -3;
    if(e.tier!=tier){
      if(ni_move_checked(&p->integrity,&p->store,p->outputs[src],tier))return -3;
      p->copies++;
    }
    uint8_t value=0;
    if(nb_read(&p->store,p->outputs[src],tier,&value,1)!=1)return -3;
  }
  uint64_t token=0;
  if(gp_start(&p->graph,id,&token))return -5;
  nof_handle output={0};
  if(nb_create(&p->store,&sum,1,&output)){
    gp_finish(&p->graph,id,token,0);
    return -6;
  }
  if(ni_register(&p->integrity,&p->store,output)){
    gp_finish(&p->graph,id,token,0);
    return -6;
  }
  if(tier==NOF_VRAM && ni_move_checked(&p->integrity,&p->store,output,tier)){
    gp_finish(&p->graph,id,token,0);
    return -6;
  }
  if(gp_finish(&p->graph,id,token,1))return -7;
  p->outputs[idx]=output;*produced=sum;
  return 0;
}
int pd_read(const pd_period *p,uint32_t id,uint8_t *value){
  if(!p||!value)return -1;
  int idx=index_of(p,id);
  if(idx<0||!p->outputs[idx].id)return -1;
  nof_entry e;
  if(nof_query(&p->store.meta,p->outputs[idx],&e))return -1;
  if(ni_verify(&p->integrity,&p->store,p->outputs[idx]))return -1;
  return nb_read(&p->store,p->outputs[idx],e.tier,value,1)==1?0:-1;
}
