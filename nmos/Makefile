CC ?= gcc
LD ?= ld
CFLAGS = -m32 -std=c11 -O2 -Wall -Wextra -Werror -ffreestanding -fno-stack-protector -fno-pic -fno-pie
LDFLAGS = -m elf_i386 -T kernel/linker.ld
.PHONY: all clean inspect
all: build/nmos.elf
build:
	mkdir -p build
build/boot.o: kernel/boot.S | build
	$(CC) -m32 -c $< -o $@
build/main.o: kernel/main.c | build
	$(CC) $(CFLAGS) -c $< -o $@
build/nmos.elf: build/boot.o build/main.o kernel/linker.ld
	$(LD) $(LDFLAGS) -o $@ build/boot.o build/main.o
inspect: all
	file build/nmos.elf
	readelf -h build/nmos.elf
clean:
	rm -rf build
