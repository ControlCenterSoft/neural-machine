#include "dual_train.h"
#include <math.h>
static float sigmoidf_stable(float z) {
    if(z>=0.0f) {float e=expf(-z); return 1.0f/(1.0f+e);}
    float e=expf(z); return e/(1.0f+e);
}
float dt_predict(const dt_cell *c, float x) {
    if(!c) return NAN;
    float a=sigmoidf_stable(c->gate);
    return a*tanhf(c->wc*x+c->bc)+(1.0f-a)*tanhf(c->wg*x+c->bg)+c->out_bias;
}
int dt_train_step(dt_cell *c, const float *x, const float *y,
                  size_t n, float lr, dt_step *result) {
    if(!c || !x || !y || !result || n==0 || n>100000 || !isfinite(lr) ||
       lr<=0 || lr>1) return -1;
    float grad[6]={0}, loss=0;
    const float a=sigmoidf_stable(c->gate);
    for(size_t i=0;i<n;i++) {
        if(!isfinite(x[i]) || !isfinite(y[i])) return -2;
        float zc=tanhf(c->wc*x[i]+c->bc), zg=tanhf(c->wg*x[i]+c->bg);
        float prediction=a*zc+(1-a)*zg+c->out_bias;
        float e=prediction-y[i], delta=2*e/(float)n;
        loss+=e*e/(float)n;
        grad[0]+=delta*a*(1-zc*zc)*x[i];
        grad[1]+=delta*a*(1-zc*zc);
        grad[2]+=delta*(1-a)*(1-zg*zg)*x[i];
        grad[3]+=delta*(1-a)*(1-zg*zg);
        grad[4]+=delta*(zc-zg)*a*(1-a);
        grad[5]+=delta;
    }
    float norm=0; for(size_t j=0;j<6;j++) norm+=grad[j]*grad[j];
    if(!isfinite(loss) || !isfinite(norm)) return -3;
    float *params[6]={&c->wc,&c->bc,&c->wg,&c->bg,&c->gate,&c->out_bias};
    for(size_t j=0;j<6;j++) {
        float updated=*params[j]-lr*grad[j];
        if(!isfinite(updated)) return -3;
    }
    for(size_t j=0;j<6;j++) *params[j]-=lr*grad[j];
    result->loss=loss; result->grad_norm=sqrtf(norm);
    return 0;
}
