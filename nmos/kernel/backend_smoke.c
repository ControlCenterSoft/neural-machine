#include "../../neabi/device_backend.h"
static tp_context context;
static db_cpu_backend backend;
int nm_backend_smoke(void){
 const int16_t m[4]={1,2,3,4},v[2]={2,3};
 int16_t result[2]={0};
 tp_tensor matrix={0},vector={0},out={0};
 db_ticket ticket={0};db_state state=DB_EMPTY;
 if(tp_create(&context,m,2,2,NOF_RAM,&matrix)||
    tp_create(&context,v,2,1,NOF_RAM,&vector))return -1;
 if(db_cpu_submit(&backend,&context,matrix,vector,&ticket))return -2;
 if(db_cpu_collect(&backend,ticket,&out)==0)return -3;
 if(db_cpu_execute(&backend))return -4;
 if(db_cpu_poll(&backend,ticket,&state)||state!=DB_DONE)return -5;
 if(db_cpu_collect(&backend,ticket,&out))return -6;
 if(tp_read(&context,&out,result,2))return -7;
 return result[0]==8&&result[1]==18?0:-8;
}
