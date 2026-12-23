#ifndef GRAPH_PERIOD_H
#define GRAPH_PERIOD_H
#include "hccp_v09.h"
#include <stddef.h>
#include <stdint.h>
typedef enum { GP_BLOCKED=0, GP_ELIGIBLE=1, GP_ACTIVE=2, GP_COMPLETE=3 } gp_state;
typedef struct {
  uint32_t id;
  hc9_device device;
  uint8_t ndeps;
  uint32_t deps[HC9_MAX_DEPS];
  gp_state state;
  uint64_t token;
} gp_node;
typedef struct {
  gp_node nodes[HC9_MAX_NODES];
  size_t count;
  uint64_t next_token;
  uint8_t busy_cpu,busy_gpu;
} gp_graph;
int gp_init(gp_graph *g,const hc9_node *nodes,const hc9_plan *plan);
int gp_state_of(const gp_graph *g,uint32_t id,gp_state *state);
int gp_start(gp_graph *g,uint32_t id,uint64_t *token);
int gp_finish(gp_graph *g,uint32_t id,uint64_t token,int success);
size_t gp_completed(const gp_graph *g);
#endif
