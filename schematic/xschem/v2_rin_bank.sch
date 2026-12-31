v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_rin_bank - generated from the simulation netlist generators; signal nets wired, controls and supplies labelled} -400 -300 0 0 0.5 0.5 {}
C {devices/iopin.sym} -700 0 0 0 {name=p1 lab=a}
C {devices/iopin.sym} -700 30 0 0 {name=p2 lab=g}
C {devices/iopin.sym} -700 60 0 0 {name=p3 lab=s0}
C {devices/iopin.sym} -700 90 0 0 {name=p4 lab=s1}
C {devices/iopin.sym} -700 120 0 0 {name=p5 lab=s2}
C {devices/iopin.sym} -700 150 0 0 {name=p6 lab=s3}
C {devices/iopin.sym} -700 180 0 0 {name=p7 lab=s4}
C {devices/iopin.sym} -700 210 0 0 {name=p8 lab=s5}
C {devices/iopin.sym} -700 240 0 0 {name=p9 lab=s6}
C {devices/iopin.sym} -700 270 0 0 {name=p10 lab=s7}
C {devices/iopin.sym} -700 300 0 0 {name=p11 lab=sb0}
C {devices/iopin.sym} -700 330 0 0 {name=p12 lab=sb1}
C {devices/iopin.sym} -700 360 0 0 {name=p13 lab=sb2}
C {devices/iopin.sym} -700 390 0 0 {name=p14 lab=sb3}
C {devices/iopin.sym} -700 420 0 0 {name=p15 lab=sb4}
C {devices/iopin.sym} -700 450 0 0 {name=p16 lab=sb5}
C {devices/iopin.sym} -700 480 0 0 {name=p17 lab=sb6}
C {devices/iopin.sym} -700 510 0 0 {name=p18 lab=sb7}
C {devices/iopin.sym} -700 540 0 0 {name=p19 lab=vdda}
C {devices/iopin.sym} -700 570 0 0 {name=p20 lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 0 0 0 0 {name=rin0
W=5.73
L=69.0498
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N -20 0 -60 0 {}
C {devices/lab_pin.sym} -60 0 0 0 {name=p21 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 180 80 0 0 {name=xg0}
N 0 100 -30 100 {lab=s0}
C {devices/lab_pin.sym} -30 100 0 0 {name=p22 sig_type=std_logic lab=s0}
N 360 60 390 60 {lab=sb0}
C {devices/lab_pin.sym} 390 60 0 1 {name=p23 sig_type=std_logic lab=sb0}
N 360 80 390 80 {lab=vdda}
C {devices/lab_pin.sym} 390 80 0 1 {name=p24 sig_type=std_logic lab=vdda}
N 360 100 390 100 {lab=vss}
C {devices/lab_pin.sym} 390 100 0 1 {name=p25 sig_type=std_logic lab=vss}
N 0 30 0 60 {}
N 0 80 -160 80 {}
N 0 -30 520 -30 {}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 0 200 0 0 {name=rin1
W=5.73
L=53.5822
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N -20 200 -60 200 {}
C {devices/lab_pin.sym} -60 200 0 0 {name=p26 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 180 280 0 0 {name=xg1}
N 0 300 -30 300 {lab=s1}
C {devices/lab_pin.sym} -30 300 0 0 {name=p27 sig_type=std_logic lab=s1}
N 360 260 390 260 {lab=sb1}
C {devices/lab_pin.sym} 390 260 0 1 {name=p28 sig_type=std_logic lab=sb1}
N 360 280 390 280 {lab=vdda}
C {devices/lab_pin.sym} 390 280 0 1 {name=p29 sig_type=std_logic lab=vdda}
N 360 300 390 300 {lab=vss}
C {devices/lab_pin.sym} 390 300 0 1 {name=p30 sig_type=std_logic lab=vss}
N 0 230 0 260 {}
N 0 280 -160 280 {}
N 0 170 520 170 {}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 0 400 0 0 {name=rin2
W=5.73
L=41.3125
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N -20 400 -60 400 {}
C {devices/lab_pin.sym} -60 400 0 0 {name=p31 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 180 480 0 0 {name=xg2}
N 0 500 -30 500 {lab=s2}
C {devices/lab_pin.sym} -30 500 0 0 {name=p32 sig_type=std_logic lab=s2}
N 360 460 390 460 {lab=sb2}
C {devices/lab_pin.sym} 390 460 0 1 {name=p33 sig_type=std_logic lab=sb2}
N 360 480 390 480 {lab=vdda}
C {devices/lab_pin.sym} 390 480 0 1 {name=p34 sig_type=std_logic lab=vdda}
N 360 500 390 500 {lab=vss}
C {devices/lab_pin.sym} 390 500 0 1 {name=p35 sig_type=std_logic lab=vss}
N 0 430 0 460 {}
N 0 480 -160 480 {}
N 0 370 520 370 {}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 0 600 0 0 {name=rin3
W=5.73
L=31.5531
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N -20 600 -60 600 {}
C {devices/lab_pin.sym} -60 600 0 0 {name=p36 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 180 680 0 0 {name=xg3}
N 0 700 -30 700 {lab=s3}
C {devices/lab_pin.sym} -30 700 0 0 {name=p37 sig_type=std_logic lab=s3}
N 360 660 390 660 {lab=sb3}
C {devices/lab_pin.sym} 390 660 0 1 {name=p38 sig_type=std_logic lab=sb3}
N 360 680 390 680 {lab=vdda}
C {devices/lab_pin.sym} 390 680 0 1 {name=p39 sig_type=std_logic lab=vdda}
N 360 700 390 700 {lab=vss}
C {devices/lab_pin.sym} 390 700 0 1 {name=p40 sig_type=std_logic lab=vss}
N 0 630 0 660 {}
N 0 680 -160 680 {}
N 0 570 520 570 {}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 0 800 0 0 {name=rin4
W=5.73
L=23.8000
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N -20 800 -60 800 {}
C {devices/lab_pin.sym} -60 800 0 0 {name=p41 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 180 880 0 0 {name=xg4}
N 0 900 -30 900 {lab=s4}
C {devices/lab_pin.sym} -30 900 0 0 {name=p42 sig_type=std_logic lab=s4}
N 360 860 390 860 {lab=sb4}
C {devices/lab_pin.sym} 390 860 0 1 {name=p43 sig_type=std_logic lab=sb4}
N 360 880 390 880 {lab=vdda}
C {devices/lab_pin.sym} 390 880 0 1 {name=p44 sig_type=std_logic lab=vdda}
N 360 900 390 900 {lab=vss}
C {devices/lab_pin.sym} 390 900 0 1 {name=p45 sig_type=std_logic lab=vss}
N 0 830 0 860 {}
N 0 880 -160 880 {}
N 0 770 520 770 {}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 0 1000 0 0 {name=rin5
W=5.73
L=17.6383
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N -20 1000 -60 1000 {}
C {devices/lab_pin.sym} -60 1000 0 0 {name=p46 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 180 1080 0 0 {name=xg5}
N 0 1100 -30 1100 {lab=s5}
C {devices/lab_pin.sym} -30 1100 0 0 {name=p47 sig_type=std_logic lab=s5}
N 360 1060 390 1060 {lab=sb5}
C {devices/lab_pin.sym} 390 1060 0 1 {name=p48 sig_type=std_logic lab=sb5}
N 360 1080 390 1080 {lab=vdda}
C {devices/lab_pin.sym} 390 1080 0 1 {name=p49 sig_type=std_logic lab=vdda}
N 360 1100 390 1100 {lab=vss}
C {devices/lab_pin.sym} 390 1100 0 1 {name=p50 sig_type=std_logic lab=vss}
N 0 1030 0 1060 {}
N 0 1080 -160 1080 {}
N 0 970 520 970 {}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 0 1200 0 0 {name=rin6
W=5.73
L=13.4697
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N -20 1200 -60 1200 {}
C {devices/lab_pin.sym} -60 1200 0 0 {name=p51 sig_type=std_logic lab=vss}
C {v2_tg_rin2x.sym} 180 1280 0 0 {name=xg6}
N 0 1300 -30 1300 {lab=s6}
C {devices/lab_pin.sym} -30 1300 0 0 {name=p52 sig_type=std_logic lab=s6}
N 360 1260 390 1260 {lab=sb6}
C {devices/lab_pin.sym} 390 1260 0 1 {name=p53 sig_type=std_logic lab=sb6}
N 360 1280 390 1280 {lab=vdda}
C {devices/lab_pin.sym} 390 1280 0 1 {name=p54 sig_type=std_logic lab=vdda}
N 360 1300 390 1300 {lab=vss}
C {devices/lab_pin.sym} 390 1300 0 1 {name=p55 sig_type=std_logic lab=vss}
N 0 1230 0 1260 {}
N 0 1280 -160 1280 {}
N 0 1170 520 1170 {}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 0 1400 0 0 {name=rin7
W=5.73
L=9.5731
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N -20 1400 -60 1400 {}
C {devices/lab_pin.sym} -60 1400 0 0 {name=p56 sig_type=std_logic lab=vss}
C {v2_tg_rin2x.sym} 180 1480 0 0 {name=xg7}
N 0 1500 -30 1500 {lab=s7}
C {devices/lab_pin.sym} -30 1500 0 0 {name=p57 sig_type=std_logic lab=s7}
N 360 1460 390 1460 {lab=sb7}
C {devices/lab_pin.sym} 390 1460 0 1 {name=p58 sig_type=std_logic lab=sb7}
N 360 1480 390 1480 {lab=vdda}
C {devices/lab_pin.sym} 390 1480 0 1 {name=p59 sig_type=std_logic lab=vdda}
N 360 1500 390 1500 {lab=vss}
C {devices/lab_pin.sym} 390 1500 0 1 {name=p60 sig_type=std_logic lab=vss}
N 0 1430 0 1460 {}
N 0 1480 -160 1480 {}
N 0 1370 520 1370 {}
N 520 -30 520 170 {}
N 520 170 520 370 {}
N 520 370 520 570 {}
N 520 570 520 770 {}
N 520 770 520 970 {}
N 520 970 520 1170 {}
N 520 1170 520 1370 {}
C {devices/lab_pin.sym} 520 -30 0 1 {name=p61 sig_type=std_logic lab=a}
N -160 80 -160 280 {}
N -160 280 -160 480 {}
N -160 480 -160 680 {}
N -160 680 -160 880 {}
N -160 880 -160 1080 {}
N -160 1080 -160 1280 {}
N -160 1280 -160 1480 {}
C {devices/lab_pin.sym} -160 80 0 0 {name=p62 sig_type=std_logic lab=g}
