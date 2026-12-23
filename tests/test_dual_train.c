#include "../neabi/dual_train.h"
#include <assert.h>
#include <math.h>
#include <stdio.h>
static float loss(const dt_cell *c,const float *x,const float *y,size_t n) {
    float s=0;for(size_t i=0;i<n;i++){float e=dt_predict(c,x[i])-y[i];s+=e*e;}
    return s/n;
}
int main(void) {
    float x[32],y[32];
    for(int i=0;i<32;i++){x[i]=(i-16)/16.0f;y[i]=tanhf(.8f*x[i]-.2f);}
    dt_cell c={.wc=.15f,.bc=.1f,.wg=-.2f,.bg=.05f,.gate=.2f,.out_bias=0};
    float initial=loss(&c,x,y,32);
    dt_step s;
    assert(dt_train_step(&c,x,y,32,0,&s)==-1);
    assert(dt_train_step(&c,x,y,32,.08f,&s)==0);
    assert(isfinite(s.grad_norm) && s.grad_norm>0);
    for(int i=0;i<299;i++) assert(dt_train_step(&c,x,y,32,.08f,&s)==0);
    float final=loss(&c,x,y,32);
    assert(final<initial*.1f);
    printf("dual_train passed: initial=%.6f final=%.6f\n",initial,final);
    return 0;
}
