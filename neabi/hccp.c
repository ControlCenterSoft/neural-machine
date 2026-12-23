#include "hccp.h"
#include <limits.h>
#include <string.h>
int hccp_handoff(hccp_buffer *b, hccp_device expected, hccp_device next, uint32_t version) {
  if (!b || b->owner!=expected || b->version!=version ||
      (next!=HCCP_CPU && next!=HCCP_GPU) || version==UINT32_MAX) return -1;
  b->owner=next; b->version++; return 0;
}
int hccp_merge(float c, float g, float w, float *result) {
  if (!result || !(w>=0.0f && w<=1.0f)) return -1;
  *result=w*c+(1.0f-w)*g; return 0;
}
int hccp_plan(const hccp_task *tasks, size_t count, hccp_period *out) {
  if (!out || (count && !tasks) || count>HCCP_MAX) return -1;
  hccp_period p={0};
  uint64_t free_at[2]={0,0};
  unsigned char done[HCCP_MAX]={0};
  for(size_t i=0;i<count;i++) {
    if (!tasks[i].id || (tasks[i].device!=HCCP_CPU && tasks[i].device!=HCCP_GPU) ||
        tasks[i].depends_on==tasks[i].id) return -2;
    for(size_t j=0;j<i;j++) if(tasks[i].id==tasks[j].id) return -2;
    if(tasks[i].depends_on) {
      size_t k=0;
      for(;k<count;k++) if(tasks[k].id==tasks[i].depends_on) break;
      if(k==count) return -2;
    }
  }
  for(size_t n=0;n<count;n++) {
    size_t chosen=count;
    uint64_t best_start=0, best_finish=UINT64_MAX;
    for(size_t i=0;i<count;i++) if(!done[i]) {
      const hccp_task *t=&tasks[i];
      uint64_t ready=0;
      if(t->depends_on) {
        size_t k=0;
        for(;k<p.count;k++) if(p.events[k].id==t->depends_on) break;
        if(k==p.count) continue;
        hccp_event *dep=&p.events[k];
        ready=dep->finish;
        if(dep->device!=t->device) {
          if(UINT64_MAX-ready<t->transfer_ticks) return -3;
          ready+=t->transfer_ticks;
        }
      }
      uint64_t start=ready>free_at[t->device-1]?ready:free_at[t->device-1];
      if(UINT64_MAX-start<t->cost_ticks) return -3;
      uint64_t finish=start+t->cost_ticks;
      if(finish<best_finish || (finish==best_finish && (chosen==count || t->id<tasks[chosen].id))) {
        chosen=i;best_start=start;best_finish=finish;
      }
    }
    if(chosen==count) return -4;
    const hccp_task *t=&tasks[chosen];
    p.events[p.count++]=(hccp_event){t->id,t->device,best_start,best_finish};
    done[chosen]=1;free_at[t->device-1]=best_finish;
    if(best_finish>p.period_ticks)p.period_ticks=best_finish;
  }
  *out=p;return 0;
}
