# gem5 RISC-V Temperature Sensor Simulation

This repository contains a bare-metal RISC-V microprocessor design simulated in gem5. 
It includes configuration scripts, assembly code, and execution scripts.

## Build Instructions
```bash
cd program
make
```

## Run Simulations
```bash
bash scripts/run_baseline.sh
bash scripts/run_lowpower.sh
```

## Folder Structure
- `configs/`: gem5 system configuration
- `program/`: RISC-V assembly and Makefile
- `scripts/`: bash scripts to execute simulations
- `results/`: simulation outputs
