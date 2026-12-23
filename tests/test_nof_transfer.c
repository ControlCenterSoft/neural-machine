#include "../neabi/nof_transfer.h"
#include <assert.h>
#include <stdio.h>
int main(void){
  nof_space s={0};nof_handle h={0};nof_entry e={0};nof_transfer t={0};
  assert(nof_create(&s,NOF_RAM,1024,&h)==0);
  assert(nof_transfer_request(&s,h,NOF_VRAM,&t)==0);
  assert(t.active && t.source==NOF_RAM && t.destination==NOF_VRAM);
  assert(nof_pin(&s,h,NOF_RAM)==-1);
  assert(nof_pin(&s,h,NOF_VRAM)==-1);
  assert(nof_transfer_ack(&s,&t,t.fence+1,1)==-1);
  assert(nof_query(&s,h,&e)==0 && e.status==NOF_MOVING);
  assert(nof_transfer_ack(&s,&t,t.fence,0)==0);
  assert(nof_query(&s,h,&e)==0 && e.tier==NOF_RAM && e.status==NOF_READY);
  assert(nof_transfer_request(&s,h,NOF_VRAM,&t)==0);
  assert(nof_transfer_ack(&s,&t,t.fence,1)==0);
  assert(nof_query(&s,h,&e)==0 && e.tier==NOF_VRAM);
  assert(nof_pin(&s,h,NOF_VRAM)==0);
  assert(nof_transfer_request(&s,h,NOF_RAM,&t)==-1);
  assert(nof_unpin(&s,h)==0);
  assert(nof_transfer_request(&s,h,NOF_RAM,&t)==0);
  assert(nof_transfer_cancel(&s,&t)==0);
  assert(nof_query(&s,h,&e)==0 && e.tier==NOF_VRAM);
  puts("NOF transfer contract: 16 checks passed");
  return 0;
}
