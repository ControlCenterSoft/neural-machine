#include "tensor_period.h"
static int valid(uint16_t r,uint16_t c){return r&&c&&(size_t)r*c<=TP_MAX_ELEMS;}
static void encode(uint8_t *dst,const int16_t *src,size_t n){
 for(size_t i=0;i<n;i++){uint16_t v=(uint16_t)src[i];dst[2*i]=(uint8_t)v;dst[2*i+1]=(uint8_t)(v>>8);}
}
static void decode(int16_t *dst,const uint8_t *src,size_t n){
 for(size_t i=0;i<n;i++)dst[i]=(int16_t)((uint16_t)src[2*i]|((uint16_t)src[2*i+1]<<8));
}
int tp_create(tp_context *ctx,const int16_t *values,uint16_t rows,uint16_t cols,nof_tier tier,tp_tensor *out){
 if(!ctx||!values||!out||!valid(rows,cols))return -1;
 uint8_t bytes[TP_MAX_ELEMS*2];nt_pending pending={0};nof_handle h={0};
 size_t n=(size_t)rows*cols;encode(bytes,values,n);
 if(nt_prepare(&ctx->store,&pending,bytes,n*2,tier))return -1;
 if(nt_commit(&ctx->store,&ctx->integrity,&pending,&h))return -1;
 *out=(tp_tensor){rows,cols,h};return 0;
}
static int load(tp_context *ctx,const tp_tensor *t,nof_tier tier,int16_t *values){
 if(!ctx||!t||!values||!valid(t->rows,t->cols)||ni_verify(&ctx->integrity,&ctx->store,t->object))return -1;
 nof_entry e;
 if(nof_query(&ctx->store.meta,t->object,&e)||e.bytes!=(size_t)t->rows*t->cols*2)return -1;
 if(e.tier!=tier){
   if(ni_move_checked(&ctx->integrity,&ctx->store,t->object,tier))return -1;
   ctx->transfers++;
 }
 uint8_t bytes[TP_MAX_ELEMS*2];
 if(nb_read(&ctx->store,t->object,tier,bytes,sizeof(bytes))!=(int)e.bytes)return -1;
 decode(values,bytes,(size_t)t->rows*t->cols);return 0;
}
int tp_matvec(tp_context *ctx,const tp_tensor *matrix,const tp_tensor *vector,nof_tier tier,tp_tensor *out){
 if(!ctx||!matrix||!vector||!out||!valid(matrix->rows,matrix->cols)||
    !valid(vector->rows,vector->cols)||vector->cols!=1||
    matrix->cols!=vector->rows||(tier!=NOF_RAM&&tier!=NOF_VRAM))return -1;
 if(ctx->store.count+1>NB_SLOTS||ctx->integrity.count+1>NB_SLOTS)return -1;
 int16_t m[TP_MAX_ELEMS],v[TP_MAX_ELEMS],result[TP_MAX_ELEMS];
 if(load(ctx,matrix,tier,m)||load(ctx,vector,tier,v))return -1;
 for(size_t i=0;i<matrix->rows;i++){
   int64_t acc=0;
   for(size_t j=0;j<matrix->cols;j++)acc+=(int32_t)m[i*matrix->cols+j]*v[j];
   if(acc>32767||acc< -32768)return -2;
   result[i]=(int16_t)acc;
 }
 return tp_create(ctx,result,matrix->rows,1,tier,out);
}
int tp_read(tp_context *ctx,const tp_tensor *t,int16_t *values,size_t cap){
 if(!ctx||!t||!values||!valid(t->rows,t->cols)||cap<(size_t)t->rows*t->cols)return -1;
 nof_entry e;
 if(nof_query(&ctx->store.meta,t->object,&e))return -1;
 return load(ctx,t,e.tier,values);
}
