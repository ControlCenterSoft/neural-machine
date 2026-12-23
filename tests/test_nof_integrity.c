#include "../neabi/nof_integrity.h"
#include <assert.h>
#include <stdio.h>
int main(void){
  nb_store store={0};ni_registry registry={0};
  uint8_t data[4]={1,2,3,4},updated[4]={5,6,7,8};
  nof_handle h={0},h2={0};
  assert(nb_create(&store,data,4,&h)==0);
  assert(ni_register(&registry,&store,h)==0);
  assert(ni_verify(&registry,&store,h)==0);
  assert(ni_move_checked(&registry,&store,h,NOF_VRAM)==0);
  assert(ni_verify(&registry,&store,h)==0);
  store.slots[0].vram_emulated[1]^=1;
  assert(ni_verify(&registry,&store,h)==-1);
  assert(ni_move_checked(&registry,&store,h,NOF_RAM)==-1);
  assert(nb_move(&store,h,NOF_RAM)==0);
  assert(ni_verify(&registry,&store,h)==-1);
  assert(nb_update(&store,h,updated,4,&h2)==0);
  assert(ni_refresh(&registry,&store,h,h2)==0);
  assert(ni_verify(&registry,&store,h2)==0);
  assert(ni_verify(&registry,&store,h)==-1);
  puts("NOF integrity: corruption, relocation, version checks PASS");
  return 0;
}
