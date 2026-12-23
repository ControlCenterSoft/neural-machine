#include "../neabi/nof_bytes.h"
#include <assert.h>
#include <stdio.h>
int main(void){
  nb_store s={0};nof_handle h={0},new_h={0};
  uint8_t original[8]={1,2,3,4,5,6,7,8},output[8]={0},replacement[8]={9,8,7,6,5,4,3,2};
  assert(nb_create(&s,original,8,&h)==0);
  assert(nb_read(&s,h,NOF_RAM,output,8)==8);
  for(int i=0;i<8;i++)assert(output[i]==original[i]);
  assert(nb_move(&s,h,NOF_VRAM)==0);
  assert(nb_read(&s,h,NOF_RAM,output,8)==-1);
  assert(nb_read(&s,h,NOF_VRAM,output,8)==8);
  for(int i=0;i<8;i++)assert(output[i]==original[i]);
  assert(nof_pin(&s.meta,h,NOF_VRAM)==0);
  assert(nb_move(&s,h,NOF_RAM)==-1);
  assert(nof_unpin(&s.meta,h)==0);
  assert(nb_update(&s,h,replacement,8,&new_h)==0);
  assert(nb_read(&s,h,NOF_VRAM,output,8)==-1);
  assert(nb_move(&s,new_h,NOF_RAM)==0);
  assert(nb_read(&s,new_h,NOF_RAM,output,8)==8);
  for(int i=0;i<8;i++)assert(output[i]==replacement[i]);
  puts("NOF bytes: real host-memory copy, pinning and version checks passed");
  return 0;
}
