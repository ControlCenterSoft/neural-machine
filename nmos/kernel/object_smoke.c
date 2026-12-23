#include "../../neabi/nof_bytes.h"
#include <stdint.h>
/* Static allocation: no hosted allocator or stack-heavy object store. */
static nb_store store;
int nm_object_smoke(void) {
    const uint8_t input[4]={2,4,6,8};
    uint8_t output[4]={0};
    nof_handle object={0};
    if(nb_create(&store,input,4,&object))return -1;
    if(nb_move(&store,object,NOF_VRAM))return -2;
    if(nb_read(&store,object,NOF_VRAM,output,4)!=4)return -3;
    for(unsigned i=0;i<4;i++)if(input[i]!=output[i])return -4;
    if(nb_move(&store,object,NOF_RAM))return -5;
    if(nb_read(&store,object,NOF_RAM,output,4)!=4)return -6;
    for(unsigned i=0;i<4;i++)if(input[i]!=output[i])return -7;
    return 0;
}
