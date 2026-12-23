#include "nof_core.h"
#include <limits.h>
static int tier_ok(nof_tier t){return t==NOF_RAM||t==NOF_VRAM||t==NOF_NVME;}
static nof_entry *lookup(nof_space *s,nof_handle h){
  if(!s||!h.id||!h.version)return 0;
  for(size_t i=0;i<s->count;i++)
    if(s->objects[i].handle.id==h.id && s->objects[i].handle.version==h.version)
      return &s->objects[i];
  return 0;
}
int nof_create(nof_space *s,nof_tier tier,size_t bytes,nof_handle *out){
  if(!s||!out||!tier_ok(tier)||!bytes||s->count==NOF_CAP||s->next_id==UINT64_MAX)return -1;
  nof_handle h={++s->next_id,1};
  s->objects[s->count++]=(nof_entry){.handle=h,.tier=tier,.status=NOF_READY,.bytes=bytes};
  *out=h;return 0;
}
int nof_pin(nof_space *s,nof_handle h,nof_tier tier){
  nof_entry *e=lookup(s,h);
  if(!e||!tier_ok(tier)||e->tier!=tier||e->status!=NOF_READY||e->pins==UINT32_MAX)return -1;
  ++e->pins;return 0;
}
int nof_unpin(nof_space *s,nof_handle h){
  nof_entry *e=lookup(s,h);
  if(!e||!e->pins)return -1;
  --e->pins;return 0;
}
int nof_begin_move(nof_space *s,nof_handle h,nof_tier dest,uint64_t *fence){
  nof_entry *e=lookup(s,h);
  if(!e||!fence||!tier_ok(dest)||dest==e->tier||e->status!=NOF_READY||
     e->pins||s->next_fence==UINT64_MAX)return -1;
  e->status=NOF_MOVING;e->destination=dest;e->fence=++s->next_fence;
  *fence=e->fence;return 0;
}
int nof_finish_move(nof_space *s,nof_handle h,uint64_t fence,int success){
  nof_entry *e=lookup(s,h);
  if(!e||!fence||e->status!=NOF_MOVING||e->fence!=fence)return -1;
  if(success)e->tier=e->destination;
  e->status=NOF_READY;e->destination=0;e->fence=0;return 0;
}
int nof_commit_write(nof_space *s,nof_handle h,nof_tier writer,nof_handle *updated){
  nof_entry *e=lookup(s,h);
  if(!e||!updated||!tier_ok(writer)||e->tier!=writer||
     e->status!=NOF_READY||e->pins||e->handle.version==UINT32_MAX)return -1;
  ++e->handle.version;*updated=e->handle;return 0;
}
int nof_query(const nof_space *s,nof_handle h,nof_entry *out){
  if(!s||!out)return -1;
  for(size_t i=0;i<s->count;i++)
    if(s->objects[i].handle.id==h.id && s->objects[i].handle.version==h.version){
      *out=s->objects[i];return 0;
    }
  return -1;
}
