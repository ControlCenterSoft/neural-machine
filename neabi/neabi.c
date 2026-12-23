#include "neabi.h"
#include <string.h>
#include <limits.h>
int ne_memory_handoff(ne_memory *obj, ne_device from, ne_device to, uint32_t expected_version) {
    if (!obj || obj->owner != from || obj->version != expected_version ||
        (to != NE_CPU && to != NE_GPU) || obj->version == UINT32_MAX) return -1;
    obj->owner = to; obj->version++; return 0;
}
int ne_schedule(const ne_node *nodes, size_t count, uint32_t transfer_ticks, ne_plan *out) {
    if (!out || (count && !nodes) || count > NE_MAX_NODES) return -1;
    memset(out, 0, sizeof(*out));
    unsigned char done[NE_MAX_NODES] = {0};
    uint64_t free_at[2] = {0,0};
    for (size_t i=0;i<count;i++) {
        if (!nodes[i].id || !nodes[i].allowed || (nodes[i].allowed & ~3) || nodes[i].ndeps>NE_MAX_DEPS) return -2;
        for (size_t j=0;j<i;j++) if (nodes[j].id==nodes[i].id) return -2;
        for (size_t j=0;j<nodes[i].ndeps;j++) {
            if (nodes[i].deps[j]==nodes[i].id) return -2;
            size_t k=0; for (;k<count;k++) if (nodes[k].id==nodes[i].deps[j]) break;
            if (k==count) return -2;
        }
    }
    for (size_t n=0;n<count;n++) {
        size_t best=NE_MAX_NODES; ne_device dev=NE_CPU;
        uint64_t best_start=0, best_finish=UINT64_MAX;
        for (size_t i=0;i<count;i++) if (!done[i]) {
            int ready=1;
            for (size_t j=0;j<nodes[i].ndeps;j++) {
                int found=0;
                for (size_t k=0;k<out->count;k++) if (out->events[k].id==nodes[i].deps[j]) { found=1; break; }
                if (!found) { ready=0; break; }
            }
            if (!ready) continue;
            for (int d=1;d<=2;d++) if (nodes[i].allowed & d) {
                uint64_t start=free_at[d-1];
                for (size_t j=0;j<nodes[i].ndeps;j++) for (size_t k=0;k<out->count;k++) {
                    const ne_event *e=&out->events[k];
                    if (e->id==nodes[i].deps[j]) {
                        uint64_t edge=e->finish+(e->device!=(ne_device)d ? transfer_ticks : 0);
                        if (edge>start) start=edge;
                    }
                }
                uint64_t cost=d==NE_CPU ? nodes[i].cpu_cost : nodes[i].gpu_cost;
                if (start>UINT64_MAX-cost) return -3;
                uint64_t finish=start+cost;
                if (finish<best_finish || (finish==best_finish && (best==NE_MAX_NODES || nodes[i].id<nodes[best].id))) {
                    best=i; dev=(ne_device)d; best_start=start; best_finish=finish;
                }
            }
        }
        if (best==NE_MAX_NODES) return -4;
        done[best]=1;
        out->events[out->count++]=(ne_event){nodes[best].id,dev,best_start,best_finish};
        free_at[dev-1]=best_finish;
        if (best_finish>out->makespan) out->makespan=best_finish;
    }
    return 0;
}
