#!/usr/bin/env bash
# Build one leaf cell (Magic DRC runs on a flattened copy, so PDK-cell internals are judged in context, not as standalone pcells): generate (.mag) -> Magic DRC -> extraction (LVS netlist) -> GDS.  usage: layout/common/build.sh <cell>
set -e; HERE="$(cd "$(dirname "$0")" && pwd)"; C=$1; mkdir -p "$HERE/../$C"; cd "$HERE/../$C"
export PDK=sky130A; : ${PDK_ROOT:=$HOME/openeda/pdk/share/pdk}; export PDK_ROOT
MAGIC="magic -dnull -noconsole -rcfile $PDK_ROOT/sky130A/libs.tech/magic/sky130A.magicrc"
python3 -I "$HERE/gen_refs.py" $C > /dev/null
rm -rf build; mkdir build
case $C in *_res|v2_rf) python3 "$HERE/gen_res.py" $C | tail -3;; *_caps) python3 "$HERE/gen_caps.py" $C | tail -3;; *) python3 "$HERE/gen_block.py" $C | tail -3;; esac
cat > build/drc.tcl <<T
load $C
select top cell
flatten ${C}_flat
load ${C}_flat
select top cell
drc euclidean on
drc style drc(full)
drc check
drc catchup
puts "DRC_COUNT: [drc listall count]"
foreach {rule boxes} [drc listall why] { puts "RULE: \$rule  ([llength \$boxes] boxes)" }
quit -noprompt
T
cat > build/ext.tcl <<T
load $C
select top cell
extract no all
extract do local
extract all
ext2spice lvs
ext2spice -o ${C}_layout.spice $C
quit -noprompt
T
cat > build/gds.tcl <<T
load $C
select top cell
gds write $C.gds
quit -noprompt
T
for s in drc ext gds; do (cd build && timeout 900 $MAGIC $s.tcl < /dev/null > $s.log 2>&1); done
cp build/$C.mag build/$C.gds ./; cp build/${C}_layout.spice ${C}_ext.spice
grep -h "DRC_COUNT\|RULE" build/drc.log || true
