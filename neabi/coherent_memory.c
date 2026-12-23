#include "coherent_memory.h"
#include <limits.h>
static int valid_device(cm_device d) { return d==CM_CPU || d==CM_GPU; }
static cm_object *get(cm_pool *p, uint32_t id) {
  if(!p) return 0;
  for(size_t i=0;i<p->count;i++) if(p->objects[i].id==id) return &p->objects[i];
  return 0;
}
int cm_create(cm_pool *p, uint32_t id, cm_device owner, size_t bytes) {
  if(!p || !id || !valid_device(owner) || !bytes || p->count>=CM_MAX_OBJECTS || get(p,id)) return -1;
  p->objects[p->count++]=(cm_object){.id=id,.version=1,.owner=owner,.state=CM_CLEAN,.bytes=bytes};
  return 0;
}
int cm_begin_transfer(cm_pool *p, uint32_t id, uint32_t expected_version,
                      cm_device dest, uint64_t *fence) {
  cm_object *o=get(p,id);
  if(!o || !fence || !valid_device(dest) || o->owner==dest ||
     o->state!=CM_CLEAN || o->version!=expected_version ||
     p->next_fence==UINT64_MAX) return -1;
  o->destination=dest; o->state=CM_IN_FLIGHT; o->fence=++p->next_fence;
  *fence=o->fence;return 0;
}
int cm_complete_transfer(cm_pool *p, uint32_t id, uint64_t fence, int success) {
  cm_object *o=get(p,id);
  if(!o || !fence || o->state!=CM_IN_FLIGHT || o->fence!=fence) return -1;
  if(success) {o->owner=o->destination;}
  o->destination=0;o->state=CM_CLEAN;o->fence=0;
  return 0;
}
int cm_begin_write(cm_pool *p, uint32_t id, cm_device writer, uint32_t expected_version) {
  cm_object *o=get(p,id);
  if(!o || o->state!=CM_CLEAN || o->owner!=writer ||
     o->version!=expected_version || o->version==UINT32_MAX) return -1;
  ++o->version;return 0;
}
int cm_readable(const cm_pool *p, uint32_t id, cm_device reader, uint32_t version) {
  if(!p || !valid_device(reader)) return 0;
  for(size_t i=0;i<p->count;i++) {
    const cm_object *o=&p->objects[i];
    if(o->id==id) return o->state==CM_CLEAN && o->owner==reader && o->version==version;
  }
  return 0;
}
