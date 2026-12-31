# v2 xschem schematics (`schematic/xschem/`)

Generated from the simulation netlist generators in `../sim` (`v2.py`, `ctl.py`), so the schematic cannot drift from the simulated circuit.
The top cell (`chipalooza_v2_amp`), the core amplifier (`v2_core`), the three switch banks (`v2_rin_bank`, `v2_cc_bank`, `v2_cf_bank`), the level shifters (`v2_lvlup`, `v2_lvlup_en`) and the leaf cells (`v2_tg_*` transmission gates, `v2_inv18`, `v2_nand2_18`, `v2_nand3_18`) are drawn with wires: the signal path, the shared buses of the banks, the parallel unit devices, the drain and gate pairs and the series stacks. Supplies, enables and the control buses are net labels. The decoder (`v2_decoder`) and the control block (`v2_ctl`) only contain instances of the cells above and are connected by net labels on every pin, placed on a generated grid (same method as `schem/gen_xschem.py` of the dsm_adc repository). `scripts/check_v2_xschem.py` builds the nets from the wires and labels and compares them with the simulation netlist, so a missing or wrong wire fails the check. Pictures: `render/img/schematic_{top,core,rin_bank,cc_bank,cf_bank,lvlup,tg_rin,tg_cc,inv18,nand3_18}.png`.

    python3 scripts/gen_v2_xschem.py     # (re)writes the .sch/.sym files here and the testbench in ../../testbenches/xschem (needs numpy only)
    python3 scripts/check_v2_xschem.py   # flattens chipalooza_v2_amp.sch and compares it with the simulated netlist; 8 injected faults must be rejected

Hierarchy: `chipalooza_v2_amp` -> `v2_core`, `v2_rin_bank` (8 x resistor + `v2_tg_rin`, 8/24 µm switch, for codes 0 to 5, or `v2_tg_rin2x`, 16/48 µm, for codes 6 and 7), `v2_cc_bank` (10/30/50 pF + `v2_tg_cc`),
`v2_cf_bank` (1/4/16 pF + `v2_tg_cf`), `v2_ctl` (`v2_decoder` + 15 level shifters `v2_lvlup`, `v2_lvlup_en`).
`testbenches/xschem/chipalooza_v2_amp_tb_ac.sch` is an AC testbench (code 7, 50 pF coupling bank); it is not netlisted by the checker.

    SKY130PR=... XSCHEM_SKY130=<clone of github.com/StefanSchippers/xschem_sky130> python3 scripts/run_xschem_sim.py
                                 # netlists tb_v2_amp.sch with xschem (3.4.4, headless), simulates it with ngspice and prints peak gain and -3 dB corners

Status: the netlist produced by xschem was simulated: code 7, 50 pF coupling bank, tt 27 C, 3.3 V / 1.8 V gives a peak gain of 25.04 dB and fL 0.447 MHz, the same as the
tt row of `results/ctl_integration.txt` (25.04 dB, 0.447 MHz; fH 1.41 MHz here against 1.26 MHz there, one step of the 20 points/decade grid).
Checked: 362 devices (347 FETs, 9 resistors, 6 capacitors) match the simulated netlist. Not done: LVS (no layout yet). xschem 3.4.4 leaves the `ad/as/pd/ps/nrd/nrs` expr() properties unevaluated, so `run_xschem_sim.py` drops them and the PDK model defaults are used, as in the repository's own sim netlists.
MIM capacitor sizes are an area-only estimate (2 fF/um^2; total 0.0555 mm^2).
