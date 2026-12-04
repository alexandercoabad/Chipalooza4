v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_inv18 - generated from the simulation netlist generators (nets connected by labels)} -300 -150 0 0 0.4 0.4 {}
C {devices/iopin.sym} -300 0 0 0 {name=p1 lab=a}
C {devices/iopin.sym} -300 30 0 0 {name=p2 lab=y}
C {devices/iopin.sym} -300 60 0 0 {name=p3 lab=vddd}
C {devices/iopin.sym} -300 90 0 0 {name=p4 lab=vss}
C {sky130_fd_pr/nfet_01v8.sym} 0 0 0 0 {name=nx L=0.25 W=1.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 20 -30 50 -30 {lab=y}
C {devices/lab_pin.sym} 50 -30 0 1 {name=p5 sig_type=std_logic lab=y}
N 20 30 50 30 {lab=vss}
C {devices/lab_pin.sym} 50 30 0 1 {name=p6 sig_type=std_logic lab=vss}
N -20 0 -50 0 {lab=a}
C {devices/lab_pin.sym} -50 0 0 0 {name=p7 sig_type=std_logic lab=a}
N 20 0 50 0 {lab=vss}
C {devices/lab_pin.sym} 50 0 0 1 {name=p8 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_01v8.sym} 0 140 0 0 {name=px L=0.25 W=2.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 20 110 50 110 {lab=vddd}
C {devices/lab_pin.sym} 50 110 0 1 {name=p9 sig_type=std_logic lab=vddd}
N 20 170 50 170 {lab=y}
C {devices/lab_pin.sym} 50 170 0 1 {name=p10 sig_type=std_logic lab=y}
N -20 140 -50 140 {lab=a}
C {devices/lab_pin.sym} -50 140 0 0 {name=p11 sig_type=std_logic lab=a}
N 20 140 50 140 {lab=vddd}
C {devices/lab_pin.sym} 50 140 0 1 {name=p12 sig_type=std_logic lab=vddd}
