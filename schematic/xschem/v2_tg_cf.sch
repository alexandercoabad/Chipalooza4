v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_tg_cf - generated from the simulation netlist generators; transmission gate, parallel unit devices on shared buses} -300 -200 0 0 0.5 0.5 {}
C {devices/iopin.sym} -700 0 0 0 {name=p1 lab=a}
C {devices/iopin.sym} -700 30 0 0 {name=p2 lab=b}
C {devices/iopin.sym} -700 60 0 0 {name=p3 lab=en}
C {devices/iopin.sym} -700 90 0 0 {name=p4 lab=enb}
C {devices/iopin.sym} -700 120 0 0 {name=p5 lab=vdda}
C {devices/iopin.sym} -700 150 0 0 {name=p6 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 0 0 0 {name=xp_0 L=0.5 W=6.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N -20 0 -20 70 {}
N -20 70 -50 70 {}
C {devices/lab_pin.sym} -50 70 0 0 {name=p7 sig_type=std_logic lab=enb}
N 50 -70 90 -70 {}
C {devices/lab_pin.sym} 90 -70 0 1 {name=p8 sig_type=std_logic lab=vdda}
N 20 0 50 0 {}
N 50 0 50 -70 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 200 0 0 {name=xn_0 L=0.5 W=2.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N -20 200 -20 130 {}
N -20 130 -50 130 {}
C {devices/lab_pin.sym} -50 130 0 0 {name=p9 sig_type=std_logic lab=en}
N 50 300 90 300 {}
C {devices/lab_pin.sym} 90 300 0 1 {name=p10 sig_type=std_logic lab=vss}
N 20 200 50 200 {}
N 50 200 50 300 {}
N 20 30 -120 30 {}
N -120 30 -120 100 {}
N -120 100 -120 170 {}
N -120 170 20 170 {}
N -120 100 -150 100 {}
C {devices/lab_pin.sym} -150 100 0 0 {name=p11 sig_type=std_logic lab=a}
N 20 -30 150 -30 {}
N 150 -30 150 100 {}
N 150 100 150 230 {}
N 150 230 20 230 {}
N 150 100 180 100 {}
C {devices/lab_pin.sym} 180 100 0 1 {name=p12 sig_type=std_logic lab=b}
