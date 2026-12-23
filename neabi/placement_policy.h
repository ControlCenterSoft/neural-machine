#ifndef PLACEMENT_POLICY_H
#define PLACEMENT_POLICY_H
#include <stdint.h>
typedef enum { HP_CPU=1, HP_GPU=2 } hp_device;
typedef struct {
  uint64_t cpu_work_us;
  uint64_t gpu_work_us;
  uint64_t cpu_queue_us;
  uint64_t gpu_queue_us;
  uint64_t transfer_us;
  uint64_t sync_us;
  uint8_t input_on_gpu;
  uint8_t gpu_available;
} hp_request;
typedef struct { hp_device device; uint64_t predicted_us; uint64_t alternative_us; } hp_decision;
int hp_choose(const hp_request *request,hp_decision *out);
#endif
