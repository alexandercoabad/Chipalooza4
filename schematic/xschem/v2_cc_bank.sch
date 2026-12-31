v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_cc_bank - generated from the simulation netlist generators; signal nets wired, controls and supplies labelled} -400 -300 0 0 0.5 0.5 {}
C {devices/iopin.sym} -700 0 0 0 {name=p1 lab=in}
C {devices/iopin.sym} -700 30 0 0 {name=p2 lab=a}
C {devices/iopin.sym} -700 60 0 0 {name=p3 lab=h1}
C {devices/iopin.sym} -700 90 0 0 {name=p4 lab=h2}
C {devices/iopin.sym} -700 120 0 0 {name=p5 lab=h3}
C {devices/iopin.sym} -700 150 0 0 {name=p6 lab=hb1}
C {devices/iopin.sym} -700 180 0 0 {name=p7 lab=hb2}
C {devices/iopin.sym} -700 210 0 0 {name=p8 lab=hb3}
C {devices/iopin.sym} -700 240 0 0 {name=p9 lab=vdda}
C {devices/iopin.sym} -700 270 0 0 {name=p10 lab=vss}
C {v2_tg_cc.sym} 180 0 0 0 {name=xcb1}
N 0 20 -30 20 {lab=h1}
C {devices/lab_pin.sym} -30 20 0 0 {name=p11 sig_type=std_logic lab=h1}
N 360 -20 390 -20 {lab=hb1}
C {devices/lab_pin.sym} 390 -20 0 1 {name=p12 sig_type=std_logic lab=hb1}
N 360 0 390 0 {lab=vdda}
C {devices/lab_pin.sym} 390 0 0 1 {name=p13 sig_type=std_logic lab=vdda}
N 360 20 390 20 {lab=vss}
C {devices/lab_pin.sym} 390 20 0 1 {name=p14 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} -160 60 0 0 {name=Ccb1 model=cap_mim_m3_1 W=70.71 L=70.71 MF=1 spiceprefix=X}
N 0 -20 -260 -20 {}
N 0 0 -160 0 {}
N -160 0 -160 30 {}
N -160 90 520 90 {}
C {v2_tg_cc.sym} 180 200 0 0 {name=xcb2}
N 0 220 -30 220 {lab=h2}
C {devices/lab_pin.sym} -30 220 0 0 {name=p15 sig_type=std_logic lab=h2}
N 360 180 390 180 {lab=hb2}
C {devices/lab_pin.sym} 390 180 0 1 {name=p16 sig_type=std_logic lab=hb2}
N 360 200 390 200 {lab=vdda}
C {devices/lab_pin.sym} 390 200 0 1 {name=p17 sig_type=std_logic lab=vdda}
N 360 220 390 220 {lab=vss}
C {devices/lab_pin.sym} 390 220 0 1 {name=p18 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} -160 260 0 0 {name=Ccb2 model=cap_mim_m3_1 W=122.47 L=122.47 MF=1 spiceprefix=X}
N 0 180 -260 180 {}
N 0 200 -160 200 {}
N -160 200 -160 230 {}
N -160 290 520 290 {}
C {v2_tg_cc.sym} 180 400 0 0 {name=xcb3}
N 0 420 -30 420 {lab=h3}
C {devices/lab_pin.sym} -30 420 0 0 {name=p19 sig_type=std_logic lab=h3}
N 360 380 390 380 {lab=hb3}
C {devices/lab_pin.sym} 390 380 0 1 {name=p20 sig_type=std_logic lab=hb3}
N 360 400 390 400 {lab=vdda}
C {devices/lab_pin.sym} 390 400 0 1 {name=p21 sig_type=std_logic lab=vdda}
N 360 420 390 420 {lab=vss}
C {devices/lab_pin.sym} 390 420 0 1 {name=p22 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} -160 460 0 0 {name=Ccb3 model=cap_mim_m3_1 W=158.11 L=158.11 MF=1 spiceprefix=X}
N 0 380 -260 380 {}
N 0 400 -160 400 {}
N -160 400 -160 430 {}
N -160 490 520 490 {}
N -260 -20 -260 180 {}
N -260 180 -260 380 {}
C {devices/lab_pin.sym} -260 -20 0 0 {name=p23 sig_type=std_logic lab=in}
N 520 90 520 290 {}
N 520 290 520 490 {}
C {devices/lab_pin.sym} 520 490 0 1 {name=p24 sig_type=std_logic lab=a}
