#include "incremental_exec.h"
#include <math.h>
#include <string.h>
static const nex_node *node_by_id(const nex_node *n,size_t count,uint32_t id) {
  for(size_t i=0;i<count;i++)if(n[i].id==id)return &n[i];
  return 0;
}
static const nex_value *value_by_id(const nex_result *r,uint32_t id) {
  for(size_t i=0;i<r->count;i++)if(r->values[i].id==id)return &r->values[i];
  return 0;
}
static int declared(const hc9_node *s,size_t count,uint32_t id,uint32_t dep) {
  for(size_t i=0;i<count;i++)if(s[i].id==id) {
    for(size_t j=0;j<s[i].ndeps;j++)if(s[i].deps[j]==dep)return 1;
    return 0;
  }
  return 0;
}
int ie_run(const nex_node *nodes,const hc9_node *schedule,size_t count,
           hc9_costs costs,const float *input,size_t width,ie_result *out) {
  if(!nodes || !schedule || !input || !out || !count || count>NEX_MAX ||
     width==0 || width>NEX_WIDTH)return -1;
  hc9_plan plan={0};
  if(hc9_schedule(schedule,count,costs,&plan))return -2;
  ie_result tmp={0};
  for(size_t step=0;step<plan.count;step++) {
    const nex_node *n=node_by_id(nodes,count,plan.events[step].id);
    if(!n)return -3;
    for(size_t j=0;j<step;j++)if(tmp.result.values[j].id==n->id)return -3;
    nex_value *dst=&tmp.result.values[tmp.result.count];
    dst->id=n->id;
    const nex_value *a=n->input_a?value_by_id(&tmp.result,n->input_a):0;
    const nex_value *b=n->input_b?value_by_id(&tmp.result,n->input_b):0;
    if(n->input_a && (!a || !declared(schedule,count,n->id,n->input_a)))return -4;
    if(n->input_b && (!b || !declared(schedule,count,n->id,n->input_b)))return -4;
    if(n->kind==NEX_INPUT) {
      if(n->input_a || n->input_b || n->rows || n->cols)return -5;
      dst->width=width;
      memcpy(dst->values,input,width*sizeof(float));
    } else if(n->kind==NEX_LINEAR) {
      if(!a || n->input_b || !n->rows || n->rows>NEX_WIDTH || n->cols!=a->width)return -5;
      dst->width=n->rows;
      for(size_t r=0;r<n->rows;r++) {
        float sum=n->bias[r];
        for(size_t c=0;c<n->cols;c++)sum+=n->weights[r*NEX_WIDTH+c]*a->values[c];
        dst->values[r]=sum;
      }
    } else if(n->kind==NEX_TANH) {
      if(!a || n->input_b)return -5;
      dst->width=a->width;
      for(size_t j=0;j<a->width;j++)dst->values[j]=tanhf(a->values[j]);
    } else if(n->kind==NEX_ADD) {
      if(!a || !b || a->width!=b->width)return -5;
      dst->width=a->width;
      for(size_t j=0;j<a->width;j++)dst->values[j]=a->values[j]+b->values[j];
    } else return -5;
    for(size_t j=0;j<dst->width;j++)if(!isfinite(dst->values[j]))return -6;
    tmp.execution_count[step]=1;
    tmp.operations++;
    tmp.result.count++;
  }
  *out=tmp;return 0;
}
