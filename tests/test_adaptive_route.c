#include "../neabi/adaptive_route.h"
#include <assert.h>
#include <stdio.h>
int main(void) {
  ar_decision d;
  ar_cost c={.cpu_compute_ms=20,.gpu_compute_ms=2,
    .input_transfer_ms=1,.output_transfer_ms=1,
    .cpu_quality=1,.gpu_quality=1,.min_quality=.9};
  assert(ar_select(&c,&d)==0 && d.choice==AR_GPU && d.expected_ms==4);
  c.input_transfer_ms=30;
  assert(ar_select(&c,&d)==0 && d.choice==AR_CPU && d.expected_ms==20);
  c.gpu_quality=.1;
  assert(ar_select(&c,&d)==0 && d.choice==AR_CPU);
  c.cpu_quality=.1;
  assert(ar_select(&c,&d)==-2);
  c.cpu_quality=1;c.gpu_quality=1;c.input_transfer_ms=1;
  c.parallel_benefit_ms=19;
  assert(ar_select(&c,&d)==0 && d.choice==AR_BOTH);
  c.parallel_benefit_ms=-1;
  assert(ar_select(&c,&d)==-1);
  puts("adaptive_route: 6 assertions passed");
  return 0;
}
