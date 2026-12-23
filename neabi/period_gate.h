#ifndef PERIOD_GATE_H
#define PERIOD_GATE_H
#include "nof_transfer.h"
#include "hccp_v09.h"
typedef enum { PG_WAIT=0, PG_READY=1, PG_RUNNING=2, PG_DONE=3 } pg_state;
typedef struct {
  uint32_t id;
  hc9_device device;
  nof_handle inputs[HC9_MAX_DEPS];
  uint8_t input_count;
  pg_state state;
  uint64_t completion_token;
} pg_task;
typedef struct {
  pg_task tasks[HC9_MAX_NODES];
  size_t count;
  uint64_t next_token;
} pg_period;
int pg_add(pg_period *p,uint32_t id,hc9_device device,
           const nof_handle *inputs,size_t count);
int pg_ready(pg_period *p,nof_space *s,uint32_t id);
int pg_start(pg_period *p,nof_space *s,uint32_t id,uint64_t *token);
int pg_finish(pg_period *p,nof_space *s,uint32_t id,uint64_t token);
#endif
