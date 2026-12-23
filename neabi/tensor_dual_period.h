#ifndef TENSOR_DUAL_PERIOD_H
#define TENSOR_DUAL_PERIOD_H
#include "tensor_period.h"
#include "period_queue.h"
typedef struct {
 tp_context tensors;
 pq_runtime queue;
 tp_tensor cpu_result,gpu_result,joined;
 uint8_t cpu_published,gpu_published;
} td_period;
int td_init(td_period *p);
int td_run(td_period *p,int16_t *result);
#endif
