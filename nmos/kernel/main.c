#include <stdint.h>
#define COM1 0x3f8
static inline void outb(uint16_t port, uint8_t value) {
    __asm__ volatile("outb %0,%1" :: "a"(value), "Nd"(port));
}
static inline uint8_t inb(uint16_t port) {
    uint8_t value;
    __asm__ volatile("inb %1,%0" : "=a"(value) : "Nd"(port));
    return value;
}
static void serial_init(void) {
    outb(COM1+1, 0); outb(COM1+3, 0x80);
    outb(COM1+0, 3); outb(COM1+1, 0);
    outb(COM1+3, 3); outb(COM1+2, 0xc7);
    outb(COM1+4, 0x0b);
}
static void putc_serial(char c) {
    unsigned timeout = 100000;
    while (!(inb(COM1+5)&0x20) && --timeout) {}
    if (timeout) outb(COM1, (uint8_t)c);
}
static void puts_serial(const char *s) {
    while (*s) { if (*s=='\n') putc_serial('\r'); putc_serial(*s++); }
}
void kernel_main(uint32_t magic, uint32_t mbi) {
    (void)mbi;
    serial_init();
    if (magic != 0x2BADB002u) {
        puts_serial("NMOS: invalid multiboot magic\n");
        return;
    }
    puts_serial("NMOS v0.2: multiboot entry OK; serial OK\n");
    puts_serial("NMOS: 32-bit bootstrap only; no scheduler/GPU/network yet\n");
}
