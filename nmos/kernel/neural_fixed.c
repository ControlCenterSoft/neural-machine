#include "neural_fixed.h"
#include <limits.h>
static int checked(int64_t v,int32_t *out) {
    if(!out || v>INT32_MAX || v<INT32_MIN)return -1;
    *out=(int32_t)v;return 0;
}
int nm_linear_eval(nm_linear2 l,int32_t x0,int32_t x1,int32_t *out) {
    int64_t p0=((int64_t)l.w0*x0)/65536;
    int64_t p1=((int64_t)l.w1*x1)/65536;
    return checked(p0+p1+l.bias,out);
}
int nm_dual_eval(nm_linear2 cpu,nm_linear2 gpu,int32_t x0,int32_t x1,int32_t *out) {
    int32_t a,b;
    if(nm_linear_eval(cpu,x0,x1,&a) || nm_linear_eval(gpu,x0,x1,&b))return -1;
    return checked((int64_t)a+b,out);
}
