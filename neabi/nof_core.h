#ifndef NOF_CORE_H
#define NOF_CORE_H
#include <stddef.h>
#include <stdint.h>
#define NOF_CAP 64
typedef enum { NOF_RAM=1, NOF_VRAM=2, NOF_NVME=3 } nof_tier;
typedef enum { NOF_READY=1, NOF_MOVING=2 } nof_status;
typedef struct { uint64_t id; uint32_t version; } nof_handle;
typedef struct {
  nof_handle handle;
  nof_tier tier, destination;
  nof_status status;
  uint64_t fence;
  size_t bytes;
  uint32_t pins;
} nof_entry;
typedef struct {
  nof_entry objects[NOF_CAP];
  size_t count;
  uint64_t next_id, next_fence;
} nof_space;
int nof_create(nof_space *s,nof_tier tier,size_t bytes,nof_handle *out);
int nof_pin(nof_space *s,nof_handle h,nof_tier tier);
int nof_unpin(nof_space *s,nof_handle h);
int nof_begin_move(nof_space *s,nof_handle h,nof_tier destination,uint64_t *fence);
int nof_finish_move(nof_space *s,nof_handle h,uint64_t fence,int success);
int nof_commit_write(nof_space *s,nof_handle h,nof_tier writer,nof_handle *updated);
int nof_query(const nof_space *s,nof_handle h,nof_entry *out);
#endif
