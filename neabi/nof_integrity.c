#include "nof_integrity.h"
uint32_t ni_checksum(const uint8_t *data,size_t n){
  uint32_t h=2166136261u;
  if(!data)return 0;
  for(size_t i=0;i<n;i++){h^=data[i];h*=16777619u;}
  return h;
}
static const nb_slot *get_slot(const nb_store *s,nof_handle h){
  if(!s)return 0;
  for(size_t i=0;i<s->count;i++)
    if(s->slots[i].handle.id==h.id&&s->slots[i].handle.version==h.version)
      return &s->slots[i];
  return 0;
}
static int measure(const nb_store *s,nof_handle h,uint32_t *hash){
  nof_entry e;const nb_slot *b=get_slot(s,h);
  if(!b||!hash||nof_query(&s->meta,h,&e)||e.status!=NOF_READY)return -1;
  if(e.tier==NOF_RAM)*hash=ni_checksum(b->ram,b->size);
  else if(e.tier==NOF_VRAM)*hash=ni_checksum(b->vram_emulated,b->size);
  else return -1;
  return 0;
}
int ni_register(ni_registry *r,const nb_store *s,nof_handle h){
  uint32_t hash;
  if(!r||r->count>=NB_SLOTS||measure(s,h,&hash))return -1;
  for(size_t i=0;i<r->count;i++)if(r->records[i].handle.id==h.id)return -1;
  r->records[r->count++]=(ni_record){h,hash,1};return 0;
}
int ni_verify(const ni_registry *r,const nb_store *s,nof_handle h){
  uint32_t hash;
  if(!r||measure(s,h,&hash))return -1;
  for(size_t i=0;i<r->count;i++){
    const ni_record *e=&r->records[i];
    if(e->valid&&e->handle.id==h.id&&e->handle.version==h.version)
      return e->checksum==hash?0:-1;
  }
  return -1;
}
int ni_move_checked(ni_registry *r,nb_store *s,nof_handle h,nof_tier dest){
  if(ni_verify(r,s,h))return -1;
  if(nb_move(s,h,dest))return -1;
  return ni_verify(r,s,h);
}
int ni_refresh(ni_registry *r,const nb_store *s,nof_handle old_h,nof_handle new_h){
  uint32_t hash;
  if(!r||old_h.id!=new_h.id||new_h.version<=old_h.version||
     measure(s,new_h,&hash))return -1;
  for(size_t i=0;i<r->count;i++)if(r->records[i].valid&&
      r->records[i].handle.id==old_h.id&&
      r->records[i].handle.version==old_h.version){
    r->records[i]=(ni_record){new_h,hash,1};return 0;
  }
  return -1;
}
