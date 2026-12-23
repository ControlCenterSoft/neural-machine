#ifndef NOF_BYTES_H
#define NOF_BYTES_H
#include "nof_core.h"
#define NB_SLOTS 8
#define NB_BYTES 4096
typedef struct {
  nof_handle handle;
  size_t size;
  uint8_t ram[NB_BYTES];
  uint8_t vram_emulated[NB_BYTES];
  uint8_t occupied;
} nb_slot;
typedef struct { nof_space meta; nb_slot slots[NB_SLOTS]; size_t count; } nb_store;
int nb_create(nb_store *s,const uint8_t *data,size_t size,nof_handle *out);
int nb_read(const nb_store *s,nof_handle h,nof_tier tier,uint8_t *out,size_t cap);
int nb_move(nb_store *s,nof_handle h,nof_tier destination);
/* Roll back only the most recently created, unpinned object. */
int nb_rollback_last(nb_store *s,nof_handle h);
int nb_update(nb_store *s,nof_handle h,const uint8_t *data,size_t size,nof_handle *updated);
#endif
