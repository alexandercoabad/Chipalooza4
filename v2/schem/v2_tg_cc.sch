v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_tg_cc - generated from the simulation netlist generators (nets connected by labels)} -300 -150 0 0 0.4 0.4 {}
C {devices/iopin.sym} -300 0 0 0 {name=p1 lab=a}
C {devices/iopin.sym} -300 30 0 0 {name=p2 lab=b}
C {devices/iopin.sym} -300 60 0 0 {name=p3 lab=en}
C {devices/iopin.sym} -300 90 0 0 {name=p4 lab=enb}
C {devices/iopin.sym} -300 120 0 0 {name=p5 lab=vdda}
C {devices/iopin.sym} -300 150 0 0 {name=p6 lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 0 0 0 {name=xn_0 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 20 -30 50 -30 {lab=a}
C {devices/lab_pin.sym} 50 -30 0 1 {name=p7 sig_type=std_logic lab=a}
N 20 30 50 30 {lab=b}
C {devices/lab_pin.sym} 50 30 0 1 {name=p8 sig_type=std_logic lab=b}
N -20 0 -50 0 {lab=en}
C {devices/lab_pin.sym} -50 0 0 0 {name=p9 sig_type=std_logic lab=en}
N 20 0 50 0 {lab=vss}
C {devices/lab_pin.sym} 50 0 0 1 {name=p10 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 140 0 0 {name=xn_1 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 20 110 50 110 {lab=a}
C {devices/lab_pin.sym} 50 110 0 1 {name=p11 sig_type=std_logic lab=a}
N 20 170 50 170 {lab=b}
C {devices/lab_pin.sym} 50 170 0 1 {name=p12 sig_type=std_logic lab=b}
N -20 140 -50 140 {lab=en}
C {devices/lab_pin.sym} -50 140 0 0 {name=p13 sig_type=std_logic lab=en}
N 20 140 50 140 {lab=vss}
C {devices/lab_pin.sym} 50 140 0 1 {name=p14 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 280 0 0 {name=xp_0 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 250 50 250 {lab=b}
C {devices/lab_pin.sym} 50 250 0 1 {name=p15 sig_type=std_logic lab=b}
N 20 310 50 310 {lab=a}
C {devices/lab_pin.sym} 50 310 0 1 {name=p16 sig_type=std_logic lab=a}
N -20 280 -50 280 {lab=enb}
C {devices/lab_pin.sym} -50 280 0 0 {name=p17 sig_type=std_logic lab=enb}
N 20 280 50 280 {lab=vdda}
C {devices/lab_pin.sym} 50 280 0 1 {name=p18 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 420 0 0 {name=xp_1 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 390 50 390 {lab=b}
C {devices/lab_pin.sym} 50 390 0 1 {name=p19 sig_type=std_logic lab=b}
N 20 450 50 450 {lab=a}
C {devices/lab_pin.sym} 50 450 0 1 {name=p20 sig_type=std_logic lab=a}
N -20 420 -50 420 {lab=enb}
C {devices/lab_pin.sym} -50 420 0 0 {name=p21 sig_type=std_logic lab=enb}
N 20 420 50 420 {lab=vdda}
C {devices/lab_pin.sym} 50 420 0 1 {name=p22 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 560 0 0 {name=xp_2 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 530 50 530 {lab=b}
C {devices/lab_pin.sym} 50 530 0 1 {name=p23 sig_type=std_logic lab=b}
N 20 590 50 590 {lab=a}
C {devices/lab_pin.sym} 50 590 0 1 {name=p24 sig_type=std_logic lab=a}
N -20 560 -50 560 {lab=enb}
C {devices/lab_pin.sym} -50 560 0 0 {name=p25 sig_type=std_logic lab=enb}
N 20 560 50 560 {lab=vdda}
C {devices/lab_pin.sym} 50 560 0 1 {name=p26 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 700 0 0 {name=xp_3 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 670 50 670 {lab=b}
C {devices/lab_pin.sym} 50 670 0 1 {name=p27 sig_type=std_logic lab=b}
N 20 730 50 730 {lab=a}
C {devices/lab_pin.sym} 50 730 0 1 {name=p28 sig_type=std_logic lab=a}
N -20 700 -50 700 {lab=enb}
C {devices/lab_pin.sym} -50 700 0 0 {name=p29 sig_type=std_logic lab=enb}
N 20 700 50 700 {lab=vdda}
C {devices/lab_pin.sym} 50 700 0 1 {name=p30 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 840 0 0 {name=xp_4 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 810 50 810 {lab=b}
C {devices/lab_pin.sym} 50 810 0 1 {name=p31 sig_type=std_logic lab=b}
N 20 870 50 870 {lab=a}
C {devices/lab_pin.sym} 50 870 0 1 {name=p32 sig_type=std_logic lab=a}
N -20 840 -50 840 {lab=enb}
C {devices/lab_pin.sym} -50 840 0 0 {name=p33 sig_type=std_logic lab=enb}
N 20 840 50 840 {lab=vdda}
C {devices/lab_pin.sym} 50 840 0 1 {name=p34 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 0 0 0 {name=xp_5 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 -30 350 -30 {lab=b}
C {devices/lab_pin.sym} 350 -30 0 1 {name=p35 sig_type=std_logic lab=b}
N 320 30 350 30 {lab=a}
C {devices/lab_pin.sym} 350 30 0 1 {name=p36 sig_type=std_logic lab=a}
N 280 0 250 0 {lab=enb}
C {devices/lab_pin.sym} 250 0 0 0 {name=p37 sig_type=std_logic lab=enb}
N 320 0 350 0 {lab=vdda}
C {devices/lab_pin.sym} 350 0 0 1 {name=p38 sig_type=std_logic lab=vdda}
