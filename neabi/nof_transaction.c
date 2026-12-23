#include "nof_transaction.h"
static void copy_bytes(uint8_t *dst,const uint8_t *src,size_t n){
  for(size_t i=0;i<n;i++)dst[i]=src[i];
}
int nt_prepare(const nb_store *s,nt_pending *p,const uint8_t *data,
               size_t n,nof_tier dest){
  if(!s||!p||p->active||!data||!n||n>NB_BYTES||
     (dest!=NOF_RAM&&dest!=NOF_VRAM)||
     s->count>=NB_SLOTS||s->meta.count>=NOF_CAP)return -1;
  p->handle=(nof_handle){0,0};
  p->size=n;p->destination=dest;
  copy_bytes(p->bytes,data,n);p->active=1;return 0;
}
int nt_commit(nb_store *s,ni_registry *r,nt_pending *p,nof_handle *out){
  if(!s||!r||!p||!out||!p->active||
     s->count>=NB_SLOTS||s->meta.count>=NOF_CAP||
     r->count>=NB_SLOTS)return -1;
  /* Stage all validation before mutating object metadata. */
  if(!p->size||p->size>NB_BYTES||
     (p->destination!=NOF_RAM&&p->destination!=NOF_VRAM))return -1;
  nof_handle h={0};
  if(nb_create(s,p->bytes,p->size,&h))return -1;
  /* With capacity reserved, registration cannot fail in this single-threaded prototype. */
  if(ni_register(r,s,h)){
    nb_rollback_last(s,h);
    return -2;
  }
  if(p->destination==NOF_VRAM&&ni_move_checked(r,s,h,NOF_VRAM)){
    if(r->count && r->records[r->count-1].handle.id==h.id){
      r->records[r->count-1]=(ni_record){0};--r->count;
    }
    nb_rollback_last(s,h);
    return -2;
  }
  p->active=0;p->handle=h;*out=h;return 0;
}
int nt_abort(nt_pending *p){
  if(!p||!p->active)return -1;
  for(size_t i=0;i<p->size;i++)p->bytes[i]=0;
  p->active=0;p->size=0;return 0;
}
