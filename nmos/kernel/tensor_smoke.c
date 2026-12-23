#include "../../neabi/tensor_period.h"
static tp_context ctx;
int nm_tensor_smoke(void){
 const int16_t m[6]={1,2,3,4,5,6},v[3]={2,3,4};
 int16_t out[2]={0};
 tp_tensor matrix={0},vector={0},result={0};
 if(tp_create(&ctx,m,2,3,NOF_RAM,&matrix))return -1;
 if(tp_create(&ctx,v,3,1,NOF_VRAM,&vector))return -2;
 if(tp_matvec(&ctx,&matrix,&vector,NOF_VRAM,&result))return -3;
 if(tp_read(&ctx,&result,out,2))return -4;
 return out[0]==20&&out[1]==47&&ctx.transfers==1?0:-5;
}
