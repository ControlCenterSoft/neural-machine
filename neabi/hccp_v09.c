#include "hccp_v09.h"
#include <limits.h>
#include <string.h>
static int add_u64(uint64_t a, uint64_t b, uint64_t *out) {
  if (UINT64_MAX-a < b) return -1;
  *out=a+b;return 0;
}
static int transfer(uint64_t bytes, hc9_costs c, uint64_t *ticks) {
  if (!c.bytes_per_tick) return -1;
  uint64_t blocks=bytes/c.bytes_per_tick + (bytes%c.bytes_per_tick!=0);
  return add_u64(c.transfer_setup_ticks,blocks,ticks);
}
int hc9_schedule(const hc9_node *nodes, size_t count, hc9_costs c, hc9_plan *out) {
  if (!out || (count && !nodes) || count>HC9_MAX_NODES || !c.bytes_per_tick) return -1;
  hc9_plan p={0};
  uint8_t done[HC9_MAX_NODES]={0};
  uint64_t free_at[2]={0,0};
  for(size_t i=0;i<count;i++) {
    const hc9_node *n=&nodes[i];
    if (!n->id || !n->allowed || (n->allowed & ~3u) || n->ndeps>HC9_MAX_DEPS) return -2;
    for(size_t j=0;j<i;j++) if(n->id==nodes[j].id) return -2;
    for(size_t j=0;j<n->ndeps;j++) {
      if(n->deps[j]==n->id) return -2;
      for(size_t k=0;k<j;k++) if(n->deps[k]==n->deps[j]) return -2;
      size_t k=0;for(;k<count;k++) if(nodes[k].id==n->deps[j]) break;
      if(k==count) return -2;
    }
  }
  for(size_t step=0;step<count;step++) {
    size_t chosen=count;
    hc9_device selected=HC9_CPU;
    uint64_t best_start=0,best_finish=UINT64_MAX;
    for(size_t i=0;i<count;i++) if(!done[i]) {
      const hc9_node *n=&nodes[i];
      int ready=1;
      for(size_t j=0;j<n->ndeps;j++) {
        size_t k=0;for(;k<p.count;k++) if(p.events[k].id==n->deps[j]) break;
        if(k==p.count) {ready=0;break;}
      }
      if(!ready) continue;
      for(unsigned d=1;d<=2;d++) if(n->allowed & d) {
        uint64_t start=free_at[d-1];
        int valid=1;
        for(size_t j=0;j<n->ndeps;j++) {
          const hc9_event *dep=0;
          for(size_t k=0;k<p.count;k++) if(p.events[k].id==n->deps[j]) {dep=&p.events[k];break;}
          uint64_t edge=dep->finish;
          if(dep->device!=(hc9_device)d) {
            uint64_t t=0;
            size_t src=0;for(;src<count;src++) if(nodes[src].id==dep->id) break;
            if(transfer(nodes[src].output_bytes,c,&t) || add_u64(edge,t,&edge)) {valid=0;break;}
          }
          if(edge>start) start=edge;
        }
        if(!valid) continue;
        uint64_t cost=d==HC9_CPU?n->cpu_ticks:n->gpu_ticks;
        if(d==HC9_GPU && add_u64(cost,c.gpu_launch_ticks,&cost)) continue;
        uint64_t finish=0;
        if(add_u64(start,cost,&finish)) continue;
        if(chosen==count || finish<best_finish ||
           (finish==best_finish && n->id<nodes[chosen].id)) {
          chosen=i;selected=(hc9_device)d;best_start=start;best_finish=finish;
        }
      }
    }
    if(chosen==count) return -4;
    done[chosen]=1;
    p.events[p.count++]=(hc9_event){nodes[chosen].id,selected,best_start,best_finish};
    free_at[selected-1]=best_finish;
    if(best_finish>p.makespan)p.makespan=best_finish;
  }
  *out=p;return 0;
}
