#include <assert.h>
#include <stdio.h>
int nm_graph_smoke(void);
int main(void){
  assert(nm_graph_smoke()==0);
  puts("NMOS kernel HCCP graph smoke: PASS");
  return 0;
}
