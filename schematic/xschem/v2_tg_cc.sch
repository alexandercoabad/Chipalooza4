v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_tg_cc - generated from the simulation netlist generators; transmission gate, parallel unit devices on shared buses} -300 -200 0 0 0.5 0.5 {}
C {devices/iopin.sym} -700 0 0 0 {name=p1 lab=a}
C {devices/iopin.sym} -700 30 0 0 {name=p2 lab=b}
C {devices/iopin.sym} -700 60 0 0 {name=p3 lab=en}
C {devices/iopin.sym} -700 90 0 0 {name=p4 lab=enb}
C {devices/iopin.sym} -700 120 0 0 {name=p5 lab=vdda}
C {devices/iopin.sym} -700 150 0 0 {name=p6 lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 0 0 0 {name=xp_0 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 200 0 0 0 {name=xp_1 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 400 0 0 0 {name=xp_2 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 0 0 0 {name=xp_3 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 800 0 0 0 {name=xp_4 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1000 0 0 0 {name=xp_5 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 -30 220 -30 {}
N 220 -30 420 -30 {}
N 420 -30 620 -30 {}
N 620 -30 820 -30 {}
N 820 -30 1020 -30 {}
N 20 30 220 30 {}
N 220 30 420 30 {}
N 420 30 620 30 {}
N 620 30 820 30 {}
N 820 30 1020 30 {}
N -20 0 -20 70 {}
N 180 0 180 70 {}
N 380 0 380 70 {}
N 580 0 580 70 {}
N 780 0 780 70 {}
N 980 0 980 70 {}
N -20 70 180 70 {}
N 180 70 380 70 {}
N 380 70 580 70 {}
N 580 70 780 70 {}
N 780 70 980 70 {}
N -20 70 -50 70 {}
C {devices/lab_pin.sym} -50 70 0 0 {name=p7 sig_type=std_logic lab=enb}
N 50 -70 250 -70 {}
N 250 -70 450 -70 {}
N 450 -70 650 -70 {}
N 650 -70 850 -70 {}
N 850 -70 1050 -70 {}
N 1050 -70 1090 -70 {}
C {devices/lab_pin.sym} 1090 -70 0 1 {name=p8 sig_type=std_logic lab=vdda}
N 20 0 50 0 {}
N 50 0 50 -70 {}
N 220 0 250 0 {}
N 250 0 250 -70 {}
N 420 0 450 0 {}
N 450 0 450 -70 {}
N 620 0 650 0 {}
N 650 0 650 -70 {}
N 820 0 850 0 {}
N 850 0 850 -70 {}
N 1020 0 1050 0 {}
N 1050 0 1050 -70 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 200 0 0 {name=xn_0 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 200 200 0 0 {name=xn_1 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 20 170 220 170 {}
N 20 230 220 230 {}
N -20 200 -20 130 {}
N 180 200 180 130 {}
N -20 130 180 130 {}
N -20 130 -50 130 {}
C {devices/lab_pin.sym} -50 130 0 0 {name=p9 sig_type=std_logic lab=en}
N 50 300 250 300 {}
N 250 300 290 300 {}
C {devices/lab_pin.sym} 290 300 0 1 {name=p10 sig_type=std_logic lab=vss}
N 20 200 50 200 {}
N 50 200 50 300 {}
N 220 200 250 200 {}
N 250 200 250 300 {}
N 20 30 -120 30 {}
N -120 30 -120 100 {}
N -120 100 -120 170 {}
N -120 170 20 170 {}
N -120 100 -150 100 {}
C {devices/lab_pin.sym} -150 100 0 0 {name=p11 sig_type=std_logic lab=a}
N 1020 -30 1150 -30 {}
N 1150 -30 1150 100 {}
N 1150 100 1150 230 {}
N 1150 230 220 230 {}
N 1150 100 1180 100 {}
C {devices/lab_pin.sym} 1180 100 0 1 {name=p12 sig_type=std_logic lab=b}
