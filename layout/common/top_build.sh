#!/usr/bin/env bash
# Top cell checks.  usage: layout/common/top_build.sh   (run route_top.py first: it writes layout/top/build/chipalooza_v2_amp.mag and routes.json)
#  1. Magic DRC of the flattened top (drc(full))   2. GDS written by Magic   3. KLayout sky130A_mr.drc of that GDS
#  4. LVS: hierarchical Magic extraction (the MiM capacitors are only connected correctly this way), Netgen against layout/chipalooza_v2_amp/chipalooza_v2_amp_sch.spice, plus wcheck.py
#  5. negative tests: fault-injected reference netlists (make_neg.py) and layout faults (top_fault.py); every one must make LVS fail
# The block .mag files refer to PDK-cell children in layout/<block>/build/ (not in the repository): build the blocks first (run_all.sh).
set -e; HERE="$(cd "$(dirname "$0")" && pwd)"; L="$HERE/.."; T="$L/top"; D=chipalooza_v2_amp; : ${PDK_ROOT:=$HOME/openeda/pdk/share/pdk}; export PDK_ROOT PDK=sky130A
MAGIC="magic -dnull -noconsole -rcfile $PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc"; NG=$PDK_ROOT/sky130A/libs.tech/netgen/sky130A_setup.tcl
BLOCKS="v2_decoder v2_lvlup v2_lvlup_en v2_core_fets v2_rf v2_rin_sw v2_rin_res v2_cc_sw v2_cc_caps v2_cf_sw v2_cf_caps"
W=$T/work; rm -rf $W; mkdir -p $W; cp "$T/build/$D.mag" $W/good.mag; cp $W/good.mag $W/$D.mag
norm() { grep -v "^timestamp\|^port [0-9]* " "$1"; }
for b in $BLOCKS; do cp $L/$b/$b.mag $W/; for f in $L/$b/build/sky130_*.mag; do
  n=$(basename $f); if [ -e $W/$n ] && ! diff -q <(norm $f) <(norm $W/$n) > /dev/null; then echo "child $n differs between blocks"; exit 3; fi; cp $f $W/; done; done
python3 -I "$HERE/gen_refs.py" $D > /dev/null; REF=$L/$D/${D}_sch.spice; python3 -I "$HERE/make_neg.py" $D
cat > $W/drc.tcl <<'T'
load chipalooza_v2_amp
select top cell
flatten -nolabels chipalooza_v2_flat
load chipalooza_v2_flat
select top cell
drc euclidean on
drc style drc(full)
drc check
drc catchup
puts "DRC_COUNT: [drc listall count]"
foreach {rule boxes} [drc listall why] { puts "RULE: $rule  ([llength $boxes] boxes)" }
quit -noprompt
T
cat > $W/gds.tcl <<'T'
load chipalooza_v2_amp
select top cell
gds write chipalooza_v2_amp.gds
quit -noprompt
T
cat > $W/ext.tcl <<'T'
load chipalooza_v2_amp
select top cell
extract no all
extract do local
extract all
ext2spice lvs
ext2spice -o chipalooza_v2_amp_ext.spice chipalooza_v2_amp
quit -noprompt
T
cd $W
$MAGIC drc.tcl < /dev/null > drc.log 2>&1; grep -h "DRC_COUNT\|RULE" drc.log | sed 's/^/magic flat DRC: /'
$MAGIC gds.tcl < /dev/null > gds.log 2>&1
klayout -b -r $PDK_ROOT/sky130A/libs.tech/klayout/drc/sky130A_mr.drc -rd input=$D.gds -rd topcell=$D -rd report=klayout_$D.lyrdb -rd feol=true -rd beol=true -rd offgrid=true -rd thr=4 > klayout.log 2>&1
echo "KLayout sky130A_mr.drc of the Magic-written GDS: $(grep -c '<item>' klayout_$D.lyrdb) items"
cat > ant.tcl <<'T'
load chipalooza_v2_amp
select top cell
flatten -nolabels chipalooza_v2_flat
load chipalooza_v2_flat
select top cell
extract all
antennacheck
quit -noprompt
T
$MAGIC ant.tcl < /dev/null > ant.log 2>&1; echo "Magic antennacheck (flat top): $(grep -ci 'violation' ant.log) violation lines, $(grep -o '[0-9]* gates analyzed' ant.log)" | tee ant.txt
cp $D.gds klayout_$D.lyrdb $T/
lvs() {   # $1 = tag, $2 = reference netlist
  $MAGIC ext.tcl < /dev/null > ext_$1.log 2>&1; cp ${D}_ext.spice ext_$1.spice
  netgen-lvs -batch lvs "ext_$1.spice $D" "$2 $D" $NG lvs_$1.out > /dev/null 2>&1; [ -s lvs_$1.out ] || { echo "NETGEN DID NOT RUN"; exit 2; }
  if grep -qiE "mismatch|property error|do not match|Netlists do not|no matching" lvs_$1.out || ! grep -q "Circuits match uniquely" lvs_$1.out; then return 1; fi
  python3 -I "$HERE/wcheck.py" ext_$1.spice $2 $D > lvs_$1.out.wcheck || return 1; return 0; }
rc=0; rm -f lvs.log
if lvs good $REF; then echo "$D lvs.out: MATCH ($(cat lvs_good.out.wcheck))" | tee -a lvs.log; else echo "$D lvs.out: FAIL" | tee -a lvs.log; rc=1; fi
for f in $L/$D/ref/neg_*.spice; do n=$(basename $f .spice); n=${n#neg_}
  if lvs $n $f; then echo "negative test (netlist) $n NOT detected" | tee -a lvs.log; rc=1; else echo "negative test (netlist) $n detected" | tee -a lvs.log; fi; done
for ft in open:in open:out open:vdda open:xcc_cm2 open:xcf_fm3 short:in:out short:vdda:vss short:vdda:vddd short:gain[0]:gain[1] short:cext:tp_bias; do
  python3 -I "$HERE/top_fault.py" good.mag $T/build/routes.json "$ft" $D.mag; n=${ft//[:\[\]]/_}
  if lvs $n $REF; then echo "negative test (layout) $ft NOT detected" | tee -a lvs.log; rc=1; else echo "negative test (layout) $ft detected" | tee -a lvs.log; fi; done
# Magic cannot LVS the MiM capacitors from a GDS (it reads the via3 cuts inside capm as plain vias, not as the mimcap contact), so the final GDS gets an independent KLayout
# connectivity check instead: capm - via3 - metal4 - via4 - metal5; the 64 plates must form 4 top-plate nets (cc: cm1..cm3, cf: common top)
echo "GDS connectivity (KLayout): $(python3 -I "$HERE/gds_conn.py" $D.gds)" | tee -a lvs.log
cp good.mag $D.mag; $MAGIC ext.tcl < /dev/null > ext.log 2>&1
cp ${D}_ext.spice $L/$D/${D}_ext.spice; cp lvs_good.out $L/$D/lvs.out; cp lvs_good.out.wcheck $L/$D/lvs.out.wcheck; cp lvs.log $L/$D/lvs.log; cp drc.log $T/magic_drc.log; cp ant.txt $T/magic_antenna.txt
exit $rc
