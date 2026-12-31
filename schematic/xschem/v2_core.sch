v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_core - generated from the simulation netlist generators; the parallel unit devices of each row share one bus per net} -300 -250 0 0 0.5 0.5 {}
C {devices/iopin.sym} -700 0 0 0 {name=p1 lab=g}
C {devices/iopin.sym} -700 30 0 0 {name=p2 lab=out}
C {devices/iopin.sym} -700 60 0 0 {name=p3 lab=vdda}
C {devices/iopin.sym} -700 90 0 0 {name=p4 lab=vss}
C {devices/iopin.sym} -700 120 0 0 {name=p5 lab=en}
C {devices/iopin.sym} -700 150 0 0 {name=p6 lab=enb}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 0 0 0 {name=hp_0 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 80 0 0 0 {name=hp_1 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 160 0 0 0 {name=hp_2 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 240 0 0 0 {name=hp_3 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 320 0 0 0 {name=hp_4 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 400 0 0 0 {name=hp_5 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 480 0 0 0 {name=hp_6 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 560 0 0 0 {name=hp_7 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 640 0 0 0 {name=hp_8 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 720 0 0 0 {name=hp_9 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 800 0 0 0 {name=hp_10 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 880 0 0 0 {name=hp_11 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 960 0 0 0 {name=hp_12 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1040 0 0 0 {name=hp_13 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1120 0 0 0 {name=hp_14 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1200 0 0 0 {name=hp_15 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1280 0 0 0 {name=hp_16 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1360 0 0 0 {name=hp_17 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 1440 0 0 0 {name=hp_18 L=0.5 W=15.7895 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N -20 0 -20 70 {}
N 60 0 60 70 {}
N 140 0 140 70 {}
N 220 0 220 70 {}
N 300 0 300 70 {}
N 380 0 380 70 {}
N 460 0 460 70 {}
N 540 0 540 70 {}
N 620 0 620 70 {}
N 700 0 700 70 {}
N 780 0 780 70 {}
N 860 0 860 70 {}
N 940 0 940 70 {}
N 1020 0 1020 70 {}
N 1100 0 1100 70 {}
N 1180 0 1180 70 {}
N 1260 0 1260 70 {}
N 1340 0 1340 70 {}
N 1420 0 1420 70 {}
N 20 -30 100 -30 {}
N 100 -30 180 -30 {}
N 180 -30 260 -30 {}
N 260 -30 340 -30 {}
N 340 -30 420 -30 {}
N 420 -30 500 -30 {}
N 500 -30 580 -30 {}
N 580 -30 660 -30 {}
N 660 -30 740 -30 {}
N 740 -30 820 -30 {}
N 820 -30 900 -30 {}
N 900 -30 980 -30 {}
N 980 -30 1060 -30 {}
N 1060 -30 1140 -30 {}
N 1140 -30 1220 -30 {}
N 1220 -30 1300 -30 {}
N 1300 -30 1380 -30 {}
N 1380 -30 1460 -30 {}
N 20 30 100 30 {}
N 100 30 180 30 {}
N 180 30 260 30 {}
N 260 30 340 30 {}
N 340 30 420 30 {}
N 420 30 500 30 {}
N 500 30 580 30 {}
N 580 30 660 30 {}
N 660 30 740 30 {}
N 740 30 820 30 {}
N 820 30 900 30 {}
N 900 30 980 30 {}
N 980 30 1060 30 {}
N 1060 30 1140 30 {}
N 1140 30 1220 30 {}
N 1220 30 1300 30 {}
N 1300 30 1380 30 {}
N 1380 30 1460 30 {}
N -20 70 60 70 {}
N 60 70 140 70 {}
N 140 70 220 70 {}
N 220 70 300 70 {}
N 300 70 380 70 {}
N 380 70 460 70 {}
N 460 70 540 70 {}
N 540 70 620 70 {}
N 620 70 700 70 {}
N 700 70 780 70 {}
N 780 70 860 70 {}
N 860 70 940 70 {}
N 940 70 1020 70 {}
N 1020 70 1100 70 {}
N 1100 70 1180 70 {}
N 1180 70 1260 70 {}
N 1260 70 1340 70 {}
N 1340 70 1420 70 {}
N 20 0 20 -30 {}
N 100 0 100 -30 {}
N 180 0 180 -30 {}
N 260 0 260 -30 {}
N 340 0 340 -30 {}
N 420 0 420 -30 {}
N 500 0 500 -30 {}
N 580 0 580 -30 {}
N 660 0 660 -30 {}
N 740 0 740 -30 {}
N 820 0 820 -30 {}
N 900 0 900 -30 {}
N 980 0 980 -30 {}
N 1060 0 1060 -30 {}
N 1140 0 1140 -30 {}
N 1220 0 1220 -30 {}
N 1300 0 1300 -30 {}
N 1380 0 1380 -30 {}
N 1460 0 1460 -30 {}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 0 200 0 0 {name=p_0 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 80 200 0 0 {name=p_1 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 160 200 0 0 {name=p_2 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 240 200 0 0 {name=p_3 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 320 200 0 0 {name=p_4 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 400 200 0 0 {name=p_5 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 480 200 0 0 {name=p_6 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/pfet_g5v0d10v5.sym} 560 200 0 0 {name=p_7 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=pfet_g5v0d10v5 spiceprefix=X}
N -20 200 -20 270 {}
N 60 200 60 270 {}
N 140 200 140 270 {}
N 220 200 220 270 {}
N 300 200 300 270 {}
N 380 200 380 270 {}
N 460 200 460 270 {}
N 540 200 540 270 {}
N 20 170 100 170 {}
N 100 170 180 170 {}
N 180 170 260 170 {}
N 260 170 340 170 {}
N 340 170 420 170 {}
N 420 170 500 170 {}
N 500 170 580 170 {}
N 20 230 100 230 {}
N 100 230 180 230 {}
N 180 230 260 230 {}
N 260 230 340 230 {}
N 340 230 420 230 {}
N 420 230 500 230 {}
N 500 230 580 230 {}
N -20 270 60 270 {}
N 60 270 140 270 {}
N 140 270 220 270 {}
N 220 270 300 270 {}
N 300 270 380 270 {}
N 380 270 460 270 {}
N 460 270 540 270 {}
N 20 200 20 170 {}
N 100 200 100 170 {}
N 180 200 180 170 {}
N 260 200 260 170 {}
N 340 200 340 170 {}
N 420 200 420 170 {}
N 500 200 500 170 {}
N 580 200 580 170 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 400 0 0 {name=n_0 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 80 400 0 0 {name=n_1 L=2.0 W=16.0000 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N -20 400 -20 330 {}
N 60 400 60 330 {}
N 20 370 100 370 {}
N 20 430 100 430 {}
N -20 330 60 330 {}
N 50 470 130 470 {}
N 20 400 50 400 {}
N 50 400 50 470 {}
N 100 400 130 400 {}
N 130 400 130 470 {}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 0 600 0 0 {name=hn_0 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 80 600 0 0 {name=hn_1 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 160 600 0 0 {name=hn_2 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 240 600 0 0 {name=hn_3 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 320 600 0 0 {name=hn_4 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 400 600 0 0 {name=hn_5 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 480 600 0 0 {name=hn_6 L=0.5 W=14.2857 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N -20 600 -20 670 {}
N 60 600 60 670 {}
N 140 600 140 670 {}
N 220 600 220 670 {}
N 300 600 300 670 {}
N 380 600 380 670 {}
N 460 600 460 670 {}
N 20 570 100 570 {}
N 100 570 180 570 {}
N 180 570 260 570 {}
N 260 570 340 570 {}
N 340 570 420 570 {}
N 420 570 500 570 {}
N 20 630 100 630 {}
N 100 630 180 630 {}
N 180 630 260 630 {}
N 260 630 340 630 {}
N 340 630 420 630 {}
N 420 630 500 630 {}
N -20 670 60 670 {}
N 60 670 140 670 {}
N 140 670 220 670 {}
N 220 670 300 670 {}
N 300 670 380 670 {}
N 380 670 460 670 {}
N 20 600 20 630 {}
N 100 600 100 630 {}
N 180 600 180 630 {}
N 260 600 260 630 {}
N 340 600 340 630 {}
N 420 600 420 630 {}
N 500 600 500 630 {}
N -60 30 20 30 {}
N -60 30 -60 170 {}
N -60 170 20 170 {}
C {devices/lab_pin.sym} -60 30 0 0 {name=p7 sig_type=std_logic lab=vcp}
N -60 230 20 230 {}
N -60 230 -60 370 {}
N -60 370 20 370 {}
N -60 430 20 430 {}
N -60 430 -60 570 {}
N -60 570 20 570 {}
C {devices/lab_pin.sym} -60 430 0 0 {name=p8 sig_type=std_logic lab=vcn}
N -120 -30 20 -30 {}
C {devices/lab_pin.sym} -120 -30 0 0 {name=p9 sig_type=std_logic lab=vdda}
N -120 630 20 630 {}
C {devices/lab_pin.sym} -120 630 0 0 {name=p10 sig_type=std_logic lab=vss}
N 1420 70 1460 70 {}
C {devices/lab_pin.sym} 1460 70 0 1 {name=p11 sig_type=std_logic lab=enb}
N 460 670 500 670 {}
C {devices/lab_pin.sym} 500 670 0 1 {name=p12 sig_type=std_logic lab=en}
N 130 470 170 470 {}
C {devices/lab_pin.sym} 170 470 0 1 {name=p13 sig_type=std_logic lab=vss}
N 540 270 700 270 {}
N 60 330 700 330 {}
N 700 270 700 300 {}
N 700 300 700 330 {}
C {devices/lab_pin.sym} 700 330 0 1 {name=p14 sig_type=std_logic lab=g}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 820 330 0 0 {name=rf
W=5.73
L=286.5000
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 700 300 820 300 {}
N 820 360 1000 360 {}
N 800 330 760 330 {}
C {devices/lab_pin.sym} 760 330 0 0 {name=p15 sig_type=std_logic lab=vss}
N 580 230 1000 230 {}
N 1000 230 1000 300 {}
N 1000 300 1000 360 {}
C {devices/lab_pin.sym} 1000 230 0 1 {name=p16 sig_type=std_logic lab=out}
C {sky130_fd_pr/nfet_g5v0d10v5.sym} 1150 330 0 0 {name=pd L=0.5 W=5 nf=1 mult=1 ad="expr('int((@nf + 1)/2) * @W / @nf * 0.29')" pd="expr('2*int((@nf + 1)/2) * (@W / @nf + 0.29)')" as="expr('int((@nf + 2)/2) * @W / @nf * 0.29')" ps="expr('2*int((@nf + 2)/2) * (@W / @nf + 0.29)')" nrd="expr('0.29 / @W ')" nrs="expr('0.29 / @W ')" sa=0 sb=0 sd=0 model=nfet_g5v0d10v5 spiceprefix=X}
N 1000 300 1170 300 {}
N 1130 330 1090 330 {}
C {devices/lab_pin.sym} 1090 330 0 0 {name=p17 sig_type=std_logic lab=enb}
N 1170 330 1170 360 {}
N 1170 360 1210 360 {}
C {devices/lab_pin.sym} 1210 360 0 1 {name=p18 sig_type=std_logic lab=vss}
