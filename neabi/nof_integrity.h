#ifndef NOF_INTEGRITY_H
#define NOF_INTEGRITY_H
#include "nof_bytes.h"
typedef struct { nof_handle handle; uint32_t checksum; int valid; } ni_record;
typedef struct { ni_record records[NB_SLOTS]; size_t count; } ni_registry;
/* FNV-1a is a lightweight corruption detector, NOT a cryptographic hash. */
uint32_t ni_checksum(const uint8_t *data,size_t length);
int ni_register(ni_registry *r,const nb_store *s,nof_handle h);
int ni_verify(const ni_registry *r,const nb_store *s,nof_handle h);
int ni_move_checked(ni_registry *r,nb_store *s,nof_handle h,nof_tier destination);
int ni_refresh(ni_registry *r,const nb_store *s,nof_handle old_h,nof_handle new_h);
#endif
