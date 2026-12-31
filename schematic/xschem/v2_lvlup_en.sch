v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_lvlup_en - generated from the simulation netlist generators; one column per stage, nets between columns labelled} -300 -250 0 0 0.5 0.5 {}
C {devices/iopin.sym} -300 0 0 0 {name=p1 lab=inp}
C {devices/iopin.sym} -300 30 0 0 {name=p2 lab=out}
C {devices/iopin.sym} -300 60 0 0 {name=p3 lab=outb}
C {devices/iopin.sym} -300 90 0 0 {name=p4 lab=vddd}
C {devices/iopin.sym} -300 120 0 0 {name=p5 lab=vdda}
C {devices/iopin.sym} -300 150 0 0 {name=p6 lab=vss}
C {sky130_fd_pr/pfet_01v8.sym} 0 0 0 0 {name=pxi L=0.25 W=2.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
C {sky130_fd_pr/nfet_01v8.sym} 0 200 0 0 {name=nxi L=0.25 W=1.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 20 30 20 100 {}
N 20 100 20 170 {}
N 20 100 50 100 {}
C {devices/lab_pin.sym} 50 100 0 1 {name=p7 sig_type=std_logic lab=x_ib}
N 20 0 20 -30 {}
N 20 -30 20 -60 {}
C {devices/lab_pin.sym} 20 -60 0 1 {name=p8 sig_type=std_logic lab=vddd}
N 20 200 20 230 {}
N 20 230 20 260 {}
C {devices/lab_pin.sym} 20 260 0 1 {name=p9 sig_type=std_logic lab=vss}
N -20 0 -20 100 {}
N -20 100 -20 200 {}
N -20 100 -50 100 {}
C {devices/lab_pin.sym} -50 100 0 0 {name=p10 sig_type=std_logic lab=inp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 380 0 0 0 {name=xmp1_0 L=0.5 W=1.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 380 200 0 0 {name=xmn1_0 L=0.5 W=4.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 400 30 400 100 {}
N 400 100 400 170 {}
N 400 100 430 100 {}
C {devices/lab_pin.sym} 430 100 0 1 {name=p11 sig_type=std_logic lab=x_nb}
N 400 0 400 -30 {}
N 400 -30 400 -60 {}
C {devices/lab_pin.sym} 400 -60 0 1 {name=p12 sig_type=std_logic lab=vdda}
N 400 200 400 230 {}
N 400 230 400 260 {}
C {devices/lab_pin.sym} 400 260 0 1 {name=p13 sig_type=std_logic lab=vss}
N 360 0 330 0 {}
C {devices/lab_pin.sym} 330 0 0 0 {name=p14 sig_type=std_logic lab=x_n}
N 360 200 330 200 {}
C {devices/lab_pin.sym} 330 200 0 0 {name=p15 sig_type=std_logic lab=inp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 760 0 0 0 {name=xmp2_0 L=0.5 W=1.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 760 200 0 0 {name=xmn2_0 L=0.5 W=4.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 780 30 780 100 {}
N 780 100 780 170 {}
N 780 100 810 100 {}
C {devices/lab_pin.sym} 810 100 0 1 {name=p16 sig_type=std_logic lab=x_n}
N 780 0 780 -30 {}
N 780 -30 780 -60 {}
C {devices/lab_pin.sym} 780 -60 0 1 {name=p17 sig_type=std_logic lab=vdda}
N 780 200 780 230 {}
N 780 230 780 260 {}
C {devices/lab_pin.sym} 780 260 0 1 {name=p18 sig_type=std_logic lab=vss}
N 740 0 710 0 {}
C {devices/lab_pin.sym} 710 0 0 0 {name=p19 sig_type=std_logic lab=x_nb}
N 740 200 710 200 {}
C {devices/lab_pin.sym} 710 200 0 0 {name=p20 sig_type=std_logic lab=x_ib}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1140 0 0 0 {name=xbp1_0 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1140 200 0 0 {name=xbn1_0 L=0.5 W=8.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1160 30 1160 100 {}
N 1160 100 1160 170 {}
N 1160 100 1190 100 {}
C {devices/lab_pin.sym} 1190 100 0 1 {name=p21 sig_type=std_logic lab=out}
N 1160 0 1160 -30 {}
N 1160 -30 1160 -60 {}
C {devices/lab_pin.sym} 1160 -60 0 1 {name=p22 sig_type=std_logic lab=vdda}
N 1160 200 1160 230 {}
N 1160 230 1160 260 {}
C {devices/lab_pin.sym} 1160 260 0 1 {name=p23 sig_type=std_logic lab=vss}
N 1120 0 1120 100 {}
N 1120 100 1120 200 {}
N 1120 100 1090 100 {}
C {devices/lab_pin.sym} 1090 100 0 0 {name=p24 sig_type=std_logic lab=x_nb}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1520 0 0 0 {name=xbp2_0 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1520 200 0 0 {name=xbn2_0 L=0.5 W=8.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1540 30 1540 100 {}
N 1540 100 1540 170 {}
N 1540 100 1570 100 {}
C {devices/lab_pin.sym} 1570 100 0 1 {name=p25 sig_type=std_logic lab=outb}
N 1540 0 1540 -30 {}
N 1540 -30 1540 -60 {}
C {devices/lab_pin.sym} 1540 -60 0 1 {name=p26 sig_type=std_logic lab=vdda}
N 1540 200 1540 230 {}
N 1540 230 1540 260 {}
C {devices/lab_pin.sym} 1540 260 0 1 {name=p27 sig_type=std_logic lab=vss}
N 1500 0 1500 100 {}
N 1500 100 1500 200 {}
N 1500 100 1470 100 {}
C {devices/lab_pin.sym} 1470 100 0 0 {name=p28 sig_type=std_logic lab=x_n}
