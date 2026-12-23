#include "period_queue.h"
int pq_init(pq_runtime *r,const hc9_node *nodes,const hc9_plan *plan){
 if(!r||!nodes||!plan)return -1;
 pq_runtime tmp={0};
 if(gp_init(&tmp.graph,nodes,plan))return -1;
 *r=tmp;return 0;
}
int pq_submit(pq_runtime *r,uint32_t id,pq_ticket *out){
 if(!r||!out)return -1;
 gp_node *node=0;
 for(size_t i=0;i<r->graph.count;i++)
  if(r->graph.nodes[i].id==id){node=&r->graph.nodes[i];break;}
 if(!node)return -1;
 pq_ticket *lane=node->device==HC9_CPU?&r->cpu:&r->gpu;
 if(lane->active)return -1;
 uint64_t token=0;
 if(gp_start(&r->graph,id,&token))return -1;
 *lane=(pq_ticket){id,node->device,token,1};
 *out=*lane;r->submissions++;return 0;
}
int pq_complete(pq_runtime *r,const pq_ticket *ticket,int success){
 if(!r||!ticket||!ticket->active||(success!=0&&success!=1))return -1;
 pq_ticket *lane=ticket->device==HC9_CPU?&r->cpu:
                 ticket->device==HC9_GPU?&r->gpu:0;
 if(!lane||!lane->active||lane->node_id!=ticket->node_id||
    lane->device!=ticket->device||lane->token!=ticket->token)return -1;
 if(gp_finish(&r->graph,ticket->node_id,ticket->token,success))return -1;
 *lane=(pq_ticket){0};r->completions++;
 if(!success)r->failures++;
 return 0;
}
size_t pq_done(const pq_runtime *r){return r?gp_completed(&r->graph):0;}
