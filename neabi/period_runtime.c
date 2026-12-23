#include "period_runtime.h"
#include <string.h>
static const nex_node *find_node(const nex_node *nodes,size_t n,uint32_t id) {
  for(size_t i=0;i<n;i++) if(nodes[i].id==id)return &nodes[i];
  return 0;
}
static const nex_value *find_value(const nex_result *r,uint32_t id) {
  for(size_t i=0;i<r->count;i++) if(r->values[i].id==id)return &r->values[i];
  return 0;
}
int pr_run(const nex_node *nodes,const hc9_node *schedule,size_t count,
           hc9_costs costs,const float *input,size_t input_width,pr_result *out) {
  if(!out || !nodes || !schedule || !input || !count || count>NEX_MAX ||
     input_width==0 || input_width>NEX_WIDTH)return -1;
  pr_result tmp={0};
  if(hc9_schedule(schedule,count,costs,&tmp.plan))return -2;
  nex_node ordered[NEX_MAX];
  for(size_t i=0;i<count;i++) {
    const hc9_event *event=&tmp.plan.events[i];
    const nex_node *node=find_node(nodes,count,event->id);
    if(!node)return -3;
    ordered[i]=*node;
    uint32_t expected[2]={node->input_a,node->input_b};
    for(size_t j=0;j<2;j++) if(expected[j]) {
      int declared=0;
      for(size_t k=0;k<count;k++) if(schedule[k].id==node->id) {
        for(size_t q=0;q<schedule[k].ndeps;q++)
          if(schedule[k].deps[q]==expected[j])declared=1;
      }
      if(!declared)return -4;
      const nex_value *source=find_value(&tmp.result,expected[j]);
      if(!source)return -5;
      cm_device dest=(cm_device)event->device;
      cm_object *obj=0;
      for(size_t k=0;k<tmp.memory.count;k++)
        if(tmp.memory.objects[k].id==expected[j])obj=&tmp.memory.objects[k];
      if(!obj)return -6;
      if(obj->owner!=dest) {
        uint64_t fence=0;
        if(cm_begin_transfer(&tmp.memory,obj->id,obj->version,dest,&fence) ||
           cm_complete_transfer(&tmp.memory,obj->id,fence,1))return -7;
        tmp.simulated_transfers++;
      }
      if(!cm_readable(&tmp.memory,obj->id,dest,obj->version))return -8;
    }
    nex_result intermediate={0};
    if(nex_run(ordered,i+1,input,input_width,&intermediate))return -9;
    tmp.result=intermediate;
    const nex_value *value=find_value(&tmp.result,node->id);
    if(!value || cm_create(&tmp.memory,node->id,(cm_device)event->device,
                           value->width*sizeof(float)))return -10;
  }
  *out=tmp;
  return 0;
}
