v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_nand3_18 - generated from the simulation netlist generators; NAND, nfets in series} -300 -200 0 0 0.5 0.5 {}
C {devices/iopin.sym} -700 0 0 0 {name=p1 lab=a}
C {devices/iopin.sym} -700 30 0 0 {name=p2 lab=b}
C {devices/iopin.sym} -700 60 0 0 {name=p3 lab=c}
C {devices/iopin.sym} -700 90 0 0 {name=p4 lab=y}
C {devices/iopin.sym} -700 120 0 0 {name=p5 lab=vddd}
C {devices/iopin.sym} -700 150 0 0 {name=p6 lab=vss}
C {sky130_fd_pr/pfet_01v8.sym} 0 0 0 0 {name=px_0 L=0.25 W=1.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} 0 200 0 0 {name=nx_0 L=0.25 W=3.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 20 0 20 -30 {}
N -20 0 -20 100 {}
N -20 100 -20 200 {}
N -20 100 -60 100 {}
C {devices/lab_pin.sym} -60 100 0 0 {name=p7 sig_type=std_logic lab=a}
N 20 200 260 200 {}
C {devices/lab_pin.sym} 260 200 0 1 {name=p8 sig_type=std_logic lab=vss}
N 20 230 20 370 {}
C {sky130_fd_pr/pfet_01v8.sym} 250 0 0 0 {name=px_1 L=0.25 W=1.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} 0 400 0 0 {name=nx_1 L=0.25 W=3.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 270 0 270 -30 {}
N 230 0 200 0 {}
C {devices/lab_pin.sym} 200 0 0 0 {name=p9 sig_type=std_logic lab=b}
N -20 400 -60 400 {}
C {devices/lab_pin.sym} -60 400 0 0 {name=p10 sig_type=std_logic lab=b}
N 20 400 260 400 {}
C {devices/lab_pin.sym} 260 400 0 1 {name=p11 sig_type=std_logic lab=vss}
N 20 430 20 570 {}
C {sky130_fd_pr/pfet_01v8.sym} 500 0 0 0 {name=px_2 L=0.25 W=1.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} 0 600 0 0 {name=nx_2 L=0.25 W=3.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 520 0 520 -30 {}
N 480 0 450 0 {}
C {devices/lab_pin.sym} 450 0 0 0 {name=p12 sig_type=std_logic lab=c}
N -20 600 -60 600 {}
C {devices/lab_pin.sym} -60 600 0 0 {name=p13 sig_type=std_logic lab=c}
N 20 -30 270 -30 {}
N 270 -30 520 -30 {}
N 20 -30 20 -60 {}
C {devices/lab_pin.sym} 20 -60 0 1 {name=p14 sig_type=std_logic lab=vddd}
N 20 30 270 30 {}
N 270 30 520 30 {}
N 20 30 20 100 {}
N 20 100 20 170 {}
N 20 100 60 100 {}
C {devices/lab_pin.sym} 60 100 0 1 {name=p15 sig_type=std_logic lab=y}
N 20 600 20 630 {}
N 20 630 20 660 {}
C {devices/lab_pin.sym} 20 660 0 1 {name=p16 sig_type=std_logic lab=vss}
