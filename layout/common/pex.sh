#!/usr/bin/env bash
# Parasitic extraction of the final top layout (hierarchical Magic extraction with C to substrate and coupling C, wire resistance not extracted) and AC simulation of it
# next to the schematic: layout/top/pex/pex_results.txt.  usage: layout/common/pex.sh   (needs route_top.py output, the blocks' build/ dirs, SKY130PR = pinned PDK clone, ngspice)
set -e; HERE="$(cd "$(dirname "$0")" && pwd)"; L="$HERE/.."; T="$L/top"; D=chipalooza_v2_amp; : ${PDK_ROOT:=$HOME/openeda/pdk/share/pdk}; export PDK_ROOT PDK=sky130A
MAGIC="magic -dnull -noconsole -rcfile $PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc"
BLOCKS="v2_decoder v2_lvlup v2_lvlup_en v2_core_fets v2_rf v2_rin_sw v2_rin_res v2_cc_sw v2_cc_caps v2_cf_sw v2_cf_caps"
W=$T/pex; rm -rf $W; mkdir -p $W; cp "$T/build/$D.mag" $W/; for b in $BLOCKS; do cp $L/$b/$b.mag $W/; cp $L/$b/build/sky130_*.mag $W/; done
cat > $W/pex.tcl <<'T'
load chipalooza_v2_amp
select top cell
extract no all
extract do local
extract do capacitance
extract do coupling
extract all
ext2spice cthresh 0.05
ext2spice rthresh infinite
ext2spice format ngspice
ext2spice -o chipalooza_v2_amp_pex.spice chipalooza_v2_amp
quit -noprompt
T
cat > $W/ext.tcl <<'T'
load chipalooza_v2_amp
select top cell
extract no all
extract do local
extract all
ext2spice lvs
ext2spice -o chipalooza_v2_amp_nopar.spice chipalooza_v2_amp
quit -noprompt
T
cat > $W/hier.tcl <<'T'
load chipalooza_v2_amp
select top cell
extract no all
extract do local
extract do capacitance
extract do coupling
extract all
ext2spice hierarchy on
ext2spice subcircuit top on
ext2spice cthresh 0.05
ext2spice rthresh infinite
ext2spice format ngspice
ext2spice -o chipalooza_v2_amp_hier.spice chipalooza_v2_amp
quit -noprompt
T
export W; (cd $W && $MAGIC hier.tcl < /dev/null > hier.log 2>&1)
(cd $W && $MAGIC pex.tcl < /dev/null > pex.log 2>&1; $MAGIC ext.tcl < /dev/null > ext.log 2>&1)
python3 -I - <<'P'      # the extraction of the top is a flat list of devices without .subckt line: wrap it as the amplifier subckt (port order of the schematic)
ports = "in cext out tp_bias vdda vddd vss gain[0] gain[1] gain[2] hp[0] hp[1] lp[0] lp[1] en"
import os; os.chdir(os.environ['W'])
body = ''.join(l for l in open('chipalooza_v2_amp_pex.spice') if not l.startswith('.end'))
open('wrapped_pex.spice', 'w').write('.subckt chipalooza_v2_amp ' + ports + '\n' + body + '.ends\n')
P
# wire resistance of the routing (pin_r.json) and the netlist with it: block pins get series resistors (wrapped_pex_wr.spice)
python3 -I $HERE/wire_r.py > /dev/null; python3 -I $HERE/wire_netlist.py
echo "now: SKY130PR=<pdk clone> python3 layout/common/pex_run.py   (about 3 minutes, writes layout/top/pex/pex_results.txt)"
