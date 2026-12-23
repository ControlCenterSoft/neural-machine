#ifndef TENSOR_PERIOD_H
#define TENSOR_PERIOD_H
#include "nof_transaction.h"
#define TP_MAX_ELEMS 256
typedef struct { uint16_t rows,cols; nof_handle object; } tp_tensor;
typedef struct { nb_store store; ni_registry integrity; size_t transfers; } tp_context;
int tp_create(tp_context *ctx,const int16_t *values,uint16_t rows,uint16_t cols,nof_tier tier,tp_tensor *out);
int tp_matvec(tp_context *ctx,const tp_tensor *matrix,const tp_tensor *vector,nof_tier compute_tier,tp_tensor *out);
int tp_read(tp_context *ctx,const tp_tensor *tensor,int16_t *values,size_t capacity);
#endif
