v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {chipalooza_v2_amp - generated from the simulation netlist generators (nets connected by labels)} -400 -300 0 0 0.5 0.5 {}
C {devices/ipin.sym} -400 0 0 0 {name=p1 lab=in}
C {devices/iopin.sym} -400 30 0 0 {name=p2 lab=cext}
C {devices/opin.sym} -400 60 0 0 {name=p3 lab=out}
C {devices/opin.sym} -400 90 0 0 {name=p4 lab=tp_bias}
C {devices/iopin.sym} -400 120 0 0 {name=p5 lab=vdda}
C {devices/iopin.sym} -400 150 0 0 {name=p6 lab=vddd}
C {devices/iopin.sym} -400 180 0 0 {name=p7 lab=vss}
C {devices/ipin.sym} -400 210 0 0 {name=p8 lab=gain[0]}
C {devices/ipin.sym} -400 240 0 0 {name=p9 lab=gain[1]}
C {devices/ipin.sym} -400 270 0 0 {name=p10 lab=gain[2]}
C {devices/ipin.sym} -400 300 0 0 {name=p11 lab=hp[0]}
C {devices/ipin.sym} -400 330 0 0 {name=p12 lab=hp[1]}
C {devices/ipin.sym} -400 360 0 0 {name=p13 lab=lp[0]}
C {devices/ipin.sym} -400 390 0 0 {name=p14 lab=lp[1]}
C {devices/ipin.sym} -400 420 0 0 {name=p15 lab=en}
C {v2_cc_bank.sym} 800 -20 0 0 {name=xcc}
N 620 -60 590 -60 {lab=in}
C {devices/lab_pin.sym} 590 -60 0 0 {name=p16 sig_type=std_logic lab=in}
N 620 -40 590 -40 {lab=cext}
C {devices/lab_pin.sym} 590 -40 0 0 {name=p17 sig_type=std_logic lab=cext}
N 620 -20 590 -20 {lab=h1}
C {devices/lab_pin.sym} 590 -20 0 0 {name=p18 sig_type=std_logic lab=h1}
N 620 0 590 0 {lab=h2}
C {devices/lab_pin.sym} 590 0 0 0 {name=p19 sig_type=std_logic lab=h2}
N 620 20 590 20 {lab=h3}
C {devices/lab_pin.sym} 590 20 0 0 {name=p20 sig_type=std_logic lab=h3}
N 980 -60 1010 -60 {lab=hb1}
C {devices/lab_pin.sym} 1010 -60 0 1 {name=p21 sig_type=std_logic lab=hb1}
N 980 -40 1010 -40 {lab=hb2}
C {devices/lab_pin.sym} 1010 -40 0 1 {name=p22 sig_type=std_logic lab=hb2}
N 980 -20 1010 -20 {lab=hb3}
C {devices/lab_pin.sym} 1010 -20 0 1 {name=p23 sig_type=std_logic lab=hb3}
N 980 0 1010 0 {lab=vdda}
C {devices/lab_pin.sym} 1010 0 0 1 {name=p24 sig_type=std_logic lab=vdda}
N 980 20 1010 20 {lab=vss}
C {devices/lab_pin.sym} 1010 20 0 1 {name=p25 sig_type=std_logic lab=vss}
C {v2_rin_bank.sym} 800 330 0 0 {name=xrin}
N 620 240 590 240 {lab=cext}
C {devices/lab_pin.sym} 590 240 0 0 {name=p26 sig_type=std_logic lab=cext}
N 620 260 590 260 {lab=tp_bias}
C {devices/lab_pin.sym} 590 260 0 0 {name=p27 sig_type=std_logic lab=tp_bias}
N 620 280 590 280 {lab=s0}
C {devices/lab_pin.sym} 590 280 0 0 {name=p28 sig_type=std_logic lab=s0}
N 620 300 590 300 {lab=s1}
C {devices/lab_pin.sym} 590 300 0 0 {name=p29 sig_type=std_logic lab=s1}
N 620 320 590 320 {lab=s2}
C {devices/lab_pin.sym} 590 320 0 0 {name=p30 sig_type=std_logic lab=s2}
N 620 340 590 340 {lab=s3}
C {devices/lab_pin.sym} 590 340 0 0 {name=p31 sig_type=std_logic lab=s3}
N 620 360 590 360 {lab=s4}
C {devices/lab_pin.sym} 590 360 0 0 {name=p32 sig_type=std_logic lab=s4}
N 620 380 590 380 {lab=s5}
C {devices/lab_pin.sym} 590 380 0 0 {name=p33 sig_type=std_logic lab=s5}
N 620 400 590 400 {lab=s6}
C {devices/lab_pin.sym} 590 400 0 0 {name=p34 sig_type=std_logic lab=s6}
N 620 420 590 420 {lab=s7}
C {devices/lab_pin.sym} 590 420 0 0 {name=p35 sig_type=std_logic lab=s7}
N 980 240 1010 240 {lab=sb0}
C {devices/lab_pin.sym} 1010 240 0 1 {name=p36 sig_type=std_logic lab=sb0}
N 980 260 1010 260 {lab=sb1}
C {devices/lab_pin.sym} 1010 260 0 1 {name=p37 sig_type=std_logic lab=sb1}
N 980 280 1010 280 {lab=sb2}
C {devices/lab_pin.sym} 1010 280 0 1 {name=p38 sig_type=std_logic lab=sb2}
N 980 300 1010 300 {lab=sb3}
C {devices/lab_pin.sym} 1010 300 0 1 {name=p39 sig_type=std_logic lab=sb3}
N 980 320 1010 320 {lab=sb4}
C {devices/lab_pin.sym} 1010 320 0 1 {name=p40 sig_type=std_logic lab=sb4}
N 980 340 1010 340 {lab=sb5}
C {devices/lab_pin.sym} 1010 340 0 1 {name=p41 sig_type=std_logic lab=sb5}
N 980 360 1010 360 {lab=sb6}
C {devices/lab_pin.sym} 1010 360 0 1 {name=p42 sig_type=std_logic lab=sb6}
N 980 380 1010 380 {lab=sb7}
C {devices/lab_pin.sym} 1010 380 0 1 {name=p43 sig_type=std_logic lab=sb7}
N 980 400 1010 400 {lab=vdda}
C {devices/lab_pin.sym} 1010 400 0 1 {name=p44 sig_type=std_logic lab=vdda}
N 980 420 1010 420 {lab=vss}
C {devices/lab_pin.sym} 1010 420 0 1 {name=p45 sig_type=std_logic lab=vss}
C {v2_core.sym} 800 660 0 0 {name=xcore}
N 620 640 590 640 {lab=tp_bias}
C {devices/lab_pin.sym} 590 640 0 0 {name=p46 sig_type=std_logic lab=tp_bias}
N 620 660 590 660 {lab=out}
C {devices/lab_pin.sym} 590 660 0 0 {name=p47 sig_type=std_logic lab=out}
N 620 680 590 680 {lab=vdda}
C {devices/lab_pin.sym} 590 680 0 0 {name=p48 sig_type=std_logic lab=vdda}
N 980 640 1010 640 {lab=vss}
C {devices/lab_pin.sym} 1010 640 0 1 {name=p49 sig_type=std_logic lab=vss}
N 980 660 1010 660 {lab=en33}
C {devices/lab_pin.sym} 1010 660 0 1 {name=p50 sig_type=std_logic lab=en33}
N 980 680 1010 680 {lab=enb33}
C {devices/lab_pin.sym} 1010 680 0 1 {name=p51 sig_type=std_logic lab=enb33}
C {v2_cf_bank.sym} 800 940 0 0 {name=xcf}
N 620 900 590 900 {lab=tp_bias}
C {devices/lab_pin.sym} 590 900 0 0 {name=p52 sig_type=std_logic lab=tp_bias}
N 620 920 590 920 {lab=out}
C {devices/lab_pin.sym} 590 920 0 0 {name=p53 sig_type=std_logic lab=out}
N 620 940 590 940 {lab=l1}
C {devices/lab_pin.sym} 590 940 0 0 {name=p54 sig_type=std_logic lab=l1}
N 620 960 590 960 {lab=l2}
C {devices/lab_pin.sym} 590 960 0 0 {name=p55 sig_type=std_logic lab=l2}
N 620 980 590 980 {lab=l3}
C {devices/lab_pin.sym} 590 980 0 0 {name=p56 sig_type=std_logic lab=l3}
N 980 900 1010 900 {lab=lb1}
C {devices/lab_pin.sym} 1010 900 0 1 {name=p57 sig_type=std_logic lab=lb1}
N 980 920 1010 920 {lab=lb2}
C {devices/lab_pin.sym} 1010 920 0 1 {name=p58 sig_type=std_logic lab=lb2}
N 980 940 1010 940 {lab=lb3}
C {devices/lab_pin.sym} 1010 940 0 1 {name=p59 sig_type=std_logic lab=lb3}
N 980 960 1010 960 {lab=vdda}
C {devices/lab_pin.sym} 1010 960 0 1 {name=p60 sig_type=std_logic lab=vdda}
N 980 980 1010 980 {lab=vss}
C {devices/lab_pin.sym} 1010 980 0 1 {name=p61 sig_type=std_logic lab=vss}
C {v2_ctl.sym} 800 1400 0 0 {name=xctl}
N 620 1200 590 1200 {lab=gain[0]}
C {devices/lab_pin.sym} 590 1200 0 0 {name=p62 sig_type=std_logic lab=gain[0]}
N 620 1220 590 1220 {lab=gain[1]}
C {devices/lab_pin.sym} 590 1220 0 0 {name=p63 sig_type=std_logic lab=gain[1]}
N 620 1240 590 1240 {lab=gain[2]}
C {devices/lab_pin.sym} 590 1240 0 0 {name=p64 sig_type=std_logic lab=gain[2]}
N 620 1260 590 1260 {lab=hp[0]}
C {devices/lab_pin.sym} 590 1260 0 0 {name=p65 sig_type=std_logic lab=hp[0]}
N 620 1280 590 1280 {lab=hp[1]}
C {devices/lab_pin.sym} 590 1280 0 0 {name=p66 sig_type=std_logic lab=hp[1]}
N 620 1300 590 1300 {lab=lp[0]}
C {devices/lab_pin.sym} 590 1300 0 0 {name=p67 sig_type=std_logic lab=lp[0]}
N 620 1320 590 1320 {lab=lp[1]}
C {devices/lab_pin.sym} 590 1320 0 0 {name=p68 sig_type=std_logic lab=lp[1]}
N 620 1340 590 1340 {lab=en}
C {devices/lab_pin.sym} 590 1340 0 0 {name=p69 sig_type=std_logic lab=en}
N 620 1360 590 1360 {lab=s0}
C {devices/lab_pin.sym} 590 1360 0 0 {name=p70 sig_type=std_logic lab=s0}
N 620 1380 590 1380 {lab=s1}
C {devices/lab_pin.sym} 590 1380 0 0 {name=p71 sig_type=std_logic lab=s1}
N 620 1400 590 1400 {lab=s2}
C {devices/lab_pin.sym} 590 1400 0 0 {name=p72 sig_type=std_logic lab=s2}
N 620 1420 590 1420 {lab=s3}
C {devices/lab_pin.sym} 590 1420 0 0 {name=p73 sig_type=std_logic lab=s3}
N 620 1440 590 1440 {lab=s4}
C {devices/lab_pin.sym} 590 1440 0 0 {name=p74 sig_type=std_logic lab=s4}
N 620 1460 590 1460 {lab=s5}
C {devices/lab_pin.sym} 590 1460 0 0 {name=p75 sig_type=std_logic lab=s5}
N 620 1480 590 1480 {lab=s6}
C {devices/lab_pin.sym} 590 1480 0 0 {name=p76 sig_type=std_logic lab=s6}
N 620 1500 590 1500 {lab=s7}
C {devices/lab_pin.sym} 590 1500 0 0 {name=p77 sig_type=std_logic lab=s7}
N 620 1520 590 1520 {lab=sb0}
C {devices/lab_pin.sym} 590 1520 0 0 {name=p78 sig_type=std_logic lab=sb0}
N 620 1540 590 1540 {lab=sb1}
C {devices/lab_pin.sym} 590 1540 0 0 {name=p79 sig_type=std_logic lab=sb1}
N 620 1560 590 1560 {lab=sb2}
C {devices/lab_pin.sym} 590 1560 0 0 {name=p80 sig_type=std_logic lab=sb2}
N 620 1580 590 1580 {lab=sb3}
C {devices/lab_pin.sym} 590 1580 0 0 {name=p81 sig_type=std_logic lab=sb3}
N 620 1600 590 1600 {lab=sb4}
C {devices/lab_pin.sym} 590 1600 0 0 {name=p82 sig_type=std_logic lab=sb4}
N 980 1200 1010 1200 {lab=sb5}
C {devices/lab_pin.sym} 1010 1200 0 1 {name=p83 sig_type=std_logic lab=sb5}
N 980 1220 1010 1220 {lab=sb6}
C {devices/lab_pin.sym} 1010 1220 0 1 {name=p84 sig_type=std_logic lab=sb6}
N 980 1240 1010 1240 {lab=sb7}
C {devices/lab_pin.sym} 1010 1240 0 1 {name=p85 sig_type=std_logic lab=sb7}
N 980 1260 1010 1260 {lab=h1}
C {devices/lab_pin.sym} 1010 1260 0 1 {name=p86 sig_type=std_logic lab=h1}
N 980 1280 1010 1280 {lab=h2}
C {devices/lab_pin.sym} 1010 1280 0 1 {name=p87 sig_type=std_logic lab=h2}
N 980 1300 1010 1300 {lab=h3}
C {devices/lab_pin.sym} 1010 1300 0 1 {name=p88 sig_type=std_logic lab=h3}
N 980 1320 1010 1320 {lab=hb1}
C {devices/lab_pin.sym} 1010 1320 0 1 {name=p89 sig_type=std_logic lab=hb1}
N 980 1340 1010 1340 {lab=hb2}
C {devices/lab_pin.sym} 1010 1340 0 1 {name=p90 sig_type=std_logic lab=hb2}
N 980 1360 1010 1360 {lab=hb3}
C {devices/lab_pin.sym} 1010 1360 0 1 {name=p91 sig_type=std_logic lab=hb3}
N 980 1380 1010 1380 {lab=l1}
C {devices/lab_pin.sym} 1010 1380 0 1 {name=p92 sig_type=std_logic lab=l1}
N 980 1400 1010 1400 {lab=l2}
C {devices/lab_pin.sym} 1010 1400 0 1 {name=p93 sig_type=std_logic lab=l2}
N 980 1420 1010 1420 {lab=l3}
C {devices/lab_pin.sym} 1010 1420 0 1 {name=p94 sig_type=std_logic lab=l3}
N 980 1440 1010 1440 {lab=lb1}
C {devices/lab_pin.sym} 1010 1440 0 1 {name=p95 sig_type=std_logic lab=lb1}
N 980 1460 1010 1460 {lab=lb2}
C {devices/lab_pin.sym} 1010 1460 0 1 {name=p96 sig_type=std_logic lab=lb2}
N 980 1480 1010 1480 {lab=lb3}
C {devices/lab_pin.sym} 1010 1480 0 1 {name=p97 sig_type=std_logic lab=lb3}
N 980 1500 1010 1500 {lab=en33}
C {devices/lab_pin.sym} 1010 1500 0 1 {name=p98 sig_type=std_logic lab=en33}
N 980 1520 1010 1520 {lab=enb33}
C {devices/lab_pin.sym} 1010 1520 0 1 {name=p99 sig_type=std_logic lab=enb33}
N 980 1540 1010 1540 {lab=vddd}
C {devices/lab_pin.sym} 1010 1540 0 1 {name=p100 sig_type=std_logic lab=vddd}
N 980 1560 1010 1560 {lab=vdda}
C {devices/lab_pin.sym} 1010 1560 0 1 {name=p101 sig_type=std_logic lab=vdda}
N 980 1580 1010 1580 {lab=vss}
C {devices/lab_pin.sym} 1010 1580 0 1 {name=p102 sig_type=std_logic lab=vss}
