v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_cc_bank - generated from the simulation netlist generators (nets connected by labels)} -400 -300 0 0 0.5 0.5 {}
C {devices/iopin.sym} -400 0 0 0 {name=p1 lab=in}
C {devices/iopin.sym} -400 30 0 0 {name=p2 lab=a}
C {devices/iopin.sym} -400 60 0 0 {name=p3 lab=h1}
C {devices/iopin.sym} -400 90 0 0 {name=p4 lab=h2}
C {devices/iopin.sym} -400 120 0 0 {name=p5 lab=h3}
C {devices/iopin.sym} -400 150 0 0 {name=p6 lab=hb1}
C {devices/iopin.sym} -400 180 0 0 {name=p7 lab=hb2}
C {devices/iopin.sym} -400 210 0 0 {name=p8 lab=hb3}
C {devices/iopin.sym} -400 240 0 0 {name=p9 lab=vdda}
C {devices/iopin.sym} -400 270 0 0 {name=p10 lab=vss}
C {v2_tg_cc.sym} 800 -40 0 0 {name=xcb1}
N 620 -60 590 -60 {lab=in}
C {devices/lab_pin.sym} 590 -60 0 0 {name=p11 sig_type=std_logic lab=in}
N 620 -40 590 -40 {lab=cm1}
C {devices/lab_pin.sym} 590 -40 0 0 {name=p12 sig_type=std_logic lab=cm1}
N 620 -20 590 -20 {lab=h1}
C {devices/lab_pin.sym} 590 -20 0 0 {name=p13 sig_type=std_logic lab=h1}
N 980 -60 1010 -60 {lab=hb1}
C {devices/lab_pin.sym} 1010 -60 0 1 {name=p14 sig_type=std_logic lab=hb1}
N 980 -40 1010 -40 {lab=vdda}
C {devices/lab_pin.sym} 1010 -40 0 1 {name=p15 sig_type=std_logic lab=vdda}
N 980 -20 1010 -20 {lab=vss}
C {devices/lab_pin.sym} 1010 -20 0 1 {name=p16 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1300 -40 0 0 {name=Ccb1 model=cap_mim_m3_1 W=70.71 L=70.71 MF=1 spiceprefix=X}
N 1300 -70 1270 -70 {lab=cm1}
C {devices/lab_pin.sym} 1270 -70 0 0 {name=p17 sig_type=std_logic lab=cm1}
N 1300 -10 1270 -10 {lab=a}
C {devices/lab_pin.sym} 1270 -10 0 0 {name=p18 sig_type=std_logic lab=a}
C {v2_tg_cc.sym} 800 220 0 0 {name=xcb2}
N 620 200 590 200 {lab=in}
C {devices/lab_pin.sym} 590 200 0 0 {name=p19 sig_type=std_logic lab=in}
N 620 220 590 220 {lab=cm2}
C {devices/lab_pin.sym} 590 220 0 0 {name=p20 sig_type=std_logic lab=cm2}
N 620 240 590 240 {lab=h2}
C {devices/lab_pin.sym} 590 240 0 0 {name=p21 sig_type=std_logic lab=h2}
N 980 200 1010 200 {lab=hb2}
C {devices/lab_pin.sym} 1010 200 0 1 {name=p22 sig_type=std_logic lab=hb2}
N 980 220 1010 220 {lab=vdda}
C {devices/lab_pin.sym} 1010 220 0 1 {name=p23 sig_type=std_logic lab=vdda}
N 980 240 1010 240 {lab=vss}
C {devices/lab_pin.sym} 1010 240 0 1 {name=p24 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1300 220 0 0 {name=Ccb2 model=cap_mim_m3_1 W=122.47 L=122.47 MF=1 spiceprefix=X}
N 1300 190 1270 190 {lab=cm2}
C {devices/lab_pin.sym} 1270 190 0 0 {name=p25 sig_type=std_logic lab=cm2}
N 1300 250 1270 250 {lab=a}
C {devices/lab_pin.sym} 1270 250 0 0 {name=p26 sig_type=std_logic lab=a}
C {v2_tg_cc.sym} 800 480 0 0 {name=xcb3}
N 620 460 590 460 {lab=in}
C {devices/lab_pin.sym} 590 460 0 0 {name=p27 sig_type=std_logic lab=in}
N 620 480 590 480 {lab=cm3}
C {devices/lab_pin.sym} 590 480 0 0 {name=p28 sig_type=std_logic lab=cm3}
N 620 500 590 500 {lab=h3}
C {devices/lab_pin.sym} 590 500 0 0 {name=p29 sig_type=std_logic lab=h3}
N 980 460 1010 460 {lab=hb3}
C {devices/lab_pin.sym} 1010 460 0 1 {name=p30 sig_type=std_logic lab=hb3}
N 980 480 1010 480 {lab=vdda}
C {devices/lab_pin.sym} 1010 480 0 1 {name=p31 sig_type=std_logic lab=vdda}
N 980 500 1010 500 {lab=vss}
C {devices/lab_pin.sym} 1010 500 0 1 {name=p32 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} 1300 480 0 0 {name=Ccb3 model=cap_mim_m3_1 W=158.11 L=158.11 MF=1 spiceprefix=X}
N 1300 450 1270 450 {lab=cm3}
C {devices/lab_pin.sym} 1270 450 0 0 {name=p33 sig_type=std_logic lab=cm3}
N 1300 510 1270 510 {lab=a}
C {devices/lab_pin.sym} 1270 510 0 0 {name=p34 sig_type=std_logic lab=a}
