# One-command reproduction of the pre-layout checks of the v2 amplifier.
# Requirements: ngspice 42, Python 3 (numpy, scipy), git.  Optional: xschem + xvfb (netlist test of the schematics).
PDK_PR_COMMIT := f62031a1be9aefe902d6d54cddd6f59b57627436
PDK_DIR       ?= $(CURDIR)/pdk/skywater-pdk-libs-sky130_fd_pr
XSKY_COMMIT   := 2bfd7d654e12492d47986b78e68bb770e633b5da
XSKY_DIR      ?= $(CURDIR)/pdk/xschem_sky130
export SKY130PR ?= $(PDK_DIR)
export SIMTMP   ?= $(CURDIR)/.simtmp

.PHONY: reproduce verify pdk xsky smoke schem ctl verify-corners verify-transient verify-mc verify-cload xschem-sim clean
reproduce: pdk smoke schem ctl          ## everything that runs in a few minutes
	@echo "reproduce: OK"
verify: reproduce verify-corners verify-transient verify-mc verify-cload   ## full pre-layout verification, about 1 hour on 2 cores

pdk:                                    ## fetch the pinned Sky130 device models
	@test -d $(PDK_DIR)/.git || (mkdir -p $(dir $(PDK_DIR)) && git clone -q https://github.com/google/skywater-pdk-libs-sky130_fd_pr $(PDK_DIR))
	@git -C $(PDK_DIR) checkout -q $(PDK_PR_COMMIT)
	@mkdir -p $(SIMTMP)

smoke: pdk                              ## checks ngspice + PDK setup, expects 25.50 dB
	cd v2/sim && python3 smoke_test.py

schem:                                  ## regenerate the xschem files and compare them with the simulated netlist (8 injected faults must be rejected)
	cd v2/schem && python3 gen_v2_xschem.py && python3 check_v2_xschem.py

ctl: pdk                                ## decoder and level shifters: truth table of all 15 patterns at 3 conditions (drop 'quick' for the full 53 conditions)
	cd v2/sim && python3 ctlsim.py quick

verify-corners: pdk                     ## spec table vs the full amplifier with real controls, 9 corners, about 6 minutes -> results/verify_corners.txt
	cd v2/sim && python3 verify_corners.py

verify-transient: pdk                   ## code staircase with the real decoder, 3 corners, about 2 minutes -> results/verify_transient.txt
	cd v2/sim && python3 verify_transient.py

verify-cload: pdk                       ## capacitive load 1 fF to 2.2 nF: peaking, step overshoot, THD, enable settling, 3 corners, about 30 minutes -> results/verify_cload.txt
	cd v2/sim && python3 verify_cload.py

verify-mc: pdk                          ## Monte Carlo of local mismatch (50 samples), about 6 minutes -> results/verify_mc.txt
	cd v2/sim && python3 verify_mc.py 50

xsky:                                   ## fetch the pinned xschem Sky130 symbols
	@test -d $(XSKY_DIR)/.git || (mkdir -p $(dir $(XSKY_DIR)) && git clone -q https://github.com/StefanSchippers/xschem_sky130.git $(XSKY_DIR))
	@git -C $(XSKY_DIR) checkout -q $(XSKY_COMMIT)

xschem-sim: pdk xsky                    ## netlist the testbench with xschem (needs xschem and xvfb-run), simulate it with ngspice, expects 25.04 dB / 0.45 MHz / 1.4 MHz
	cd v2/schem && XSCHEM_SKY130=$(XSKY_DIR) python3 run_xschem_sim.py

clean:
	rm -rf $(SIMTMP) v2/schem/_xrun v2/sim/__pycache__ v2/schem/__pycache__
