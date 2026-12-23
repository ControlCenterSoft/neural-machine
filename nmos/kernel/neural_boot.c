#include "neural_fixed.h"
#include <stdint.h>
int nm_object_smoke(void);
int nm_graph_smoke(void);
int nm_dataflow_smoke(void);
int nm_tensor_smoke(void);
int nm_placement_smoke(void);
int nm_queue_smoke(void);
int nm_dual_tensor_smoke(void);
int nm_backend_smoke(void);
#define COM1 0x3f8
static inline void outb(uint16_t port,uint8_t v) {
    __asm__ volatile("outb %0,%1"::"a"(v),"Nd"(port));
}
static inline uint8_t inb(uint16_t port) {
    uint8_t v;__asm__ volatile("inb %1,%0":"=a"(v):"Nd"(port));return v;
}
static void serial_init(void) {
    outb(COM1+1,0);outb(COM1+3,0x80);
    outb(COM1,3);outb(COM1+1,0);
    outb(COM1+3,3);outb(COM1+2,0xc7);outb(COM1+4,0x0b);
}
static void emit(const char *s) {
    while(*s) {
        unsigned n=100000;
        while(!(inb(COM1+5)&0x20) && --n){}
        if(!n)return;
        if(*s=='\n')outb(COM1,'\r');
        outb(COM1,(uint8_t)*s++);
    }
}
void kernel_main(uint32_t magic,uint32_t mbi) {
    (void)mbi;
    serial_init();
    if(magic!=0x2BADB002u) {emit("NMOS: BAD BOOT\n");return;}
    emit("NMOS: BOOT OK\n");
    nm_linear2 cpu={2*65536,-65536,0};
    nm_linear2 gpu={65536,65536,0};
    int32_t output=0;
    if(nm_dual_eval(cpu,gpu,65536,2*65536,&output)==0 && output==3*65536)
        emit("NMOS: CPU NEURAL GRAPH PASS (GPU BRANCH EMULATED)\n");
    else emit("NMOS: NEURAL GRAPH FAIL\n");
    if(nm_object_smoke()==0)
        emit("NMOS: NOF BYTE OBJECT PASS (VRAM EMULATED)\n");
    else emit("NMOS: NOF BYTE OBJECT FAIL\n");
    if(nm_graph_smoke()==0)
        emit("NMOS: HCCP DEPENDENCY GRAPH PASS (GPU EMULATED)\n");
    else emit("NMOS: HCCP DEPENDENCY GRAPH FAIL\n");
    if(nm_dataflow_smoke()==0)
        emit("NMOS: NOF HCCP DATAFLOW PASS (GPU EMULATED)\n");
    else emit("NMOS: NOF HCCP DATAFLOW FAIL\n");
    if(nm_tensor_smoke()==0)
        emit("NMOS: NOF TENSOR MATVEC PASS (GPU EMULATED)\n");
    else emit("NMOS: NOF TENSOR MATVEC FAIL\n");
    if(nm_placement_smoke()==0)
        emit("NMOS: HCCP PLACEMENT POLICY PASS (GPU EMULATED)\n");
    else emit("NMOS: HCCP PLACEMENT POLICY FAIL\n");
    if(nm_queue_smoke()==0)
        emit("NMOS: HCCP DUAL LANE QUEUE PASS (GPU EMULATED)\n");
    else emit("NMOS: HCCP DUAL LANE QUEUE FAIL\n");
    if(nm_dual_tensor_smoke()==0)
        emit("NMOS: HCCP NOF DUAL TENSOR PASS (GPU EMULATED)\n");
    else emit("NMOS: HCCP NOF DUAL TENSOR FAIL\n");
    if(nm_backend_smoke()==0)
        emit("NMOS: CPU DEVICE BACKEND PASS\n");
    else emit("NMOS: CPU DEVICE BACKEND FAIL\n");
}
