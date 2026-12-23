#include "../neabi/coherent_memory.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
  cm_pool p={0};uint64_t fence=0;
  assert(cm_create(&p,10,CM_CPU,4096)==0);
  assert(cm_create(&p,10,CM_GPU,4096)==-1);
  assert(cm_readable(&p,10,CM_CPU,1));
  assert(cm_begin_transfer(&p,10,1,CM_GPU,&fence)==0);
  assert(!cm_readable(&p,10,CM_CPU,1));
  assert(!cm_readable(&p,10,CM_GPU,1));
  assert(cm_begin_write(&p,10,CM_CPU,1)==-1);
  assert(cm_complete_transfer(&p,10,fence+1,1)==-1);
  assert(cm_complete_transfer(&p,10,fence,1)==0);
  assert(cm_readable(&p,10,CM_GPU,1));
  assert(cm_begin_write(&p,10,CM_GPU,1)==0);
  assert(!cm_readable(&p,10,CM_GPU,1));
  assert(cm_readable(&p,10,CM_GPU,2));
  assert(cm_begin_transfer(&p,10,1,CM_CPU,&fence)==-1);
  assert(cm_begin_transfer(&p,10,2,CM_CPU,&fence)==0);
  assert(cm_complete_transfer(&p,10,fence,0)==0);
  assert(cm_readable(&p,10,CM_GPU,2));
  assert(!cm_readable(&p,10,CM_CPU,2));
  puts("coherent_memory: 15 assertions passed");
  return 0;
}
