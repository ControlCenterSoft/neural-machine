#ifndef NOF_TRANSFER_H
#define NOF_TRANSFER_H
#include "nof_core.h"
#include <stdint.h>
typedef struct {
  nof_handle object;
  nof_tier source, destination;
  uint64_t fence;
  int active;
} nof_transfer;
/* Initiation only. The caller must actually copy bytes using a device driver. */
int nof_transfer_request(nof_space *space,nof_handle object,
                         nof_tier destination,nof_transfer *transfer);
/* Driver acknowledgement: completion may only be signalled after verified copy. */
int nof_transfer_ack(nof_space *space,nof_transfer *transfer,
                     uint64_t completed_fence,int copy_succeeded);
/* Explicit cancellation; restores original residency metadata. */
int nof_transfer_cancel(nof_space *space,nof_transfer *transfer);
#endif
