#ifndef INCREMENTAL_EXEC_H
#define INCREMENTAL_EXEC_H
#include "neural_exec.h"
#include "hccp_v09.h"
typedef struct {
  nex_result result;
  uint32_t execution_count[NEX_MAX];
  size_t operations;
} ie_result;
/* Executes every node once, in dependency order. Device labels are simulated. */
int ie_run(const nex_node *nodes, const hc9_node *schedule, size_t count,
           hc9_costs costs, const float *input, size_t width, ie_result *out);
#endif
