#include "neural_exec.h"
#include <math.h>
#include <string.h>
static const nex_value *lookup(const nex_result *r, uint32_t id) {
    for (size_t i=0;i<r->count;i++) if(r->values[i].id==id) return &r->values[i];
    return NULL;
}
int nex_run(const nex_node *nodes, size_t count, const float *input, size_t input_width, nex_result *out) {
    if (!out || !nodes || !input || !input_width || input_width>NEX_WIDTH || count>NEX_MAX) return -1;
    nex_result temp={0};
    for(size_t i=0;i<count;i++) {
        const nex_node *n=&nodes[i];
        if(!n->id || lookup(&temp,n->id)) return -2;
        nex_value *dst=&temp.values[temp.count];
        dst->id=n->id;
        const nex_value *a=lookup(&temp,n->input_a);
        const nex_value *b=lookup(&temp,n->input_b);
        if(n->kind==NEX_INPUT) {
            if(n->rows || n->cols || n->input_a || n->input_b) return -3;
            dst->width=input_width;
            memcpy(dst->values,input,input_width*sizeof(float));
        } else if(n->kind==NEX_LINEAR) {
            if(!a || n->input_b || n->rows==0 || n->rows>NEX_WIDTH || n->cols!=a->width) return -3;
            dst->width=n->rows;
            for(size_t r=0;r<n->rows;r++) {
                float sum=n->bias[r];
                for(size_t c=0;c<n->cols;c++) sum+=n->weights[r*NEX_WIDTH+c]*a->values[c];
                dst->values[r]=sum;
            }
        } else if(n->kind==NEX_TANH) {
            if(!a || n->input_b) return -3;
            dst->width=a->width;
            for(size_t j=0;j<a->width;j++) dst->values[j]=tanhf(a->values[j]);
        } else if(n->kind==NEX_ADD) {
            if(!a || !b || a->width!=b->width) return -3;
            dst->width=a->width;
            for(size_t j=0;j<a->width;j++) dst->values[j]=a->values[j]+b->values[j];
        } else return -3;
        temp.count++;
    }
    *out=temp;
    return 0;
}
