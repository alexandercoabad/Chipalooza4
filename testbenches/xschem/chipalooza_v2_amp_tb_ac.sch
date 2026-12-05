v {xschem version=3.4.8RC file_version=1.3}
G {}
K {}
V {}
S {}
E {}
T {chipalooza_v2_amp_tb_ac - AC gain, code 7, 50 pF coupling bank, enabled; same conditions as v2/sim/ctlint.py (generated, xschem not run)} -300 -400 0 0 0.5 0.5 {}
C {chipalooza_v2_amp.sym} 800 400 0 0 {name=x1}
N 620 330 590 330 {lab=in}
C {devices/lab_pin.sym} 590 330 0 0 {name=p1 sig_type=std_logic lab=in}
N 620 350 590 350 {lab=cext}
C {devices/lab_pin.sym} 590 350 0 0 {name=p2 sig_type=std_logic lab=cext}
N 620 370 590 370 {lab=out}
C {devices/lab_pin.sym} 590 370 0 0 {name=p3 sig_type=std_logic lab=out}
N 620 390 590 390 {lab=tp_bias}
C {devices/lab_pin.sym} 590 390 0 0 {name=p4 sig_type=std_logic lab=tp_bias}
N 620 410 590 410 {lab=vdda}
C {devices/lab_pin.sym} 590 410 0 0 {name=p5 sig_type=std_logic lab=vdda}
N 620 430 590 430 {lab=vddd}
C {devices/lab_pin.sym} 590 430 0 0 {name=p6 sig_type=std_logic lab=vddd}
N 620 450 590 450 {lab=GND}
C {devices/lab_pin.sym} 590 450 0 0 {name=p7 sig_type=std_logic lab=GND}
N 620 470 590 470 {lab=gain0}
C {devices/lab_pin.sym} 590 470 0 0 {name=p8 sig_type=std_logic lab=gain0}
N 980 330 1010 330 {lab=gain1}
C {devices/lab_pin.sym} 1010 330 0 1 {name=p9 sig_type=std_logic lab=gain1}
N 980 350 1010 350 {lab=gain2}
C {devices/lab_pin.sym} 1010 350 0 1 {name=p10 sig_type=std_logic lab=gain2}
N 980 370 1010 370 {lab=hp0}
C {devices/lab_pin.sym} 1010 370 0 1 {name=p11 sig_type=std_logic lab=hp0}
N 980 390 1010 390 {lab=hp1}
C {devices/lab_pin.sym} 1010 390 0 1 {name=p12 sig_type=std_logic lab=hp1}
N 980 410 1010 410 {lab=lp0}
C {devices/lab_pin.sym} 1010 410 0 1 {name=p13 sig_type=std_logic lab=lp0}
N 980 430 1010 430 {lab=lp1}
C {devices/lab_pin.sym} 1010 430 0 1 {name=p14 sig_type=std_logic lab=lp1}
N 980 450 1010 450 {lab=en}
C {devices/lab_pin.sym} 1010 450 0 1 {name=p15 sig_type=std_logic lab=en}
C {devices/vsource.sym} -300 600 0 0 {name=Vdda value="3.3"}
N -300 570 -330 570 {lab=vdda}
C {devices/lab_pin.sym} -330 570 0 0 {name=p16 sig_type=std_logic lab=vdda}
N -300 630 -330 630 {lab=GND}
C {devices/lab_pin.sym} -330 630 0 0 {name=p17 sig_type=std_logic lab=GND}
C {devices/vsource.sym} -140 600 0 0 {name=Vddd value="1.8"}
N -140 570 -170 570 {lab=vddd}
C {devices/lab_pin.sym} -170 570 0 0 {name=p18 sig_type=std_logic lab=vddd}
N -140 630 -170 630 {lab=GND}
C {devices/lab_pin.sym} -170 630 0 0 {name=p19 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 20 600 0 0 {name=Vin value="dc 0 ac 1"}
N 20 570 -10 570 {lab=in}
C {devices/lab_pin.sym} -10 570 0 0 {name=p20 sig_type=std_logic lab=in}
N 20 630 -10 630 {lab=GND}
C {devices/lab_pin.sym} -10 630 0 0 {name=p21 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 180 600 0 0 {name=Vg0 value="1.8"}
N 180 570 150 570 {lab=gain0}
C {devices/lab_pin.sym} 150 570 0 0 {name=p22 sig_type=std_logic lab=gain0}
N 180 630 150 630 {lab=GND}
C {devices/lab_pin.sym} 150 630 0 0 {name=p23 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 340 600 0 0 {name=Vg1 value="1.8"}
N 340 570 310 570 {lab=gain1}
C {devices/lab_pin.sym} 310 570 0 0 {name=p24 sig_type=std_logic lab=gain1}
N 340 630 310 630 {lab=GND}
C {devices/lab_pin.sym} 310 630 0 0 {name=p25 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 500 600 0 0 {name=Vg2 value="1.8"}
N 500 570 470 570 {lab=gain2}
C {devices/lab_pin.sym} 470 570 0 0 {name=p26 sig_type=std_logic lab=gain2}
N 500 630 470 630 {lab=GND}
C {devices/lab_pin.sym} 470 630 0 0 {name=p27 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 660 600 0 0 {name=Vhp0 value="1.8"}
N 660 570 630 570 {lab=hp0}
C {devices/lab_pin.sym} 630 570 0 0 {name=p28 sig_type=std_logic lab=hp0}
N 660 630 630 630 {lab=GND}
C {devices/lab_pin.sym} 630 630 0 0 {name=p29 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 820 600 0 0 {name=Vhp1 value="1.8"}
N 820 570 790 570 {lab=hp1}
C {devices/lab_pin.sym} 790 570 0 0 {name=p30 sig_type=std_logic lab=hp1}
N 820 630 790 630 {lab=GND}
C {devices/lab_pin.sym} 790 630 0 0 {name=p31 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 980 600 0 0 {name=Vlp0 value="0"}
N 980 570 950 570 {lab=lp0}
C {devices/lab_pin.sym} 950 570 0 0 {name=p32 sig_type=std_logic lab=lp0}
N 980 630 950 630 {lab=GND}
C {devices/lab_pin.sym} 950 630 0 0 {name=p33 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 1140 600 0 0 {name=Vlp1 value="0"}
N 1140 570 1110 570 {lab=lp1}
C {devices/lab_pin.sym} 1110 570 0 0 {name=p34 sig_type=std_logic lab=lp1}
N 1140 630 1110 630 {lab=GND}
C {devices/lab_pin.sym} 1110 630 0 0 {name=p35 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 1300 600 0 0 {name=Ven value="1.8"}
N 1300 570 1270 570 {lab=en}
C {devices/lab_pin.sym} 1270 570 0 0 {name=p36 sig_type=std_logic lab=en}
N 1300 630 1270 630 {lab=GND}
C {devices/lab_pin.sym} 1270 630 0 0 {name=p37 sig_type=std_logic lab=GND}
C {devices/vsource.sym} 1460 600 0 0 {name=Vmid value="1.65"}
N 1460 570 1430 570 {lab=vmid}
C {devices/lab_pin.sym} 1430 570 0 0 {name=p38 sig_type=std_logic lab=vmid}
N 1460 630 1430 630 {lab=GND}
C {devices/lab_pin.sym} 1430 630 0 0 {name=p39 sig_type=std_logic lab=GND}
C {devices/res.sym} 1500 700 0 0 {name=Rload value=100k m=1}
N 1500 670 1470 670 {lab=out}
C {devices/lab_pin.sym} 1470 670 0 0 {name=p40 sig_type=std_logic lab=out}
N 1500 730 1470 730 {lab=vmid}
C {devices/lab_pin.sym} 1470 730 0 0 {name=p41 sig_type=std_logic lab=vmid}
C {devices/capa.sym} 1700 700 0 0 {name=Cload value=20p m=1}
N 1700 670 1670 670 {lab=out}
C {devices/lab_pin.sym} 1670 670 0 0 {name=p42 sig_type=std_logic lab=out}
N 1700 730 1670 730 {lab=GND}
C {devices/lab_pin.sym} 1670 730 0 0 {name=p43 sig_type=std_logic lab=GND}
C {devices/code_shown.sym} 1200 -100 0 0 {name=SPICE only_toplevel=false value=".lib $::SKY130_MODELS/sky130.lib.spice tt
.temp 27
.option savecurrents
.control
save all
op
remzerovec
write chipalooza_v2_amp_tb_ac.raw
set appendwrite
ac dec 20 1k 1G
remzerovec
write chipalooza_v2_amp_tb_ac.raw
meas ac gpk MAX vdb(out)
quit 0
.endc
"}
