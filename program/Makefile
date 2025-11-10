CC = riscv64-unknown-elf-gcc
CFLAGS = -O2 -static
TARGET = sensor_test

all:
	$(CC) $(CFLAGS) sensor_test.S -o $(TARGET)

clean:
	rm -f $(TARGET) *.o
