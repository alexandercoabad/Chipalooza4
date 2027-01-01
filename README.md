# Chipalooza Challenge #4: programmable-gain inverter amplifier (Sky130)

[![ci](https://github.com/alexandercoabad/Chipalooza4/actions/workflows/ci.yaml/badge.svg)](https://github.com/alexandercoabad/Chipalooza4/actions/workflows/ci.yaml)

Self-biased CMOS inverter amplifier with a switched input-resistor bank (8 gain codes),
a switched on-chip coupling-capacitor bank (off / 10 / 30 / 50 pF, external capacitor on CEXT),
a switched feedback-capacitor bank (0 / 1 / 4 / 16 pF) and an enable. 3.3 V analog supply.
The proposal and the schematic review summary are in `docs/`. Status: schematic and layout done. The v2 results below are schematic simulations; the top-cell layout (0.24 mm2, Sky130A) is DRC clean (Magic and KLayout), matches the schematic in LVS (17 injected faults detected) and has been simulated with extracted parasitic capacitance (AC and transient): see `layout/README.md`.

**Note on the proposal document.** `docs/Chipalooza_Challenge4_proposal.docx` is the document as submitted for the proposal review and is deliberately not updated. Where its numbers differ from the results in this repository (gain step, gain error, upper corner at the top code, power-down current), the repository and `docs/Chipalooza_4_Schematic_Review_Summary.docx` are current; the differences are listed in the summary's "Changes since the proposal" section.

## Use as a filter

- Band-pass amplifier: one selectable corner on each side of the midband. High-pass edge: the coupling capacitor (off, 10, 30 or 50 pF on chip, or an external capacitor on CEXT) with the input resistor; first order (measured +20 dB/decade), on-chip corner 106 kHz to 1.36 MHz. Low-pass edge: the feedback capacitor (0, 1, 4 or 16 pF) across the 100 kΩ Rf; corner 0.70 to 1.45 MHz at the widest setting (code 7), lower with the larger settings.
- Not a standalone filter: the input is AC-coupled, so DC is always blocked (never a true low-pass); with the feedback capacitor off, the upper edge is set by the amplifier's own bandwidth (at least 0.70 MHz at code 7), so the high-pass is not unlimited either.
- The roll-off above the low-pass corner is gentler than first order (about −12 dB/decade between 5 and 30 MHz for 16 pF at code 7, simulated), so the low-pass edge should not be quoted as a clean first-order filter.

## Layout of this repository

| Path | Contents |
|---|---|
| `v1/` | First-generation design (4 gain steps), as submitted to Tiny Tapeout SKY 25a: xschem schematics, Magic layout, extracted netlist (`mag/mixedsignal_rcx.spice`), GDS, LEF, docs |
| `v1/sim/` | v1 simulation scripts: schematic with the real transmission-gate mux (`v1val2.py`), post-layout extracted netlist (`v1rcx.py`, `v1_overlay.py`) |
| `v1/bench/` | `digitize_video_frames.py`: reads the Bode curves from frames of a bench screen recording (the video itself is not in the repo) |
| `v2/sim/` | v2 simulation scripts and design data (`rin_design.json`, input-resistor values) |
| `schematic/xschem/` | xschem schematics of the v2 amplifier (top `chipalooza_v2_amp`, core, banks, decoder and level shifters: 16 cells), generated from the simulation netlist generators; `xschemrc`. The top cell, core, three switch banks, level shifters and the small leaf cells (transmission gates, inverter, NANDs) are drawn with wires, the decoder and control block (instances only) with net labels (pictures: `render/img/schematic_*.png`) |
| `testbenches/xschem/` | `chipalooza_v2_amp_tb_ac.sch`, the AC testbench (code 7, 50 pF coupling bank), and its `xschemrc` |
| `netlist/schematic/` | `chipalooza_v2_amp.spice`, the xschem SPICE netlist of the top cell (made by `make schematic-netlist`; the input of the LVS at the layout stage) |
| `scripts/` | `gen_v2_xschem.py` (generates the schematics), `check_v2_xschem.py` (compares them with the simulated netlist), `run_xschem_sim.py` (netlists the testbench with xschem and simulates it) |
| `submission.yaml` | Submission description of the template; slot size is TBD (Sky130 slot sizes not published) |
| `layout/` | Sub-block layouts (Magic, Sky130A): 20 cells (switches, 1.8 V logic, level shifters, decoder, core transistors, Rin and Rf resistors, 1-D and 2-D capacitor banks), all Magic and KLayout DRC clean with Netgen LVS match and fault tests detected (`make layout-cells`); the top cell `layout/top/chipalooza_v2_amp.gds` (floorplan, router, Magic-written GDS; `make layout-floorplan layout-top`); parasitic extraction and post-layout AC and transient simulation (`make layout-pex`). Method, results and open points: `layout/README.md`. |
| `render/img/top_final.png` | Picture of the final top layout (0.235 mm², DRC and LVS clean). Early work on the IHP Chipalooza template extrapolated to Sky130; to be redone on the final Sky130 template. GDS: `layout/top/chipalooza_v2_amp.gds`. |
| `tools/` | `setup_open_pdks.sh`: builds Magic and the Sky130A PDK from pinned commits (from the dsm_adc entry) |
| `final/gds/` | Copy of the final top GDS (`chipalooza_v2_amp.gds`). No LEF or header (`final/lef`, `final/vh`) yet |
| `floorplan/`, `verification/{drc,lvs}/`, `netlist/{layout,pex}/`, `render/img/` | Template folders; the top-cell results are in `layout/top/` (DRC, LVS, `pex/`) and the pictures in `render/img/top_*.png` |
| `Makefile`, `.github/workflows/ci.yaml` | `make reproduce` (smoke test, schematic check, control truth tables) and `make verify` (adds the three `verify_*.py` runs); CI runs `reproduce` and `xschem` (`make xschem-sim`, the xschem netlist simulated in ngspice) on every push and `verify` on demand; `make verify-extra` (mismatch Monte Carlo at ss 110 °C, the 312-run on-chip-bank sweep and the 288-run low-pass sweep, about 1 hour on 2 cores) is the manual CI job `verify-extra` |
| `results/` | Summary plots (`results/plots/`) and small JSON/text summaries from the gap-closing runs (no raw data dumps) |
| `docs/plots/` | Eight result plots (PNG) and `Chipalooza_4_Result_Plots.pdf` (all of them): gain vs frequency, high-pass and low-pass settings, gain error over corners, noise, coupling-bank sweep, Monte Carlo, load, THD vs load for all eight gain codes; made by `make plots` from `results/*.json` and `results/ac_curves.json` (`make plots-data`) |
| `docs/` | `Chipalooza_Challenge4_proposal.docx` (proposal as submitted, not updated) and `Chipalooza_4_Schematic_Review_Summary.docx` (summary for the schematic design review, current numbers) and `Amplifier_Project_Documentation.docx` (project documentation: architecture, results, layout, post-layout simulation, limitations), and `Chipalooza_4_Amplifier_Schematic.{pdf,png,svg}` (textbook-style drawing of the whole circuit: coupling bank, input-resistor bank, inverter core with enables, Rf and feedback-capacitor bank, control block) |

**Template.** The folder layout follows the IHP example template of rule 18 (`simi1505/sg13cmos5l_chipalooza_analog_project`) where there is something to put in it:
`schematic/xschem`, `testbenches/xschem`, `netlist/`, `scripts/`, `final/`, `layout/`, `floorplan/`, `verification/`, `render/` and `submission.yaml`. That template is specific to
the IHP process and its IIC-OSIC-TOOLS `sak-*` scripts; the Sky130 template had not been published when this was written, so the layout-stage Makefile targets
(DRC, LVS, PEX, LEF, LIB, header, GDS copy) are not here yet. The simulation flow stays in `v2/sim/` and `results/` (the template keeps simulations in `testbenches/xschem/plot_simulations/`),
and v1 (the Tiny Tapeout submission) stays in `v1/`.

The v1 file and module names (`tt_um_..._mixedsignal`) are those of the Tiny Tapeout submission and are left
unchanged so that the GDS, LEF, Magic and extracted views stay consistent.

## v1 mux codes

Code = `ui_in[1:0]`. From the schematic: 00 = no parallel resistor (300 kohm feedback), 01 = 30 kohm path
(about 27 kohm), 10 = 3 kohm path (about 3 kohm), 11 = 100 kohm path (about 75 kohm).
Measured by an independent tester at 100 kHz, 20 mVpp in: 637, 222, 151, 340 mV for codes 0 to 3
(30.1, 20.9, 17.6, 24.6 dB), which follows the order of the effective feedback resistances.

## Verification status (schematic level; layout checks in `layout/README.md`)

All checks below are schematic-level (ngspice, Sky130 models); the layout, DRC, LVS and post-layout simulation results are in `layout/README.md` and `layout/top/`. `make reproduce` runs the quick ones, `make verify` the spec table, staircase, Monte Carlo, load and noise runs, and `make verify-extra` the later sweeps (on-chip banks, low-pass settings, Monte Carlo at ss 110 °C).

| Check | Result | Where |
|---|---|---|
| xschem schematics vs the simulated netlist (flat graph comparison, 362 devices) with 8 injected faults | match; all 8 faults rejected | `scripts/check_v2_xschem.py` |
| xschem netlist of the testbench simulated in ngspice (code 7, 50 pF bank, tt) | 25.04 dB, fL 0.447 MHz = `ctl_integration.txt`; re-run on the current schematic (after the code 6/7 switch change): peak gain 25.04 dB, fL 0.447 MHz, fH 1.41 MHz | `scripts/run_xschem_sim.py` |
| Decoder + level shifters: all 15 control patterns, levels, static current, delay | correct over the simulated conditions | `results/ctl_corners.txt` |
| Full amplifier with real controls and switched banks vs the ideal-control netlist | gain at most 0.17 dB lower; corners within one grid step (20 points/decade) | `results/ctl_integration.txt` |
| Spec table vs the full amplifier (real controls), 9 PVT corners, 216 runs | 13 of 13 rows pass; notes below | `results/verify_corners.txt`, `.json` |
| Code staircase 0 -> 7 -> 0 with the real decoder, 800 kHz sine, 3 corners | pass: amplitude within 0.10 dB of the AC gain in every segment; settles within 1 cycle (1.2 us) of a code change; V(g) disturbance < 40 mV | `results/verify_transient.txt` |
| Monte Carlo of local mismatch of all thick-oxide devices, 50 samples, tt and ss 110 °C (2.97 V / 1.62 V) | pass: gain sigma 0.002 / 0.005 / 0.005 dB (codes 0 / 3 / 7) at tt and 0.007 / 0.015 / 0.015 dB at ss 110 °C (spread at most 0.08 dB), bias sigma 0.6 mV (0.497 to 0.498 of VDD_A at ss 110 °C), supply current at most 0.264 mA at ss 110 °C. The coupling node between CEXT and the branches has only capacitors and leakage at DC; the script sets `.nodeset v(a)` (without it 3 of 150 samples at ss 110 °C settled on a non-physical DC point, a simulator artifact) | `results/verify_mc.txt`, `results/verify_mc_ss_110.txt` |
| Schematic sweep of the on-chip coupling banks (10, 30, 50 pF), 8 codes x 13 corners (0 to 110 °C and -40 °C), low-pass off, 312 runs | **all inside the limits:** peak gain 10.60 dB (10 pF, code 0, ss 110 °C; limit 10.5) to 26.06 dB (limit 27), fL 105.7 kHz to 1.36 MHz (limit 100 kHz to 1.5 MHz), upper corner at code 7 at least 1.09 MHz (limit 0.5). The 0.10 dB margin at 10 pF, code 0, ss 110 °C is the smallest in the design | `results/schematic_banks_all_corners.txt`, `layout/common/schem_banks.py` |
| Schematic sweep of the four low-pass settings, external-capacitor mode, 8 codes x 9 corners (0 to 110 °C), 288 runs | pass: peak gain 10.98 to 26.05 dB, widest setting (LP 0) upper corner 0.695 MHz at worst (limit 0.5), the corner falls with every LP step at every code and corner (LP 1: 0.53 to 1.34 MHz, LP 2: 0.29 to 0.42 MHz, LP 3: 0.093 to 0.13 MHz) | `results/schematic_lp_all_corners.txt`, `layout/common/schem_lp.py` |
| Capacitive load 1 fF to 2.2 nF on the output (100 kohm resistive load kept), codes 0 and 7, 3 corners | stable at every load: no peaking above 0.19 dB, step overshoot at most 9.5 %, THD of a 100 kHz sine driven for 1 Vpp at most -48.6 dB (the delivered swing falls with the load, from 1 Vpp at 20 pF to 0.06 Vpp at 2.2 nF; with the swing near 1 Vpp at most -50.5 dB), enable settling at most 7.1 us. Bandwidth falls with CL (output resistance about 8 kohm): code 7 loses 0.2 dB at 100 kHz with 47 pF and 1.0 dB (tt) to 1.8 dB (ss, 110 C) with 100 pF | `results/verify_cload.txt` |
| Noise of the full amplifier (real controls), input-referred, 8 codes at 9 corners | pass: 10.9 to 29.9 nV/√Hz at 100 kHz against the 35 nV/√Hz limit (worst: code 0, ss, 110 °C, 2.97 V); at tt 26.0 (code 0) to 13.2 (code 7). Flicker corner 13 to 32 kHz: 66 to 112 nV/√Hz at 1 kHz and 5.5 to 9.7 µVrms from 20 Hz to 20 kHz (a 1 Vpp output is 69 to 82 dB above that, unweighted). Code 0, tt: Rin 20.0, inverter NMOS 12.1, Rf 10.2, inverter PMOS 4.1, selected switch 2.5 nV/√Hz; the Rin term equals √(4kT·Rin) exactly. Post-layout (extracted C and the routing's wire resistance): at most +1.1 % in external-capacitor mode; at 100 kHz with the 50 pF bank the worst case (code 0, ss, 110 °C) rises from 33.7 to 34.6 nV/√Hz (1.1 % below the limit). With the on-chip coupling bank the 100 kHz figure is not met with 10 pF (72 of 72 corner and code runs above 35 nV/√Hz) or with 30 pF at codes 0 to 2 at the hot corners (9 of 72, worst 39.5); it is met with 50 pF (worst 33.7). Under the clarified specification (the limit for the on-chip banks is evaluated at the gain peak) every setting passes: at most 28.0 nV/√Hz in the passband (29.4 nV/√Hz post-layout with the wire resistance, hot corner). Tables in the Noise note below | `results/verify_noise.txt`, `.json`; `layout/top/pex/pex_noise_results.txt` |
| Post-layout AC runs of the final top (layout + extracted C + wire R), required range 0 to 110 °C: external-capacitor mode 8 codes x 9 corners; on-chip banks 8 codes x 3 banks x 9 corners | **External-capacitor mode: every row checked passes** (72 runs): peak gain 10.97 to 25.78 dB (limit 10.5 to 27), gain step 1.63 to 2.16 dB (1.6 to 2.2), gain error -1.74 to +0.55 dB (-3 to +2), upper corner at least 0.67 MHz (0.5), supply current 0.23 to 0.80 mA (1.2). **On-chip banks: 9 runs miss the peak-gain minimum of 10.5 dB (known, not fixed):** 10 pF code 0 at 8 of 9 corners (9.21 to 10.40 dB; 10.06 dB at tt; 1.29 dB below at worst, ss 110 °C) and 30 pF code 0 at ss 110 °C (10.36 dB). 50 pF is inside the limits (fL at least 102.0 kHz at ss 0 °C; the 98.5 kHz at ss -40 °C is outside the required range). A full schematic sweep of the on-chip banks (8 codes x 3 banks x 13 corners, 312 runs, `results/schematic_banks_all_corners.txt`) is inside every limit (lowest peak gain 10.60 dB at 10 pF code 0, ss 110 °C; fL 105.7 kHz to 1.36 MHz; upper corner at least 1.09 MHz). The schematic is inside the limits at the same corners (10 pF code 0, ss 110 °C: 10.60 dB schematic, 9.38 dB with extracted C, 9.21 dB with C and wire R): the extracted capacitance causes most of it (about 1.1 to 1.2 dB at 10 pF, 0.4 dB at 30 pF), the wire resistance adds 0.1 to 0.2 dB. The design is frozen, so the layout is not changed. Gain step and gain error are not evaluated for the on-chip banks: the proposal's Table 1 already shows their peak below the design gain at high codes (10 pF, code 7: -1.75 dB, no flat passband). **Proposed specification change (sent to the organizer by email, who had replied that the peak gain may be re-specified; formal approval pending):** for the on-chip coupling banks (10, 30, 50 pF) the minimum peak gain at code 0 is 9 dB; the external-capacitor mode keeps 10.5 to 27 dB. The lowest post-layout peak gain in all runs (9.21 dB, 10 pF, code 0, ss 110 °C) is inside the proposed limit (0.21 dB margin); the schematic's lowest is 10.60 dB and meets the original 10.5 dB. The power-down output level is not covered by this change. **Power-down (EN = 0), post-layout, 0 to 110 °C (18 runs, `layout/top/pex/pex_powerdown.txt`):** the supply currents are inside the limits (at most 81 nA from VDD_A, 9.8 nA from VDD_D), but the parked output voltage is 10.24 mV (ss, 110 °C) and 10.41 mV (fs, 110 °C) against the 10 mV limit (schematic: 9.56 and 9.73 mV); the other runs are at most 8.8 mV (known, not fixed). | `layout/top/pex/pex_range_0_110.txt`, `pex_all_corners.txt`, `pex_attribution.txt`, `pex_sweep*.py` |
| PVT with ideal controls (480 runs): gain, step, input impedance, bias, upper corner | gain error -1.58/+0.86 dB, step 1.70 to 2.18 dB (monotonic), Zin 4.94 to 29.42 kohm | `results/pvt_summary.txt` |
| THD (worst -45.8 dB at 1 Vpp, limit -40 dB), settling after enable (worst 9.8 µs, limit 50 µs), load, R/C corners, upper corner | pass; re-run with the 16/48 um switches on codes 6 and 7 | `results/gaps_*.json`, `results/fh_results.txt`, `results/plots/` |

### Specification table (schematic, full amplifier with real controls, 9 corners, 216 runs)

All 13 rows pass (`results/verify_corners.txt`, recreated by `make verify-corners`). Corners: tt 27 °C, 3.3 V / 1.8 V, and ss, ff, sf, fs at -40 °C and 110 °C with VDD_A 2.97 to 3.63 V and VDD_D 1.62 to 1.98 V (the combinations are listed in the first line of the results file). External-capacitor mode = 1 µF on CEXT, gain at 100 kHz. Post-layout results and the known post-layout misses are in `layout/README.md` and in the verification table above.

| Specification | Limit | Simulated | Result |
|---|---|---|---|
| Midband gain | 10.5 to 27 dB | 11.02 to 26.36 dB | PASS |
| Gain error vs nominal | -3 to +2 dB | -1.59 dB (code 7, ss 110 °C) to +0.86 dB (code 7, ff -40 °C) | PASS |
| Gain step, monotonic | 1.6 to 2.2 dB | 1.70 dB (codes 6->7, ss 110 °C) to 2.18 dB (codes 6->7, ff -40 °C) | PASS |
| Input impedance (100 kHz) | 4 to 32 kΩ | 4.93 to 29.42 kΩ | PASS |
| Bias point | 0.44 to 0.55 of VDD_A | 0.458 to 0.538 (V(g) 1.380 to 1.904 V) | PASS |
| Supply current, enabled | <= 1.2 mA (VDD_A + VDD_D) | 0.230 to 0.926 mA (core + decoder + level shifters) | PASS |
| On-chip high-pass corner | 100 kHz to 1.5 MHz | 106 kHz to 1.36 MHz | PASS |
| Peak gain with the on-chip bank | 10.5 to 27 dB | 10.60 to 26.06 dB | PASS |
| Upper corner, widest setting, code 7 | >= 500 kHz | 0.70 to 1.45 MHz | PASS |
| Upper corner decreases with every low-pass setting (codes 0 and 7) | monotonic | all corners | PASS |
| Power-down current VDD_A | <= 1 µA | 78.73 nA max | PASS |
| Power-down current VDD_D | <= 1 µA | 7.8 nA max (code 0, hp 0, lp 0, fs 110 °C, 2.97 V); 0.1 nA at 27 °C and below | PASS |
| Power-down output | < 10 mV | 9.73 mV max | PASS |

Not rows of this table but also checked at schematic level: noise (35 nV/√Hz at 100 kHz in external-capacitor mode, at the gain peak for the on-chip banks, see the organizer's clarification below), THD, settling, load stability, Monte Carlo, the 312-run on-chip-bank sweep and the 288-run low-pass sweep.

Notes on `verify_corners.py` (all 13 rows pass):
- **Gain step.** Simulated steps are 1.70 to 2.18 dB (codes 6 to 7 at both extremes), inside the 1.6 to 2.2 dB window. The earlier version failed at 2.24 dB (ff, 3.63 V, -40 C): the 6 to 7 step spread was 0.62 dB, wider than the 0.6 dB window, mostly from the on-resistance of the branch transmission gate in series with the 3.1 kohm code 7 resistor. The switches of codes 6 and 7 are now 16/48 um (`TG_SCALE` in `v2.py`; codes 0 to 5 stay 8/24 um) and their input resistors were re-solved to 4701 and 3341 ohm for 23.5 and 25.5 dB at tt. Cost: a little more area, and 0.70 MHz instead of 0.73 MHz as the lowest upper corner at code 7 (limit 0.5 MHz).
- **Power-down current from VDD_D.** The 1.8 V decoder devices were lengthened from 0.15 to 0.25 um (`LDEC` in `ctl.py`). The VDD_D power-down current (EN = 0) is 7.8 nA worst case (code 0, fs, 110 C, VDD_A 2.97 V / VDD_D 1.62 V) against the 1 uA limit, and at most 0.1 nA at 27 C and below; the VDD_A current is at most 79 nA everywhere. The 0.15 um version leaked up to 7.6 uA at 110 C (`verify_corners_L0.15.txt`, `ctl_leak_study.txt`).
- The power-down output voltage is at most 9.73 mV against a 10 mV limit: little margin.

- **Supply rejection.** Weak, as expected for a single-stage inverter amplifier: PSRR is 2.8 to 4.8 dB from 100 Hz to 10 MHz at every code and corner simulated (`results/psrr.txt`). Ripple on VDD_A appears at the output at 0.6 to 0.7 times the gain of a signal at the input (supply-to-output gain 8.4 dB at code 0 and 20.9 dB at code 7, typical corner, 1 kHz). The amplifier needs a clean VDD_A (regulated or well-decoupled supply); the simulation has an ideal supply and no board decoupling.
  **Limitation (known, not fixed):** the self-biased inverter's trip point moves with VDD_A (input-referred ripple of about gm_p / (gm_n + gm_p) of the supply change, 0.5 to 0.7), and the loop amplifies it by the same factor as the signal, so PSRR stays near 3 to 5 dB at every code. Sizing cannot change this by more than 1 to 2 dB and the layout has no effect on it. Raising it by 20 dB or more needs a different architecture (a current-source load instead of the PMOS, or an on-chip follower regulator for the inverter supply, each at the cost of swing, THD and a full re-verification), which was not done; the design relies on a clean or regulated VDD_A. PSRR is not one of the verified specification rows.

- **Noise.** The input-referred density at 100 kHz meets the 35 nV/√Hz limit at every code and corner (10.9 to 29.9 nV/√Hz), and `verify_noise.py` shows where it comes from: Rin and the inverter NMOS dominate at code 0, the NMOS alone at code 7 (10.1 of 13.2 nV/√Hz), the selected switch adds 2 to 4 nV/√Hz, the decoder and level shifters nothing. Limits of this result (the 100 kHz point applies to the external-capacitor mode; for the on-chip coupling banks the specification is evaluated in the passband, see (4)):
  (1) The ngspice poly-resistor model has no thermal noise, so the noise runs use ideal resistors (as `sims2.py` does); the resistors' process spread is not in the corner table (a ±15 % change of Rin changes √(4kT·Rin) by about ±7 %, and the 100 kHz margin at the worst corner is 15 %).
  (2) ngspice's `.noise` returns a wrong result (output noise 50 dB too low, while the AC gain of the same netlist is right) when the cross-coupled level-shifter latches are in the netlist; `.options rshunt=1e9` fixes it, and replacing the decoder and shifters by ideal gate levels changes the noise by at most 0.09 %.
  (3) The 100 kHz point is above the flicker corner (13 to 32 kHz), but in the audio band the flicker noise dominates (66 to 112 nV/√Hz at 1 kHz).
  (4) **Coupling bank: the 100 kHz noise figure is not met with 10 pF at any code or corner, and not with 30 pF at codes 0 to 2 at the hot corners.** With an on-chip coupling capacitor, 100 kHz lies on the high-pass slope (or, for 10 pF, deep in the stopband: the corner is 0.56 to 1.41 MHz and the gain at 100 kHz is about −4 dB), and input-referred noise is output noise divided by gain, so the density at 100 kHz is higher than in external-capacitor mode. No design with a corner above 100 kHz can avoid this. The proposal specifies both an on-chip corner up to 1.5 MHz and the noise at 100 kHz, so the two lines conflicted for the on-chip settings; we asked the organizer, who answered that it is fine to clarify the specification and not to change the limits (see the clarification below), and this repository reports both numbers. Over all 8 codes and 9 corners (`verify_noise.py`, section C3; low-pass off):
  - **10 pF:** above 35 nV/√Hz at 100 kHz in 72 of 72 runs (68.6 to 72.3 at the typical corner, up to 82.2 at ss, 110 °C, 2.97 V).
  - **30 pF:** above 35 nV/√Hz in 9 of 72 runs (codes 0, 1 and 2 at the hot corners, worst 39.5 at code 0, ss, 110 °C); 34.5 (code 0), 29.2 (code 3) and 26.1 (code 7) at the typical corner, so at code 0 the typical corner is only 1.5 % inside the limit.
  - **50 pF:** 0 of 72 runs above 35 nV/√Hz, worst 33.7 (code 0, ss, 110 °C).
  - **At the frequency of peak gain (the passband of each setting):** 6.9 to 28.0 nV/√Hz for 10 pF and 6.6 to 27.3 nV/√Hz for 30 and 50 pF, none above 35 (the target range of 13 to 26 nV/√Hz is exceeded slightly, by up to 2 nV/√Hz, at the hot corners at the lowest codes).
  The noise at 100 kHz is therefore verified in external-capacitor mode and with the 50 pF bank, and is above 35 nV/√Hz at 100 kHz with 10 pF and with 30 pF at codes 0 to 2 at the hot corners (the numbers above stay in the repository). **Specification clarification (confirmed by the challenge organizer, Tim Edwards, 7 Dec 2026):** the 35 nV/√Hz limit is not changed; for the on-chip coupling settings (10, 30 and 50 pF) the noise limit is evaluated at the frequency of peak gain (the passband), for the external-capacitor mode at 100 kHz. With that clarification the noise specification is met in every setting: external-capacitor mode 10.9 to 29.9 nV/√Hz at 100 kHz, on-chip banks at most 28.0 nV/√Hz at the gain peak (schematic) and at most 29.4 nV/√Hz post-layout with the wire resistance. The margin of the external-capacitor mode and the 50 pF bank at 100 kHz after layout is 1.1 % at the worst corner (34.6 nV/√Hz). Typical-corner table (tt, 27 °C, 3.3 V, low-pass off; section C2):

  | Code (gain) | Coupling bank | Gain at 100 kHz (dB) | Noise at 100 kHz (nV/√Hz) | Gain peak (dB) at (kHz) | Noise at gain peak (nV/√Hz) |
  |---|---|---|---|---|---|
  | 0 (11.5 dB) | off (external capacitor mode) | 11.52 | 25.97 | flat band | same as at 100 kHz |
  | 0 | 10 pF | −4.27 | 72.30 | 11.50 at 1778 | 23.76 |
  | 0 | 30 pF | 4.48 | 34.46 | 11.51 at 1122 | 23.39 |
  | 0 | 50 pF | 7.63 | 29.35 | 11.51 at 891 | 23.38 |
  | 3 (17.5 dB) | off | 17.54 | 18.54 | flat band | same as at 100 kHz |
  | 3 | 10 pF | −4.17 | 69.86 | 17.04 at 1585 | 16.00 |
  | 3 | 30 pF | 5.19 | 29.20 | 17.36 at 1000 | 15.57 |
  | 3 | 50 pF | 9.24 | 22.98 | 17.42 at 794 | 15.57 |
  | 7 (25.5 dB) | off | 25.62 | 13.20 | flat band | same as at 100 kHz |
  | 7 | 10 pF | −4.15 | 68.58 | 23.82 at 1585 | 9.82 |
  | 7 | 30 pF | 5.41 | 26.09 | 24.96 at 1000 | 9.25 |
  | 7 | 50 pF | 9.83 | 18.90 | 25.19 at 794 | 9.27 |

  "Off" is the external-capacitor mode (1 µF on CEXT): the response is flat from the audio band to the upper corner, so 100 kHz is an in-band point; the highest point of that flat top (6 kHz) is in the flicker-noise region (38 to 48 nV/√Hz) and says nothing about the band, so it is not used.

  Worst case over the 9 corners, per code (nV/√Hz; the worst corner is ss, 110 °C, 2.97 V for every entry; limit 35 at 100 kHz; section C3):

  | Code | 10 pF: at 100 kHz / at gain peak | 30 pF: at 100 kHz / at gain peak | 50 pF: at 100 kHz / at gain peak |
  |---|---|---|---|
  | 0 | 82.2 / 28.0 | 39.5 / 27.3 | 33.7 / 27.3 |
  | 1 | 81.0 / 24.6 | 37.0 / 23.9 | 30.8 / 24.0 |
  | 2 | 80.1 / 21.8 | 35.1 / 21.1 | 28.5 / 21.1 |
  | 3 | 79.4 / 19.3 | 33.5 / 18.6 | 26.5 / 18.7 |
  | 4 | 78.9 / 17.3 | 32.3 / 16.5 | 25.0 / 16.6 |
  | 5 | 78.5 / 15.5 | 31.3 / 14.7 | 23.7 / 14.8 |
  | 6 | 78.1 / 13.9 | 30.5 / 13.0 | 22.6 / 13.1 |
  | 7 | 77.9 / 12.6 | 29.9 / 11.6 | 21.8 / 11.8 |
  (5) These are Sky130 model results; no measurement.

**Independent reproduction (GitHub Actions, ubuntu-24.04, ngspice 42, pinned Sky130 models, commit aebea1e).**
- Run #18 (on push): `reproduce` (smoke test, xschem regeneration and netlist comparison, control truth tables) and `xschem` (xschem netlist simulated in ngspice) both passed: https://github.com/alexandercoabad/Chipalooza4/actions/runs/47323131937
- Run #19 (manual, `make verify`, before `verify-noise` was added to it): `verify` passed in 10 min 20 s, 13/13 spec rows, code staircase, Monte Carlo and capacitive-load sweep; its `verify_*` result files are identical to the committed `results/verify_*` (text identical, JSON within 2e-15 relative): https://github.com/alexandercoabad/Chipalooza4/actions/runs/47323477712
- Run #64 (manual, commit 0b01c45, all four jobs): `reproduce` 36 s, `xschem` 28 s, `verify` 17 min 46 s (including `verify-noise`) and `verify-extra` 11 min 24 s (Monte Carlo at ss 110 °C, 312-run on-chip-bank sweep, 288-run low-pass sweep) all passed; artifacts `verify-results` and `verify-extra-results`. The result files of the run are identical to the committed `results/` files except for the wall-clock `time` line of each text file (JSON within 2e-15 relative), including `schematic_banks_all_corners.txt` and `schematic_lp_all_corners.txt` byte for byte: https://github.com/alexandercoabad/Chipalooza4/actions/runs/48196628477
- Copies of the run summaries are in `docs/ci/` (`run_18_reproduce_xschem.pdf`, `run_19_verify.pdf`, `run_64_all_jobs.pdf`). GitHub deletes run logs and artifacts after about 90 days; the committed `results/` files are the lasting record.

Not covered, and not claimed: resistor and capacitor mismatch (the ngspice poly-resistor and MiM models carry no local mismatch), 1.8 V-device mismatch, supply sequencing, ESD, the resistance of the metal inside the blocks (the routing's wire resistance is in the post-layout netlist, `layout/top/pex/wrapped_pex_wr.spice`), electromigration of the metal inside the blocks (the routed supply nets were checked: single via cuts exceed the limit above 100 C, see `layout/README.md`), noise measurements.

## Requirements

- ngspice 42 (tested), Python 3 with `numpy` and `scipy` (`pip install -r requirements.txt`)
- Sky130 device models: `git clone https://github.com/google/skywater-pdk-libs-sky130_fd_pr`
- Environment variables: `SKY130PR=/path/to/that/clone` (required), `SIMTMP=/some/tmp/dir` (optional scratch directory)
- Run every script from its own directory: each directory has a `.spiceinit` that ngspice picks up from the working directory.

## Quick start

```
export SKY130PR=/path/to/skywater-pdk-libs-sky130_fd_pr
cd v2/sim && python3 smoke_test.py      # expects about 25.5 dB
```

## Reproducing the v2 results (`v2/sim/`)

| Script | What it does |
|---|---|
| `design.py`, `sizing.py` | Input-resistor design (`rin_design.json`) and device sizing |
| `pvt.py`, `analyze_pvt.py` | Gain, step size, input impedance over 5 process corners, 3 supplies, 4 temperatures |
| `sims2.py` | High-pass corners vs coupling capacitor and code, low-pass corners vs feedback capacitor, R/C corner runs, input-referred noise, enable/power-down current |
| `thd.py` | THD at the corners |
| `gaps.py`, `fh.py` | Settling after enable, load and THD gap-closing runs, upper corner |
| `bias_sweep.py` | Bias voltage and supply current over PVT |
| `make_plots.py` | Summary plots written to `results/plots/` (gain vs frequency and vs code, high-pass and upper corners, noise, enable settling); simulates what it needs, about 3 minutes on 2 cores, then reuses `plot_cache.pkl` (`--fresh` to re-simulate) |
| `verify_corners.py`, `verify_transient.py`, `verify_mc.py`, `verify_cload.py`, `verify_noise.py`, `verify_common.py`, `mismatch.py` | Spec-table check of the full amplifier with real controls over 9 corners; code-staircase transient; mismatch Monte Carlo (`mismatch.py` is the per-instance mismatch injector of the dsm_adc repository); outputs `results/verify_*.txt` |
| `run_rest.py`, `rerun30.py`, `rerun50.py`, `rerun100.py` | Re-runs for coupling-capacitor bank changes (the bank is `HPC` in `v2.py`; the current bank is 10/30/50 pF) |
| `verify_noise.py` | Noise of the full amplifier with real controls (ngspice `.noise`, ideal resistors): input-referred density for all codes at 9 corners, integrated noise, flicker corner, contribution of every device group with closed-form checks, bank modes, coupling-bank comparison (off, 10, 30, 50 pF at codes 0, 3, 7, section C2; all codes and corners, section C3), cross-check against ideal gate levels (about 6 minutes); output `results/verify_noise.txt` and `.json` |
| `psrr.py` | Supply rejection: supply-to-output gain and PSRR vs frequency for codes 0, 3, 7 at 6 corners; output in `results/psrr.txt` |
| `ctl.py` | Control decoder (1.8 V logic: GAIN[2:0] to 8 one-hot branch selects, HP[1:0] and LP[1:0] to 3 one-hot capacitor selects) and 15 thick-oxide 1.8 V to 3.3 V level shifters with true and complement outputs, transistor level |
| `ctlsim.py` | DC truth table of all 15 control patterns, logic levels, static supply currents and input-to-output delay over process, supply and temperature; output in `results/ctl_corners.txt` |
| `ctlint.py` | The full amplifier driven by the real decoder and shifters, with switched Cc and Cf banks, compared with the ideal-control netlist; output in `results/ctl_integration.txt` |

Scripts write `.pkl`/`.json` result files into the working directory; these are not committed (they can be regenerated).
`pvt.py`/`analyze_pvt.py` were re-run in this repository layout (480 runs, 0 failed, about 7 minutes on 2 cores) with the 16/48 um switches on codes 6 and 7: gain error -1.58/+0.86 dB, step 1.70-2.18 dB (monotonic at every corner), Zin 4.94-29.42 kOhm, bias 1.315-1.987 V, Idd 0.23-0.93 mA, upper corner min 0.73 MHz. The proposal still quotes the numbers from before that change (-2.06/+1.11 dB, step 1.62-2.24 dB, Zin 4.89 kOhm, upper corner 0.82 MHz). Output: `results/pvt_summary.txt`. `pvt.py` uses a 1 uF coupling capacitor, so it does not exercise the 10/30/50 pF bank.
`rerun30.py` and `rerun50.py` were re-run in this layout; output in `results/rerun_cc_bank.txt` (fL 200-708 kHz at 30 pF and 126-447 kHz at 50 pF, worst settling 9.83 µs).
Also checked in this repository layout: `smoke_test.py`, `make_plots.py`, `rerun30.py`, `v1/sim/v1_overlay.py`, `v1/sim/v1val2.py`.
The plots show pre-layout typical-corner or stated-corner results; the 100 kHz point in the noise plot is the spec point, and the settling plot is for code 0.

## Reproducing the v1 comparison (`v1/sim/`)

```
cd v1/sim
python3 v1val2.py       # schematic with the real mux, 4 codes
python3 v1_overlay.py   # post-layout extracted netlist, 100 nF coupling, 1 Mohm || 24 pF load (AD3 input)
```

Proposal Figures 1 and 2 were produced separately from these scripts.

## License

Apache-2.0 (see `LICENSE`).


## Control decoder and level shifters (pre-layout, schematic level)

The 1.8 V controls are decoded in the 1.8 V domain and shifted to the 3.3 V analog supply (`v2/sim/ctl.py`). The level shifter in the separate SMACD repository is a 3.3 V to 1.8 V down-shifter and could not be reused for this direction; this one is new (cross-coupled thick-oxide latch, input inverter on VDD_D, output buffers on VDD_A).

- Over 53 process, supply and temperature conditions all 15 control patterns give correct levels (within 1 % of VDD_A of the rails). Input-to-output delay 0.76 to 2.84 ns (decoder devices 0.25 um, branch switches of codes 6 and 7 at 16/48 um).
- Static supply current: VDD_A at most 96 nA. With the decoder devices at 0.25 um the VDD_D current with EN = 0 is at most 9.0 nA over the 53 conditions (`results/ctl_corners.txt`; 0.1 nA typical at 27 C, 3.3 nA at ff 110 C) and 7.8 nA in the spec-table corners (`results/verify_corners.txt`); at most 12.1 nA over all patterns. The power-down limit in the proposal (1 uA) therefore holds for VDD_A and VDD_D in every simulated condition. The 0.15 um version gave up to 7.6 uA at fs 110 C (`results/ctl_leak_study.txt`).
- With the real controls and switched capacitor banks the gain is at most 0.17 dB below the ideal-control netlist and the corner frequencies are within one grid step. The Cc switches must sit between the input and the capacitor: on the capacitor-to-virtual-ground side, a 4/12 µm switch cost 1.5 dB at the top code (its on-resistance adds to the 3 kΩ branch) and a large one cost 0.5 dB at 10 pF (off-switch junction capacitance on the virtual ground).
- Layout, LVS and post-layout simulation of the whole amplifier were done later (`layout/README.md`). Not done: large-signal (THD) effect of the switches, supply sequencing, ESD. Area is not extracted (rough estimate in the review notes).
