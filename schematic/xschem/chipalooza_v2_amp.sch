v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {chipalooza_v2_amp - generated from the simulation netlist generators; signal path wired, supplies and control buses labelled} -500 -500 0 0 0.5 0.5 {}
C {devices/ipin.sym} -700 -450 0 0 {name=p1 lab=in}
C {devices/iopin.sym} -700 -420 0 0 {name=p2 lab=cext}
C {devices/opin.sym} -700 -390 0 0 {name=p3 lab=out}
C {devices/opin.sym} -700 -360 0 0 {name=p4 lab=tp_bias}
C {devices/iopin.sym} -700 -330 0 0 {name=p5 lab=vdda}
C {devices/iopin.sym} -700 -300 0 0 {name=p6 lab=vddd}
C {devices/iopin.sym} -700 -270 0 0 {name=p7 lab=vss}
C {devices/ipin.sym} -700 -240 0 0 {name=p8 lab=gain[0]}
C {devices/ipin.sym} -700 -210 0 0 {name=p9 lab=gain[1]}
C {devices/ipin.sym} -700 -180 0 0 {name=p10 lab=gain[2]}
C {devices/ipin.sym} -700 -150 0 0 {name=p11 lab=hp[0]}
C {devices/ipin.sym} -700 -120 0 0 {name=p12 lab=hp[1]}
C {devices/ipin.sym} -700 -90 0 0 {name=p13 lab=lp[0]}
C {devices/ipin.sym} -700 -60 0 0 {name=p14 lab=lp[1]}
C {devices/ipin.sym} -700 -30 0 0 {name=p15 lab=en}
C {v2_cc_bank.sym} 0 0 0 0 {name=xcc}
N -180 -60 -210 -60 {lab=h1}
C {devices/lab_pin.sym} -210 -60 0 0 {name=p16 sig_type=std_logic lab=h1}
N -180 -40 -210 -40 {lab=h2}
C {devices/lab_pin.sym} -210 -40 0 0 {name=p17 sig_type=std_logic lab=h2}
N -180 -20 -210 -20 {lab=h3}
C {devices/lab_pin.sym} -210 -20 0 0 {name=p18 sig_type=std_logic lab=h3}
N -180 20 -210 20 {lab=hb1}
C {devices/lab_pin.sym} -210 20 0 0 {name=p19 sig_type=std_logic lab=hb1}
N -180 40 -210 40 {lab=hb2}
C {devices/lab_pin.sym} -210 40 0 0 {name=p20 sig_type=std_logic lab=hb2}
N -180 60 -210 60 {lab=hb3}
C {devices/lab_pin.sym} -210 60 0 0 {name=p21 sig_type=std_logic lab=hb3}
N 180 -20 210 -20 {lab=vdda}
C {devices/lab_pin.sym} 210 -20 0 1 {name=p22 sig_type=std_logic lab=vdda}
N 180 20 210 20 {lab=vss}
C {devices/lab_pin.sym} 210 20 0 1 {name=p23 sig_type=std_logic lab=vss}
C {v2_rin_bank.sym} 700 0 0 0 {name=xrin}
N 520 -80 490 -80 {lab=s0}
C {devices/lab_pin.sym} 490 -80 0 0 {name=p24 sig_type=std_logic lab=s0}
N 520 -60 490 -60 {lab=s1}
C {devices/lab_pin.sym} 490 -60 0 0 {name=p25 sig_type=std_logic lab=s1}
N 520 -40 490 -40 {lab=s2}
C {devices/lab_pin.sym} 490 -40 0 0 {name=p26 sig_type=std_logic lab=s2}
N 520 -20 490 -20 {lab=s3}
C {devices/lab_pin.sym} 490 -20 0 0 {name=p27 sig_type=std_logic lab=s3}
N 520 20 490 20 {lab=s4}
C {devices/lab_pin.sym} 490 20 0 0 {name=p28 sig_type=std_logic lab=s4}
N 520 40 490 40 {lab=s5}
C {devices/lab_pin.sym} 490 40 0 0 {name=p29 sig_type=std_logic lab=s5}
N 520 60 490 60 {lab=s6}
C {devices/lab_pin.sym} 490 60 0 0 {name=p30 sig_type=std_logic lab=s6}
N 520 80 490 80 {lab=s7}
C {devices/lab_pin.sym} 490 80 0 0 {name=p31 sig_type=std_logic lab=s7}
N 880 -80 910 -80 {lab=sb0}
C {devices/lab_pin.sym} 910 -80 0 1 {name=p32 sig_type=std_logic lab=sb0}
N 880 -60 910 -60 {lab=sb1}
C {devices/lab_pin.sym} 910 -60 0 1 {name=p33 sig_type=std_logic lab=sb1}
N 880 -40 910 -40 {lab=sb2}
C {devices/lab_pin.sym} 910 -40 0 1 {name=p34 sig_type=std_logic lab=sb2}
N 880 -20 910 -20 {lab=sb3}
C {devices/lab_pin.sym} 910 -20 0 1 {name=p35 sig_type=std_logic lab=sb3}
N 880 20 910 20 {lab=sb4}
C {devices/lab_pin.sym} 910 20 0 1 {name=p36 sig_type=std_logic lab=sb4}
N 880 40 910 40 {lab=sb5}
C {devices/lab_pin.sym} 910 40 0 1 {name=p37 sig_type=std_logic lab=sb5}
N 880 60 910 60 {lab=sb6}
C {devices/lab_pin.sym} 910 60 0 1 {name=p38 sig_type=std_logic lab=sb6}
N 880 80 910 80 {lab=sb7}
C {devices/lab_pin.sym} 910 80 0 1 {name=p39 sig_type=std_logic lab=sb7}
N 880 -100 910 -100 {lab=vdda}
C {devices/lab_pin.sym} 910 -100 0 1 {name=p40 sig_type=std_logic lab=vdda}
N 880 100 910 100 {lab=vss}
C {devices/lab_pin.sym} 910 100 0 1 {name=p41 sig_type=std_logic lab=vss}
C {v2_core.sym} 1400 0 0 0 {name=xcore}
N 1220 -40 1190 -40 {lab=vdda}
C {devices/lab_pin.sym} 1190 -40 0 0 {name=p42 sig_type=std_logic lab=vdda}
N 1580 20 1610 20 {lab=vss}
C {devices/lab_pin.sym} 1610 20 0 1 {name=p43 sig_type=std_logic lab=vss}
N 1220 -20 1190 -20 {lab=en33}
C {devices/lab_pin.sym} 1190 -20 0 0 {name=p44 sig_type=std_logic lab=en33}
N 1220 20 1190 20 {lab=enb33}
C {devices/lab_pin.sym} 1190 20 0 0 {name=p45 sig_type=std_logic lab=enb33}
C {v2_cf_bank.sym} 1400 330 0 0 {name=xcf}
N 1220 270 1190 270 {lab=l1}
C {devices/lab_pin.sym} 1190 270 0 0 {name=p46 sig_type=std_logic lab=l1}
N 1220 290 1190 290 {lab=l2}
C {devices/lab_pin.sym} 1190 290 0 0 {name=p47 sig_type=std_logic lab=l2}
N 1220 310 1190 310 {lab=l3}
C {devices/lab_pin.sym} 1190 310 0 0 {name=p48 sig_type=std_logic lab=l3}
N 1220 350 1190 350 {lab=lb1}
C {devices/lab_pin.sym} 1190 350 0 0 {name=p49 sig_type=std_logic lab=lb1}
N 1220 370 1190 370 {lab=lb2}
C {devices/lab_pin.sym} 1190 370 0 0 {name=p50 sig_type=std_logic lab=lb2}
N 1220 390 1190 390 {lab=lb3}
C {devices/lab_pin.sym} 1190 390 0 0 {name=p51 sig_type=std_logic lab=lb3}
N 1580 310 1610 310 {lab=vdda}
C {devices/lab_pin.sym} 1610 310 0 1 {name=p52 sig_type=std_logic lab=vdda}
N 1580 350 1610 350 {lab=vss}
C {devices/lab_pin.sym} 1610 350 0 1 {name=p53 sig_type=std_logic lab=vss}
C {v2_ctl.sym} 700 800 0 0 {name=xctl}
N 520 600 490 600 {lab=gain[0]}
C {devices/lab_pin.sym} 490 600 0 0 {name=p54 sig_type=std_logic lab=gain[0]}
N 520 620 490 620 {lab=gain[1]}
C {devices/lab_pin.sym} 490 620 0 0 {name=p55 sig_type=std_logic lab=gain[1]}
N 520 640 490 640 {lab=gain[2]}
C {devices/lab_pin.sym} 490 640 0 0 {name=p56 sig_type=std_logic lab=gain[2]}
N 520 660 490 660 {lab=hp[0]}
C {devices/lab_pin.sym} 490 660 0 0 {name=p57 sig_type=std_logic lab=hp[0]}
N 520 680 490 680 {lab=hp[1]}
C {devices/lab_pin.sym} 490 680 0 0 {name=p58 sig_type=std_logic lab=hp[1]}
N 520 700 490 700 {lab=lp[0]}
C {devices/lab_pin.sym} 490 700 0 0 {name=p59 sig_type=std_logic lab=lp[0]}
N 520 720 490 720 {lab=lp[1]}
C {devices/lab_pin.sym} 490 720 0 0 {name=p60 sig_type=std_logic lab=lp[1]}
N 520 740 490 740 {lab=en}
C {devices/lab_pin.sym} 490 740 0 0 {name=p61 sig_type=std_logic lab=en}
N 520 760 490 760 {lab=s0}
C {devices/lab_pin.sym} 490 760 0 0 {name=p62 sig_type=std_logic lab=s0}
N 520 780 490 780 {lab=s1}
C {devices/lab_pin.sym} 490 780 0 0 {name=p63 sig_type=std_logic lab=s1}
N 520 800 490 800 {lab=s2}
C {devices/lab_pin.sym} 490 800 0 0 {name=p64 sig_type=std_logic lab=s2}
N 520 820 490 820 {lab=s3}
C {devices/lab_pin.sym} 490 820 0 0 {name=p65 sig_type=std_logic lab=s3}
N 520 840 490 840 {lab=s4}
C {devices/lab_pin.sym} 490 840 0 0 {name=p66 sig_type=std_logic lab=s4}
N 520 860 490 860 {lab=s5}
C {devices/lab_pin.sym} 490 860 0 0 {name=p67 sig_type=std_logic lab=s5}
N 520 880 490 880 {lab=s6}
C {devices/lab_pin.sym} 490 880 0 0 {name=p68 sig_type=std_logic lab=s6}
N 520 900 490 900 {lab=s7}
C {devices/lab_pin.sym} 490 900 0 0 {name=p69 sig_type=std_logic lab=s7}
N 520 920 490 920 {lab=sb0}
C {devices/lab_pin.sym} 490 920 0 0 {name=p70 sig_type=std_logic lab=sb0}
N 520 940 490 940 {lab=sb1}
C {devices/lab_pin.sym} 490 940 0 0 {name=p71 sig_type=std_logic lab=sb1}
N 520 960 490 960 {lab=sb2}
C {devices/lab_pin.sym} 490 960 0 0 {name=p72 sig_type=std_logic lab=sb2}
N 520 980 490 980 {lab=sb3}
C {devices/lab_pin.sym} 490 980 0 0 {name=p73 sig_type=std_logic lab=sb3}
N 520 1000 490 1000 {lab=sb4}
C {devices/lab_pin.sym} 490 1000 0 0 {name=p74 sig_type=std_logic lab=sb4}
N 880 600 910 600 {lab=sb5}
C {devices/lab_pin.sym} 910 600 0 1 {name=p75 sig_type=std_logic lab=sb5}
N 880 620 910 620 {lab=sb6}
C {devices/lab_pin.sym} 910 620 0 1 {name=p76 sig_type=std_logic lab=sb6}
N 880 640 910 640 {lab=sb7}
C {devices/lab_pin.sym} 910 640 0 1 {name=p77 sig_type=std_logic lab=sb7}
N 880 660 910 660 {lab=h1}
C {devices/lab_pin.sym} 910 660 0 1 {name=p78 sig_type=std_logic lab=h1}
N 880 680 910 680 {lab=h2}
C {devices/lab_pin.sym} 910 680 0 1 {name=p79 sig_type=std_logic lab=h2}
N 880 700 910 700 {lab=h3}
C {devices/lab_pin.sym} 910 700 0 1 {name=p80 sig_type=std_logic lab=h3}
N 880 720 910 720 {lab=hb1}
C {devices/lab_pin.sym} 910 720 0 1 {name=p81 sig_type=std_logic lab=hb1}
N 880 740 910 740 {lab=hb2}
C {devices/lab_pin.sym} 910 740 0 1 {name=p82 sig_type=std_logic lab=hb2}
N 880 760 910 760 {lab=hb3}
C {devices/lab_pin.sym} 910 760 0 1 {name=p83 sig_type=std_logic lab=hb3}
N 880 780 910 780 {lab=l1}
C {devices/lab_pin.sym} 910 780 0 1 {name=p84 sig_type=std_logic lab=l1}
N 880 800 910 800 {lab=l2}
C {devices/lab_pin.sym} 910 800 0 1 {name=p85 sig_type=std_logic lab=l2}
N 880 820 910 820 {lab=l3}
C {devices/lab_pin.sym} 910 820 0 1 {name=p86 sig_type=std_logic lab=l3}
N 880 840 910 840 {lab=lb1}
C {devices/lab_pin.sym} 910 840 0 1 {name=p87 sig_type=std_logic lab=lb1}
N 880 860 910 860 {lab=lb2}
C {devices/lab_pin.sym} 910 860 0 1 {name=p88 sig_type=std_logic lab=lb2}
N 880 880 910 880 {lab=lb3}
C {devices/lab_pin.sym} 910 880 0 1 {name=p89 sig_type=std_logic lab=lb3}
N 880 900 910 900 {lab=en33}
C {devices/lab_pin.sym} 910 900 0 1 {name=p90 sig_type=std_logic lab=en33}
N 880 920 910 920 {lab=enb33}
C {devices/lab_pin.sym} 910 920 0 1 {name=p91 sig_type=std_logic lab=enb33}
N 880 940 910 940 {lab=vddd}
C {devices/lab_pin.sym} 910 940 0 1 {name=p92 sig_type=std_logic lab=vddd}
N 880 960 910 960 {lab=vdda}
C {devices/lab_pin.sym} 910 960 0 1 {name=p93 sig_type=std_logic lab=vdda}
N 880 980 910 980 {lab=vss}
C {devices/lab_pin.sym} 910 980 0 1 {name=p94 sig_type=std_logic lab=vss}
N -300 0 -180 0 {}
C {devices/lab_pin.sym} -300 0 0 0 {name=p95 sig_type=std_logic lab=in}
N 180 0 350 0 {}
N 350 0 520 0 {}
N 350 0 350 -40 {}
C {devices/lab_pin.sym} 350 -40 0 1 {name=p96 sig_type=std_logic lab=cext}
N 880 0 1050 0 {}
N 1050 0 1220 0 {}
N 1050 0 1050 -40 {}
C {devices/lab_pin.sym} 1050 -40 0 1 {name=p97 sig_type=std_logic lab=tp_bias}
N 1050 0 1050 330 {}
N 1050 330 1220 330 {}
N 1580 0 1750 0 {}
N 1750 0 1850 0 {}
C {devices/lab_pin.sym} 1850 0 0 1 {name=p98 sig_type=std_logic lab=out}
N 1750 0 1750 330 {}
N 1750 330 1580 330 {}
