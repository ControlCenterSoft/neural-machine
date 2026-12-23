#include "nof_transfer.h"
int nof_transfer_request(nof_space *s,nof_handle h,nof_tier dest,nof_transfer *t){
  if(!s||!t||t->active)return -1;
  nof_entry e;
  if(nof_query(s,h,&e))return -1;
  uint64_t fence=0;
  if(nof_begin_move(s,h,dest,&fence))return -1;
  *t=(nof_transfer){.object=h,.source=e.tier,.destination=dest,
                    .fence=fence,.active=1};
  return 0;
}
int nof_transfer_ack(nof_space *s,nof_transfer *t,uint64_t fence,int ok){
  if(!s||!t||!t->active||fence!=t->fence||!fence)return -1;
  if(nof_finish_move(s,t->object,fence,ok?1:0))return -1;
  t->active=0;
  return 0;
}
int nof_transfer_cancel(nof_space *s,nof_transfer *t){
  if(!s||!t||!t->active)return -1;
  if(nof_finish_move(s,t->object,t->fence,0))return -1;
  t->active=0;
  return 0;
}
