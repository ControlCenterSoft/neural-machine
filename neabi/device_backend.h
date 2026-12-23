#ifndef DEVICE_BACKEND_H
#define DEVICE_BACKEND_H
#include "tensor_period.h"
typedef enum { DB_EMPTY=0,DB_SUBMITTED=1,DB_DONE=2,DB_FAILED=3 } db_state;
typedef struct { uint64_t serial; db_state state; int status; } db_ticket;
typedef struct {
 tp_context *ctx;
 tp_tensor matrix,vector,output;
 uint64_t next_serial;
 db_ticket ticket;
 uint8_t has_output;
} db_cpu_backend;
int db_cpu_submit(db_cpu_backend *b,tp_context *ctx,tp_tensor matrix,tp_tensor vector,db_ticket *ticket);
int db_cpu_execute(db_cpu_backend *b);
int db_cpu_poll(const db_cpu_backend *b,db_ticket ticket,db_state *state);
int db_cpu_collect(db_cpu_backend *b,db_ticket ticket,tp_tensor *out);
#endif
