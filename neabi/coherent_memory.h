#ifndef COHERENT_MEMORY_H
#define COHERENT_MEMORY_H
#include <stddef.h>
#include <stdint.h>
#define CM_MAX_OBJECTS 64
typedef enum { CM_CPU=1, CM_GPU=2 } cm_device;
typedef enum { CM_INVALID=0, CM_CLEAN=1, CM_IN_FLIGHT=2 } cm_state;
typedef struct {
  uint32_t id, version;
  cm_device owner, destination;
  cm_state state;
  uint64_t fence;
  size_t bytes;
} cm_object;
typedef struct { cm_object objects[CM_MAX_OBJECTS]; size_t count; uint64_t next_fence; } cm_pool;
int cm_create(cm_pool *pool, uint32_t id, cm_device owner, size_t bytes);
int cm_begin_transfer(cm_pool *pool, uint32_t id, uint32_t expected_version,
                      cm_device destination, uint64_t *fence);
int cm_complete_transfer(cm_pool *pool, uint32_t id, uint64_t fence, int success);
int cm_begin_write(cm_pool *pool, uint32_t id, cm_device writer, uint32_t expected_version);
int cm_readable(const cm_pool *pool, uint32_t id, cm_device reader, uint32_t version);
#endif
