# Update: 1.8 V decoder length 0.15 -> 0.25 um, .spiceinit files

Copy these files over the repository (same paths).

| File | Change |
|---|---|
| `v2/sim/ctl.py` | `LDEC` (channel length of the 1.8 V logic devices), default 0.25 um, override with `CTL_L=<um>` |
| `v2/sim/ctl_leak_study.py` | New: power-down leakage vs length (`python3 ctl_leak_study.py 0.15 0.25 0.35 0.5`, about 6 minutes) |
| `v2/schem/v2_inv18, v2_nand2_18, v2_nand3_18, v2_lvlup, v2_lvlup_en .sch` | Regenerated with `gen_v2_xschem.py`; `check_v2_xschem.py` passes (362 devices match, 8 injected faults rejected) |
| `v2/sim/.spiceinit`, `v1/sim/.spiceinit` | New (were missing): `set ngbehavior=hsa`, `set skywaterpdk`, `option noinit` |
| `results/ctl_leak_study.txt` | New summary of the length study |
| `results/verify_corners.txt/.json` | Re-run with 0.25 um: 12/13 pass (VDD_D power-down 7.8 nA); old run kept as `verify_corners_L0.15.txt` |

Superseded by the update below: the stored decoder, integration, transient and Monte Carlo results were re-run, and the gain-step row now passes.

# Update 2: 16/48 um branch switches on codes 6 and 7

Gain-step row (1.6 to 2.2 dB) failed at 2.24 dB (codes 6 to 7, ff, 3.63 V, -40 C): the step spread over PVT was 0.62 dB, wider than the 0.6 dB window, mainly from the branch-switch on-resistance in series with the 3.1 kohm code 7 resistor.
Fix: the transmission gates of codes 6 and 7 are twice as wide. No spec change.

| File | Change |
|---|---|
| `v2/sim/v2.py` | `TG_SCALE = [1,1,1,1,1,1,2,2]`; `tg()` takes `scale`; branch switches of codes 6 and 7 are 16/48 um |
| `v2/sim/rin_design.json` | Codes 6 and 7 re-solved at tt/27 C/3.3 V: 4701.48 and 3341.41 ohm (were 4446.69 and 3086.66) |
| `v2/sim/ctlsim.py` | Branch-switch gate loads follow `TG_SCALE`; "15 control patterns" (the script has always tested 15, not 16) |
| `v2/schem/gen_v2_xschem.py`, `v2/schem/*.sch/.sym` | New leaf cell `v2_tg_rin2x` used by branches 6 and 7; regenerated; `check_v2_xschem.py` passes |
| `results/verify_corners.txt/.json` | 13/13 pass: gain step 1.70 to 2.18 dB, gain error -1.59/+0.86 dB, upper corner 0.70 to 1.45 MHz |
| `results/verify_transient.txt`, `verify_mc.txt/.json` | Re-run (pass); gain sigma at code 7 0.005 dB |
| `results/ctl_corners.txt`, `ctl_integration.txt` | Re-run with 0.25 um decoder and the new switches (these were from 0.15 um) |
| `results/pvt_summary.txt` | Re-run, 480 runs: step 1.70 to 2.18 dB, gain error -1.58/+0.86 dB, upper corner min 0.73 MHz |
| `results/plots/` | Regenerated with `make_plots.py --fresh` |
| `results/gaps_*.json`, `fh_results.txt`, `rerun_cc_bank.txt` | Re-run (see below) |

Also re-run after this change with the new switches: `gaps.py` (`gaps_load/pvt/rc/thd/settle.json`), `fh.py` (`fh_results.txt`), `rerun30.py` and `rerun50.py` (`rerun_cc_bank.txt`). Worst THD at 1 Vpp is -45.8 dB (ff, 3.63 V, 110 C, code 7; limit -40 dB), worst settling after enable 9.8 us (limit 50 us), upper corner at code 7 at least 0.73 MHz. `gaps_settle.json` was previously a 160 pF coupling run; it now follows `gaps.py` (50 pF, the current bank). Code 0 numbers moved slightly too (peaking 0.16 to 0.18 dB), because the larger off-switches add capacitance on the virtual ground.

Not re-run: the xschem netlist simulation (`run_xschem_sim.py`; xschem is not available here). `docs/Chipalooza_Challenge4_proposal.docx` is the submitted document and is deliberately not changed; it still quotes the numbers from before the switch change (gain step 1.62 to 2.24 dB, gain error -2.1/+1.1 dB, upper corner 0.89 MHz at the top code, power-down 0.3 uA).

# Update 3: capacitive-load test, Makefile and CI

| File | Change |
|---|---|
| `v2/sim/verify_cload.py` | New: output capacitance 1 fF to 2.2 nF, codes 0 and 7, 3 corners: gain at 1 kHz and 100 kHz, peaking, upper corner, step overshoot, THD at 1 Vpp, enable settling (about 30 minutes) |
| `results/verify_cload.txt`, `.json` | Results: stable at every load (peaking at most 0.19 dB, overshoot at most 9.5 %, THD at most -48.6 dB, enable settling at most 7.1 us); bandwidth falls with CL (code 7 loses 1 dB at 100 kHz with 100 pF) |
| `Makefile`, `.github/workflows/ci.yaml` | `make verify-cload`; `make verify` now takes about an hour; CI runs it in the on-demand `verify` job |
| `README.md` | Capacitive-load row in the verification table; the "PVT with ideal controls" row now has its result column |
| `docs/Chipalooza_4_Schematic_Review_Summary.docx` | Capacitive-load bullet; run time of `make verify` corrected |

# Update 4: CI badge and xschem job

| File | Change |
|---|---|
| `README.md` | CI status badge; CI description |
| `.github/workflows/ci.yaml` | New `xschem` job: installs xschem and xvfb, runs `make xschem-sim` on every push |
| `Makefile` | `make xsky` fetches the xschem Sky130 symbols at a pinned commit; `make xschem-sim` uses it |
| `v2/schem/run_xschem_sim.py` | Exits non-zero unless the result is 25.04 dB (+-0.1), fL 0.40 to 0.50 MHz, fH 1.3 to 1.5 MHz |

# Update 5: CI evidence

| File | Change |
|---|---|
| `README.md` | "Independent reproduction" paragraph with links to runs #18 and #19 |
| `docs/ci/run_18_reproduce_xschem.pdf`, `docs/ci/run_19_verify.pdf` | Run summaries of the two GitHub Actions runs |
| `Makefile`, `.github/workflows/ci.yaml` | Run-time comments corrected: `make verify` takes about 10 minutes on GitHub's runners, about an hour on 2 cores; per-target estimates removed |
| `docs/Chipalooza_4_Schematic_Review_Summary.docx` | Run time corrected; CI runs referenced |

# Update 6: repository layout follows the Chipalooza template (rule 18)

| Change | Detail |
|---|---|
| `v2/schem/` removed | Schematics and symbols are in `schematic/xschem/`, the testbench is `testbenches/xschem/chipalooza_v2_amp_tb_ac.sch` (renamed from `tb_v2_amp.sch`), the scripts are in `scripts/`; the `.sch` and `.sym` files are byte-identical to the previous ones |
| Scripts | `gen_v2_xschem.py`, `check_v2_xschem.py`, `run_xschem_sim.py` use the new default paths; `make schem` and `make xschem-sim` are unchanged for the user; all checks still pass (362 devices, 8 faults rejected, 25.04 dB / 0.447 MHz / 1.41 MHz) |
| New | `submission.yaml` (slot size TBD), `xschemrc` files, `.gitignore`, `netlist/schematic/chipalooza_v2_amp.spice` (`make schematic-netlist`), empty template folders `final/ layout/ floorplan/ verification/ netlist/{layout,pex}/ render/` |
| CI | The `xschem` job also runs `make schematic-netlist` |
| Earlier entries | Entries above that mention `v2/schem/` describe the repository before this update |



## Update 7 (5-6 Dec 2026): sub-block layouts

- New `layout/`: the dsm_adc row/channel generator (`layout/common/`, extended: 1.8 V devices, MiM capacitors, resistors, stricter spacing checks) and a generic build, DRC, LVS and fault-test flow.
- 16 cells laid out and checked, all clean: Magic DRC 0, KLayout `sky130A_mr` 0 items, Netgen LVS match, every injected fault detected. Switches, 1.8 V gates, level shifters, decoder, inverter core (without Rf), Rin switches, Rin and Rf resistors, both cap banks.
- Found: Netgen's sky130 setup adds the widths of parallel devices and did not flag a width fault on one of them; added `layout/common/wcheck.py` (summed size per device group) as a second LVS verdict.
- Found: the Sky130 MiM pcell is limited to 30 um, so the 10/30/50 pF and 1/4/16 pF capacitors are arrays of unit capacitors (same total area within 0.1 %).
- Not done (see `layout/README.md`): the control block `v2_ctl` as one cell (router did not converge), the top cell and all block-to-block routing, extraction and post-layout simulation, a compact floorplan (`v2_cc_bank` is 1137 um wide).
- New `make layout-cells` and `tools/setup_open_pdks.sh` (from the dsm_adc entry). Not in CI (the PDK build takes about 6 minutes).

## Update 8 (6 Dec 2026): 2-D capacitor arrays and a floorplan of the top cell

- New `layout/common/gen_caps.py`: MiM capacitor arrays (rows of unit capacitors, via4 + metal5 for the top plates, metal4 bus and trunk for the bottom plates). New cells `v2_cc_caps` (51 caps, 343 x 197 um), `v2_cf_caps` (13 caps, 108 x 153 um) and the switch halves `v2_cc_sw`, `v2_cf_sw`; `gen_refs.py`, `build.sh`, `run_all.sh` know them. All four: Magic 0, KLayout 0, LVS match, every injected fault detected (5 of 5 and 6 of 6).
- New `layout/common/floorplan.py`, `plot_floorplan.py`, `layout/top/` (placed GDS and `floorplan.json`), `render/img/top_floorplan.png`, `top_placed.png`: the blocks placed in rows, die 558 x 578 um. Placement only: no wiring yet.
- `layout/README.md` has the new cells and a "Top cell, work in progress" section. The old `v2_cc_bank` and `v2_cf_bank` are unchanged.
- Files to copy: everything in `upload_steps_1_2.zip` over the repository (same paths).

## Update 9 (6 Dec 2026): routing of the top cell

- New `layout/common/route_top.py`: pins of all blocks are mapped to the nets of the amplifier netlist and routed (metal3 escape columns plus a maze router on metal2/metal3/metal4). 64 multi-pin nets routed, 0 failed; KLayout DRC (sky130A_mr.drc) of the whole top: 0 violations.
- `floorplan.py` changed: the six h/l level shifters now stand in single rows (no stacked pair), die 558 x 562 um.
- New files: `layout/top/v2_top_routed.gds`, `route_summary.txt`, `nets.json`, `klayout_top.lyrdb`, `render/img/top_routed.png`; `top_floorplan.png` and `top_placed.png` are redrawn.
- Not verified yet: flat LVS of the top against the amplifier netlist (next step).


## Update 10 (7 Dec 2026): top cell checked, cap-array via4 fix

- New `layout/common/top_build.sh`, `top_fault.py`, `gds_conn.py`; `route_top.py` also writes `layout/top/build/chipalooza_v2_amp.mag` and `routes.json`; new reference `layout/chipalooza_v2_amp/chipalooza_v2_amp_sch.spice` (506 devices), `lvs.out`, `chipalooza_v2_amp_ext.spice`.
- Result for `layout/top/chipalooza_v2_amp.gds`: Magic DRC 0, KLayout DRC 0, Netgen match with `wcheck` OK, 7/7 netlist and 10/10 layout faults detected, 64 caps form 4 top-plate nets in the GDS.
- **Fix of Update 6/7 (cap arrays):** via4 was drawn 0.8 um and Magic wrote no via4 cut, so the cap-array GDS had floating top plates. `gen_caps.py` now draws 1.18 um; `v2_cc_caps` and `v2_cf_caps` GDS rebuilt. Please replace the old files.
- `wcheck.py`: any hierarchy depth, 0.1 % tolerance.
- `render/img/top_final.png`: the finished top layout. PSRR limitation text added to README.md and submission.yaml.

## Update 11 (7 Dec 2026): compacted top

- `floorplan.py`: channels 30 -> 8 um, escape margins x 0.85 (settings `CH`, `ESCF`). Die 558 x 562 -> 549 x 452 um (0.314 -> 0.248 mm2, -21 %); all 64 nets still route; Magic DRC 0, KLayout DRC 0, LVS match, 17/17 negative tests detected, 4 top-plate nets in the GDS. Pictures redrawn.

## Update 12 (7 Dec 2026): feedback resistor moved left

- `floorplan.py`: the tall Rf column now sits 5 um (`RF_X`) from the nearest block instead of 25 um right of the widest row. Die 549 -> 529 um wide (0.248 -> 0.239 mm2; GDS 518 x 454 um = 0.235 mm2). Same checks as Update 11: DRC 0 / 0, LVS match, 17/17 negative tests, 4 top-plate nets.

## Update 13 (7 Dec 2026): post-layout parasitic simulation

- New `layout/common/pex.sh`, `pex_tb.py`, `pex_run.py`, Makefile target `layout-pex`; results in `layout/top/pex/` (`pex_results.txt`, extracted netlists). Schematic, layout without parasitics and layout with extracted parasitic C compared in 17 configurations; the schematic reproduces the xschem result (25.06 dB, 0.41 / 1.40 MHz). Layout + C: peak gain -0.2 to -0.3 dB (-1.5 dB for the 10 pF coupling bank), corners shift by up to 16 % (fL) and 24 % (fH), all within the specification table. Wire resistance not extracted.

## Update 14 (7 Dec 2026): post-layout transient

- New `layout/common/pex_tran.py`, `layout/top/pex/pex_tran_results.txt`: code staircase 0 -> 7 -> 0 with the layout + extracted parasitic C: all codes reached, amplitude 0.19 to 0.42 dB below the schematic, bias within +-41 mV, steady supply current 0.487 mA, peak current at a code change 1.74 mA (schematic 0.98 mA). The test takes about 30 minutes (three 300 us runs).

## Update 15 (7 Dec 2026): antenna check, wire resistance, supply drop

- `top_build.sh` runs Magic `antennacheck` on the flat top (0 violations, 100 gate nets). New `layout/common/wire_r.py` and `layout/top/pex/wire_r.txt`: effective resistance of each routed net (worst 256 ohm, supplies to the core 29 / 34 ohm = 14 / 17 mV at 0.487 mA). Electromigration is only compared by current per width (0.8 mA/um on the 0.6 um rails): not a formal check.

## Update 16 (7 Dec 2026): noise

| File | Change |
|---|---|
| `v2/sim/verify_noise.py` | New: `.noise` analysis of the full amplifier with the real decoder, level shifters and switched banks (ideal resistors, `.options rshunt=1e9`): input-referred density for 8 codes at 9 corners, 1/f corner, integrated noise 20 Hz to 20 kHz and 10 kHz to 1 MHz, contribution of each device group at 100 kHz (power sum equals the total; Rin equals sqrt(4kT Rin)), bank modes (10/50 pF, 16 pF), cross-check with ideal gate levels (about 2 minutes) |
| `results/verify_noise.txt`, `.json` | Results: 10.9 to 29.9 nV/rtHz at 100 kHz (limit 35), flicker corner 13 to 32 kHz, 5.5 to 9.7 uVrms from 20 Hz to 20 kHz; with the on-chip 10 pF coupling capacitor the 100 kHz point is on the high-pass slope and reads 68 to 72 nV/rtHz (9.8 nV/rtHz in its own band) |
| `layout/common/pex_noise.py`, `layout/top/pex/pex_noise_results.txt` | New: noise of the schematic, layout and layout + extracted C netlists; +0.1 to 0.2 % at 100 kHz in external-capacitor mode (+0.5 to +1.3 % with the estimated wire-resistance noise) |
| `Makefile`, `.github/workflows/ci.yaml` | `make verify-noise` (part of `make verify`, and of the on-demand CI `verify` job), `make layout-pex-noise` |
| `README.md`, `layout/README.md` | Noise row and notes (including the 10 pF caveat), `verify_noise.py` in the script table, "post-layout noise" removed from the not-done lists |
| `docs/Chipalooza_4_Schematic_Review_Summary.docx` | Noise and supply-rejection bullets |
| `docs/Amplifier_Project_Documentation.docx`, `.pdf` | Noise results; post-layout noise no longer listed as open |
| Note | CI run #19 predates `verify-noise`; run the `verify` job again after pushing to get its evidence |

## Update 17 (7 Dec 2026): noise versus coupling bank (30 pF run added, corner runs, spec conflict stated)

| File | Change |
|---|---|
| `v2/sim/verify_noise.py` | Bank section C2: off, 10, 30, 50 pF at codes 0, 3, 7 (was off, 10, 50 pF at codes 0 and 7), compact table. New section C3: the three coupling banks at all 8 codes and 9 corners (worst noise at 100 kHz and at the gain peak). Now about 6 minutes (was about 2) |
| `Makefile` | `verify-noise` runtime comment |
| `results/verify_noise.txt/.json` | Re-run (335 s, TOTAL: PASS); sections A, B, D unchanged. C3 lines are INFO and do not enter the verdict |
| `README.md`, `docs/Amplifier_Project_Documentation.docx/.pdf`, `docs/Chipalooza_4_Schematic_Review_Summary.docx` | Noise-versus-bank tables (typical corner and worst case per code) and the statement below |

Result: the noise at 100 kHz with the on-chip coupling bank is above the 35 nV/rtHz limit in 72 of 72 runs with 10 pF (worst 82.2), in 9 of 72 runs with 30 pF (codes 0 to 2 at the hot corners, worst 39.5) and in none with 50 pF (worst 33.7); at the gain peak it is 6.6 to 28.0 nV/rtHz for all three. With a corner above 100 kHz the gain at 100 kHz is low and the input-referred density is correspondingly high; the proposal specifies both an on-chip corner up to 1.5 MHz and the noise at 100 kHz, so the two lines conflict for the on-chip settings. The repository reports both numbers and does not reinterpret the specification; whether the noise limit applies in the passband for the on-chip settings is a question for the challenge organizer. `docs/Chipalooza_Challenge4_proposal.docx` (the submitted proposal) is not changed.

## Update 18 (7 Dec 2026): wire resistance in the post-layout netlist

| File | Change |
|---|---|
| `layout/common/pex.sh` | Also writes a hierarchical extraction with C (`chipalooza_v2_amp_hier.spice`), then runs `wire_r.py` and `wire_netlist.py` |
| `layout/common/wire_r.py` | Also writes `top/pex/pin_r.json` (resistance from the first pin of each net to every pin) |
| `layout/common/wire_netlist.py` | New: series resistors (118, 9.9 kohm in total) at the block pins -> `wrapped_pex_wr.spice`; `wrapped_pex_r0.spice` is the same netlist with R x 0.001 (check against the flat C netlist: peak within 0.03 dB) |
| `layout/common/pex_tb.py` | Repeats a run with `.nodeset v(tp_bias)` if ngspice settles on a non-biased operating point (3 runs of the wire-R netlist) |
| `layout/common/pex_run.py`, `pex_noise.py` | Fourth netlist "layout + C + wire R"; pex_noise adds 3 hot-corner on-chip-bank configurations (50 pF code 0 and 7, 30 pF code 0 at ss 110 C) |
| `layout/top/pex/pex_results.txt`, `pex_noise_results.txt`, `pin_r.json`, `wrapped_pex_wr.spice`, `wrapped_pex_r0.spice`, `chipalooza_v2_amp_hier.spice` | New or re-run |
| `README.md`, `layout/README.md`, `Makefile` | Text updated (wire resistance is in the netlist; noise numbers) |

Result: with the wire resistance the peak gain is lower by 0.2 to 2.0 dB against the schematic (0.1 to 0.5 dB more than with C only), fL from -19 % to +3 %, fH by 4 to 28 %. Noise at 100 kHz in external-capacitor mode +0.5 to +1.1 %. In the passband of the on-chip banks +3.8 to +8.6 % (50 pF), +23 % (10 pF, code 7), at most 29.3 nV/rtHz at the hot corner. **At 100 kHz with the 50 pF bank, code 0, ss 110 C, 2.97 V the density is 34.6 nV/rtHz post-layout (limit 35, margin 1.1 %; schematic 33.7).** The documentation docx and the email to the organizer quote "3 to 19 %" and "about 4 % margin": both are superseded by this update.

## Update 19 (7 Dec 2026): electromigration check of the supply nets

| File | Change |
|---|---|
| `layout/common/em_check.py`, `layout/top/pex/em_check.txt` | New: block supply currents from an operating point of the wire-R netlist (8 cases), solved on the routed VDD_A / VSS networks; current per rectangle (mA/um) and per via cut against the PDK limits (`sky130_fd_pr.tlef`, Tj = 90 C; halved above 100 C) |
| `Makefile`, `layout/README.md`, `README.md` | `make layout-em`; results and limits |

Result: wires pass (28 % of the limit at tt 27 C, 54 % at tt 110 C, 85 % at ff 110 C). Single via2/via3 cuts on the supply trunks do not: 98 % at tt 27 C, 189 % at tt 110 C, 298 % at ff 110 C (6 of 51 VDD_A and 8 of 83 VSS cuts over the limit above 100 C); 2 to 3 cuts per junction are needed. Not changed in the layout; fix = via arrays at the supply junctions (router change, then DRC / LVS / extraction again).

## Update 20 (7 Dec 2026): via3 resistance corrected, wire-resistance and EM results re-run

| File | Change |
|---|---|
| `layout/common/wire_r.py`, `layout/common/em_check.py` | via3 resistance 0.38 -> 3.41 ohm per cut (Magic `sky130A.tech`: via1 4.5, via2 3.41, via3 3.41, via4 0.38 ohm); the 0.38 ohm value belongs to via4 |
| `layout/top/pex/wire_r.txt`, `pin_r.json`, `wrapped_pex_wr.spice`, `wrapped_pex_r0.spice` | Re-generated (routing identical to the committed layout, XOR 0 on all layers) |
| `layout/top/pex/pex_results.txt`, `pex_noise_results.txt`, `em_check.txt` | Re-run with the corrected netlist |
| `layout/README.md` | Numbers of the wire-resistance, noise and electromigration paragraphs updated |
| `docs/Amplifier_Project_Documentation.docx`, `.pdf` | Same numbers updated (the submitted proposal is unchanged) |

Result: the series resistance is 10.8 kohm in total (was 9.9). Supply rails: port to core 35 ohm (VDD_A) and 46 ohm (VSS), 17 and 22 mV at the steady current (was 29/34 ohm); worst pin-to-pin `vss` 198 ohm (was 156). Post-layout against the schematic: peak -2.0 to +0.1 dB, fL -20 % to +2 %, fH -5 % to -29 %; supply current 0.464 mA at tt 27 C. Noise with the 50 pF bank +3.8 to +8.8 %, 10 pF +23 %; at 100 kHz, 50 pF, code 0, ss 110 C: 34.62 nV/rtHz (unchanged, 1.1 % below the limit). Electromigration: wires 28 % / 54 % / 84 % of the limit (tt 27 C / tt 110 C / ff 110 C); single via2/via3 cuts 97 % / 188 % / 295 %; 6 of 51 VDD_A and 8 of 83 VSS cuts are over the limit above 100 C, 2 to 3 cuts per junction are needed. Conclusions unchanged. `pex_tran.py` does not use the wire resistance and was not re-run.

## Update 21 (8 Dec 2026): noise specification clarified by the organizer

The challenge organizer (Tim Edwards) answered on 7 Dec 2026 that it is fine to clarify the specification and not to change the limits (option A of our message): for the on-chip coupling settings (10, 30, 50 pF) the 35 nV/rtHz limit is evaluated at the frequency of peak gain; the external-capacitor mode stays at 100 kHz. `README.md` (noise row and note), `submission.yaml` and `docs/Amplifier_Project_Documentation.docx` state this. The numbers are unchanged: external-capacitor mode 10.9 to 29.9 nV/rtHz at 100 kHz, on-chip banks at most 28.0 (schematic) and 29.4 (post-layout, with wire resistance) nV/rtHz at the gain peak, so the noise specification is met in every setting. The post-layout margin at 100 kHz with the 50 pF bank (1.1 %) no longer decides compliance. No change to the design or the layout.

## Update 22 (8 Dec 2026): post-layout AC sweep over all corners, 9 misses documented

| File | Change |
|---|---|
| `layout/top/pex/pex_sweep.py`, `pex_all_corners.txt` | Added: post-layout (layout + C + wire R) sweep of 8 codes x 3 on-chip banks x 9 corners = 216 runs |
| `layout/top/pex/pex_attribution.txt` | New: the corners with a miss on the schematic, layout without parasitics, layout + C, layout + C + wire R |
| `README.md`, `layout/README.md`, `submission.yaml`, `docs/Amplifier_Project_Documentation.docx`, `.pdf` | The 9 misses are stated as a known limitation |

Result: 207 of 216 runs inside the limits; 9 outside, all at code 0: 10 pF peak gain 9.21 to 10.48 dB at 7 of 9 corners (limit 10.5), 30 pF 10.36 dB at ss 110 C, 50 pF fL 98.5 kHz at ss -40 C (limit 100). The schematic is inside the limits at those corners; the extracted capacitance causes most of the shortfall (about 1.1 to 1.2 dB at 10 pF, 0.4 dB at 30 pF, 5 kHz of fL at 50 pF), the wire resistance 0.1 to 0.2 dB. The design is frozen; the layout is not changed. The earlier statement in the documentation that the parasitic capacitance alone violates no specification row is withdrawn.

## Update 23 (8 Dec 2026): post-layout results restricted to the required range 0 to 110 C, external-capacitor mode added

The proposal's temperature row is 0 to 110 C; -40 C was only an extra. Update 22 counted 9 misses in the 216-run sweep (27, 110 and -40 C); 3 of them are at -40 C (two 10 pF runs and the 50 pF fL of 98.5 kHz). New runs: external-capacitor mode over 8 codes x 9 corners (0/27/110 C) and the on-chip banks at 0 C.

| File | Change |
|---|---|
| `layout/top/pex/pex_range_0_110.txt`, `pex_sweep_ext.py`, `pex_sweep_0c.py` | New: results and scripts |
| `layout/common/pex_tb.py` | External-capacitor mode (HP = 0) now has 1 uF on CEXT in the test bench (it had none; `pex_run.py` never used HP = 0) |
| `README.md`, `layout/README.md`, `submission.yaml`, `docs/Amplifier_Project_Documentation.docx`, `.pdf` | Statements replaced |

Result: external-capacitor mode passes every row checked over 0 to 110 C (peak gain 10.97 to 25.78 dB, gain step 1.63 to 2.16 dB, gain error -1.74 to +0.55 dB, upper corner at least 0.67 MHz, supply current 0.23 to 0.80 mA). On-chip banks, same range: the 50 pF bank is inside the limits (fL at least 102.0 kHz at ss 0 C); 9 runs miss the 10.5 dB peak-gain minimum, all at code 0: 10 pF at 8 of 9 corners (9.21 to 10.40 dB), 30 pF at ss 110 C (10.36 dB). Gain step and gain error are not evaluated for the on-chip banks (the proposal's Table 1 shows their peak below the design gain at high codes).

## Update 24 (8 Dec 2026): schematic sweep of the on-chip banks

| File | Change |
|---|---|
| `layout/common/schem_banks.py`, `schem_banks_report.py` | New: schematic AC sweep of the 10/30/50 pF banks, 8 codes x 13 corners (312 runs), and its report |
| `results/schematic_banks_0.json`, `_1.json`, `schematic_banks_all_corners.txt` | New: raw results and summary |
| `README.md`, `docs/Amplifier_Project_Documentation.docx`, `.pdf` | One sentence added to the post-layout row / section |

Result: 0 of 312 runs outside the limits (peak gain 10.5 to 27 dB, fL 100 kHz to 1.5 MHz, upper corner at least 0.5 MHz at code 7). Lowest peak gain 10.60 dB (10 pF, code 0, ss 110 C); fL 105.7 kHz (50 pF, ss -40 C) to 1.36 MHz; upper corner at least 1.09 MHz. The post-layout shortfall at 10 pF code 0 therefore comes from the extracted parasitics, not from the schematic.

## Update 25 (9 Dec 2026): schematic and pre-layout tasks

| File | Change |
|---|---|
| `layout/common/schem_lp.py`, `schem_lp_report.py`, `results/schematic_lp_0.json`, `_1.json`, `schematic_lp_all_corners.txt` | New: schematic AC sweep of the four low-pass settings, 8 codes x 9 corners (0 to 110 C), 288 runs |
| `v2/sim/verify_mc.py` | Optional corner arguments (`N corner T VDD_A VDD_D`); `.nodeset v(a)` on the coupling node; results for tt unchanged |
| `results/verify_mc_ss_110.txt`, `.json` | New: Monte Carlo at ss 110 C, 2.97 V / 1.62 V, 50 samples |
| `README.md`, `docs/Amplifier_Project_Documentation.docx`, `.pdf`, `docs/Chipalooza_4_Schematic_Review_Summary.docx` | Results added; the review summary now has the organizer's noise clarification, the bank and low-pass sweeps, the Monte Carlo at ss 110 C and the early layout status |

Results: low-pass settings pass (peak gain 10.98 to 26.05 dB, widest-setting upper corner at least 0.695 MHz, corner falls with every setting at every code and corner). Monte Carlo at ss 110 C passes (gain sigma at most 0.015 dB, bias 0.497 to 0.498 of VDD_A, supply current at most 0.264 mA). The first ss 110 C run had 3 of 150 samples at 0 gain: the node between CEXT and the branches (capacitors and leakage only) was solved at -3e10 V by ngspice; with `.nodeset v(a)` all samples are valid, and the tt result is identical to before. Pin count against the challenge's resource list (rule 7): 3 dedicated pins (limit 3), 8 digital controls (24), 2 shared analog lines (4): inside.

## Update 26 (9 Dec 2026): post-layout power-down check

| File | Change |
|---|---|
| `layout/top/pex/pex_powerdown.py`, `pex_powerdown.txt` | New: EN = 0 operating point of the schematic and of layout + C + wire R, codes 0 and 7, 9 corners from 0 to 110 C (18 runs each) |
| `layout/common/pex_tb.py` | New `op_only` mode (operating point with `rshunt=1e12` and a `tp_bias` nodeset): without rshunt ngspice settled on a non-physical state (v(tp_bias) above VDD_A, 0.3 mA) in some layout runs |
| `README.md`, `layout/README.md`, `docs/Amplifier_Project_Documentation.docx`, `.pdf`, `docs/Chipalooza_4_Schematic_Review_Summary.docx` | Result added |

Result: the supply currents are inside the limits (layout: at most 81 nA from VDD_A, 9.8 nA from VDD_D; schematic 80 and 9.3 nA). The parked output voltage is above the 10 mV limit in 4 of 18 layout runs: 10.24 mV (ss, 110 C) and 10.41 mV (fs, 110 C), both codes; the other 14 runs are at most 8.8 mV. The schematic gives 9.56 and 9.73 mV at the same corners, so the schematic passes (thin margin) and the layout misses by 0.24 to 0.41 mV. Known, not fixed (design frozen).

## Update 27 (9 Dec 2026): make targets and CI job for the later sweeps

| File | Change |
|---|---|
| `Makefile` | New targets `verify-mc-hot`, `verify-banks`, `verify-lp` and `verify-extra` (all three). `verify-banks` and `verify-lp` delete their saved JSON first, so a run recomputes everything (the scripts resume otherwise). `make verify` is unchanged |
| `.github/workflows/ci.yaml` | New manual job `verify-extra` (about 1 hour, uploads `results/schematic_*_all_corners.txt` and `results/verify_mc_ss_110.txt`) |
| `README.md` | Both are mentioned in the file table and the verification section |

The recipe lines were run here on the saved results (resume mode, instant) and the reports match the committed ones; the full recomputation takes about 1 hour and was not repeated for this change.

## Update 28 (9 Dec 2026): CI run #64

Manual run of all four jobs on commit 0b01c45: all passed (`reproduce` 36 s, `xschem` 28 s, `verify` 17 min 46 s, `verify-extra` 11 min 24 s). `README.md` lists the run; its summary is in `docs/ci/run_64_all_jobs.pdf`. The artifacts were compared with the committed `results/` files: `verify_corners`, `verify_mc`, `verify_mc_ss_110` (JSON), `verify_cload`, `verify_noise` and `verify_transient` differ only in the wall-clock `time` line (JSON within 2e-15 relative); `schematic_banks_all_corners.txt` and `schematic_lp_all_corners.txt` are byte-identical.

## Update 29 (9 Dec 2026): proposed re-specification of the on-chip peak gain

The organizer replied that the peak gain could be re-specified and that the schematic phase is the time to keep working on the schematic and simulation. The team proposed by email: for the on-chip coupling banks (10, 30, 50 pF) the minimum peak gain at code 0 is 9 dB; the external-capacitor mode keeps 10.5 to 27 dB. The repository now states the proposal as pending approval. The lowest post-layout peak gain in all runs is 9.21 dB (10 pF, code 0, ss 110 C), inside the proposed limit; the schematic's lowest is 10.60 dB (10.5 dB limit met). The power-down output level (10.24 and 10.41 mV against 10 mV at two hot corners) is not covered and stays listed as a known miss. Changed: `README.md`, `layout/README.md`, `submission.yaml`, `docs/Amplifier_Project_Documentation.docx`, `.pdf`, `docs/Chipalooza_4_Schematic_Review_Summary.docx`. The proposal document is not edited.

## Update 30 (31 Dec 2026): wired top cell, core amplifier, switch banks and level shifters

The top schematic, `v2_core`, the three switch banks and the two level shifters are now drawn with wires instead of labels only: the signal path of the top cell (in, cext, tp_bias, out), the four rows of parallel unit devices in the core (one bus per net), the shared buses of the Rin, Cc and Cf banks (in or a, g, out, and the node between passive and switch), and the drain and gate pairs of the level-shifter stages. Supplies, enables and the control buses stay as labels; the decoder, control block and small leaf cells are unchanged (labels). Changed: `scripts/gen_v2_xschem.py` (wiring, pin layout of four block symbols), `scripts/check_v2_xschem.py` (nets are now built from wire end points and labels; it also rejects diagonal wires, pins or labels touching the middle of a wire, and one net carrying two names), the regenerated `schematic/xschem/*.sch/.sym`, the regenerated `netlist/schematic/chipalooza_v2_amp.spice`, and six pictures in `render/img/schematic_*.png`.

Checks run: `check_v2_xschem.py` passes (362 devices match the simulation netlist, the 8 injected faults are rejected, and removing a wire from any wired sheet is rejected); `make schematic-netlist` with xschem 3.4.4 gives the same netlist as before except that one line (`Xrf`) moved and the unnamed internal nets of the banks now get xschem's automatic names (net1, net2 ... instead of b0, cm1, fm1 ...), so it is functionally identical; `make xschem-sim` passes (peak 25.04 dB at 794 kHz, fL 447 kHz, fH 1.41 MHz, no ngspice problems). Simulation results and specifications are unchanged.

## Update 31 (31 Dec 2026): textbook-style schematic drawing

Added `docs/Chipalooza_4_Amplifier_Schematic.pdf`, `.png` and `.svg`: a hand-drawn style diagram of the whole circuit for readers who do not open xschem (coupling bank Cc 10/30/50 pF, input-resistor bank R0 to R7 with switches, inverter with header and footer enable devices and the pull-down, Rf = 100 kOhm, feedback-capacitor bank 1/4/16 pF, and the 1.8 V control block). Component values and device sizes (total W/L of the parallel unit devices) were taken from the simulation netlist. The drawing is documentation only: the xschem schematics remain the source that is checked against the simulated netlist. `README.md` lists the files. The drawing was checked line by line against the flat netlist (topology, W/L totals, R and C values, switch controls, bulk connections, 15 level shifters).

## Update 32 (31 Dec 2026): wired leaf cells

The leaf cells are now drawn with wires as well: the transmission gates (`v2_tg_rin`, `v2_tg_rin2x`, `v2_tg_cc`, `v2_tg_cf`: pfet row over nfet row with shared a, b, gate and bulk buses), `v2_inv18` and the two NANDs (parallel pfets, series nfets). Only the decoder and the control block (instances only) remain label-connected; the supplies and controls are labels in every cell. Changed: `scripts/gen_v2_xschem.py`, the regenerated `schematic/xschem/*.sch`, `netlist/schematic/chipalooza_v2_amp.spice` and four pictures in `render/img/`.

Checks: `check_v2_xschem.py` passes (362 devices match, 8 injected faults rejected). Every wire of every sheet was deleted one at a time (866 deletions in 16 sheets) and the check rejected all of them (this test is not part of the repository). `make xschem-sim` passes (25.04 dB, 447 kHz, 1.41 MHz, no ngspice problems); the xschem netlist is functionally unchanged.

## Update 33 (31 Dec 2026): specification table in the README

`README.md` now contains the 13-row specification table (limit, simulated range, result) of the schematic check as a subsection of the verification status, taken from `results/verify_corners.txt`. Before, the README only said "13 of 13 rows pass" and pointed to the results file; the table itself was in the review summary and in the project documentation. No numbers changed.

## Update 34 (1 Jan 2027): result plots

Added `docs/plots/` with seven plots of the schematic-level results (gain vs frequency for the 8 codes, high-pass and low-pass settings, gain error over the 9 corners, noise, coupling-bank sweep over 13 corners, mismatch Monte Carlo, load) and one combined PDF. `scripts/plot_results.py` (`make plots`) draws them from `results/*.json` and the new `results/ac_curves.json`, which `v2/sim/collect_ac_curves.py` (`make plots-data`, about 1.5 minutes, needs the PDK) produces from the same netlist as `make verify`. The plots show schematic results only; the post-layout misses are described in `layout/README.md`. No simulation, specification or schematic changed, and CI is unchanged.

## Update 35 (1 Jan 2027): wording of the capacitive-load THD

The load sweep drives a 100 kHz sine sized for 1 Vpp at the output without load (`verify_cload.py`, section C). With a heavy load the output pole lowers the delivered swing (`vpp` in `results/verify_cload.json`: about 1 Vpp at 20 pF, 0.09 to 0.58 Vpp at 470 pF and 0.06 to 0.53 Vpp at 2.2 nF), so the THD values at heavy loads are at a smaller swing. The texts said "THD at 1 Vpp at most -48.6 dB" for the whole sweep; the -48.6 dB is the worst value of the sweep (code 0, ss 110 C, 2.2 nF, 0.22 Vpp). Corrected in `README.md`, `docs/Chipalooza_4_Schematic_Review_Summary.docx` and `docs/Amplifier_Project_Documentation.docx`: the worst THD with the swing near 1 Vpp (20 pF) is -50.5 dB (code 7, ff -40 C, 1.09 Vpp). The THD specification (-40 dB at 1 Vpp, worst -45.8 dB, `results/gaps_thd.json`) is a separate check at the nominal load and is unchanged. The plot `docs/plots/fig7_load.png` now shows the delivered swing at each point. No number of the simulations changed.

## Update 36 (1 Jan 2027): more load points for the THD plot

`v2/sim/verify_cload_thd.py` (`make verify-cload-thd`, about 25 minutes on 2 cores) adds THD runs at 47, 100, 220 and 1000 pF (codes 0 and 7, 3 corners, 24 runs, same test as section C of `verify_cload.py`) to `results/verify_cload_thd.json`; `docs/plots/fig7_load.png` now uses them. Result: code 0 stays at about -63.5 dB (typical corner) up to 220 pF and degrades beyond it (-52.9 dB at 1 nF, 0.63 Vpp), while code 7 improves with load because its swing collapses (0.19 Vpp at 1 nF); the two curves cross at about 250 pF. The worst value of the whole load sweep stays -48.6 dB (code 0, ss 110 C, 2.2 nF, 0.22 Vpp) and the worst with the swing near 1 Vpp stays -50.5 dB; nothing in Update 35 changes.

## Update 37 (1 Jan 2027): description of the filter behaviour

`README.md`, `docs/Chipalooza_4_Schematic_Review_Summary.docx` and `docs/Amplifier_Project_Documentation.docx` (and its pdf) now state how the circuit behaves as a filter: a programmable band-pass amplifier with a first-order high-pass edge (coupling capacitor with the input resistor, measured +20 dB/decade) and a low-pass edge (feedback capacitor across Rf) whose roll-off is gentler than first order (about -12 dB/decade between 5 and 30 MHz at 16 pF, code 7, from `results/ac_curves.json`); it is not a standalone low-pass or high-pass filter (AC-coupled input, upper edge set by the amplifier bandwidth when the feedback capacitor is off). No numbers changed.

## Update 38 (1 Jan 2027): top layout picture in the docs

`render/img/top_final.png` (already in the repository) is now embedded in `layout/README.md` under the final top GDS description and linked from a new row in the main `README.md`. Both state that the layout is early work on the IHP Chipalooza template extrapolated to Sky130 and will be redone on the final Sky130 template. No design or simulation files changed.

## Update 39 (1 Jan 2027): THD vs load for all eight gain codes

`v2/sim/verify_cload_thd_codes.py` (`make verify-cload-thd-codes`, about 45 minutes on 2 cores) runs the THD-vs-load test of `verify_cload.py` section C for codes 1 to 6 (tt, 20 pF to 2.2 nF, 42 runs); results in `results/verify_cload_thd_codes.json`. New plot `docs/plots/fig8_thd_all_codes.png` shows all eight codes. Result: all codes reach about -61 to -63 dB near 220 pF and fan out on both sides. Below 220 pF the THD is worse for higher codes; above it the order reverses, because the delivered swing collapses faster at high gain (0.09 Vpp for code 7, 0.35 Vpp for code 0 at 2.2 nF). The trend is smooth, code 4 is not flat (-57.3 dB at 20 pF, -61.3 dB at 220 pF, -57.3 dB at 2.2 nF). Worst value of codes 1 to 6: -52.4 dB (code 1, 2.2 nF), well inside the -40 dB limit.
