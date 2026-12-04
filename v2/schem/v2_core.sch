v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_core - generated from the simulation netlist generators (nets connected by labels)} -300 -150 0 0 0.4 0.4 {}
C {devices/iopin.sym} -300 0 0 0 {name=p1 lab=g}
C {devices/iopin.sym} -300 30 0 0 {name=p2 lab=out}
C {devices/iopin.sym} -300 60 0 0 {name=p3 lab=vdda}
C {devices/iopin.sym} -300 90 0 0 {name=p4 lab=vss}
C {devices/iopin.sym} -300 120 0 0 {name=p5 lab=en}
C {devices/iopin.sym} -300 150 0 0 {name=p6 lab=enb}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 0 0 0 {name=hp_0 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 -30 50 -30 {lab=vdda}
C {devices/lab_pin.sym} 50 -30 0 1 {name=p7 sig_type=std_logic lab=vdda}
N 20 30 50 30 {lab=vcp}
C {devices/lab_pin.sym} 50 30 0 1 {name=p8 sig_type=std_logic lab=vcp}
N -20 0 -50 0 {lab=enb}
C {devices/lab_pin.sym} -50 0 0 0 {name=p9 sig_type=std_logic lab=enb}
N 20 0 50 0 {lab=vdda}
C {devices/lab_pin.sym} 50 0 0 1 {name=p10 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 140 0 0 {name=hp_1 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 110 50 110 {lab=vdda}
C {devices/lab_pin.sym} 50 110 0 1 {name=p11 sig_type=std_logic lab=vdda}
N 20 170 50 170 {lab=vcp}
C {devices/lab_pin.sym} 50 170 0 1 {name=p12 sig_type=std_logic lab=vcp}
N -20 140 -50 140 {lab=enb}
C {devices/lab_pin.sym} -50 140 0 0 {name=p13 sig_type=std_logic lab=enb}
N 20 140 50 140 {lab=vdda}
C {devices/lab_pin.sym} 50 140 0 1 {name=p14 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 280 0 0 {name=hp_2 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 250 50 250 {lab=vdda}
C {devices/lab_pin.sym} 50 250 0 1 {name=p15 sig_type=std_logic lab=vdda}
N 20 310 50 310 {lab=vcp}
C {devices/lab_pin.sym} 50 310 0 1 {name=p16 sig_type=std_logic lab=vcp}
N -20 280 -50 280 {lab=enb}
C {devices/lab_pin.sym} -50 280 0 0 {name=p17 sig_type=std_logic lab=enb}
N 20 280 50 280 {lab=vdda}
C {devices/lab_pin.sym} 50 280 0 1 {name=p18 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 420 0 0 {name=hp_3 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 390 50 390 {lab=vdda}
C {devices/lab_pin.sym} 50 390 0 1 {name=p19 sig_type=std_logic lab=vdda}
N 20 450 50 450 {lab=vcp}
C {devices/lab_pin.sym} 50 450 0 1 {name=p20 sig_type=std_logic lab=vcp}
N -20 420 -50 420 {lab=enb}
C {devices/lab_pin.sym} -50 420 0 0 {name=p21 sig_type=std_logic lab=enb}
N 20 420 50 420 {lab=vdda}
C {devices/lab_pin.sym} 50 420 0 1 {name=p22 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 560 0 0 {name=hp_4 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 530 50 530 {lab=vdda}
C {devices/lab_pin.sym} 50 530 0 1 {name=p23 sig_type=std_logic lab=vdda}
N 20 590 50 590 {lab=vcp}
C {devices/lab_pin.sym} 50 590 0 1 {name=p24 sig_type=std_logic lab=vcp}
N -20 560 -50 560 {lab=enb}
C {devices/lab_pin.sym} -50 560 0 0 {name=p25 sig_type=std_logic lab=enb}
N 20 560 50 560 {lab=vdda}
C {devices/lab_pin.sym} 50 560 0 1 {name=p26 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 700 0 0 {name=hp_5 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 670 50 670 {lab=vdda}
C {devices/lab_pin.sym} 50 670 0 1 {name=p27 sig_type=std_logic lab=vdda}
N 20 730 50 730 {lab=vcp}
C {devices/lab_pin.sym} 50 730 0 1 {name=p28 sig_type=std_logic lab=vcp}
N -20 700 -50 700 {lab=enb}
C {devices/lab_pin.sym} -50 700 0 0 {name=p29 sig_type=std_logic lab=enb}
N 20 700 50 700 {lab=vdda}
C {devices/lab_pin.sym} 50 700 0 1 {name=p30 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 840 0 0 {name=hp_6 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 20 810 50 810 {lab=vdda}
C {devices/lab_pin.sym} 50 810 0 1 {name=p31 sig_type=std_logic lab=vdda}
N 20 870 50 870 {lab=vcp}
C {devices/lab_pin.sym} 50 870 0 1 {name=p32 sig_type=std_logic lab=vcp}
N -20 840 -50 840 {lab=enb}
C {devices/lab_pin.sym} -50 840 0 0 {name=p33 sig_type=std_logic lab=enb}
N 20 840 50 840 {lab=vdda}
C {devices/lab_pin.sym} 50 840 0 1 {name=p34 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 0 0 0 {name=hp_7 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 -30 350 -30 {lab=vdda}
C {devices/lab_pin.sym} 350 -30 0 1 {name=p35 sig_type=std_logic lab=vdda}
N 320 30 350 30 {lab=vcp}
C {devices/lab_pin.sym} 350 30 0 1 {name=p36 sig_type=std_logic lab=vcp}
N 280 0 250 0 {lab=enb}
C {devices/lab_pin.sym} 250 0 0 0 {name=p37 sig_type=std_logic lab=enb}
N 320 0 350 0 {lab=vdda}
C {devices/lab_pin.sym} 350 0 0 1 {name=p38 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 140 0 0 {name=hp_8 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 110 350 110 {lab=vdda}
C {devices/lab_pin.sym} 350 110 0 1 {name=p39 sig_type=std_logic lab=vdda}
N 320 170 350 170 {lab=vcp}
C {devices/lab_pin.sym} 350 170 0 1 {name=p40 sig_type=std_logic lab=vcp}
N 280 140 250 140 {lab=enb}
C {devices/lab_pin.sym} 250 140 0 0 {name=p41 sig_type=std_logic lab=enb}
N 320 140 350 140 {lab=vdda}
C {devices/lab_pin.sym} 350 140 0 1 {name=p42 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 280 0 0 {name=hp_9 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 250 350 250 {lab=vdda}
C {devices/lab_pin.sym} 350 250 0 1 {name=p43 sig_type=std_logic lab=vdda}
N 320 310 350 310 {lab=vcp}
C {devices/lab_pin.sym} 350 310 0 1 {name=p44 sig_type=std_logic lab=vcp}
N 280 280 250 280 {lab=enb}
C {devices/lab_pin.sym} 250 280 0 0 {name=p45 sig_type=std_logic lab=enb}
N 320 280 350 280 {lab=vdda}
C {devices/lab_pin.sym} 350 280 0 1 {name=p46 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 420 0 0 {name=hp_10 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 390 350 390 {lab=vdda}
C {devices/lab_pin.sym} 350 390 0 1 {name=p47 sig_type=std_logic lab=vdda}
N 320 450 350 450 {lab=vcp}
C {devices/lab_pin.sym} 350 450 0 1 {name=p48 sig_type=std_logic lab=vcp}
N 280 420 250 420 {lab=enb}
C {devices/lab_pin.sym} 250 420 0 0 {name=p49 sig_type=std_logic lab=enb}
N 320 420 350 420 {lab=vdda}
C {devices/lab_pin.sym} 350 420 0 1 {name=p50 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 560 0 0 {name=hp_11 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 530 350 530 {lab=vdda}
C {devices/lab_pin.sym} 350 530 0 1 {name=p51 sig_type=std_logic lab=vdda}
N 320 590 350 590 {lab=vcp}
C {devices/lab_pin.sym} 350 590 0 1 {name=p52 sig_type=std_logic lab=vcp}
N 280 560 250 560 {lab=enb}
C {devices/lab_pin.sym} 250 560 0 0 {name=p53 sig_type=std_logic lab=enb}
N 320 560 350 560 {lab=vdda}
C {devices/lab_pin.sym} 350 560 0 1 {name=p54 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 700 0 0 {name=hp_12 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 670 350 670 {lab=vdda}
C {devices/lab_pin.sym} 350 670 0 1 {name=p55 sig_type=std_logic lab=vdda}
N 320 730 350 730 {lab=vcp}
C {devices/lab_pin.sym} 350 730 0 1 {name=p56 sig_type=std_logic lab=vcp}
N 280 700 250 700 {lab=enb}
C {devices/lab_pin.sym} 250 700 0 0 {name=p57 sig_type=std_logic lab=enb}
N 320 700 350 700 {lab=vdda}
C {devices/lab_pin.sym} 350 700 0 1 {name=p58 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 300 840 0 0 {name=hp_13 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 320 810 350 810 {lab=vdda}
C {devices/lab_pin.sym} 350 810 0 1 {name=p59 sig_type=std_logic lab=vdda}
N 320 870 350 870 {lab=vcp}
C {devices/lab_pin.sym} 350 870 0 1 {name=p60 sig_type=std_logic lab=vcp}
N 280 840 250 840 {lab=enb}
C {devices/lab_pin.sym} 250 840 0 0 {name=p61 sig_type=std_logic lab=enb}
N 320 840 350 840 {lab=vdda}
C {devices/lab_pin.sym} 350 840 0 1 {name=p62 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 0 0 0 {name=hp_14 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 620 -30 650 -30 {lab=vdda}
C {devices/lab_pin.sym} 650 -30 0 1 {name=p63 sig_type=std_logic lab=vdda}
N 620 30 650 30 {lab=vcp}
C {devices/lab_pin.sym} 650 30 0 1 {name=p64 sig_type=std_logic lab=vcp}
N 580 0 550 0 {lab=enb}
C {devices/lab_pin.sym} 550 0 0 0 {name=p65 sig_type=std_logic lab=enb}
N 620 0 650 0 {lab=vdda}
C {devices/lab_pin.sym} 650 0 0 1 {name=p66 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 140 0 0 {name=hp_15 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 620 110 650 110 {lab=vdda}
C {devices/lab_pin.sym} 650 110 0 1 {name=p67 sig_type=std_logic lab=vdda}
N 620 170 650 170 {lab=vcp}
C {devices/lab_pin.sym} 650 170 0 1 {name=p68 sig_type=std_logic lab=vcp}
N 580 140 550 140 {lab=enb}
C {devices/lab_pin.sym} 550 140 0 0 {name=p69 sig_type=std_logic lab=enb}
N 620 140 650 140 {lab=vdda}
C {devices/lab_pin.sym} 650 140 0 1 {name=p70 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 280 0 0 {name=hp_16 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 620 250 650 250 {lab=vdda}
C {devices/lab_pin.sym} 650 250 0 1 {name=p71 sig_type=std_logic lab=vdda}
N 620 310 650 310 {lab=vcp}
C {devices/lab_pin.sym} 650 310 0 1 {name=p72 sig_type=std_logic lab=vcp}
N 580 280 550 280 {lab=enb}
C {devices/lab_pin.sym} 550 280 0 0 {name=p73 sig_type=std_logic lab=enb}
N 620 280 650 280 {lab=vdda}
C {devices/lab_pin.sym} 650 280 0 1 {name=p74 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 420 0 0 {name=hp_17 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 620 390 650 390 {lab=vdda}
C {devices/lab_pin.sym} 650 390 0 1 {name=p75 sig_type=std_logic lab=vdda}
N 620 450 650 450 {lab=vcp}
C {devices/lab_pin.sym} 650 450 0 1 {name=p76 sig_type=std_logic lab=vcp}
N 580 420 550 420 {lab=enb}
C {devices/lab_pin.sym} 550 420 0 0 {name=p77 sig_type=std_logic lab=enb}
N 620 420 650 420 {lab=vdda}
C {devices/lab_pin.sym} 650 420 0 1 {name=p78 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 560 0 0 {name=hp_18 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 620 530 650 530 {lab=vdda}
C {devices/lab_pin.sym} 650 530 0 1 {name=p79 sig_type=std_logic lab=vdda}
N 620 590 650 590 {lab=vcp}
C {devices/lab_pin.sym} 650 590 0 1 {name=p80 sig_type=std_logic lab=vcp}
N 580 560 550 560 {lab=enb}
C {devices/lab_pin.sym} 550 560 0 0 {name=p81 sig_type=std_logic lab=enb}
N 620 560 650 560 {lab=vdda}
C {devices/lab_pin.sym} 650 560 0 1 {name=p82 sig_type=std_logic lab=vdda}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 700 0 0 {name=p_0 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 620 670 650 670 {lab=vcp}
C {devices/lab_pin.sym} 650 670 0 1 {name=p83 sig_type=std_logic lab=vcp}
N 620 730 650 730 {lab=out}
C {devices/lab_pin.sym} 650 730 0 1 {name=p84 sig_type=std_logic lab=out}
N 580 700 550 700 {lab=g}
C {devices/lab_pin.sym} 550 700 0 0 {name=p85 sig_type=std_logic lab=g}
N 620 700 650 700 {lab=vcp}
C {devices/lab_pin.sym} 650 700 0 1 {name=p86 sig_type=std_logic lab=vcp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 600 840 0 0 {name=p_1 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 620 810 650 810 {lab=vcp}
C {devices/lab_pin.sym} 650 810 0 1 {name=p87 sig_type=std_logic lab=vcp}
N 620 870 650 870 {lab=out}
C {devices/lab_pin.sym} 650 870 0 1 {name=p88 sig_type=std_logic lab=out}
N 580 840 550 840 {lab=g}
C {devices/lab_pin.sym} 550 840 0 0 {name=p89 sig_type=std_logic lab=g}
N 620 840 650 840 {lab=vcp}
C {devices/lab_pin.sym} 650 840 0 1 {name=p90 sig_type=std_logic lab=vcp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 900 0 0 0 {name=p_2 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 920 -30 950 -30 {lab=vcp}
C {devices/lab_pin.sym} 950 -30 0 1 {name=p91 sig_type=std_logic lab=vcp}
N 920 30 950 30 {lab=out}
C {devices/lab_pin.sym} 950 30 0 1 {name=p92 sig_type=std_logic lab=out}
N 880 0 850 0 {lab=g}
C {devices/lab_pin.sym} 850 0 0 0 {name=p93 sig_type=std_logic lab=g}
N 920 0 950 0 {lab=vcp}
C {devices/lab_pin.sym} 950 0 0 1 {name=p94 sig_type=std_logic lab=vcp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 900 140 0 0 {name=p_3 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 920 110 950 110 {lab=vcp}
C {devices/lab_pin.sym} 950 110 0 1 {name=p95 sig_type=std_logic lab=vcp}
N 920 170 950 170 {lab=out}
C {devices/lab_pin.sym} 950 170 0 1 {name=p96 sig_type=std_logic lab=out}
N 880 140 850 140 {lab=g}
C {devices/lab_pin.sym} 850 140 0 0 {name=p97 sig_type=std_logic lab=g}
N 920 140 950 140 {lab=vcp}
C {devices/lab_pin.sym} 950 140 0 1 {name=p98 sig_type=std_logic lab=vcp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 900 280 0 0 {name=p_4 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 920 250 950 250 {lab=vcp}
C {devices/lab_pin.sym} 950 250 0 1 {name=p99 sig_type=std_logic lab=vcp}
N 920 310 950 310 {lab=out}
C {devices/lab_pin.sym} 950 310 0 1 {name=p100 sig_type=std_logic lab=out}
N 880 280 850 280 {lab=g}
C {devices/lab_pin.sym} 850 280 0 0 {name=p101 sig_type=std_logic lab=g}
N 920 280 950 280 {lab=vcp}
C {devices/lab_pin.sym} 950 280 0 1 {name=p102 sig_type=std_logic lab=vcp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 900 420 0 0 {name=p_5 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 920 390 950 390 {lab=vcp}
C {devices/lab_pin.sym} 950 390 0 1 {name=p103 sig_type=std_logic lab=vcp}
N 920 450 950 450 {lab=out}
C {devices/lab_pin.sym} 950 450 0 1 {name=p104 sig_type=std_logic lab=out}
N 880 420 850 420 {lab=g}
C {devices/lab_pin.sym} 850 420 0 0 {name=p105 sig_type=std_logic lab=g}
N 920 420 950 420 {lab=vcp}
C {devices/lab_pin.sym} 950 420 0 1 {name=p106 sig_type=std_logic lab=vcp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 900 560 0 0 {name=p_6 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 920 530 950 530 {lab=vcp}
C {devices/lab_pin.sym} 950 530 0 1 {name=p107 sig_type=std_logic lab=vcp}
N 920 590 950 590 {lab=out}
C {devices/lab_pin.sym} 950 590 0 1 {name=p108 sig_type=std_logic lab=out}
N 880 560 850 560 {lab=g}
C {devices/lab_pin.sym} 850 560 0 0 {name=p109 sig_type=std_logic lab=g}
N 920 560 950 560 {lab=vcp}
C {devices/lab_pin.sym} 950 560 0 1 {name=p110 sig_type=std_logic lab=vcp}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 900 700 0 0 {name=p_7 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N 920 670 950 670 {lab=vcp}
C {devices/lab_pin.sym} 950 670 0 1 {name=p111 sig_type=std_logic lab=vcp}
N 920 730 950 730 {lab=out}
C {devices/lab_pin.sym} 950 730 0 1 {name=p112 sig_type=std_logic lab=out}
N 880 700 850 700 {lab=g}
C {devices/lab_pin.sym} 850 700 0 0 {name=p113 sig_type=std_logic lab=g}
N 920 700 950 700 {lab=vcp}
C {devices/lab_pin.sym} 950 700 0 1 {name=p114 sig_type=std_logic lab=vcp}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 900 840 0 0 {name=n_0 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 920 810 950 810 {lab=out}
C {devices/lab_pin.sym} 950 810 0 1 {name=p115 sig_type=std_logic lab=out}
N 920 870 950 870 {lab=vcn}
C {devices/lab_pin.sym} 950 870 0 1 {name=p116 sig_type=std_logic lab=vcn}
N 880 840 850 840 {lab=g}
C {devices/lab_pin.sym} 850 840 0 0 {name=p117 sig_type=std_logic lab=g}
N 920 840 950 840 {lab=vss}
C {devices/lab_pin.sym} 950 840 0 1 {name=p118 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1200 0 0 0 {name=n_1 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1220 -30 1250 -30 {lab=out}
C {devices/lab_pin.sym} 1250 -30 0 1 {name=p119 sig_type=std_logic lab=out}
N 1220 30 1250 30 {lab=vcn}
C {devices/lab_pin.sym} 1250 30 0 1 {name=p120 sig_type=std_logic lab=vcn}
N 1180 0 1150 0 {lab=g}
C {devices/lab_pin.sym} 1150 0 0 0 {name=p121 sig_type=std_logic lab=g}
N 1220 0 1250 0 {lab=vss}
C {devices/lab_pin.sym} 1250 0 0 1 {name=p122 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1200 140 0 0 {name=hn_0 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1220 110 1250 110 {lab=vcn}
C {devices/lab_pin.sym} 1250 110 0 1 {name=p123 sig_type=std_logic lab=vcn}
N 1220 170 1250 170 {lab=vss}
C {devices/lab_pin.sym} 1250 170 0 1 {name=p124 sig_type=std_logic lab=vss}
N 1180 140 1150 140 {lab=en}
C {devices/lab_pin.sym} 1150 140 0 0 {name=p125 sig_type=std_logic lab=en}
N 1220 140 1250 140 {lab=vss}
C {devices/lab_pin.sym} 1250 140 0 1 {name=p126 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1200 280 0 0 {name=hn_1 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1220 250 1250 250 {lab=vcn}
C {devices/lab_pin.sym} 1250 250 0 1 {name=p127 sig_type=std_logic lab=vcn}
N 1220 310 1250 310 {lab=vss}
C {devices/lab_pin.sym} 1250 310 0 1 {name=p128 sig_type=std_logic lab=vss}
N 1180 280 1150 280 {lab=en}
C {devices/lab_pin.sym} 1150 280 0 0 {name=p129 sig_type=std_logic lab=en}
N 1220 280 1250 280 {lab=vss}
C {devices/lab_pin.sym} 1250 280 0 1 {name=p130 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1200 420 0 0 {name=hn_2 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1220 390 1250 390 {lab=vcn}
C {devices/lab_pin.sym} 1250 390 0 1 {name=p131 sig_type=std_logic lab=vcn}
N 1220 450 1250 450 {lab=vss}
C {devices/lab_pin.sym} 1250 450 0 1 {name=p132 sig_type=std_logic lab=vss}
N 1180 420 1150 420 {lab=en}
C {devices/lab_pin.sym} 1150 420 0 0 {name=p133 sig_type=std_logic lab=en}
N 1220 420 1250 420 {lab=vss}
C {devices/lab_pin.sym} 1250 420 0 1 {name=p134 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1200 560 0 0 {name=hn_3 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1220 530 1250 530 {lab=vcn}
C {devices/lab_pin.sym} 1250 530 0 1 {name=p135 sig_type=std_logic lab=vcn}
N 1220 590 1250 590 {lab=vss}
C {devices/lab_pin.sym} 1250 590 0 1 {name=p136 sig_type=std_logic lab=vss}
N 1180 560 1150 560 {lab=en}
C {devices/lab_pin.sym} 1150 560 0 0 {name=p137 sig_type=std_logic lab=en}
N 1220 560 1250 560 {lab=vss}
C {devices/lab_pin.sym} 1250 560 0 1 {name=p138 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1200 700 0 0 {name=hn_4 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1220 670 1250 670 {lab=vcn}
C {devices/lab_pin.sym} 1250 670 0 1 {name=p139 sig_type=std_logic lab=vcn}
N 1220 730 1250 730 {lab=vss}
C {devices/lab_pin.sym} 1250 730 0 1 {name=p140 sig_type=std_logic lab=vss}
N 1180 700 1150 700 {lab=en}
C {devices/lab_pin.sym} 1150 700 0 0 {name=p141 sig_type=std_logic lab=en}
N 1220 700 1250 700 {lab=vss}
C {devices/lab_pin.sym} 1250 700 0 1 {name=p142 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1200 840 0 0 {name=hn_5 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1220 810 1250 810 {lab=vcn}
C {devices/lab_pin.sym} 1250 810 0 1 {name=p143 sig_type=std_logic lab=vcn}
N 1220 870 1250 870 {lab=vss}
C {devices/lab_pin.sym} 1250 870 0 1 {name=p144 sig_type=std_logic lab=vss}
N 1180 840 1150 840 {lab=en}
C {devices/lab_pin.sym} 1150 840 0 0 {name=p145 sig_type=std_logic lab=en}
N 1220 840 1250 840 {lab=vss}
C {devices/lab_pin.sym} 1250 840 0 1 {name=p146 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1500 0 0 0 {name=hn_6 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1520 -30 1550 -30 {lab=vcn}
C {devices/lab_pin.sym} 1550 -30 0 1 {name=p147 sig_type=std_logic lab=vcn}
N 1520 30 1550 30 {lab=vss}
C {devices/lab_pin.sym} 1550 30 0 1 {name=p148 sig_type=std_logic lab=vss}
N 1480 0 1450 0 {lab=en}
C {devices/lab_pin.sym} 1450 0 0 0 {name=p149 sig_type=std_logic lab=en}
N 1520 0 1550 0 {lab=vss}
C {devices/lab_pin.sym} 1550 0 0 1 {name=p150 sig_type=std_logic lab=vss}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1500 140 0 0 {name=pd L=0.5 W=5 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1520 110 1550 110 {lab=out}
C {devices/lab_pin.sym} 1550 110 0 1 {name=p151 sig_type=std_logic lab=out}
N 1520 170 1550 170 {lab=vss}
C {devices/lab_pin.sym} 1550 170 0 1 {name=p152 sig_type=std_logic lab=vss}
N 1480 140 1450 140 {lab=enb}
C {devices/lab_pin.sym} 1450 140 0 0 {name=p153 sig_type=std_logic lab=enb}
N 1520 140 1550 140 {lab=vss}
C {devices/lab_pin.sym} 1550 140 0 1 {name=p154 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 1500 280 0 0 {name=rf
W=5.73
L=286.5000
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 1500 250 1470 250 {lab=g}
C {devices/lab_pin.sym} 1470 250 0 0 {name=p155 sig_type=std_logic lab=g}
N 1500 310 1470 310 {lab=out}
C {devices/lab_pin.sym} 1470 310 0 0 {name=p156 sig_type=std_logic lab=out}
N 1480 280 1450 280 {lab=vss}
C {devices/lab_pin.sym} 1450 280 0 0 {name=p157 sig_type=std_logic lab=vss}
