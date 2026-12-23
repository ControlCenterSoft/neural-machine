#ifndef ADAPTIVE_ROUTE_H
#define ADAPTIVE_ROUTE_H
#include <stdint.h>
typedef enum { AR_CPU=1, AR_GPU=2, AR_BOTH=3 } ar_device;
typedef struct {
  double cpu_compute_ms, gpu_compute_ms;
  double input_transfer_ms, output_transfer_ms;
  double gpu_queue_ms, cpu_queue_ms;
  double sync_ms;
  double cpu_quality, gpu_quality;
  double min_quality;
  double parallel_benefit_ms;
} ar_cost;
typedef struct { ar_device choice; double expected_ms; } ar_decision;
int ar_select(const ar_cost *cost, ar_decision *out);
#endif
