#include "period_objects.h"
static const hc9_node *node_find(const hc9_node *n,size_t count,uint32_t id){
  for(size_t i=0;i<count;i++)if(n[i].id==id)return &n[i];
  return 0;
}
static nof_handle binding_find(const po_binding *b,size_t count,uint32_t id){
  for(size_t i=0;i<count;i++)if(b[i].node_id==id)return b[i].object;
  return (nof_handle){0,0};
}
int po_validate_period(nof_space *space,const hc9_node *nodes,size_t count,
                       const hc9_plan *plan,const po_binding *bindings,
                       size_t *handoffs){
  if(!space||!nodes||!plan||!bindings||!handoffs||!count||
     count>HC9_MAX_NODES||plan->count!=count)return -1;
  /* Preflight all references before any metadata changes. */
  for(size_t i=0;i<count;i++){
    const hc9_event *event=&plan->events[i];
    const hc9_node *node=node_find(nodes,count,event->id);
    nof_entry output;
    if(!node||nof_query(space,binding_find(bindings,count,event->id),&output))return -2;
    for(size_t j=0;j<node->ndeps;j++){
      nof_entry source;
      if(nof_query(space,binding_find(bindings,count,node->deps[j]),&source))return -2;
      size_t k=0;
      for(;k<i;k++)if(plan->events[k].id==node->deps[j])break;
      if(k==i)return -3;
    }
  }
  size_t moves=0;
  for(size_t i=0;i<count;i++){
    const hc9_event *event=&plan->events[i];
    const hc9_node *node=node_find(nodes,count,event->id);
    nof_tier tier=event->device==HC9_CPU?NOF_RAM:NOF_VRAM;
    for(size_t j=0;j<node->ndeps;j++){
      nof_handle h=binding_find(bindings,count,node->deps[j]);
      nof_entry entry;
      if(nof_query(space,h,&entry))return -4;
      if(entry.tier!=tier){
        uint64_t fence;
        if(nof_begin_move(space,h,tier,&fence) ||
           nof_finish_move(space,h,fence,1))return -5;
        ++moves;
      }
      if(nof_pin(space,h,tier) || nof_unpin(space,h))return -6;
    }
    /* Output is a pre-registered logical object, not computed bytes. */
  }
  *handoffs=moves;return 0;
}
