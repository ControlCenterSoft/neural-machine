#include "graph_period.h"
#include <stdint.h>
static gp_node *lookup(gp_graph *g,uint32_t id){
  if(!g||!id)return 0;
  for(size_t i=0;i<g->count;i++)if(g->nodes[i].id==id)return &g->nodes[i];
  return 0;
}
static void refresh(gp_graph *g){
  for(size_t i=0;i<g->count;i++){
    gp_node *n=&g->nodes[i];
    if(n->state==GP_ACTIVE||n->state==GP_COMPLETE)continue;
    int ready=1;
    for(size_t j=0;j<n->ndeps;j++){
      gp_node *dep=lookup(g,n->deps[j]);
      if(!dep||dep->state!=GP_COMPLETE){ready=0;break;}
    }
    n->state=ready?GP_ELIGIBLE:GP_BLOCKED;
  }
}
int gp_init(gp_graph *g,const hc9_node *nodes,const hc9_plan *plan){
  if(!g||!nodes||!plan||!plan->count||plan->count>HC9_MAX_NODES)return -1;
  gp_graph tmp={0};
  for(size_t i=0;i<plan->count;i++){
    const hc9_event *event=&plan->events[i];
    if((event->device!=HC9_CPU&&event->device!=HC9_GPU)||!event->id)return -1;
    const hc9_node *src=0;
    for(size_t j=0;j<plan->count;j++)if(nodes[j].id==event->id)src=&nodes[j];
    if(!src||src->ndeps>HC9_MAX_DEPS||lookup(&tmp,event->id))return -1;
    gp_node *dst=&tmp.nodes[tmp.count++];
    dst->id=event->id;dst->device=event->device;dst->ndeps=src->ndeps;
    for(size_t j=0;j<src->ndeps;j++){
      if(src->deps[j]==src->id)return -1;
      for(size_t k=0;k<j;k++)if(src->deps[k]==src->deps[j])return -1;
      dst->deps[j]=src->deps[j];
    }
  }
  for(size_t i=0;i<tmp.count;i++)
    for(size_t j=0;j<tmp.nodes[i].ndeps;j++)
      if(!lookup(&tmp,tmp.nodes[i].deps[j]))return -1;
  /* Reject cycles even if a caller supplies a handcrafted plan. */
  uint8_t resolved[HC9_MAX_NODES]={0};
  for(size_t pass=0;pass<tmp.count;pass++){
    size_t chosen=tmp.count;
    for(size_t i=0;i<tmp.count;i++)if(!resolved[i]){
      int ready=1;
      for(size_t j=0;j<tmp.nodes[i].ndeps;j++){
        size_t k=0;
        for(;k<tmp.count;k++)if(tmp.nodes[k].id==tmp.nodes[i].deps[j])break;
        if(k==tmp.count||!resolved[k]){ready=0;break;}
      }
      if(ready){chosen=i;break;}
    }
    if(chosen==tmp.count)return -1;
    resolved[chosen]=1;
  }
  refresh(&tmp);*g=tmp;return 0;
}
int gp_state_of(const gp_graph *g,uint32_t id,gp_state *state){
  if(!g||!state)return -1;
  for(size_t i=0;i<g->count;i++)if(g->nodes[i].id==id){
    *state=g->nodes[i].state;return 0;
  }
  return -1;
}
int gp_start(gp_graph *g,uint32_t id,uint64_t *token){
  gp_node *n=lookup(g,id);
  if(!n||!token||n->state!=GP_ELIGIBLE||g->next_token==UINT64_MAX)return -1;
  uint8_t *busy=n->device==HC9_CPU?&g->busy_cpu:&g->busy_gpu;
  if(*busy)return -1;
  *busy=1;n->state=GP_ACTIVE;n->token=++g->next_token;*token=n->token;
  return 0;
}
int gp_finish(gp_graph *g,uint32_t id,uint64_t token,int success){
  gp_node *n=lookup(g,id);
  if(!n||n->state!=GP_ACTIVE||!token||token!=n->token)return -1;
  uint8_t *busy=n->device==HC9_CPU?&g->busy_cpu:&g->busy_gpu;
  *busy=0;n->token=0;n->state=success?GP_COMPLETE:GP_ELIGIBLE;
  refresh(g);return 0;
}
size_t gp_completed(const gp_graph *g){
  if(!g)return 0;
  size_t n=0;for(size_t i=0;i<g->count;i++)if(g->nodes[i].state==GP_COMPLETE)n++;
  return n;
}
