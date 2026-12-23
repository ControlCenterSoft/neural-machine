#ifndef NMOS_NEURAL_FIXED_H
#define NMOS_NEURAL_FIXED_H
#include <stdint.h>
/* Q16.16 fixed-point inference; avoids libc/libm in the freestanding kernel. */
typedef struct { int32_t w0,w1,bias; } nm_linear2;
int nm_linear_eval(nm_linear2 layer,int32_t x0,int32_t x1,int32_t *result);
int nm_dual_eval(nm_linear2 cpu,nm_linear2 gpu,int32_t x0,int32_t x1,int32_t *result);
#endif
