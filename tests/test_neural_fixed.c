#include "../nmos/kernel/neural_fixed.h"
#include <assert.h>
#include <stdint.h>
#include <stdio.h>
int main(void) {
    nm_linear2 cpu={2*65536,-65536,0};
    nm_linear2 gpu={65536,65536,0};
    int32_t result=0;
    assert(nm_dual_eval(cpu,gpu,65536,2*65536,&result)==0);
    assert(result==3*65536);
    nm_linear2 overflow={INT32_MAX,INT32_MAX,INT32_MAX};
    assert(nm_linear_eval(overflow,INT32_MAX,INT32_MAX,&result)==-1);
    assert(nm_linear_eval(cpu,65536,65536,0)==-1);
    puts("NMOS fixed-point inference tests passed");
    return 0;
}
