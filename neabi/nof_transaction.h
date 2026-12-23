#ifndef NOF_TRANSACTION_H
#define NOF_TRANSACTION_H
#include "nof_integrity.h"
typedef struct {
  nof_handle handle;
  uint8_t bytes[NB_BYTES];
  size_t size;
  nof_tier destination;
  int active;
} nt_pending;
int nt_prepare(const nb_store *s,nt_pending *pending,const uint8_t *bytes,
               size_t size,nof_tier destination);
int nt_commit(nb_store *s,ni_registry *integrity,nt_pending *pending,
              nof_handle *published);
int nt_abort(nt_pending *pending);
#endif
