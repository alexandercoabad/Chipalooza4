v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_rin_bank - generated from the simulation netlist generators (nets connected by labels)} -400 -300 0 0 0.5 0.5 {}
C {devices/iopin.sym} -400 0 0 0 {name=p1 lab=a}
C {devices/iopin.sym} -400 30 0 0 {name=p2 lab=g}
C {devices/iopin.sym} -400 60 0 0 {name=p3 lab=s0}
C {devices/iopin.sym} -400 90 0 0 {name=p4 lab=s1}
C {devices/iopin.sym} -400 120 0 0 {name=p5 lab=s2}
C {devices/iopin.sym} -400 150 0 0 {name=p6 lab=s3}
C {devices/iopin.sym} -400 180 0 0 {name=p7 lab=s4}
C {devices/iopin.sym} -400 210 0 0 {name=p8 lab=s5}
C {devices/iopin.sym} -400 240 0 0 {name=p9 lab=s6}
C {devices/iopin.sym} -400 270 0 0 {name=p10 lab=s7}
C {devices/iopin.sym} -400 300 0 0 {name=p11 lab=sb0}
C {devices/iopin.sym} -400 330 0 0 {name=p12 lab=sb1}
C {devices/iopin.sym} -400 360 0 0 {name=p13 lab=sb2}
C {devices/iopin.sym} -400 390 0 0 {name=p14 lab=sb3}
C {devices/iopin.sym} -400 420 0 0 {name=p15 lab=sb4}
C {devices/iopin.sym} -400 450 0 0 {name=p16 lab=sb5}
C {devices/iopin.sym} -400 480 0 0 {name=p17 lab=sb6}
C {devices/iopin.sym} -400 510 0 0 {name=p18 lab=sb7}
C {devices/iopin.sym} -400 540 0 0 {name=p19 lab=vdda}
C {devices/iopin.sym} -400 570 0 0 {name=p20 lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 600 -40 0 0 {name=rin0
W=5.73
L=69.0498
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 600 -70 570 -70 {lab=a}
C {devices/lab_pin.sym} 570 -70 0 0 {name=p21 sig_type=std_logic lab=a}
N 600 -10 570 -10 {lab=b0}
C {devices/lab_pin.sym} 570 -10 0 0 {name=p22 sig_type=std_logic lab=b0}
N 580 -40 550 -40 {lab=vss}
C {devices/lab_pin.sym} 550 -40 0 0 {name=p23 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 1100 -40 0 0 {name=xg0}
N 920 -60 890 -60 {lab=b0}
C {devices/lab_pin.sym} 890 -60 0 0 {name=p24 sig_type=std_logic lab=b0}
N 920 -40 890 -40 {lab=g}
C {devices/lab_pin.sym} 890 -40 0 0 {name=p25 sig_type=std_logic lab=g}
N 920 -20 890 -20 {lab=s0}
C {devices/lab_pin.sym} 890 -20 0 0 {name=p26 sig_type=std_logic lab=s0}
N 1280 -60 1310 -60 {lab=sb0}
C {devices/lab_pin.sym} 1310 -60 0 1 {name=p27 sig_type=std_logic lab=sb0}
N 1280 -40 1310 -40 {lab=vdda}
C {devices/lab_pin.sym} 1310 -40 0 1 {name=p28 sig_type=std_logic lab=vdda}
N 1280 -20 1310 -20 {lab=vss}
C {devices/lab_pin.sym} 1310 -20 0 1 {name=p29 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 600 220 0 0 {name=rin1
W=5.73
L=53.5822
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 600 190 570 190 {lab=a}
C {devices/lab_pin.sym} 570 190 0 0 {name=p30 sig_type=std_logic lab=a}
N 600 250 570 250 {lab=b1}
C {devices/lab_pin.sym} 570 250 0 0 {name=p31 sig_type=std_logic lab=b1}
N 580 220 550 220 {lab=vss}
C {devices/lab_pin.sym} 550 220 0 0 {name=p32 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 1100 220 0 0 {name=xg1}
N 920 200 890 200 {lab=b1}
C {devices/lab_pin.sym} 890 200 0 0 {name=p33 sig_type=std_logic lab=b1}
N 920 220 890 220 {lab=g}
C {devices/lab_pin.sym} 890 220 0 0 {name=p34 sig_type=std_logic lab=g}
N 920 240 890 240 {lab=s1}
C {devices/lab_pin.sym} 890 240 0 0 {name=p35 sig_type=std_logic lab=s1}
N 1280 200 1310 200 {lab=sb1}
C {devices/lab_pin.sym} 1310 200 0 1 {name=p36 sig_type=std_logic lab=sb1}
N 1280 220 1310 220 {lab=vdda}
C {devices/lab_pin.sym} 1310 220 0 1 {name=p37 sig_type=std_logic lab=vdda}
N 1280 240 1310 240 {lab=vss}
C {devices/lab_pin.sym} 1310 240 0 1 {name=p38 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 600 480 0 0 {name=rin2
W=5.73
L=41.3125
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 600 450 570 450 {lab=a}
C {devices/lab_pin.sym} 570 450 0 0 {name=p39 sig_type=std_logic lab=a}
N 600 510 570 510 {lab=b2}
C {devices/lab_pin.sym} 570 510 0 0 {name=p40 sig_type=std_logic lab=b2}
N 580 480 550 480 {lab=vss}
C {devices/lab_pin.sym} 550 480 0 0 {name=p41 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 1100 480 0 0 {name=xg2}
N 920 460 890 460 {lab=b2}
C {devices/lab_pin.sym} 890 460 0 0 {name=p42 sig_type=std_logic lab=b2}
N 920 480 890 480 {lab=g}
C {devices/lab_pin.sym} 890 480 0 0 {name=p43 sig_type=std_logic lab=g}
N 920 500 890 500 {lab=s2}
C {devices/lab_pin.sym} 890 500 0 0 {name=p44 sig_type=std_logic lab=s2}
N 1280 460 1310 460 {lab=sb2}
C {devices/lab_pin.sym} 1310 460 0 1 {name=p45 sig_type=std_logic lab=sb2}
N 1280 480 1310 480 {lab=vdda}
C {devices/lab_pin.sym} 1310 480 0 1 {name=p46 sig_type=std_logic lab=vdda}
N 1280 500 1310 500 {lab=vss}
C {devices/lab_pin.sym} 1310 500 0 1 {name=p47 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 600 740 0 0 {name=rin3
W=5.73
L=31.5531
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 600 710 570 710 {lab=a}
C {devices/lab_pin.sym} 570 710 0 0 {name=p48 sig_type=std_logic lab=a}
N 600 770 570 770 {lab=b3}
C {devices/lab_pin.sym} 570 770 0 0 {name=p49 sig_type=std_logic lab=b3}
N 580 740 550 740 {lab=vss}
C {devices/lab_pin.sym} 550 740 0 0 {name=p50 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 1100 740 0 0 {name=xg3}
N 920 720 890 720 {lab=b3}
C {devices/lab_pin.sym} 890 720 0 0 {name=p51 sig_type=std_logic lab=b3}
N 920 740 890 740 {lab=g}
C {devices/lab_pin.sym} 890 740 0 0 {name=p52 sig_type=std_logic lab=g}
N 920 760 890 760 {lab=s3}
C {devices/lab_pin.sym} 890 760 0 0 {name=p53 sig_type=std_logic lab=s3}
N 1280 720 1310 720 {lab=sb3}
C {devices/lab_pin.sym} 1310 720 0 1 {name=p54 sig_type=std_logic lab=sb3}
N 1280 740 1310 740 {lab=vdda}
C {devices/lab_pin.sym} 1310 740 0 1 {name=p55 sig_type=std_logic lab=vdda}
N 1280 760 1310 760 {lab=vss}
C {devices/lab_pin.sym} 1310 760 0 1 {name=p56 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 600 1000 0 0 {name=rin4
W=5.73
L=23.8000
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 600 970 570 970 {lab=a}
C {devices/lab_pin.sym} 570 970 0 0 {name=p57 sig_type=std_logic lab=a}
N 600 1030 570 1030 {lab=b4}
C {devices/lab_pin.sym} 570 1030 0 0 {name=p58 sig_type=std_logic lab=b4}
N 580 1000 550 1000 {lab=vss}
C {devices/lab_pin.sym} 550 1000 0 0 {name=p59 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 1100 1000 0 0 {name=xg4}
N 920 980 890 980 {lab=b4}
C {devices/lab_pin.sym} 890 980 0 0 {name=p60 sig_type=std_logic lab=b4}
N 920 1000 890 1000 {lab=g}
C {devices/lab_pin.sym} 890 1000 0 0 {name=p61 sig_type=std_logic lab=g}
N 920 1020 890 1020 {lab=s4}
C {devices/lab_pin.sym} 890 1020 0 0 {name=p62 sig_type=std_logic lab=s4}
N 1280 980 1310 980 {lab=sb4}
C {devices/lab_pin.sym} 1310 980 0 1 {name=p63 sig_type=std_logic lab=sb4}
N 1280 1000 1310 1000 {lab=vdda}
C {devices/lab_pin.sym} 1310 1000 0 1 {name=p64 sig_type=std_logic lab=vdda}
N 1280 1020 1310 1020 {lab=vss}
C {devices/lab_pin.sym} 1310 1020 0 1 {name=p65 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 600 1260 0 0 {name=rin5
W=5.73
L=17.6383
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 600 1230 570 1230 {lab=a}
C {devices/lab_pin.sym} 570 1230 0 0 {name=p66 sig_type=std_logic lab=a}
N 600 1290 570 1290 {lab=b5}
C {devices/lab_pin.sym} 570 1290 0 0 {name=p67 sig_type=std_logic lab=b5}
N 580 1260 550 1260 {lab=vss}
C {devices/lab_pin.sym} 550 1260 0 0 {name=p68 sig_type=std_logic lab=vss}
C {v2_tg_rin.sym} 1100 1260 0 0 {name=xg5}
N 920 1240 890 1240 {lab=b5}
C {devices/lab_pin.sym} 890 1240 0 0 {name=p69 sig_type=std_logic lab=b5}
N 920 1260 890 1260 {lab=g}
C {devices/lab_pin.sym} 890 1260 0 0 {name=p70 sig_type=std_logic lab=g}
N 920 1280 890 1280 {lab=s5}
C {devices/lab_pin.sym} 890 1280 0 0 {name=p71 sig_type=std_logic lab=s5}
N 1280 1240 1310 1240 {lab=sb5}
C {devices/lab_pin.sym} 1310 1240 0 1 {name=p72 sig_type=std_logic lab=sb5}
N 1280 1260 1310 1260 {lab=vdda}
C {devices/lab_pin.sym} 1310 1260 0 1 {name=p73 sig_type=std_logic lab=vdda}
N 1280 1280 1310 1280 {lab=vss}
C {devices/lab_pin.sym} 1310 1280 0 1 {name=p74 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 600 1520 0 0 {name=rin6
W=5.73
L=13.4697
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 600 1490 570 1490 {lab=a}
C {devices/lab_pin.sym} 570 1490 0 0 {name=p75 sig_type=std_logic lab=a}
N 600 1550 570 1550 {lab=b6}
C {devices/lab_pin.sym} 570 1550 0 0 {name=p76 sig_type=std_logic lab=b6}
N 580 1520 550 1520 {lab=vss}
C {devices/lab_pin.sym} 550 1520 0 0 {name=p77 sig_type=std_logic lab=vss}
C {v2_tg_rin2x.sym} 1100 1520 0 0 {name=xg6}
N 920 1500 890 1500 {lab=b6}
C {devices/lab_pin.sym} 890 1500 0 0 {name=p78 sig_type=std_logic lab=b6}
N 920 1520 890 1520 {lab=g}
C {devices/lab_pin.sym} 890 1520 0 0 {name=p79 sig_type=std_logic lab=g}
N 920 1540 890 1540 {lab=s6}
C {devices/lab_pin.sym} 890 1540 0 0 {name=p80 sig_type=std_logic lab=s6}
N 1280 1500 1310 1500 {lab=sb6}
C {devices/lab_pin.sym} 1310 1500 0 1 {name=p81 sig_type=std_logic lab=sb6}
N 1280 1520 1310 1520 {lab=vdda}
C {devices/lab_pin.sym} 1310 1520 0 1 {name=p82 sig_type=std_logic lab=vdda}
N 1280 1540 1310 1540 {lab=vss}
C {devices/lab_pin.sym} 1310 1540 0 1 {name=p83 sig_type=std_logic lab=vss}
C {sky130_fd_pr/res_xhigh_po_5p73.sym} 600 1780 0 0 {name=rin7
W=5.73
L=9.5731
model=res_xhigh_po_5p73
spiceprefix=X
mult=1}
N 600 1750 570 1750 {lab=a}
C {devices/lab_pin.sym} 570 1750 0 0 {name=p84 sig_type=std_logic lab=a}
N 600 1810 570 1810 {lab=b7}
C {devices/lab_pin.sym} 570 1810 0 0 {name=p85 sig_type=std_logic lab=b7}
N 580 1780 550 1780 {lab=vss}
C {devices/lab_pin.sym} 550 1780 0 0 {name=p86 sig_type=std_logic lab=vss}
C {v2_tg_rin2x.sym} 1100 1780 0 0 {name=xg7}
N 920 1760 890 1760 {lab=b7}
C {devices/lab_pin.sym} 890 1760 0 0 {name=p87 sig_type=std_logic lab=b7}
N 920 1780 890 1780 {lab=g}
C {devices/lab_pin.sym} 890 1780 0 0 {name=p88 sig_type=std_logic lab=g}
N 920 1800 890 1800 {lab=s7}
C {devices/lab_pin.sym} 890 1800 0 0 {name=p89 sig_type=std_logic lab=s7}
N 1280 1760 1310 1760 {lab=sb7}
C {devices/lab_pin.sym} 1310 1760 0 1 {name=p90 sig_type=std_logic lab=sb7}
N 1280 1780 1310 1780 {lab=vdda}
C {devices/lab_pin.sym} 1310 1780 0 1 {name=p91 sig_type=std_logic lab=vdda}
N 1280 1800 1310 1800 {lab=vss}
C {devices/lab_pin.sym} 1310 1800 0 1 {name=p92 sig_type=std_logic lab=vss}
