#include <assert.h>
#include <stdio.h>
int nm_dataflow_smoke(void);
int main(void){
  assert(nm_dataflow_smoke()==0);
  puts("NMOS kernel dataflow routine: PASS (GPU emulated)");
  return 0;
}
