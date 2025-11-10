from m5.objects import *
import m5

system = System()
system.clk_domain = SrcClockDomain(clock='1GHz', voltage_domain=VoltageDomain())
system.mem_mode = 'timing'
system.mem_ranges = [AddrRange('512MB')]

system.cpu = TimingSimpleCPU()
system.membus = SystemXBar()

class TempSensor(BasicPioDevice):
    type = 'TempSensor'
    cxx_header = "dev/sensor.hh"
    def __init__(self):
        super().__init__()
        self.temperature = 25

    def read(self, addr):
        self.temperature += 1
        return self.temperature

system.sensor = TempSensor()
system.sensor.pio_addr = 0x10000000
system.sensor.pio_size = 0x100

system.cpu.icache_port = system.membus.cpu_side_ports
system.cpu.dcache_port = system.membus.cpu_side_ports
system.system_port = system.membus.cpu_side_ports

system.mem_ctrl = MemCtrl()
system.mem_ctrl.dram = DDR3_1600_8x8()
system.mem_ctrl.dram.range = system.mem_ranges[0]
system.mem_ctrl.port = system.membus.mem_side_ports

binary = "program/sensor_test"
system.cpu.workload = SEWorkload.init_compatible(binary)
system.cpu.createThreads()

root = Root(full_system=False, system=system)
m5.instantiate()
print("Running temperature sensor simulation...")
exit_event = m5.simulate()
print("Simulation exited @ tick {} because {}".format(m5.curTick(), exit_event.getCause()))
