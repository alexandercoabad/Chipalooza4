v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_cf_bank - generated from the simulation netlist generators; signal nets wired, controls and supplies labelled} -400 -300 0 0 0.5 0.5 {}
C {devices/iopin.sym} -700 0 0 0 {name=p1 lab=g}
C {devices/iopin.sym} -700 30 0 0 {name=p2 lab=out}
C {devices/iopin.sym} -700 60 0 0 {name=p3 lab=l1}
C {devices/iopin.sym} -700 90 0 0 {name=p4 lab=l2}
C {devices/iopin.sym} -700 120 0 0 {name=p5 lab=l3}
C {devices/iopin.sym} -700 150 0 0 {name=p6 lab=lb1}
C {devices/iopin.sym} -700 180 0 0 {name=p7 lab=lb2}
C {devices/iopin.sym} -700 210 0 0 {name=p8 lab=lb3}
C {devices/iopin.sym} -700 240 0 0 {name=p9 lab=vdda}
C {devices/iopin.sym} -700 270 0 0 {name=p10 lab=vss}
C {v2_tg_cf.sym} 180 0 0 0 {name=xfb1}
N 0 20 -30 20 {lab=l1}
C {devices/lab_pin.sym} -30 20 0 0 {name=p11 sig_type=std_logic lab=l1}
N 360 -20 390 -20 {lab=lb1}
C {devices/lab_pin.sym} 390 -20 0 1 {name=p12 sig_type=std_logic lab=lb1}
N 360 0 390 0 {lab=vdda}
C {devices/lab_pin.sym} 390 0 0 1 {name=p13 sig_type=std_logic lab=vdda}
N 360 20 390 20 {lab=vss}
C {devices/lab_pin.sym} 390 20 0 1 {name=p14 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} -120 -110 0 0 {name=Cfb1 model=cap_mim_m3_1 W=22.36 L=22.36 MF=1 spiceprefix=X}
N 0 -20 -60 -20 {}
N -60 -20 -60 -80 {}
N -60 -80 -120 -80 {}
N 0 0 -200 0 {}
N -120 -140 520 -140 {}
C {v2_tg_cf.sym} 180 240 0 0 {name=xfb2}
N 0 260 -30 260 {lab=l2}
C {devices/lab_pin.sym} -30 260 0 0 {name=p15 sig_type=std_logic lab=l2}
N 360 220 390 220 {lab=lb2}
C {devices/lab_pin.sym} 390 220 0 1 {name=p16 sig_type=std_logic lab=lb2}
N 360 240 390 240 {lab=vdda}
C {devices/lab_pin.sym} 390 240 0 1 {name=p17 sig_type=std_logic lab=vdda}
N 360 260 390 260 {lab=vss}
C {devices/lab_pin.sym} 390 260 0 1 {name=p18 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} -120 130 0 0 {name=Cfb2 model=cap_mim_m3_1 W=44.72 L=44.72 MF=1 spiceprefix=X}
N 0 220 -60 220 {}
N -60 220 -60 160 {}
N -60 160 -120 160 {}
N 0 240 -200 240 {}
N -120 100 520 100 {}
C {v2_tg_cf.sym} 180 480 0 0 {name=xfb3}
N 0 500 -30 500 {lab=l3}
C {devices/lab_pin.sym} -30 500 0 0 {name=p19 sig_type=std_logic lab=l3}
N 360 460 390 460 {lab=lb3}
C {devices/lab_pin.sym} 390 460 0 1 {name=p20 sig_type=std_logic lab=lb3}
N 360 480 390 480 {lab=vdda}
C {devices/lab_pin.sym} 390 480 0 1 {name=p21 sig_type=std_logic lab=vdda}
N 360 500 390 500 {lab=vss}
C {devices/lab_pin.sym} 390 500 0 1 {name=p22 sig_type=std_logic lab=vss}
C {sky130_fd_pr/cap_mim_m3_1.sym} -120 370 0 0 {name=Cfb3 model=cap_mim_m3_1 W=89.44 L=89.44 MF=1 spiceprefix=X}
N 0 460 -60 460 {}
N -60 460 -60 400 {}
N -60 400 -120 400 {}
N 0 480 -200 480 {}
N -120 340 520 340 {}
N -200 0 -200 240 {}
N -200 240 -200 480 {}
C {devices/lab_pin.sym} -200 0 0 0 {name=p23 sig_type=std_logic lab=out}
N 520 -140 520 100 {}
N 520 100 520 340 {}
C {devices/lab_pin.sym} 520 -140 0 1 {name=p24 sig_type=std_logic lab=g}
