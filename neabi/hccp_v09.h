#ifndef HCCP_V09_H
#define HCCP_V09_H
#include <stddef.h>
#include <stdint.h>
#define HC9_MAX_NODES 64
#define HC9_MAX_DEPS 8
typedef enum { HC9_CPU=1, HC9_GPU=2 } hc9_device;
typedef struct {
  uint32_t id;
  uint32_t deps[HC9_MAX_DEPS];
  uint8_t ndeps;
  uint8_t allowed; /* bitmask of CPU and GPU */
  uint64_t cpu_ticks, gpu_ticks;
  uint64_t output_bytes;
} hc9_node;
typedef struct {
  uint32_t id;
  hc9_device device;
  uint64_t start, finish;
} hc9_event;
typedef struct {
  hc9_event events[HC9_MAX_NODES];
  size_t count;
  uint64_t makespan;
} hc9_plan;
typedef struct {
  uint64_t bytes_per_tick;
  uint64_t transfer_setup_ticks;
  uint64_t gpu_launch_ticks;
} hc9_costs;
int hc9_schedule(const hc9_node *nodes, size_t count, hc9_costs costs, hc9_plan *out);
#endif
