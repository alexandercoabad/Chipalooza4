v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_cf_bank - generated from the simulation netlist generators (nets connected by labels)} -400 -300 0 0 0.5 0.5 {}
C {devices/iopin.sym} -400 0 0 0 {name=p1 lab=g}
C {devices/iopin.sym} -400 30 0 0 {name=p2 lab=out}
C {devices/iopin.sym} -400 60 0 0 {name=p3 lab=l1}
C {devices/iopin.sym} -400 90 0 0 {name=p4 lab=l2}
C {devices/iopin.sym} -400 120 0 0 {name=p5 lab=l3}
C {devices/iopin.sym} -400 150 0 0 {name=p6 lab=lb1}
C {devices/iopin.sym} -400 180 0 0 {name=p7 lab=lb2}
C {devices/iopin.sym} -400 210 0 0 {name=p8 lab=lb3}
C {devices/iopin.sym} -400 240 0 0 {name=p9 lab=vdda}
C {devices/iopin.sym} -400 270 0 0 {name=p10 lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} 600 -40 0 0 {name=Cfb1 model=cap_mim_m3_1 W=22.36 L=22.36 MF=1 spiceprefix=X}
N 600 -70 570 -70 {lab=g}
C {devices/lab_pin.sym} 570 -70 0 0 {name=p11 sig_type=std_logic lab=g}
N 600 -10 570 -10 {lab=fm1}
C {devices/lab_pin.sym} 570 -10 0 0 {name=p12 sig_type=std_logic lab=fm1}
C {v2_tg_cf.sym} 1100 -40 0 0 {name=xfb1}
N 920 -60 890 -60 {lab=fm1}
C {devices/lab_pin.sym} 890 -60 0 0 {name=p13 sig_type=std_logic lab=fm1}
N 920 -40 890 -40 {lab=out}
C {devices/lab_pin.sym} 890 -40 0 0 {name=p14 sig_type=std_logic lab=out}
N 920 -20 890 -20 {lab=l1}
C {devices/lab_pin.sym} 890 -20 0 0 {name=p15 sig_type=std_logic lab=l1}
N 1280 -60 1310 -60 {lab=lb1}
C {devices/lab_pin.sym} 1310 -60 0 1 {name=p16 sig_type=std_logic lab=lb1}
N 1280 -40 1310 -40 {lab=vdda}
C {devices/lab_pin.sym} 1310 -40 0 1 {name=p17 sig_type=std_logic lab=vdda}
N 1280 -20 1310 -20 {lab=vss}
C {devices/lab_pin.sym} 1310 -20 0 1 {name=p18 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} 600 220 0 0 {name=Cfb2 model=cap_mim_m3_1 W=44.72 L=44.72 MF=1 spiceprefix=X}
N 600 190 570 190 {lab=g}
C {devices/lab_pin.sym} 570 190 0 0 {name=p19 sig_type=std_logic lab=g}
N 600 250 570 250 {lab=fm2}
C {devices/lab_pin.sym} 570 250 0 0 {name=p20 sig_type=std_logic lab=fm2}
C {v2_tg_cf.sym} 1100 220 0 0 {name=xfb2}
N 920 200 890 200 {lab=fm2}
C {devices/lab_pin.sym} 890 200 0 0 {name=p21 sig_type=std_logic lab=fm2}
N 920 220 890 220 {lab=out}
C {devices/lab_pin.sym} 890 220 0 0 {name=p22 sig_type=std_logic lab=out}
N 920 240 890 240 {lab=l2}
C {devices/lab_pin.sym} 890 240 0 0 {name=p23 sig_type=std_logic lab=l2}
N 1280 200 1310 200 {lab=lb2}
C {devices/lab_pin.sym} 1310 200 0 1 {name=p24 sig_type=std_logic lab=lb2}
N 1280 220 1310 220 {lab=vdda}
C {devices/lab_pin.sym} 1310 220 0 1 {name=p25 sig_type=std_logic lab=vdda}
N 1280 240 1310 240 {lab=vss}
C {devices/lab_pin.sym} 1310 240 0 1 {name=p26 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} 600 480 0 0 {name=Cfb3 model=cap_mim_m3_1 W=89.44 L=89.44 MF=1 spiceprefix=X}
N 600 450 570 450 {lab=g}
C {devices/lab_pin.sym} 570 450 0 0 {name=p27 sig_type=std_logic lab=g}
N 600 510 570 510 {lab=fm3}
C {devices/lab_pin.sym} 570 510 0 0 {name=p28 sig_type=std_logic lab=fm3}
C {v2_tg_cf.sym} 1100 480 0 0 {name=xfb3}
N 920 460 890 460 {lab=fm3}
C {devices/lab_pin.sym} 890 460 0 0 {name=p29 sig_type=std_logic lab=fm3}
N 920 480 890 480 {lab=out}
C {devices/lab_pin.sym} 890 480 0 0 {name=p30 sig_type=std_logic lab=out}
N 920 500 890 500 {lab=l3}
C {devices/lab_pin.sym} 890 500 0 0 {name=p31 sig_type=std_logic lab=l3}
N 1280 460 1310 460 {lab=lb3}
C {devices/lab_pin.sym} 1310 460 0 1 {name=p32 sig_type=std_logic lab=lb3}
N 1280 480 1310 480 {lab=vdda}
C {devices/lab_pin.sym} 1310 480 0 1 {name=p33 sig_type=std_logic lab=vdda}
N 1280 500 1310 500 {lab=vss}
C {devices/lab_pin.sym} 1310 500 0 1 {name=p34 sig_type=std_logic lab=vss}
