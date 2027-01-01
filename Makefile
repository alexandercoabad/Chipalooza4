# One-command reproduction of the pre-layout checks of the v2 amplifier.
# Requirements: ngspice 42, Python 3 (numpy, scipy), git.  Optional: xschem + xvfb (netlist test of the schematics).
PDK_PR_COMMIT := f62031a1be9aefe902d6d54cddd6f59b57627436
PDK_DIR       ?= $(CURDIR)/pdk/skywater-pdk-libs-sky130_fd_pr
XSKY_COMMIT   := 2bfd7d654e12492d47986b78e68bb770e633b5da
XSKY_DIR      ?= $(CURDIR)/pdk/xschem_sky130
export SKY130PR ?= $(PDK_DIR)
export SIMTMP   ?= $(CURDIR)/.simtmp

.PHONY: layout-floorplan layout-top layout-pex layout-pex-noise layout-em layout-cells reproduce verify pdk xsky smoke schematic-netlist schem ctl verify-corners verify-transient verify-mc verify-cload verify-noise verify-banks verify-lp verify-mc-hot verify-extra xschem-sim plots plots-data verify-cload-thd verify-cload-thd-codes clean
reproduce: pdk smoke schem ctl          ## everything that runs in a few minutes
	@echo "reproduce: OK"
verify: reproduce verify-corners verify-transient verify-mc verify-cload verify-noise   ## full pre-layout verification: about 10 minutes on GitHub's runners, about 1 hour on 2 cores

pdk:                                    ## fetch the pinned Sky130 device models
	@test -d $(PDK_DIR)/.git || (mkdir -p $(dir $(PDK_DIR)) && git clone -q https://github.com/google/skywater-pdk-libs-sky130_fd_pr $(PDK_DIR))
	@git -C $(PDK_DIR) checkout -q $(PDK_PR_COMMIT)
	@mkdir -p $(SIMTMP)

smoke: pdk                              ## checks ngspice + PDK setup, expects 25.50 dB
	cd v2/sim && python3 smoke_test.py

schem:                                  ## (schematic/xschem, testbenches/xschem) regenerate the xschem files and compare them with the simulated netlist (8 injected faults must be rejected)
	cd scripts && python3 gen_v2_xschem.py && python3 check_v2_xschem.py

ctl: pdk                                ## decoder and level shifters: truth table of all 15 patterns at 3 conditions (drop 'quick' for the full 53 conditions)
	cd v2/sim && python3 ctlsim.py quick

verify-corners: pdk                     ## spec table vs the full amplifier with real controls, 9 corners -> results/verify_corners.txt
	cd v2/sim && python3 verify_corners.py

verify-transient: pdk                   ## code staircase with the real decoder, 3 corners -> results/verify_transient.txt
	cd v2/sim && python3 verify_transient.py

verify-cload: pdk                       ## capacitive load 1 fF to 2.2 nF: peaking, step overshoot, THD, enable settling, 3 corners -> results/verify_cload.txt
	cd v2/sim && python3 verify_cload.py

verify-noise: pdk                      ## noise of the full amplifier: 8 codes x 9 corners, contributions, banks (about 6 minutes) -> results/verify_noise.txt
	cd v2/sim && python3 verify_noise.py

verify-mc: pdk                          ## Monte Carlo of local mismatch (50 samples) -> results/verify_mc.txt
	cd v2/sim && python3 verify_mc.py 50

verify-mc-hot: pdk                      ## Monte Carlo of local mismatch at ss 110 C, 2.97 V / 1.62 V (50 samples, about 4 minutes) -> results/verify_mc_ss_110.txt
	cd v2/sim && python3 verify_mc.py 50 ss 110 2.97 1.62

verify-banks: pdk                       ## schematic sweep of the on-chip coupling banks, 8 codes x 3 banks x 13 corners = 312 runs (about 25 minutes on 2 cores; the saved results are deleted first) -> results/schematic_banks_all_corners.txt
	rm -f results/schematic_banks_0.json results/schematic_banks_1.json
	(python3 layout/common/schem_banks.py 0 & python3 layout/common/schem_banks.py 1 & wait)
	python3 layout/common/schem_banks_report.py

verify-lp: pdk                          ## schematic sweep of the four low-pass settings, 8 codes x 4 settings x 9 corners = 288 runs (about 30 minutes on 2 cores; the saved results are deleted first) -> results/schematic_lp_all_corners.txt
	rm -f results/schematic_lp_0.json results/schematic_lp_1.json
	(python3 layout/common/schem_lp.py 0 & python3 layout/common/schem_lp.py 1 & wait)
	python3 layout/common/schem_lp_report.py

verify-extra: verify-mc-hot verify-banks verify-lp   ## the sweeps added after the first verify (not part of 'make verify'; about 1 hour on 2 cores)

plots:                                  ## (docs/plots) result plots from results/*.json (needs matplotlib)
	python3 scripts/plot_results.py

plots-data: pdk                         ## (results/ac_curves.json) AC curves for the plots, about 1.5 minutes
	cd v2/sim && python3 collect_ac_curves.py

verify-cload-thd: pdk                   ## (results/verify_cload_thd.json) THD at four more load values, 3 corners, about 25 minutes on 2 cores
	cd v2/sim && python3 verify_cload_thd.py

verify-cload-thd-codes: pdk             ## (results/verify_cload_thd_codes.json) THD vs load for codes 1-6, tt, about 45 minutes on 2 cores
	cd v2/sim && python3 verify_cload_thd_codes.py

xsky:                                   ## fetch the pinned xschem Sky130 symbols
	@test -d $(XSKY_DIR)/.git || (mkdir -p $(dir $(XSKY_DIR)) && git clone -q https://github.com/StefanSchippers/xschem_sky130.git $(XSKY_DIR))
	@git -C $(XSKY_DIR) checkout -q $(XSKY_COMMIT)

schematic-netlist: xsky                 ## xschem SPICE netlist of the top cell -> netlist/schematic/chipalooza_v2_amp.spice (for LVS and the layout stage); needs xschem and xvfb-run
	XSCHEM_SKY130=$(XSKY_DIR) xvfb-run -a xschem -n -s -q --no_x --rcfile schematic/xschem/xschemrc schematic/xschem/chipalooza_v2_amp.sch
	sed -i 's#$(CURDIR)/##g' netlist/schematic/chipalooza_v2_amp.spice          # no absolute paths in the committed netlist

xschem-sim: pdk xsky                    ## netlist the testbench with xschem (needs xschem and xvfb-run), simulate it with ngspice, expects 25.04 dB / 0.45 MHz / 1.4 MHz
	cd scripts && XSCHEM_SKY130=$(XSKY_DIR) python3 run_xschem_sim.py

# where tools/setup_open_pdks.sh installed Magic and the Sky130A PDK (about 6 minutes; also needs apt: klayout netgen-lvs)
OPENEDA ?= $(HOME)/openeda

layout-floorplan:                        ## placed and routed top cell (layout/top/v2_top_routed.gds); run after layout-cells
	cd layout/common && python3 floorplan.py && python3 plot_floorplan.py ../../render/img/top_floorplan.png && python3 route_top.py

layout-top:                              ## final top GDS, Magic + KLayout DRC, LVS with fault tests (about 30 s); run after layout-floorplan
	PATH=$(OPENEDA)/magicinst/bin:$$PATH PDK_ROOT=$(OPENEDA)/pdk/share/pdk layout/common/top_build.sh

layout-pex: pdk                          ## parasitic extraction of the top (C, and the routing's wire R as series resistors) and AC simulation next to the schematic -> layout/top/pex/pex_results.txt and pex_tran_results.txt (about 4 minutes + 30 minutes for the transient)
	PATH=$(OPENEDA)/magicinst/bin:$$PATH PDK_ROOT=$(OPENEDA)/pdk/share/pdk layout/common/pex.sh && python3 layout/common/pex_run.py && python3 layout/common/pex_tran.py

layout-pex-noise: pdk                    ## post-layout noise: schematic / layout / layout + extracted C / + wire R, needs layout-pex first (about 1 minute) -> layout/top/pex/pex_noise_results.txt
	python3 layout/common/pex_noise.py

layout-em: pdk                          ## electromigration check of the routed VDD_A and VSS (needs layout-pex first, about 3 minutes) -> layout/top/pex/em_check.txt
	PATH=$(OPENEDA)/magicinst/bin:$$PATH PDK_ROOT=$(OPENEDA)/pdk/share/pdk SKY130PR=$(OPENEDA)/skywater-pdk-libs-sky130_fd_pr python3 layout/common/em_check.py

layout-cells:                           ## all sub-block layouts: generate, Magic DRC, KLayout DRC, Netgen LVS + fault tests (about 30 min on 2 cores); needs tools/setup_open_pdks.sh
	PATH=$(OPENEDA)/magicinst/bin:$$PATH PDK_ROOT=$(OPENEDA)/pdk/share/pdk layout/common/run_all.sh

clean:
	rm -rf layout/*/build $(SIMTMP) scripts/_xrun v2/sim/__pycache__ scripts/__pycache__ testbenches/xschem/simulations
