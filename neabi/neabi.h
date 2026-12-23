#ifndef NEABI_H
#define NEABI_H
#include <stddef.h>
#include <stdint.h>
#define NE_MAX_NODES 64
#define NE_MAX_DEPS 8
typedef enum { NE_CPU=1, NE_GPU=2 } ne_device;
typedef struct { uint32_t id; uint32_t version; ne_device owner; size_t bytes; } ne_memory;
typedef struct { uint32_t id; uint32_t deps[NE_MAX_DEPS]; size_t ndeps; uint32_t cpu_cost; uint32_t gpu_cost; ne_device allowed; } ne_node;
typedef struct { uint32_t id; ne_device device; uint64_t start, finish; } ne_event;
typedef struct { ne_event events[NE_MAX_NODES]; size_t count; uint64_t makespan; } ne_plan;
/* Costs are abstract ticks, not measured wall-clock time. */
int ne_schedule(const ne_node *nodes, size_t count, uint32_t transfer_ticks, ne_plan *out);
int ne_memory_handoff(ne_memory *obj, ne_device from, ne_device to, uint32_t expected_version);
#endif
