#ifndef PERIOD_OBJECTS_H
#define PERIOD_OBJECTS_H
#include "nof_core.h"
#include "hccp_v09.h"
typedef struct { uint32_t node_id; nof_handle object; } po_binding;
/* Simulates residency transitions for a precomputed HCCP plan.
   No physical transfers, no actual GPU execution. */
int po_validate_period(nof_space *space,const hc9_node *nodes,size_t count,
                       const hc9_plan *plan,const po_binding *bindings,
                       size_t *handoffs);
#endif
