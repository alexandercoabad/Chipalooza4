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

Not re-run with 0.25 um (stored results are from 0.15 um): `ctlsim.py` (`ctl_corners.txt`), `ctlint.py` (`ctl_integration.txt`), `verify_mc.py`, `verify_transient.py`.
Remaining failing row: gain step maximum 2.24 dB against 2.2 dB (needs a spec change; rule 9).
