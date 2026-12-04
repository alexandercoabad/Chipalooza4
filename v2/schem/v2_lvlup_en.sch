v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_lvlup_en - generated from the simulation netlist generators (nets connected by labels)} -300 -150 0 0 0.4 0.4 {}
C {devices/iopin.sym} -300 0 0 0 {name=p1 lab=inp}
C {devices/iopin.sym} -300 30 0 0 {name=p2 lab=out}
C {devices/iopin.sym} -300 60 0 0 {name=p3 lab=outb}
C {devices/iopin.sym} -300 90 0 0 {name=p4 lab=vddd}
C {devices/iopin.sym} -300 120 0 0 {name=p5 lab=vdda}
C {devices/iopin.sym} -300 150 0 0 {name=p6 lab=vss}
C {sky130_fd_pr/nfet_01v8.sym} 0 0 0 0 {name=nxi L=0.15 W=1.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_01v8 spiceprefix=X}
N 20 -30 50 -30 {lab=x_ib}
C {devices/lab_pin.sym} 50 -30 0 1 {name=p7 sig_type=std_logic lab=x_ib}
N 20 30 50 30 {lab=vss}
C {devices/lab_pin.sym} 50 30 0 1 {name=p8 sig_type=std_logic lab=vss}
N -20 0 -50 0 {lab=inp}
C {devices/lab_pin.sym} -50 0 0 0 {name=p9 sig_type=std_logic lab=inp}
N 20 0 50 0 {lab=vss}
C {devices/lab_pin.sym} 50 0 0 1 {name=p10 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_01v8.sym} 0 140 0 0 {name=pxi L=0.15 W=2.0 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_01v8 spiceprefix=X}
N 20 110 50 110 {lab=vddd}
C {devices/lab_pin.sym} 50 110 0 1 {name=p11 sig_type=std_logic lab=vddd}
N 20 170 50 170 {lab=x_ib}
C {devices/lab_pin.sym} 50 170 0 1 {name=p12 sig_type=std_logic lab=x_ib}
N -20 140 -50 140 {lab=inp}
C {devices/lab_pin.sym} -50 140 0 0 {name=p13 sig_type=std_logic lab=inp}
N 20 140 50 140 {lab=vddd}
C {devices/lab_pin.sym} 50 140 0 1 {name=p14 sig_type=std_logic lab=vddd}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 280 0 0 {name=xmn1_0 L=0.5 W=4.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 20 250 50 250 {lab=x_nb}
C {devices/lab_pin.sym} 50 250 0 1 {name=p15 sig_type=std_logic lab=x_nb}
N 20 310 50 310 {lab=vss}
C {devices/lab_pin.sym} 50 310 0 1 {name=p16 sig_type=std_logic lab=vss}
N -20 280 -50 280 {lab=inp}
C {devices/lab_pin.sym} -50 280 0 0 {name=p17 sig_type=std_logic lab=inp}
N 20 280 50 280 {lab=vss}
C {devices/lab_pin.sym} 50 280 0 1 {name=p18 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 420 0 0 {name=xmn2_0 L=0.5 W=4.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 20 390 50 390 {lab=x_n}
C {devices/lab_pin.sym} 50 390 0 1 {name=p19 sig_type=std_logic lab=x_n}
N 20 450 50 450 {lab=vss}
C {devices/lab_pin.sym} 50 450 0 1 {name=p20 sig_type=std_logic lab=vss}
N -20 420 -50 420 {lab=x_ib}
C {devices/lab_pin.sym} -50 420 0 0 {name=p21 sig_type=std_logic lab=x_ib}
N 20 420 50 420 {lab=vss}
C {devices/lab_pin.sym} 50 420 0 1 {name=p22 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 560 0 0 {name=xmp1_0 L=0.5 W=1.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 530 50 530 {lab=vdda}
C {devices/lab_pin.sym} 50 530 0 1 {name=p23 sig_type=std_logic lab=vdda}
N 20 590 50 590 {lab=x_nb}
C {devices/lab_pin.sym} 50 590 0 1 {name=p24 sig_type=std_logic lab=x_nb}
N -20 560 -50 560 {lab=x_n}
C {devices/lab_pin.sym} -50 560 0 0 {name=p25 sig_type=std_logic lab=x_n}
N 20 560 50 560 {lab=vdda}
C {devices/lab_pin.sym} 50 560 0 1 {name=p26 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 700 0 0 {name=xmp2_0 L=0.5 W=1.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 670 50 670 {lab=vdda}
C {devices/lab_pin.sym} 50 670 0 1 {name=p27 sig_type=std_logic lab=vdda}
N 20 730 50 730 {lab=x_n}
C {devices/lab_pin.sym} 50 730 0 1 {name=p28 sig_type=std_logic lab=x_n}
N -20 700 -50 700 {lab=x_nb}
C {devices/lab_pin.sym} -50 700 0 0 {name=p29 sig_type=std_logic lab=x_nb}
N 20 700 50 700 {lab=vdda}
C {devices/lab_pin.sym} 50 700 0 1 {name=p30 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 840 0 0 {name=xbn1_0 L=0.5 W=8.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 20 810 50 810 {lab=out}
C {devices/lab_pin.sym} 50 810 0 1 {name=p31 sig_type=std_logic lab=out}
N 20 870 50 870 {lab=vss}
C {devices/lab_pin.sym} 50 870 0 1 {name=p32 sig_type=std_logic lab=vss}
N -20 840 -50 840 {lab=x_nb}
C {devices/lab_pin.sym} -50 840 0 0 {name=p33 sig_type=std_logic lab=x_nb}
N 20 840 50 840 {lab=vss}
C {devices/lab_pin.sym} 50 840 0 1 {name=p34 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 0 0 0 {name=xbp1_0 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 -30 350 -30 {lab=vdda}
C {devices/lab_pin.sym} 350 -30 0 1 {name=p35 sig_type=std_logic lab=vdda}
N 320 30 350 30 {lab=out}
C {devices/lab_pin.sym} 350 30 0 1 {name=p36 sig_type=std_logic lab=out}
N 280 0 250 0 {lab=x_nb}
C {devices/lab_pin.sym} 250 0 0 0 {name=p37 sig_type=std_logic lab=x_nb}
N 320 0 350 0 {lab=vdda}
C {devices/lab_pin.sym} 350 0 0 1 {name=p38 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 300 140 0 0 {name=xbn2_0 L=0.5 W=8.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 320 110 350 110 {lab=outb}
C {devices/lab_pin.sym} 350 110 0 1 {name=p39 sig_type=std_logic lab=outb}
N 320 170 350 170 {lab=vss}
C {devices/lab_pin.sym} 350 170 0 1 {name=p40 sig_type=std_logic lab=vss}
N 280 140 250 140 {lab=x_n}
C {devices/lab_pin.sym} 250 140 0 0 {name=p41 sig_type=std_logic lab=x_n}
N 320 140 350 140 {lab=vss}
C {devices/lab_pin.sym} 350 140 0 1 {name=p42 sig_type=std_logic lab=vss}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 280 0 0 {name=xbp2_0 L=0.5 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 250 350 250 {lab=vdda}
C {devices/lab_pin.sym} 350 250 0 1 {name=p43 sig_type=std_logic lab=vdda}
N 320 310 350 310 {lab=outb}
C {devices/lab_pin.sym} 350 310 0 1 {name=p44 sig_type=std_logic lab=outb}
N 280 280 250 280 {lab=x_n}
C {devices/lab_pin.sym} 250 280 0 0 {name=p45 sig_type=std_logic lab=x_n}
N 320 280 350 280 {lab=vdda}
C {devices/lab_pin.sym} 350 280 0 1 {name=p46 sig_type=std_logic lab=vdda}
