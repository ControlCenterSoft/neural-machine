#include "../neabi/period_gate.h"
#include <assert.h>
#include <stdio.h>
int main(void){
  nof_space s={0};pg_period p={0};nof_handle a={0},b={0};
  nof_transfer t={0};uint64_t token=0;
  assert(nof_create(&s,NOF_RAM,16,&a)==0);
  assert(nof_create(&s,NOF_VRAM,16,&b)==0);
  nof_handle inputs[2]={a,b};
  assert(pg_add(&p,9,HC9_GPU,inputs,2)==0);
  assert(pg_ready(&p,&s,9)==0);
  assert(pg_start(&p,&s,9,&token)==-1);
  assert(nof_transfer_request(&s,a,NOF_VRAM,&t)==0);
  assert(pg_ready(&p,&s,9)==0);
  assert(nof_transfer_ack(&s,&t,t.fence+1,1)==-1);
  assert(pg_ready(&p,&s,9)==0);
  assert(nof_transfer_ack(&s,&t,t.fence,1)==0);
  assert(pg_ready(&p,&s,9)==1);
  assert(pg_start(&p,&s,9,&token)==0);
  assert(nof_transfer_request(&s,a,NOF_RAM,&t)==-1);
  assert(pg_finish(&p,&s,9,token+1)==-1);
  assert(pg_finish(&p,&s,9,token)==0);
  assert(pg_finish(&p,&s,9,token)==-1);
  assert(nof_transfer_request(&s,a,NOF_RAM,&t)==0);
  assert(nof_transfer_cancel(&s,&t)==0);
  puts("period_gate: 15 assertions passed");
  return 0;
}
