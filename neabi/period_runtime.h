#ifndef PERIOD_RUNTIME_H
#define PERIOD_RUNTIME_H
#include "neural_exec.h"
#include "hccp_v09.h"
#include "coherent_memory.h"
typedef struct {
  hc9_plan plan;
  nex_result result;
  cm_pool memory;
  size_t simulated_transfers;
} pr_result;
/* Executes all nodes on host CPU; GPU assignments are simulated only. */
int pr_run(const nex_node *nodes, const hc9_node *schedule,
           size_t count, hc9_costs costs, const float *input,
           size_t input_width, pr_result *out);
#endif
