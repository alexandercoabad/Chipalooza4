v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_inv18 - generated from the simulation netlist generators; inverter} -300 -200 0 0 0.5 0.5 {}
C {devices/iopin.sym} -700 0 0 0 {name=p1 lab=a}
C {devices/iopin.sym} -700 30 0 0 {name=p2 lab=y}
C {devices/iopin.sym} -700 60 0 0 {name=p3 lab=vddd}
C {devices/iopin.sym} -700 90 0 0 {name=p4 lab=vss}
C {sky130_fd_pr/pfet_01v8.sym} 0 0 0 0 {name=px L=0.25 W=2.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} 0 200 0 0 {name=nx L=0.25 W=1.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 20 30 20 100 {}
N 20 100 20 170 {}
N 20 100 60 100 {}
C {devices/lab_pin.sym} 60 100 0 1 {name=p5 sig_type=std_logic lab=y}
N 20 0 20 -30 {}
N 20 -30 20 -60 {}
C {devices/lab_pin.sym} 20 -60 0 1 {name=p6 sig_type=std_logic lab=vddd}
N 20 200 20 230 {}
N 20 230 20 260 {}
C {devices/lab_pin.sym} 20 260 0 1 {name=p7 sig_type=std_logic lab=vss}
N -20 0 -20 100 {}
N -20 100 -20 200 {}
N -20 100 -60 100 {}
C {devices/lab_pin.sym} -60 100 0 0 {name=p8 sig_type=std_logic lab=a}
