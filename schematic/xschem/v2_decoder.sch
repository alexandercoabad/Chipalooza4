v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {v2_decoder - generated from the simulation netlist generators (nets connected by labels)} -400 -300 0 0 0.5 0.5 {}
C {devices/iopin.sym} -400 0 0 0 {name=p1 lab=gn0}
C {devices/iopin.sym} -400 30 0 0 {name=p2 lab=gn1}
C {devices/iopin.sym} -400 60 0 0 {name=p3 lab=gn2}
C {devices/iopin.sym} -400 90 0 0 {name=p4 lab=hp0}
C {devices/iopin.sym} -400 120 0 0 {name=p5 lab=hp1}
C {devices/iopin.sym} -400 150 0 0 {name=p6 lab=lp0}
C {devices/iopin.sym} -400 180 0 0 {name=p7 lab=lp1}
C {devices/iopin.sym} -400 210 0 0 {name=p8 lab=d_s0}
C {devices/iopin.sym} -400 240 0 0 {name=p9 lab=d_s1}
C {devices/iopin.sym} -400 270 0 0 {name=p10 lab=d_s2}
C {devices/iopin.sym} -400 300 0 0 {name=p11 lab=d_s3}
C {devices/iopin.sym} -400 330 0 0 {name=p12 lab=d_s4}
C {devices/iopin.sym} -400 360 0 0 {name=p13 lab=d_s5}
C {devices/iopin.sym} -400 390 0 0 {name=p14 lab=d_s6}
C {devices/iopin.sym} -400 420 0 0 {name=p15 lab=d_s7}
C {devices/iopin.sym} -400 450 0 0 {name=p16 lab=d_h1}
C {devices/iopin.sym} -400 480 0 0 {name=p17 lab=d_h2}
C {devices/iopin.sym} -400 510 0 0 {name=p18 lab=d_h3}
C {devices/iopin.sym} -400 540 0 0 {name=p19 lab=d_l1}
C {devices/iopin.sym} -400 570 0 0 {name=p20 lab=d_l2}
C {devices/iopin.sym} -400 600 0 0 {name=p21 lab=d_l3}
C {devices/iopin.sym} -400 630 0 0 {name=p22 lab=vddd}
C {devices/iopin.sym} -400 660 0 0 {name=p23 lab=vss}
C {v2_inv18.sym} 600 -50 0 0 {name=xdg_gn0}
N 420 -60 390 -60 {lab=gn0}
C {devices/lab_pin.sym} 390 -60 0 0 {name=p24 sig_type=std_logic lab=gn0}
N 420 -40 390 -40 {lab=gn0_b}
C {devices/lab_pin.sym} 390 -40 0 0 {name=p25 sig_type=std_logic lab=gn0_b}
N 780 -60 810 -60 {lab=vddd}
C {devices/lab_pin.sym} 810 -60 0 1 {name=p26 sig_type=std_logic lab=vddd}
N 780 -40 810 -40 {lab=vss}
C {devices/lab_pin.sym} 810 -40 0 1 {name=p27 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 600 170 0 0 {name=xdg_gn1}
N 420 160 390 160 {lab=gn1}
C {devices/lab_pin.sym} 390 160 0 0 {name=p28 sig_type=std_logic lab=gn1}
N 420 180 390 180 {lab=gn1_b}
C {devices/lab_pin.sym} 390 180 0 0 {name=p29 sig_type=std_logic lab=gn1_b}
N 780 160 810 160 {lab=vddd}
C {devices/lab_pin.sym} 810 160 0 1 {name=p30 sig_type=std_logic lab=vddd}
N 780 180 810 180 {lab=vss}
C {devices/lab_pin.sym} 810 180 0 1 {name=p31 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 600 390 0 0 {name=xdg_gn2}
N 420 380 390 380 {lab=gn2}
C {devices/lab_pin.sym} 390 380 0 0 {name=p32 sig_type=std_logic lab=gn2}
N 420 400 390 400 {lab=gn2_b}
C {devices/lab_pin.sym} 390 400 0 0 {name=p33 sig_type=std_logic lab=gn2_b}
N 780 380 810 380 {lab=vddd}
C {devices/lab_pin.sym} 810 380 0 1 {name=p34 sig_type=std_logic lab=vddd}
N 780 400 810 400 {lab=vss}
C {devices/lab_pin.sym} 810 400 0 1 {name=p35 sig_type=std_logic lab=vss}
C {v2_nand3_18.sym} 600 620 0 0 {name=xdns0}
N 420 600 390 600 {lab=gn0_b}
C {devices/lab_pin.sym} 390 600 0 0 {name=p36 sig_type=std_logic lab=gn0_b}
N 420 620 390 620 {lab=gn1_b}
C {devices/lab_pin.sym} 390 620 0 0 {name=p37 sig_type=std_logic lab=gn1_b}
N 420 640 390 640 {lab=gn2_b}
C {devices/lab_pin.sym} 390 640 0 0 {name=p38 sig_type=std_logic lab=gn2_b}
N 780 600 810 600 {lab=dn_s0}
C {devices/lab_pin.sym} 810 600 0 1 {name=p39 sig_type=std_logic lab=dn_s0}
N 780 620 810 620 {lab=vddd}
C {devices/lab_pin.sym} 810 620 0 1 {name=p40 sig_type=std_logic lab=vddd}
N 780 640 810 640 {lab=vss}
C {devices/lab_pin.sym} 810 640 0 1 {name=p41 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 600 850 0 0 {name=xdis0}
N 420 840 390 840 {lab=dn_s0}
C {devices/lab_pin.sym} 390 840 0 0 {name=p42 sig_type=std_logic lab=dn_s0}
N 420 860 390 860 {lab=d_s0}
C {devices/lab_pin.sym} 390 860 0 0 {name=p43 sig_type=std_logic lab=d_s0}
N 780 840 810 840 {lab=vddd}
C {devices/lab_pin.sym} 810 840 0 1 {name=p44 sig_type=std_logic lab=vddd}
N 780 860 810 860 {lab=vss}
C {devices/lab_pin.sym} 810 860 0 1 {name=p45 sig_type=std_logic lab=vss}
C {v2_nand3_18.sym} 600 1080 0 0 {name=xdns1}
N 420 1060 390 1060 {lab=gn0}
C {devices/lab_pin.sym} 390 1060 0 0 {name=p46 sig_type=std_logic lab=gn0}
N 420 1080 390 1080 {lab=gn1_b}
C {devices/lab_pin.sym} 390 1080 0 0 {name=p47 sig_type=std_logic lab=gn1_b}
N 420 1100 390 1100 {lab=gn2_b}
C {devices/lab_pin.sym} 390 1100 0 0 {name=p48 sig_type=std_logic lab=gn2_b}
N 780 1060 810 1060 {lab=dn_s1}
C {devices/lab_pin.sym} 810 1060 0 1 {name=p49 sig_type=std_logic lab=dn_s1}
N 780 1080 810 1080 {lab=vddd}
C {devices/lab_pin.sym} 810 1080 0 1 {name=p50 sig_type=std_logic lab=vddd}
N 780 1100 810 1100 {lab=vss}
C {devices/lab_pin.sym} 810 1100 0 1 {name=p51 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 600 1310 0 0 {name=xdis1}
N 420 1300 390 1300 {lab=dn_s1}
C {devices/lab_pin.sym} 390 1300 0 0 {name=p52 sig_type=std_logic lab=dn_s1}
N 420 1320 390 1320 {lab=d_s1}
C {devices/lab_pin.sym} 390 1320 0 0 {name=p53 sig_type=std_logic lab=d_s1}
N 780 1300 810 1300 {lab=vddd}
C {devices/lab_pin.sym} 810 1300 0 1 {name=p54 sig_type=std_logic lab=vddd}
N 780 1320 810 1320 {lab=vss}
C {devices/lab_pin.sym} 810 1320 0 1 {name=p55 sig_type=std_logic lab=vss}
C {v2_nand3_18.sym} 600 1540 0 0 {name=xdns2}
N 420 1520 390 1520 {lab=gn0_b}
C {devices/lab_pin.sym} 390 1520 0 0 {name=p56 sig_type=std_logic lab=gn0_b}
N 420 1540 390 1540 {lab=gn1}
C {devices/lab_pin.sym} 390 1540 0 0 {name=p57 sig_type=std_logic lab=gn1}
N 420 1560 390 1560 {lab=gn2_b}
C {devices/lab_pin.sym} 390 1560 0 0 {name=p58 sig_type=std_logic lab=gn2_b}
N 780 1520 810 1520 {lab=dn_s2}
C {devices/lab_pin.sym} 810 1520 0 1 {name=p59 sig_type=std_logic lab=dn_s2}
N 780 1540 810 1540 {lab=vddd}
C {devices/lab_pin.sym} 810 1540 0 1 {name=p60 sig_type=std_logic lab=vddd}
N 780 1560 810 1560 {lab=vss}
C {devices/lab_pin.sym} 810 1560 0 1 {name=p61 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 1700 -50 0 0 {name=xdis2}
N 1520 -60 1490 -60 {lab=dn_s2}
C {devices/lab_pin.sym} 1490 -60 0 0 {name=p62 sig_type=std_logic lab=dn_s2}
N 1520 -40 1490 -40 {lab=d_s2}
C {devices/lab_pin.sym} 1490 -40 0 0 {name=p63 sig_type=std_logic lab=d_s2}
N 1880 -60 1910 -60 {lab=vddd}
C {devices/lab_pin.sym} 1910 -60 0 1 {name=p64 sig_type=std_logic lab=vddd}
N 1880 -40 1910 -40 {lab=vss}
C {devices/lab_pin.sym} 1910 -40 0 1 {name=p65 sig_type=std_logic lab=vss}
C {v2_nand3_18.sym} 1700 180 0 0 {name=xdns3}
N 1520 160 1490 160 {lab=gn0}
C {devices/lab_pin.sym} 1490 160 0 0 {name=p66 sig_type=std_logic lab=gn0}
N 1520 180 1490 180 {lab=gn1}
C {devices/lab_pin.sym} 1490 180 0 0 {name=p67 sig_type=std_logic lab=gn1}
N 1520 200 1490 200 {lab=gn2_b}
C {devices/lab_pin.sym} 1490 200 0 0 {name=p68 sig_type=std_logic lab=gn2_b}
N 1880 160 1910 160 {lab=dn_s3}
C {devices/lab_pin.sym} 1910 160 0 1 {name=p69 sig_type=std_logic lab=dn_s3}
N 1880 180 1910 180 {lab=vddd}
C {devices/lab_pin.sym} 1910 180 0 1 {name=p70 sig_type=std_logic lab=vddd}
N 1880 200 1910 200 {lab=vss}
C {devices/lab_pin.sym} 1910 200 0 1 {name=p71 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 1700 410 0 0 {name=xdis3}
N 1520 400 1490 400 {lab=dn_s3}
C {devices/lab_pin.sym} 1490 400 0 0 {name=p72 sig_type=std_logic lab=dn_s3}
N 1520 420 1490 420 {lab=d_s3}
C {devices/lab_pin.sym} 1490 420 0 0 {name=p73 sig_type=std_logic lab=d_s3}
N 1880 400 1910 400 {lab=vddd}
C {devices/lab_pin.sym} 1910 400 0 1 {name=p74 sig_type=std_logic lab=vddd}
N 1880 420 1910 420 {lab=vss}
C {devices/lab_pin.sym} 1910 420 0 1 {name=p75 sig_type=std_logic lab=vss}
C {v2_nand3_18.sym} 1700 640 0 0 {name=xdns4}
N 1520 620 1490 620 {lab=gn0_b}
C {devices/lab_pin.sym} 1490 620 0 0 {name=p76 sig_type=std_logic lab=gn0_b}
N 1520 640 1490 640 {lab=gn1_b}
C {devices/lab_pin.sym} 1490 640 0 0 {name=p77 sig_type=std_logic lab=gn1_b}
N 1520 660 1490 660 {lab=gn2}
C {devices/lab_pin.sym} 1490 660 0 0 {name=p78 sig_type=std_logic lab=gn2}
N 1880 620 1910 620 {lab=dn_s4}
C {devices/lab_pin.sym} 1910 620 0 1 {name=p79 sig_type=std_logic lab=dn_s4}
N 1880 640 1910 640 {lab=vddd}
C {devices/lab_pin.sym} 1910 640 0 1 {name=p80 sig_type=std_logic lab=vddd}
N 1880 660 1910 660 {lab=vss}
C {devices/lab_pin.sym} 1910 660 0 1 {name=p81 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 1700 870 0 0 {name=xdis4}
N 1520 860 1490 860 {lab=dn_s4}
C {devices/lab_pin.sym} 1490 860 0 0 {name=p82 sig_type=std_logic lab=dn_s4}
N 1520 880 1490 880 {lab=d_s4}
C {devices/lab_pin.sym} 1490 880 0 0 {name=p83 sig_type=std_logic lab=d_s4}
N 1880 860 1910 860 {lab=vddd}
C {devices/lab_pin.sym} 1910 860 0 1 {name=p84 sig_type=std_logic lab=vddd}
N 1880 880 1910 880 {lab=vss}
C {devices/lab_pin.sym} 1910 880 0 1 {name=p85 sig_type=std_logic lab=vss}
C {v2_nand3_18.sym} 1700 1100 0 0 {name=xdns5}
N 1520 1080 1490 1080 {lab=gn0}
C {devices/lab_pin.sym} 1490 1080 0 0 {name=p86 sig_type=std_logic lab=gn0}
N 1520 1100 1490 1100 {lab=gn1_b}
C {devices/lab_pin.sym} 1490 1100 0 0 {name=p87 sig_type=std_logic lab=gn1_b}
N 1520 1120 1490 1120 {lab=gn2}
C {devices/lab_pin.sym} 1490 1120 0 0 {name=p88 sig_type=std_logic lab=gn2}
N 1880 1080 1910 1080 {lab=dn_s5}
C {devices/lab_pin.sym} 1910 1080 0 1 {name=p89 sig_type=std_logic lab=dn_s5}
N 1880 1100 1910 1100 {lab=vddd}
C {devices/lab_pin.sym} 1910 1100 0 1 {name=p90 sig_type=std_logic lab=vddd}
N 1880 1120 1910 1120 {lab=vss}
C {devices/lab_pin.sym} 1910 1120 0 1 {name=p91 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 1700 1330 0 0 {name=xdis5}
N 1520 1320 1490 1320 {lab=dn_s5}
C {devices/lab_pin.sym} 1490 1320 0 0 {name=p92 sig_type=std_logic lab=dn_s5}
N 1520 1340 1490 1340 {lab=d_s5}
C {devices/lab_pin.sym} 1490 1340 0 0 {name=p93 sig_type=std_logic lab=d_s5}
N 1880 1320 1910 1320 {lab=vddd}
C {devices/lab_pin.sym} 1910 1320 0 1 {name=p94 sig_type=std_logic lab=vddd}
N 1880 1340 1910 1340 {lab=vss}
C {devices/lab_pin.sym} 1910 1340 0 1 {name=p95 sig_type=std_logic lab=vss}
C {v2_nand3_18.sym} 1700 1560 0 0 {name=xdns6}
N 1520 1540 1490 1540 {lab=gn0_b}
C {devices/lab_pin.sym} 1490 1540 0 0 {name=p96 sig_type=std_logic lab=gn0_b}
N 1520 1560 1490 1560 {lab=gn1}
C {devices/lab_pin.sym} 1490 1560 0 0 {name=p97 sig_type=std_logic lab=gn1}
N 1520 1580 1490 1580 {lab=gn2}
C {devices/lab_pin.sym} 1490 1580 0 0 {name=p98 sig_type=std_logic lab=gn2}
N 1880 1540 1910 1540 {lab=dn_s6}
C {devices/lab_pin.sym} 1910 1540 0 1 {name=p99 sig_type=std_logic lab=dn_s6}
N 1880 1560 1910 1560 {lab=vddd}
C {devices/lab_pin.sym} 1910 1560 0 1 {name=p100 sig_type=std_logic lab=vddd}
N 1880 1580 1910 1580 {lab=vss}
C {devices/lab_pin.sym} 1910 1580 0 1 {name=p101 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 2800 -50 0 0 {name=xdis6}
N 2620 -60 2590 -60 {lab=dn_s6}
C {devices/lab_pin.sym} 2590 -60 0 0 {name=p102 sig_type=std_logic lab=dn_s6}
N 2620 -40 2590 -40 {lab=d_s6}
C {devices/lab_pin.sym} 2590 -40 0 0 {name=p103 sig_type=std_logic lab=d_s6}
N 2980 -60 3010 -60 {lab=vddd}
C {devices/lab_pin.sym} 3010 -60 0 1 {name=p104 sig_type=std_logic lab=vddd}
N 2980 -40 3010 -40 {lab=vss}
C {devices/lab_pin.sym} 3010 -40 0 1 {name=p105 sig_type=std_logic lab=vss}
C {v2_nand3_18.sym} 2800 180 0 0 {name=xdns7}
N 2620 160 2590 160 {lab=gn0}
C {devices/lab_pin.sym} 2590 160 0 0 {name=p106 sig_type=std_logic lab=gn0}
N 2620 180 2590 180 {lab=gn1}
C {devices/lab_pin.sym} 2590 180 0 0 {name=p107 sig_type=std_logic lab=gn1}
N 2620 200 2590 200 {lab=gn2}
C {devices/lab_pin.sym} 2590 200 0 0 {name=p108 sig_type=std_logic lab=gn2}
N 2980 160 3010 160 {lab=dn_s7}
C {devices/lab_pin.sym} 3010 160 0 1 {name=p109 sig_type=std_logic lab=dn_s7}
N 2980 180 3010 180 {lab=vddd}
C {devices/lab_pin.sym} 3010 180 0 1 {name=p110 sig_type=std_logic lab=vddd}
N 2980 200 3010 200 {lab=vss}
C {devices/lab_pin.sym} 3010 200 0 1 {name=p111 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 2800 410 0 0 {name=xdis7}
N 2620 400 2590 400 {lab=dn_s7}
C {devices/lab_pin.sym} 2590 400 0 0 {name=p112 sig_type=std_logic lab=dn_s7}
N 2620 420 2590 420 {lab=d_s7}
C {devices/lab_pin.sym} 2590 420 0 0 {name=p113 sig_type=std_logic lab=d_s7}
N 2980 400 3010 400 {lab=vddd}
C {devices/lab_pin.sym} 3010 400 0 1 {name=p114 sig_type=std_logic lab=vddd}
N 2980 420 3010 420 {lab=vss}
C {devices/lab_pin.sym} 3010 420 0 1 {name=p115 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 2800 630 0 0 {name=xdh_hp0}
N 2620 620 2590 620 {lab=hp0}
C {devices/lab_pin.sym} 2590 620 0 0 {name=p116 sig_type=std_logic lab=hp0}
N 2620 640 2590 640 {lab=hp0_b}
C {devices/lab_pin.sym} 2590 640 0 0 {name=p117 sig_type=std_logic lab=hp0_b}
N 2980 620 3010 620 {lab=vddd}
C {devices/lab_pin.sym} 3010 620 0 1 {name=p118 sig_type=std_logic lab=vddd}
N 2980 640 3010 640 {lab=vss}
C {devices/lab_pin.sym} 3010 640 0 1 {name=p119 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 2800 850 0 0 {name=xdh_hp1}
N 2620 840 2590 840 {lab=hp1}
C {devices/lab_pin.sym} 2590 840 0 0 {name=p120 sig_type=std_logic lab=hp1}
N 2620 860 2590 860 {lab=hp1_b}
C {devices/lab_pin.sym} 2590 860 0 0 {name=p121 sig_type=std_logic lab=hp1_b}
N 2980 840 3010 840 {lab=vddd}
C {devices/lab_pin.sym} 3010 840 0 1 {name=p122 sig_type=std_logic lab=vddd}
N 2980 860 3010 860 {lab=vss}
C {devices/lab_pin.sym} 3010 860 0 1 {name=p123 sig_type=std_logic lab=vss}
C {v2_nand2_18.sym} 2800 1080 0 0 {name=xdnh1}
N 2620 1060 2590 1060 {lab=hp0}
C {devices/lab_pin.sym} 2590 1060 0 0 {name=p124 sig_type=std_logic lab=hp0}
N 2620 1080 2590 1080 {lab=hp1_b}
C {devices/lab_pin.sym} 2590 1080 0 0 {name=p125 sig_type=std_logic lab=hp1_b}
N 2620 1100 2590 1100 {lab=dn_h1}
C {devices/lab_pin.sym} 2590 1100 0 0 {name=p126 sig_type=std_logic lab=dn_h1}
N 2980 1060 3010 1060 {lab=vddd}
C {devices/lab_pin.sym} 3010 1060 0 1 {name=p127 sig_type=std_logic lab=vddd}
N 2980 1080 3010 1080 {lab=vss}
C {devices/lab_pin.sym} 3010 1080 0 1 {name=p128 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 2800 1310 0 0 {name=xdih1}
N 2620 1300 2590 1300 {lab=dn_h1}
C {devices/lab_pin.sym} 2590 1300 0 0 {name=p129 sig_type=std_logic lab=dn_h1}
N 2620 1320 2590 1320 {lab=d_h1}
C {devices/lab_pin.sym} 2590 1320 0 0 {name=p130 sig_type=std_logic lab=d_h1}
N 2980 1300 3010 1300 {lab=vddd}
C {devices/lab_pin.sym} 3010 1300 0 1 {name=p131 sig_type=std_logic lab=vddd}
N 2980 1320 3010 1320 {lab=vss}
C {devices/lab_pin.sym} 3010 1320 0 1 {name=p132 sig_type=std_logic lab=vss}
C {v2_nand2_18.sym} 2800 1540 0 0 {name=xdnh2}
N 2620 1520 2590 1520 {lab=hp0_b}
C {devices/lab_pin.sym} 2590 1520 0 0 {name=p133 sig_type=std_logic lab=hp0_b}
N 2620 1540 2590 1540 {lab=hp1}
C {devices/lab_pin.sym} 2590 1540 0 0 {name=p134 sig_type=std_logic lab=hp1}
N 2620 1560 2590 1560 {lab=dn_h2}
C {devices/lab_pin.sym} 2590 1560 0 0 {name=p135 sig_type=std_logic lab=dn_h2}
N 2980 1520 3010 1520 {lab=vddd}
C {devices/lab_pin.sym} 3010 1520 0 1 {name=p136 sig_type=std_logic lab=vddd}
N 2980 1540 3010 1540 {lab=vss}
C {devices/lab_pin.sym} 3010 1540 0 1 {name=p137 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 3900 -50 0 0 {name=xdih2}
N 3720 -60 3690 -60 {lab=dn_h2}
C {devices/lab_pin.sym} 3690 -60 0 0 {name=p138 sig_type=std_logic lab=dn_h2}
N 3720 -40 3690 -40 {lab=d_h2}
C {devices/lab_pin.sym} 3690 -40 0 0 {name=p139 sig_type=std_logic lab=d_h2}
N 4080 -60 4110 -60 {lab=vddd}
C {devices/lab_pin.sym} 4110 -60 0 1 {name=p140 sig_type=std_logic lab=vddd}
N 4080 -40 4110 -40 {lab=vss}
C {devices/lab_pin.sym} 4110 -40 0 1 {name=p141 sig_type=std_logic lab=vss}
C {v2_nand2_18.sym} 3900 180 0 0 {name=xdnh3}
N 3720 160 3690 160 {lab=hp0}
C {devices/lab_pin.sym} 3690 160 0 0 {name=p142 sig_type=std_logic lab=hp0}
N 3720 180 3690 180 {lab=hp1}
C {devices/lab_pin.sym} 3690 180 0 0 {name=p143 sig_type=std_logic lab=hp1}
N 3720 200 3690 200 {lab=dn_h3}
C {devices/lab_pin.sym} 3690 200 0 0 {name=p144 sig_type=std_logic lab=dn_h3}
N 4080 160 4110 160 {lab=vddd}
C {devices/lab_pin.sym} 4110 160 0 1 {name=p145 sig_type=std_logic lab=vddd}
N 4080 180 4110 180 {lab=vss}
C {devices/lab_pin.sym} 4110 180 0 1 {name=p146 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 3900 410 0 0 {name=xdih3}
N 3720 400 3690 400 {lab=dn_h3}
C {devices/lab_pin.sym} 3690 400 0 0 {name=p147 sig_type=std_logic lab=dn_h3}
N 3720 420 3690 420 {lab=d_h3}
C {devices/lab_pin.sym} 3690 420 0 0 {name=p148 sig_type=std_logic lab=d_h3}
N 4080 400 4110 400 {lab=vddd}
C {devices/lab_pin.sym} 4110 400 0 1 {name=p149 sig_type=std_logic lab=vddd}
N 4080 420 4110 420 {lab=vss}
C {devices/lab_pin.sym} 4110 420 0 1 {name=p150 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 3900 630 0 0 {name=xdl_lp0}
N 3720 620 3690 620 {lab=lp0}
C {devices/lab_pin.sym} 3690 620 0 0 {name=p151 sig_type=std_logic lab=lp0}
N 3720 640 3690 640 {lab=lp0_b}
C {devices/lab_pin.sym} 3690 640 0 0 {name=p152 sig_type=std_logic lab=lp0_b}
N 4080 620 4110 620 {lab=vddd}
C {devices/lab_pin.sym} 4110 620 0 1 {name=p153 sig_type=std_logic lab=vddd}
N 4080 640 4110 640 {lab=vss}
C {devices/lab_pin.sym} 4110 640 0 1 {name=p154 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 3900 850 0 0 {name=xdl_lp1}
N 3720 840 3690 840 {lab=lp1}
C {devices/lab_pin.sym} 3690 840 0 0 {name=p155 sig_type=std_logic lab=lp1}
N 3720 860 3690 860 {lab=lp1_b}
C {devices/lab_pin.sym} 3690 860 0 0 {name=p156 sig_type=std_logic lab=lp1_b}
N 4080 840 4110 840 {lab=vddd}
C {devices/lab_pin.sym} 4110 840 0 1 {name=p157 sig_type=std_logic lab=vddd}
N 4080 860 4110 860 {lab=vss}
C {devices/lab_pin.sym} 4110 860 0 1 {name=p158 sig_type=std_logic lab=vss}
C {v2_nand2_18.sym} 3900 1080 0 0 {name=xdnl1}
N 3720 1060 3690 1060 {lab=lp0}
C {devices/lab_pin.sym} 3690 1060 0 0 {name=p159 sig_type=std_logic lab=lp0}
N 3720 1080 3690 1080 {lab=lp1_b}
C {devices/lab_pin.sym} 3690 1080 0 0 {name=p160 sig_type=std_logic lab=lp1_b}
N 3720 1100 3690 1100 {lab=dn_l1}
C {devices/lab_pin.sym} 3690 1100 0 0 {name=p161 sig_type=std_logic lab=dn_l1}
N 4080 1060 4110 1060 {lab=vddd}
C {devices/lab_pin.sym} 4110 1060 0 1 {name=p162 sig_type=std_logic lab=vddd}
N 4080 1080 4110 1080 {lab=vss}
C {devices/lab_pin.sym} 4110 1080 0 1 {name=p163 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 3900 1310 0 0 {name=xdil1}
N 3720 1300 3690 1300 {lab=dn_l1}
C {devices/lab_pin.sym} 3690 1300 0 0 {name=p164 sig_type=std_logic lab=dn_l1}
N 3720 1320 3690 1320 {lab=d_l1}
C {devices/lab_pin.sym} 3690 1320 0 0 {name=p165 sig_type=std_logic lab=d_l1}
N 4080 1300 4110 1300 {lab=vddd}
C {devices/lab_pin.sym} 4110 1300 0 1 {name=p166 sig_type=std_logic lab=vddd}
N 4080 1320 4110 1320 {lab=vss}
C {devices/lab_pin.sym} 4110 1320 0 1 {name=p167 sig_type=std_logic lab=vss}
C {v2_nand2_18.sym} 3900 1540 0 0 {name=xdnl2}
N 3720 1520 3690 1520 {lab=lp0_b}
C {devices/lab_pin.sym} 3690 1520 0 0 {name=p168 sig_type=std_logic lab=lp0_b}
N 3720 1540 3690 1540 {lab=lp1}
C {devices/lab_pin.sym} 3690 1540 0 0 {name=p169 sig_type=std_logic lab=lp1}
N 3720 1560 3690 1560 {lab=dn_l2}
C {devices/lab_pin.sym} 3690 1560 0 0 {name=p170 sig_type=std_logic lab=dn_l2}
N 4080 1520 4110 1520 {lab=vddd}
C {devices/lab_pin.sym} 4110 1520 0 1 {name=p171 sig_type=std_logic lab=vddd}
N 4080 1540 4110 1540 {lab=vss}
C {devices/lab_pin.sym} 4110 1540 0 1 {name=p172 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 5000 -50 0 0 {name=xdil2}
N 4820 -60 4790 -60 {lab=dn_l2}
C {devices/lab_pin.sym} 4790 -60 0 0 {name=p173 sig_type=std_logic lab=dn_l2}
N 4820 -40 4790 -40 {lab=d_l2}
C {devices/lab_pin.sym} 4790 -40 0 0 {name=p174 sig_type=std_logic lab=d_l2}
N 5180 -60 5210 -60 {lab=vddd}
C {devices/lab_pin.sym} 5210 -60 0 1 {name=p175 sig_type=std_logic lab=vddd}
N 5180 -40 5210 -40 {lab=vss}
C {devices/lab_pin.sym} 5210 -40 0 1 {name=p176 sig_type=std_logic lab=vss}
C {v2_nand2_18.sym} 5000 180 0 0 {name=xdnl3}
N 4820 160 4790 160 {lab=lp0}
C {devices/lab_pin.sym} 4790 160 0 0 {name=p177 sig_type=std_logic lab=lp0}
N 4820 180 4790 180 {lab=lp1}
C {devices/lab_pin.sym} 4790 180 0 0 {name=p178 sig_type=std_logic lab=lp1}
N 4820 200 4790 200 {lab=dn_l3}
C {devices/lab_pin.sym} 4790 200 0 0 {name=p179 sig_type=std_logic lab=dn_l3}
N 5180 160 5210 160 {lab=vddd}
C {devices/lab_pin.sym} 5210 160 0 1 {name=p180 sig_type=std_logic lab=vddd}
N 5180 180 5210 180 {lab=vss}
C {devices/lab_pin.sym} 5210 180 0 1 {name=p181 sig_type=std_logic lab=vss}
C {v2_inv18.sym} 5000 410 0 0 {name=xdil3}
N 4820 400 4790 400 {lab=dn_l3}
C {devices/lab_pin.sym} 4790 400 0 0 {name=p182 sig_type=std_logic lab=dn_l3}
N 4820 420 4790 420 {lab=d_l3}
C {devices/lab_pin.sym} 4790 420 0 0 {name=p183 sig_type=std_logic lab=d_l3}
N 5180 400 5210 400 {lab=vddd}
C {devices/lab_pin.sym} 5210 400 0 1 {name=p184 sig_type=std_logic lab=vddd}
N 5180 420 5210 420 {lab=vss}
C {devices/lab_pin.sym} 5210 420 0 1 {name=p185 sig_type=std_logic lab=vss}
