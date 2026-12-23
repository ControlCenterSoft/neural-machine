#include "../nmos/kernel/neural_fixed.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
/* Deterministic reference vectors for the freestanding Q16.16 kernel. */
int main(void) {
  const nm_linear2 a={65536,0,0}, b={0,65536,0};
  int32_t result=0;
  for(int32_t i=-200;i<=200;i++) {
    int32_t x=i*1024,y=(200-i)*512;
    assert(nm_dual_eval(a,b,x,y,&result)==0);
    assert(result==x+y);
  }
  assert(nm_dual_eval(a,b,0,0,&result)==0 && result==0);
  assert(nm_dual_eval(a,b,65536,-65536,&result)==0 && result==0);
  puts("NMOS neural vectors: 403 cases passed");
  return 0;
}
