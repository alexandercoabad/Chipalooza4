# layout/ : sub-block layouts (Magic, Sky130A), 5 Dec 2026

Same method as `layout/` in the dsm_adc SMACD entry: the row/channel generator (`common/autolay3.py`, copied from `dsm_adc/layout/clkgen/`) builds each cell from PDK pcells
(Magic `gencell`), one reference netlist per cell is the single source of truth, and each cell is checked with Magic DRC, the official KLayout `sky130A_mr.drc` deck, Netgen LVS and
fault-injected netlists that must fail LVS.

## Status

| Cell (schematic subckt) | Size (width of the row, um) | Magic DRC | KLayout `sky130A_mr` | Netgen LVS | Fault tests that fail LVS |
|---|---|---|---|---|---|
| `v2_tg_rin` (8 / 24 um switch) | 21.8 | 0 | 0 items | match | 6 of 6 |
| `v2_tg_rin2x` (16 / 48 um switch, codes 6 and 7) | 40.1 | 0 | 0 items | match | 6 of 6 |
| `v2_tg_cc` (16 / 6 x 16 um switch of the coupling-cap bank) | 76.7 | 0 | 0 items | match | 6 of 6 |
| `v2_tg_cf` (2 / 6 um switch of the feedback-cap bank) | 9.6 | 0 | 0 items | match | 6 of 6 |

Reproduce: `make layout-cells` (needs `tools/setup_open_pdks.sh`, plus apt `klayout netgen-lvs`; about 1 minute after the one-time PDK build).
Checked 5 Dec 2026 on the cloud sandbox; the deck was also run on a copy with an injected 0.2 um metal2 sliver and reported m2.1 and m2.6, so the 0 above is not a deck that silently did nothing.

## What is **not** laid out yet

- **1.8 V logic and the level shifters** (`v2_inv18`, `v2_nand2_18`, `v2_nand3_18`, `v2_lvlup`, `v2_lvlup_en`, so also the decoder and `v2_ctl`): the engine's strap pitch is tuned for the 0.5 um thick-oxide
  devices of dsm_adc. With the 0.25 um 1.8 V devices (strip pitch 0.54 um) the 0.3 um metal3/metal4 straps and the via pads break met2.2, met3.2, met4.2 and met1.6 (tried, about 12 to 90 violations per cell,
  `autolay3.py` has a first half-fix, `narrow`, that clears met2 and met4 but not met3). Needs a router change (offset pad rows), not a different cell size.
- **Inverter core** (`v2_core`), **resistor banks** (`v2_rin_bank` and the 100 k feedback resistor), **MiM cap banks** (`v2_cc_bank`, `v2_cf_bank`) and **the top cell**: the generator has no poly-resistor
  cell and none of these has been placed. dsm_adc builds its top by scripted KLayout placement (`layout/top_compact/`); nothing like it exists here yet.
- No parasitic extraction or post-layout simulation. The switch on-resistance and the cap-bank parasitics are the first things worth extracting.
- No flat LVS: only single cells are checked.

## Notes on how LVS is done

- `common/gen_refs.py` writes `<cell>/<cell>_sch.spice` from `netlist/schematic/chipalooza_v2_amp.spice`; a device wider than 8 um becomes `ceil(W/8)` equal parallel instances (one single-finger cell each). The total W is unchanged.
- Netgen's sky130 setup merges parallel devices and **adds their widths**, and a +25 % width fault on one of three parallel pfets was not flagged by it. `common/wcheck.py` therefore compares the summed W
  and the L values per device group (model, drain/source pair, gate, bulk) between extraction and reference, to 0.5 %, and `lvs.sh` requires both Netgen and `wcheck.py` to pass. With it all six faults are caught.
- `common/make_neg.py` makes the faults: gate/source swap, width +25 %, bulk to the other rail, drain-source short, a missing device, a moved connection.

## Files

`common/` generator and scripts, `<cell>/` holds `<cell>.mag`, `<cell>.gds`, `<cell>_ext.spice` (extracted), `<cell>_sch.spice` (reference), `lvs.out`, `lvs_neg_*.out`, `klayout_<cell>.lyrdb`, `ref/neg_*.spice`.
The GDS files are the cell layouts, not a submission: `final/gds/` stays empty until there is a top cell.
