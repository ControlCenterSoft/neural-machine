#include "tensor_dual_period.h"
static const hc9_node nodes[3]={
 {1,{0},0,HC9_CPU,1,100,2},
 {2,{0},0,HC9_GPU,100,1,2},
 {3,{1,2},2,HC9_CPU,1,100,2}
};
static const hc9_plan plan={
 .events={{1,HC9_CPU,0,1},{2,HC9_GPU,0,1},{3,HC9_CPU,1,2}},
 .count=3,.makespan=2
};
int td_init(td_period *p){
 if(!p)return -1;
 volatile uint8_t *raw=(volatile uint8_t *)p;
 for(size_t i=0;i<sizeof(*p);i++)raw[i]=0;
 return pq_init(&p->queue,nodes,&plan);
}
int td_run(td_period *p,int16_t *result){
 if(!p||!result)return -1;
 const int16_t ma[4]={1,2,3,4},mb[4]={2,0,0,3},v[2]={2,3};
 tp_tensor a={0},b={0},vector={0};
 pq_ticket cpu={0},gpu={0},join={0};
 int16_t av[2]={0},bv[2]={0},combined[2]={0};
 if(tp_create(&p->tensors,ma,2,2,NOF_RAM,&a)||
    tp_create(&p->tensors,mb,2,2,NOF_VRAM,&b)||
    tp_create(&p->tensors,v,2,1,NOF_RAM,&vector))return -2;
 if(pq_submit(&p->queue,1,&cpu)||pq_submit(&p->queue,2,&gpu))return -3;
 if(pq_submit(&p->queue,3,&join)==0)return -4;
 if(tp_matvec(&p->tensors,&a,&vector,NOF_RAM,&p->cpu_result))return -5;
 p->cpu_published=1;
 if(pq_complete(&p->queue,&cpu,1))return -6;
 if(pq_submit(&p->queue,3,&join)==0)return -7;
 if(tp_matvec(&p->tensors,&b,&vector,NOF_VRAM,&p->gpu_result))return -8;
 p->gpu_published=1;
 if(pq_complete(&p->queue,&gpu,1))return -9;
 if(!p->cpu_published||!p->gpu_published)return -10;
 if(pq_submit(&p->queue,3,&join))return -11;
 if(tp_read(&p->tensors,&p->cpu_result,av,2)||
    tp_read(&p->tensors,&p->gpu_result,bv,2))return -12;
 for(size_t i=0;i<2;i++)combined[i]=(int16_t)(av[i]+bv[i]);
 if(tp_create(&p->tensors,combined,2,1,NOF_RAM,&p->joined))return -13;
 if(pq_complete(&p->queue,&join,1))return -14;
 if(tp_read(&p->tensors,&p->joined,result,2))return -15;
 return pq_done(&p->queue)==3&&result[0]==12&&result[1]==27?0:-16;
}
