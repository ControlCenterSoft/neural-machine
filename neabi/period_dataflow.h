#ifndef PERIOD_DATAFLOW_H
#define PERIOD_DATAFLOW_H
#include "nof_integrity.h"
#include "graph_period.h"
typedef struct {
  nb_store store;
  ni_registry integrity;
  gp_graph graph;
  nof_handle outputs[HC9_MAX_NODES];
  uint32_t ids[HC9_MAX_NODES];
  size_t count;
  size_t copies;
} pd_period;
/* Software reference: all arithmetic runs on CPU; GPU tier is emulated RAM. */
int pd_init(pd_period *p,const hc9_node *nodes,const hc9_plan *plan);
int pd_execute(pd_period *p,uint32_t id,const uint32_t *dependencies,
               size_t ndeps,uint8_t input,uint8_t *produced);
int pd_read(const pd_period *p,uint32_t id,uint8_t *value);
#endif
