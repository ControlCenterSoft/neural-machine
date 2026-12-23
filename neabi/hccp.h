#ifndef HCCP_H
#define HCCP_H
#include <stddef.h>
#include <stdint.h>
#define HCCP_MAX 32
typedef enum { HCCP_CPU=1, HCCP_GPU=2 } hccp_device;
typedef struct { uint32_t id, version; hccp_device owner; float value; } hccp_buffer;
typedef struct {
  uint32_t id;
  hccp_device device;
  uint32_t depends_on; /* zero means independent */
  uint32_t cost_ticks;
  uint32_t transfer_ticks;
} hccp_task;
typedef struct { uint32_t id; hccp_device device; uint64_t start, finish; } hccp_event;
typedef struct { hccp_event events[HCCP_MAX]; size_t count; uint64_t period_ticks; } hccp_period;
int hccp_plan(const hccp_task *tasks, size_t count, hccp_period *out);
int hccp_handoff(hccp_buffer *buffer, hccp_device expected, hccp_device next, uint32_t version);
int hccp_merge(float cpu_value, float gpu_value, float cpu_weight, float *result);
#endif
