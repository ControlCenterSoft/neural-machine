#include "../neabi/nof_core.h"
#include <assert.h>
#include <stdio.h>
int main(void){
  nof_space s={0};nof_handle h={0},h2={0};nof_entry e={0};uint64_t f=0;
  assert(nof_create(&s,NOF_RAM,4096,&h)==0);
  assert(nof_pin(&s,h,NOF_RAM)==0);
  assert(nof_begin_move(&s,h,NOF_VRAM,&f)==-1);
  assert(nof_unpin(&s,h)==0);
  assert(nof_begin_move(&s,h,NOF_VRAM,&f)==0);
  assert(nof_pin(&s,h,NOF_RAM)==-1);
  assert(nof_finish_move(&s,h,f+1,1)==-1);
  assert(nof_finish_move(&s,h,f,1)==0);
  assert(nof_query(&s,h,&e)==0 && e.tier==NOF_VRAM);
  assert(nof_commit_write(&s,h,NOF_RAM,&h2)==-1);
  assert(nof_commit_write(&s,h,NOF_VRAM,&h2)==0);
  assert(h2.version==2 && h2.id==h.id);
  assert(nof_query(&s,h,&e)==-1);
  assert(nof_begin_move(&s,h2,NOF_NVME,&f)==0);
  assert(nof_finish_move(&s,h2,f,0)==0);
  assert(nof_query(&s,h2,&e)==0 && e.tier==NOF_VRAM);
  puts("NOF core: 15 assertions passed");
  return 0;
}
