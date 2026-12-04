# Chipalooza Challenge #4: programmable-gain inverter amplifier (Sky130)

Self-biased CMOS inverter amplifier with a switched input-resistor bank (8 gain codes),
a switched on-chip coupling-capacitor bank (off / 10 / 30 / 50 pF, external capacitor on CEXT),
a switched feedback-capacitor bank (0 / 1 / 4 / 16 pF) and an enable. 3.3 V analog supply.
The proposal is in `docs/`. Status: proposal stage; all v2 results are pre-layout schematic simulation.

## Layout of this repository

| Path | Contents |
|---|---|
| `v1/` | First-generation design (4 gain steps), as submitted to Tiny Tapeout SKY 25a: xschem schematics, Magic layout, extracted netlist (`mag/mixedsignal_rcx.spice`), GDS, LEF, docs |
| `v1/sim/` | v1 simulation scripts: schematic with the real transmission-gate mux (`v1val2.py`), post-layout extracted netlist (`v1rcx.py`, `v1_overlay.py`) |
| `v1/bench/` | `digitize_video_frames.py`: reads the Bode curves from frames of a bench screen recording (the video itself is not in the repo) |
| `v2/sim/` | v2 simulation scripts and design data (`rin_design.json`, input-resistor values) |
| `v2/schem/` | xschem schematics of the v2 amplifier (top, core, banks, decoder and level shifters; 15 cells + testbench), generated from the simulation netlist generators by `gen_v2_xschem.py` and re-checked by `check_v2_xschem.py` (xschem itself not run) |
| `results/` | Summary plots (`results/plots/`) and small JSON/text summaries from the gap-closing runs (no raw data dumps) |
| `docs/` | Proposal document |

The v1 file and module names (`tt_um_..._mixedsignal`) are those of the Tiny Tapeout submission and are left
unchanged so that the GDS, LEF, Magic and extracted views stay consistent.

## v1 mux codes

Code = `ui_in[1:0]`. From the schematic: 00 = no parallel resistor (300 kohm feedback), 01 = 30 kohm path
(about 27 kohm), 10 = 3 kohm path (about 3 kohm), 11 = 100 kohm path (about 75 kohm).
Measured by an independent tester at 100 kHz, 20 mVpp in: 637, 222, 151, 340 mV for codes 0 to 3
(30.1, 20.9, 17.6, 24.6 dB), which follows the order of the effective feedback resistances.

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
| `run_rest.py`, `rerun30.py`, `rerun50.py`, `rerun100.py` | Re-runs for coupling-capacitor bank changes (the bank is `HPC` in `v2.py`; the current bank is 10/30/50 pF) |
| `ctl.py` | Control decoder (1.8 V logic: GAIN[2:0] to 8 one-hot branch selects, HP[1:0] and LP[1:0] to 3 one-hot capacitor selects) and 15 thick-oxide 1.8 V to 3.3 V level shifters with true and complement outputs, transistor level |
| `ctlsim.py` | DC truth table of all 16 control patterns, logic levels, static supply currents and input-to-output delay over process, supply and temperature; output in `results/ctl_corners.txt` |
| `ctlint.py` | The full amplifier driven by the real decoder and shifters, with switched Cc and Cf banks, compared with the ideal-control netlist; output in `results/ctl_integration.txt` |

Scripts write `.pkl`/`.json` result files into the working directory; these are not committed (they can be regenerated).
`pvt.py`/`analyze_pvt.py` were re-run in this repository layout (480 runs, 0 failed, about 7 minutes on 2 cores) and reproduce the proposal numbers: gain error -2.06/+1.11 dB, step 1.62-2.24 dB (monotonic at every corner), Zin 4.89-29.42 kOhm, bias 1.315-1.987 V, Idd 0.23-0.93 mA, upper corner min 0.82 MHz. Output: `results/pvt_summary.txt`. `pvt.py` uses a 1 uF coupling capacitor, so it does not exercise the 10/30/50 pF bank.
`rerun30.py` and `rerun50.py` were re-run in this layout; output in `results/rerun_cc_bank.txt` (fL 200-708 kHz at 30 pF and 126-447 kHz at 50 pF, worst settling 9.84 µs).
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

- Over 53 process, supply and temperature conditions all 16 control patterns give correct levels (within 1 % of VDD_A of the rails). Input-to-output delay 0.7 to 2.8 ns.
- Static supply current: VDD_A at most 96 nA; VDD_D 5.6 nA typical (27 C, 1.8 V), up to 2.2 µA at ff 110 C and up to 7.6 µA at fs 110 C with EN = 0. The power-down limit in the proposal (1 µA) therefore holds for VDD_A in every simulated condition, and for VDD_D at 27 C in every corner (at most 0.15 µA) and at 110 C only for the tt and ss corners; see `results/ctl_corners.txt`.
- With the real controls and switched capacitor banks the gain is at most 0.16 dB below the ideal-control netlist and the corner frequencies are unchanged. The Cc switches must sit between the input and the capacitor: on the capacitor-to-virtual-ground side, a 4/12 µm switch cost 1.5 dB at the top code (its on-resistance adds to the 3 kΩ branch) and a large one cost 0.5 dB at 10 pF (off-switch junction capacitance on the virtual ground).
- Not done: layout, LVS, post-layout simulation, large-signal (THD) effect of the switches, supply sequencing, ESD. Area is not extracted (rough estimate in the review notes).
