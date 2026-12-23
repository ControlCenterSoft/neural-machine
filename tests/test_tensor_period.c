#include "../neabi/tensor_period.h"
#include <assert.h>
#include <stdio.h>
static tp_context ctx;
int main(void){
 int16_t m[6]={1,2,3,4,5,6},v[3]={2,3,4},out[2]={0};
 tp_tensor matrix={0},vector={0},result={0};
 assert(tp_create(&ctx,m,2,3,NOF_RAM,&matrix)==0);
 assert(tp_create(&ctx,v,3,1,NOF_VRAM,&vector)==0);
 assert(tp_matvec(&ctx,&matrix,&vector,NOF_VRAM,&result)==0);
 assert(tp_read(&ctx,&result,out,2)==0);
 assert(out[0]==20&&out[1]==47);
 assert(ctx.transfers==1);
 ctx.store.slots[0].vram_emulated[0]^=1;
 assert(tp_matvec(&ctx,&matrix,&vector,NOF_VRAM,&result)==-1);
 puts("tensor_period: matrix-vector result, cross-tier copy, corruption rejection PASS");
 return 0;
}
