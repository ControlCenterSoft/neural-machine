#include "adaptive_route.h"
#include <math.h>
static int valid(double x) { return isfinite(x) && x>=0.0; }
int ar_select(const ar_cost *c, ar_decision *out) {
  if(!c || !out || !valid(c->cpu_compute_ms) || !valid(c->gpu_compute_ms) ||
     !valid(c->input_transfer_ms) || !valid(c->output_transfer_ms) ||
     !valid(c->gpu_queue_ms) || !valid(c->cpu_queue_ms) || !valid(c->sync_ms) ||
     !valid(c->parallel_benefit_ms) || !valid(c->cpu_quality) ||
     !valid(c->gpu_quality) || !valid(c->min_quality) ||
     c->cpu_quality>1 || c->gpu_quality>1 || c->min_quality>1) return -1;
  double cpu=c->cpu_queue_ms+c->cpu_compute_ms;
  double gpu=c->gpu_queue_ms+c->input_transfer_ms+c->gpu_compute_ms+
             c->output_transfer_ms+c->sync_ms;
  /* BOTH assumes independent branches, transfers and a final join. */
  double both=fmax(cpu,c->gpu_queue_ms+c->input_transfer_ms+c->gpu_compute_ms+
                   c->output_transfer_ms)+c->sync_ms;
  both=fmax(0.0,both-c->parallel_benefit_ms);
  double best=INFINITY; ar_device choice=AR_CPU;
  if(c->cpu_quality>=c->min_quality) {best=cpu;choice=AR_CPU;}
  if(c->gpu_quality>=c->min_quality && gpu<best) {best=gpu;choice=AR_GPU;}
  /* Combined quality cannot be inferred from individual scores. Require both
     branches to meet the threshold until a measured fusion model exists. */
  if(c->cpu_quality>=c->min_quality && c->gpu_quality>=c->min_quality &&
     both<best) {best=both;choice=AR_BOTH;}
  if(!isfinite(best)) return -2;
  out->choice=choice;out->expected_ms=best;return 0;
}
