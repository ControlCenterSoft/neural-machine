#ifndef PERIOD_QUEUE_H
#define PERIOD_QUEUE_H
#include "graph_period.h"
typedef struct { uint32_t node_id; hc9_device device; uint64_t token; uint8_t active; } pq_ticket;
typedef struct { gp_graph graph; pq_ticket cpu,gpu; uint64_t submissions,completions,failures; } pq_runtime;
int pq_init(pq_runtime *r,const hc9_node *nodes,const hc9_plan *plan);
int pq_submit(pq_runtime *r,uint32_t id,pq_ticket *out);
int pq_complete(pq_runtime *r,const pq_ticket *ticket,int success);
size_t pq_done(const pq_runtime *r);
#endif
