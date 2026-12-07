# layout/ : sub-block layouts (Magic, Sky130A), 5-6 Dec 2026

Same method as `layout/` in the dsm_adc SMACD entry: the row/channel generator (`common/autolay3.py`, copied from `dsm_adc/layout/clkgen/` and extended) builds each cell from PDK pcells
(Magic `gencell`); one flat reference netlist per cell is the single source of truth (`common/gen_refs.py`, from `netlist/schematic/chipalooza_v2_amp.spice`); each cell is checked with Magic DRC,
the official KLayout `sky130A_mr.drc` deck, Netgen LVS and fault-injected netlists that must fail LVS.

## Status: 20 cells, all clean

Pictures of every cell are in [`../render/img/`](../render/img/); the cell names in the first column link to them.

Widths are the cell width in um (the resistor cells are 9.4 um to 292 um tall, fixed by the resistor length). Columns: Magic DRC errors (flattened cell), KLayout `sky130A_mr` items, Netgen + `wcheck.py` LVS,
and how many of the fault-injected netlists fail LVS.

| Cell | What it is | Width um | Magic | KLayout | LVS | Faults detected |
|---|---|---|---|---|---|---|
| [`v2_tg_rin`](../render/img/v2_tg_rin.png) | Rin switch, 8 / 24 um | 21.8 | 0 | 0 | match | 6 of 6 |
| [`v2_tg_rin2x`](../render/img/v2_tg_rin2x.png) | Rin switch, 16 / 48 um (gain codes 6, 7) | 40.1 | 0 | 0 | match | 6 of 6 |
| [`v2_tg_cc`](../render/img/v2_tg_cc.png) | coupling-cap bank switch | 76.7 | 0 | 0 | match | 6 of 6 |
| [`v2_tg_cf`](../render/img/v2_tg_cf.png) | feedback-cap bank switch | 9.6 | 0 | 0 | match | 6 of 6 |
| [`v2_inv18`](../render/img/v2_inv18.png) | 1.8 V inverter | 9.8 | 0 | 0 | match | 6 of 6 |
| [`v2_nand2_18`](../render/img/v2_nand2_18.png) | 1.8 V NAND2 | 16.2 | 0 | 0 | match | 6 of 6 |
| [`v2_nand3_18`](../render/img/v2_nand3_18.png) | 1.8 V NAND3 | 22.6 | 0 | 0 | match | 6 of 6 |
| [`v2_lvlup`](../render/img/v2_lvlup.png) | level shifter 1.8 V to 3.3 V | 37.1 | 0 | 0 | match | 6 of 6 |
| [`v2_lvlup_en`](../render/img/v2_lvlup_en.png) | level shifter with enable pair | 56.6 | 0 | 0 | match | 6 of 6 |
| [`v2_decoder`](../render/img/v2_decoder.png) | gain / HP / LP decoder (114 devices) | 427.4 | 0 | 0 | match | 6 of 6 |
| [`v2_cf_bank`](../render/img/v2_cf_bank.png) | feedback-cap bank: 3 MiM + 3 switches | 237.8 | 0 | 0 | match | 7 of 7 |
| [`v2_cc_bank`](../render/img/v2_cc_bank.png) | coupling-cap bank: 51 unit MiM + 3 switches | 1136.7 | 0 | 0 | match | 7 of 7 |
| [`v2_cc_sw`](../render/img/v2_cc_sw.png) | coupling-cap bank switches only (no capacitors) | 276.4 | 0 | 0 | match | 6 of 6 |
| [`v2_cc_caps`](../render/img/v2_cc_caps.png) | 51 unit MiM capacitors as a 2-D array, 342.8 x 197.1 um | 342.8 | 0 | 0 | match | 5 of 5 |
| [`v2_cf_sw`](../render/img/v2_cf_sw.png) | feedback-cap bank switches only | 18.4 | 0 | 0 | match | 6 of 6 |
| [`v2_cf_caps`](../render/img/v2_cf_caps.png) | 13 unit MiM capacitors as a 2-D array, 107.9 x 153.4 um | 107.9 | 0 | 0 | match | 5 of 5 |
| [`v2_core_fets`](../render/img/v2_core_fets.png) | inverter core, all transistors (no Rf) | 430.2 | 0 | 0 | match | 6 of 6 |
| [`v2_rin_sw`](../render/img/v2_rin_sw.png) | 8 Rin switches (no resistors) | 241.1 | 0 | 0 | match | 6 of 6 |
| [`v2_rin_res`](../render/img/v2_rin_res.png) | 8 poly Rin resistors | n/a (fixed) | 0 | 0 | match | 5 of 5 |
| [`v2_rf`](../render/img/v2_rf.png) | 100 k feedback poly resistor | n/a (fixed) | 0 | 0 | match | 5 of 5 |

Reproduce: `make layout-cells` (about 15 minutes on 2 cores after the one-time PDK build; needs `tools/setup_open_pdks.sh` and apt `klayout netgen-lvs`). Each cell directory holds a `summary.txt` with the numbers above.
Checked 5-6 Dec 2026 in the cloud sandbox. The KLayout deck was also run on a copy with an injected 0.2 um metal2 sliver and flagged it, so the 0 is not a deck that did nothing.

Click a cell name to see its picture (`render/img/`, made by `common/render.py` from the GDS).

## What is **not** laid out

- **The control block `v2_ctl`** (decoder plus 15 level shifters, 266 devices, flat): the router did not converge (1 unresolved conflict after 60 000 iterations, about 45 minutes, 977 um wide, no usable layout). Its parts
  (`v2_decoder`, `v2_lvlup`, `v2_lvlup_en`) are laid out individually; a version without the decoder (the 152 level-shifter devices) was started but not finished.
- **Top cell LVS is from Magic's extraction of the `.mag` files, not from the GDS**: Magic cannot connect a MiM capacitor from a GDS (the via3 cuts inside `capm` are read as plain vias), so a flat GDS read-back gives 64 unconnected top plates. The GDS gets an independent KLayout connectivity check instead (`common/gds_conn.py`: the 64 plates form 4 top-plate nets). The block `.mag` files refer to PDK-cell children in `layout/<cell>/build/`, which is gitignored: the GDS files are the deliverable, and `run_all.sh` rebuilds the children (same seed, identical GDS).
- **Post-layout simulation has the extracted capacitance, and the routing's wire resistance as series resistors at the block pins** (`common/wire_netlist.py`; not included: the metal inside the blocks; electromigration: see below); post-layout noise: see `common/pex_noise.py` below.
- **Cell shapes**: the row generator makes long strips (`v2_core_fets` 427 um, `v2_decoder` 424 um). The capacitor banks are split into a switch cell and a 2-D capacitor array (`v2_cc_sw` + `v2_cc_caps`, `v2_cf_sw` + `v2_cf_caps`, made by `common/gen_caps.py`); the old one-piece `v2_cc_bank` (1137 um strip) and `v2_cf_bank` stay as they were.
  The capacitors are not arranged for matching (no common centroid).
- **The `v2_core` resistor Rf and the Rin resistors are separate cells** (`v2_rf`, `v2_rin_res`), and the Rin switches are `v2_rin_sw`; the core transistors are `v2_core_fets`. They are reassembled in the top cell.

## Top cell (placed, routed and checked)

- `common/floorplan.py` places the 24 instances of 16 distinct cells (decoder, 14 + 1 level shifters, core transistors, Rf, Rin switches and resistors, cc and cf switches and capacitor arrays) in rows: [`render/img/top_floorplan.png`](../render/img/top_floorplan.png) (diagram), [`render/img/top_placed.png`](../render/img/top_placed.png) (placed layout, no wiring), `top/v2_top_placed.gds`.
- `common/route_top.py` maps every pin label of every block to its net of `netlist/schematic/chipalooza_v2_amp.spice` and routes the nets between the blocks: [`render/img/top_routed.png`](../render/img/top_routed.png), `top/v2_top_routed.gds`, `top/route_summary.txt`, `top/nets.json`.
  - Every pin leaves its block on its own metal3 column (the metal2 stub is extended; cap-array pins on metal4/metal5 and resistor pins on metal1 get the matching via stacks), then a maze router connects the terminals on a 0.9 um grid with metal2 (horizontal), metal3 (vertical) and metal4 (horizontal). Block outlines are obstacles. Signal wires are 0.3 um wide, vdda / vddd / vss 0.6 um.
  - Result: **64 multi-pin nets routed, 0 failed** (198 pins, 73 nets; the 9 single-pin nets are the amplifier's own inputs and outputs), 21.9 mm of wire on the grid, 144 via2 and 136 via3.
  - **Final top GDS `top/chipalooza_v2_amp.gds`** (written by Magic from `top/build/chipalooza_v2_amp.mag`; picture `render/img/top_final.png`): Magic DRC of the flattened top 0, KLayout `sky130A_mr.drc` 0 violations.
  - **Top LVS** (`common/top_build.sh`): hierarchical Magic extraction against the flat 506-device amplifier netlist `chipalooza_v2_amp/chipalooza_v2_amp_sch.spice`: Netgen "Circuits match uniquely", all 15 pins equivalent, `wcheck.py` OK. Negative tests, all detected: 7 netlist faults and 10 layout faults (5 opens: in, out, vdda, xcc_cm2, xcf_fm3; 5 shorts: in-out, vdda-vss, vdda-vddd, gain[0]-gain[1], cext-tp_bias).
  - **Bug found and fixed on the way:** the cap arrays drew the via4 contact 0.8 um square; Magic needs 1.18 um (0.8 cut + 2 x 0.19) and otherwise writes **no via4 cut**, so in the earlier cap-array GDS every top plate was floating (KLayout connectivity: 51 and 13 separate plates instead of 3 and 1). `gen_caps.py` now draws 1.18 um; the cap-array GDS files were rebuilt and re-verified (Magic 0, KLayout 0, LVS match, faults 5/5).
  - `wcheck.py` now expands any hierarchy depth and uses a 0.1 % tolerance (a +25 % width on one 8 um finger of 474 um was missed at 0.5 %).
- Size: the final GDS covers 518 x 454 um = 0.235 mm2 (die 529 x 452 um = 0.239 mm2, blocks 67 %); the tall feedback resistor stands 5 um from the nearest block (`RF_X`). Compaction: the routing channels between the rows went from 30 to 8 um and the escape margins to 85 % (`CH` and `ESCF` in `floorplan.py`); 6 um channels or 70 % margins no longer route (the router leaves nets open). Before: 542 x 562 um = 0.305 mm2. The Sky130 slot sizes are not published; the IHP template sizes (large 500 x 415 um = 0.21 mm2) are smaller than this floorplan.
- **Post-layout AC simulation** (`common/pex.sh`, `pex_tb.py`, `pex_run.py`; `top/pex/pex_results.txt`): Magic extraction of the final top (C to substrate and coupling C; a fourth netlist adds the wire resistance, see below) in the same test bench as the xschem one, 17 configurations (all 8 gain codes, HP 1 to 3, LP 1 to 3, SS 110 C and FF -40 C). The layout without parasitics reproduces the schematic (peak within 0.1 dB, fL and fH within 3 %, except FF -40 C code 0 fH 7.45 -> 7.28 MHz); the parasitic C lowers the peak gain by 0.2 to 0.3 dB, fL by 4 to 8 % and fH by 3 to 13 %; the largest change is HP = 1 (10 pF coupling bank, code 7): peak 23.65 -> 22.14 dB, fL 1.17 -> 0.98 MHz, because about 1 pF on CEXT loads the small capacitor; FF -40 C code 0: fH 7.45 -> 5.68 MHz. Gain steps stay 1.85 to 1.94 dB, bias 1.627 V (0.493 VDD_A), supply current 0.487 mA, PSRR 4.0 dB at 100 kHz (schematic 4 to 5 dB): no specification row is violated. **With the wire resistance** (`wrapped_pex_wr.spice`, 118 series resistors from `wire_r.py`, 9.9 kohm in total): against the schematic the peak gain is lower by 0.2 to 2.0 dB (0.2 to 0.8 dB for codes 0 to 7 of the 50 pF bank at tt; 2.0 dB for the 10 pF bank at code 7), fL from -19 % to +3 %, fH by 4 to 28 % (the largest fH change is FF -40 C code 0, 7.45 -> 5.38 MHz); against the netlist with C only, the wire resistance costs another 0.1 to 0.5 dB of gain, because 150 to 250 ohm (CEXT and the selected input branch) is in series with the 4 to 32 kohm input resistor, and it lowers the supply current from 0.487 to 0.469 mA (the supply wires drop 14 to 17 mV to the core, `wire_r.txt`). Bias 1.627 V unchanged; PSRR at 100 kHz unchanged (0.0 dB change in all 17 runs). For three runs ngspice settled on a non-biased operating point; `pex_tb.py` repeats those with `.nodeset v(tp_bias)` (the result is the biased point, as in the other netlists). Wire resistance of a net with more than two pins is modelled as a star around its first pin (the port): exact for port-to-pin paths and two-pin nets, pessimistic for pin-to-pin paths.
- **Post-layout transient** (`common/pex_tran.py`, `top/pex/pex_tran_results.txt`): gain code 0 -> 7 -> 0 with an 800 kHz, 10 mV sine (HP = 3, tt, as `verify_transient.py`, ideal control inputs), schematic vs layout vs layout + extracted C. All 16 segments follow the code; the output amplitude is within 0.02 dB of the schematic without parasitics and 0.19 to 0.42 dB below it with parasitic C (the same shift as in the AC test). Bias node V(tp_bias) 1.572 to 1.654 V (schematic 1.599 to 1.680 V). Supply current 0.487 mA steady; the peak at a code change grows from 0.98 mA (schematic) to 1.74 mA with the parasitic C (charging of the control wires, short spike). Noise: see the next item.
- **Post-layout noise** (`common/pex_noise.py`, `top/pex/pex_noise_results.txt`, `make layout-pex-noise`): `.noise` analysis of the same netlists (schematic, layout without parasitics, layout + extracted C, layout + C + wire R) in the test bench of `pex_tb.py`, with the poly resistors replaced by ideal resistors of the same value (the ngspice model has no thermal noise) and `.options rshunt=1e9` (needed for `.noise` with the level-shifter latches). External-capacitor mode, codes 0, 3, 7 at tt and code 0 at ss 110 C: the input-referred density at 100 kHz changes by 0.1 to 0.2 % with the extracted C; the netlist with the wire resistance (fourth netlist, `wrapped_pex_wr.spice`; earlier versions only estimated it) gives +0.5 % (code 0), +0.6 % (code 3), +1.1 % (code 7), +0.5 % (code 0, ss 110 C), matching the earlier estimate (+0.5 to +1.3 %). With the on-chip coupling bank the extracted C lowers the gain at MHz and the input-referred density at the gain peak rises; with wire R: 50 pF +3.8 % (code 0, tt), +8.6 % (code 7), +4.1 % (code 0, ss 110 C, 28.5 nV/rtHz), +6.2 % (code 7, ss); 30 pF +7.3 % (code 0, ss, 29.3 nV/rtHz); 10 pF (code 7, tt) +23 % (12.1 nV/rtHz at 1.4 MHz): all passband values stay below 35 nV/rtHz (the earlier "3 to 19 %" were without the wire resistance). **At 100 kHz with the 50 pF bank, code 0, ss 110 C, 2.97 V (the worst case): schematic 33.7, layout + C 34.4, layout + C + wire R 34.6 nV/rtHz, i.e. 1.1 % below the 35 limit (was 3.7 % in the schematic); with 30 pF the same corner reads 39.5 (schematic) and 40.4 (layout + C + wire R).** Wire resistance of the metal inside the blocks is not included.
- **Antenna check:** Magic `antennacheck` on the flat top: 0 violations, 100 gate nets analysed (`top/magic_antenna.txt`, run by `top_build.sh`).
- **Wire resistance and supply drop** (`common/wire_r.py`, `top/pex/wire_r.txt`): effective resistance of the routing of every net from the routed rectangles (met2 0.125, met3 and met4 0.047 ohm/sq, via cuts 0.4 to 4.5 ohm; metal inside the blocks not included). Worst pin-to-pin: 256 ohm (control net h2), `out` 247 ohm, `cext` 165 ohm, `tp_bias` 133 ohm, `vdda` 146 ohm, `vss` 156 ohm; against 3 to 100 kohm resistors in the signal path and corners below 7 MHz this is negligible (165 ohm x 50 pF = 8 ns). Supply: port to core 29 ohm (VDD_A) and 34 ohm (VSS) = 14 and 17 mV at the steady 0.487 mA; the level-shifter pins are 90 to 124 ohm away but take only switching current (the 1.74 mA peak over 100 ohm would be about 0.17 V for a few ns). The R network is in the netlist (`wrapped_pex_wr.spice`).
- **Electromigration of the supply nets (`common/em_check.py`, `top/pex/em_check.txt`, `make layout-em`): block currents from an operating point of the wire-resistance netlist (8 cases: tt 27/110 C, ff -40/110 C, ss 110 C, codes 0 and 7; 0.256 to 0.874 mA total), solved on the routed VDD_A and VSS networks and compared with the PDK limits at Tj = 90 C (`sky130_fd_pr.tlef`: met2 2.8, met3 and met4 6.8 mA/um; via1 0.29, via2 and via3 0.48, via4 2.49 mA per cut), halved above 100 C. **Wires pass** (worst 28 % of the limit at tt 27 C, 54 % at tt 110 C, 85 % at ff 110 C). **Single via cuts do not**: the supply trunks use one via2 or via3 cut per junction, and the whole block current passes some of them: 0.469 mA against 0.48 mA per cut (98 %) at the typical corner, 189 % at tt 110 C (0.455 mA against 0.24 mA), 298 % at ff 110 C; 6 of 51 VDD_A and 8 of 83 VSS cuts are over the limit above 100 C, and 2 to 3 cuts per junction are needed. The port sits at the first pin of the net (not at a pad on the die edge), so the port stack is assessed again when the I/O pins exist. Not checked: metal inside the blocks, VDD_D (leakage only in the steady state).
- Not done: I/O pins at the die edge, multiple via cuts at the supply junctions (electromigration, above), the resistance of the metal inside the blocks (the routing's wire resistance is in the netlist), common-centroid matching of the capacitors. The die (0.24 mm2) is still larger than the IHP large slot (0.21 mm2).

## How the checks work, and their limits

- `common/gen_refs.py` flattens the xschem netlist. A MOSFET wider than 8 um becomes `ceil(W/8)` equal parallel single-finger instances (the router cannot strap multi-finger cells at 0.4 um pitch). A MiM capacitor is limited to 30 um
  by the PDK pcell: bigger ones (up to 158 um, 50 pF) are `ceil(area/899 um2)` equal square unit capacitors in parallel, total area equal within 0.1 %. The LVS reference is therefore this split netlist, not the schematic one-to-one.
- Netgen's sky130 setup merges parallel devices and **adds their widths**, and a +25 % width fault on one of three parallel pfets was not flagged. `common/wcheck.py` compares the summed W and the L values (MOSFET), the summed
  area (MiM) and the summed length (resistor) per device group between extraction and reference, to 0.5 %. `lvs.sh` requires both to pass. Internal nets are not compared by name (Magic and xschem name them differently), so they count as one anonymous net in
  that check only; Netgen still compares the full connectivity.
- Faults (`common/make_neg.py`): gate/source swap, width +25 %, bulk to the other rail, drain-source short, missing device, moved connection (transistor cells); size +25 %, short, moved end, wrong bulk, missing resistor (resistor cells);
  size +25 % of one capacitor/resistor (banks).
- Magic DRC runs on a flattened copy of each cell, so PDK-cell internals are judged in context.
- **Resistor guard rings**: each ring has a local tie (mcon and metal1 pad, with a `vss` label); the rings and the `vss` rail are **not** wired together, they only share a net name in the extraction. Wiring is part of the top cell.
- Capacitor plates: the first net of a capacitor in the netlist is drawn as the top plate, the second as the bottom plate (the one with the larger parasitic to the substrate). Check that this is the orientation you want for the cap banks.

## Changes to the dsm_adc generator (`common/autolay3.py`)

A fifth spec key `dev` (1.8 V `01v8` devices next to thick-oxide ones); single-row cells; for 0.25 um devices the strip pads jump outwards on metal2 and the unused poly contact frame is filled (m1.6);
the gate jumper picks a position at least 0.6 um from every strip strap (the 2 um long-channel cells); via2/via3 spacing and same-net metal spacing in the router check; the top plate and the bottom bar of a MiM capacitor are routing obstacles.

## Files

`common/` scripts. `<cell>/` holds `<cell>.mag`, `<cell>.gds`, `<cell>_ext.spice` (extracted), `<cell>_sch.spice` (reference), `lvs.out`, `summary.txt`, `klayout_<cell>.lyrdb`, `ref/neg_*.spice`.
The GDS files are cell layouts, not a submission: `final/gds/` stays empty until there is a top cell.
