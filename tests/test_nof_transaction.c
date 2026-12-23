#include "../neabi/nof_transaction.h"
#include <assert.h>
#include <stdio.h>
static nb_store s;
static ni_registry registry;
static nt_pending pending;
int main(void){
  uint8_t data[4]={1,3,5,7},readback[4]={0};
  nof_handle h={0};
  assert(nt_prepare(&s,&pending,data,4,NOF_VRAM)==0);
  assert(s.count==0 && registry.count==0);
  assert(nt_prepare(&s,&pending,data,4,NOF_RAM)==-1);
  assert(nt_commit(&s,&registry,&pending,&h)==0);
  assert(h.id && s.count==1 && registry.count==1);
  assert(nb_read(&s,h,NOF_VRAM,readback,4)==4);
  for(int i=0;i<4;i++)assert(readback[i]==data[i]);
  assert(ni_verify(&registry,&s,h)==0);
  assert(nt_commit(&s,&registry,&pending,&h)==-1);
  assert(nt_prepare(&s,&pending,data,4,NOF_RAM)==0);
  assert(nt_abort(&pending)==0);
  assert(s.count==1 && registry.count==1);
  assert(nt_prepare(&s,&pending,data,4,NOF_RAM)==0);
  s.count=NB_SLOTS;
  assert(nt_commit(&s,&registry,&pending,&h)==-1);
  assert(registry.count==1);
  s.count=1;
  assert(nt_abort(&pending)==0);
  puts("NOF transaction: staged publication and abort PASS");
  return 0;
}
