#include "nof_bytes.h"
static void copy(uint8_t *dst,const uint8_t *src,size_t n){
  for(size_t i=0;i<n;i++)dst[i]=src[i];
}
static int equal(const uint8_t *a,const uint8_t *b,size_t n){
  for(size_t i=0;i<n;i++)if(a[i]!=b[i])return 0;
  return 1;
}
static nb_slot *slot(nb_store *s,nof_handle h){
  if(!s)return 0;
  for(size_t i=0;i<s->count;i++)
    if(s->slots[i].handle.id==h.id && s->slots[i].handle.version==h.version)
      return &s->slots[i];
  return 0;
}
int nb_create(nb_store *s,const uint8_t *data,size_t n,nof_handle *out){
  if(!s||!data||!out||!n||n>NB_BYTES||s->count>=NB_SLOTS)return -1;
  nof_handle h;
  if(nof_create(&s->meta,NOF_RAM,n,&h))return -1;
  nb_slot *b=&s->slots[s->count++];
  b->handle=h;b->size=n;b->occupied=1;
  copy(b->ram,data,n);*out=h;return 0;
}
int nb_read(const nb_store *s,nof_handle h,nof_tier tier,uint8_t *out,size_t cap){
  if(!s||!out)return -1;
  nof_entry e;
  if(nof_query(&s->meta,h,&e)||e.status!=NOF_READY||e.tier!=tier)return -1;
  nb_slot *b=slot((nb_store *)s,h);
  if(!b||cap<b->size)return -1;
  if(tier==NOF_RAM)copy(out,b->ram,b->size);
  else if(tier==NOF_VRAM)copy(out,b->vram_emulated,b->size);
  else return -1;
  return (int)b->size;
}
int nb_move(nb_store *s,nof_handle h,nof_tier dest){
  if(!s||(dest!=NOF_RAM&&dest!=NOF_VRAM))return -1;
  nof_entry e;nb_slot *b=slot(s,h);uint64_t fence;
  if(!b||nof_query(&s->meta,h,&e)||e.tier==dest||
     (e.tier!=NOF_RAM&&e.tier!=NOF_VRAM))return -1;
  if(nof_begin_move(&s->meta,h,dest,&fence))return -1;
  uint8_t *source=e.tier==NOF_RAM?b->ram:b->vram_emulated;
  uint8_t *target=dest==NOF_RAM?b->ram:b->vram_emulated;
  copy(target,source,b->size);
  if(!equal(source,target,b->size)){
    nof_finish_move(&s->meta,h,fence,0);return -1;
  }
  return nof_finish_move(&s->meta,h,fence,1);
}
int nb_rollback_last(nb_store *s,nof_handle h){
  if(!s||!s->count||!s->meta.count)return -1;
  nb_slot *b=&s->slots[s->count-1];
  nof_entry *e=&s->meta.objects[s->meta.count-1];
  if(b->handle.id!=h.id||b->handle.version!=h.version||
     e->handle.id!=h.id||e->handle.version!=h.version||
     e->status!=NOF_READY||e->pins)return -1;
  for(size_t i=0;i<b->size;i++){b->ram[i]=0;b->vram_emulated[i]=0;}
  b->handle=(nof_handle){0,0};b->size=0;b->occupied=0;
  *e=(nof_entry){0};
  --s->count;--s->meta.count;
  /* Never reuse object IDs: stale handles must remain invalid. */
  return 0;
}
int nb_update(nb_store *s,nof_handle h,const uint8_t *data,size_t n,nof_handle *updated){
  nb_slot *b=slot(s,h);nof_entry e;
  if(!b||!data||!updated||n!=b->size||
     nof_query(&s->meta,h,&e)||e.tier==NOF_NVME)return -1;
  if(nof_commit_write(&s->meta,h,e.tier,updated))return -1;
  copy(e.tier==NOF_RAM?b->ram:b->vram_emulated,data,n);
  b->handle=*updated;return 0;
}
