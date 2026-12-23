#ifndef DUAL_TRAIN_H
#define DUAL_TRAIN_H
#include <stddef.h>
/* Trainable two-branch scalar cell. Both branches currently run on CPU.
   The same math is intended for future NMOS CPU/GPU backends. */
typedef struct {
    float wc, bc, wg, bg, gate, out_bias;
} dt_cell;
typedef struct { float loss, grad_norm; } dt_step;
float dt_predict(const dt_cell *cell, float x);
int dt_train_step(dt_cell *cell, const float *x, const float *y,
                  size_t count, float lr, dt_step *result);
#endif
