#include "../neabi/neural_exec.h"
#include <assert.h>
#include <math.h>
#include <stdio.h>
int main(void) {
    nex_node nodes[5]={0};
    nodes[0].id=1; nodes[0].kind=NEX_INPUT;
    nodes[1].id=2; nodes[1].kind=NEX_LINEAR; nodes[1].input_a=1; nodes[1].rows=1; nodes[1].cols=2;
    nodes[1].weights[0]=2; nodes[1].weights[1]=-1; nodes[1].bias[0]=0.5f;
    nodes[2].id=3; nodes[2].kind=NEX_TANH; nodes[2].input_a=2;
    nodes[3].id=4; nodes[3].kind=NEX_LINEAR; nodes[3].input_a=1; nodes[3].rows=1; nodes[3].cols=2;
    nodes[3].weights[0]=1; nodes[3].weights[1]=1;
    nodes[4].id=5; nodes[4].kind=NEX_ADD; nodes[4].input_a=3; nodes[4].input_b=4;
    float input[]={1,2}; nex_result out={0};
    assert(nex_run(nodes,5,input,2,&out)==0);
    assert(out.count==5 && out.values[4].width==1);
    assert(fabsf(out.values[4].values[0]-(tanhf(.5f)+3.0f))<1e-6f);
    nodes[4].input_b=99;
    assert(nex_run(nodes,5,input,2,&out)==-3);
    nodes[4].input_b=4; nodes[4].id=3;
    assert(nex_run(nodes,5,input,2,&out)==-2);
    puts("neural_exec: 3 checks passed");
    return 0;
}
