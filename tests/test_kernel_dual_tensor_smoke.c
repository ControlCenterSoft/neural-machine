#include <assert.h>
#include <stdio.h>
int nm_dual_tensor_smoke(void);
int main(void){
 assert(nm_dual_tensor_smoke()==0);
 puts("NMOS kernel dual-tensor routine PASS (GPU emulated)");
 return 0;
}
