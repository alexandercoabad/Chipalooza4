#!/usr/bin/env bash
# LVS (Netgen, official sky130A setup) of the extracted layout against <cell>_sch.spice, plus fault-injected netlists that must FAIL (make_neg.py).
# Verdict is explicit: property errors, pin mismatches and "do not match" all count as a failure, and wcheck.py must also pass (total W per device group; Netgen
# merges parallel devices and did not flag a width fault on one of them).  usage: layout/common/lvs.sh <cell>   (run build.sh first)
HERE="$(cd "$(dirname "$0")" && pwd)"; C=$1; cd "$HERE/../$C"; : ${PDK_ROOT:=$HOME/openeda/pdk/share/pdk}
S=$PDK_ROOT/sky130A/libs.tech/netgen/sky130A_setup.tcl
run() { netgen-lvs -batch lvs "${C}_ext.spice $C" "$1 $C" $S $2 > /dev/null 2>&1
        if [ ! -s $2 ]; then echo "NETGEN DID NOT RUN ($2 missing)"; exit 2; fi
        if grep -qiE "mismatch|property error|do not match|Netlists do not|no matching" $2 || ! grep -q "Circuits match uniquely" $2; then return 1; fi
        python3 -I "$HERE/wcheck.py" ${C}_ext.spice $1 $C > $2.wcheck || return 1; return 0; }
python3 -I "$HERE/make_neg.py" $C
rc=0
if run ${C}_sch.spice lvs.out; then echo "$C lvs.out: MATCH"; else echo "$C lvs.out: FAIL"; rc=1; fi
for f in ref/neg_*.spice; do n=$(basename $f .spice); n=${n#neg_}
  if run $f lvs_neg_$n.out; then echo "negative test $n NOT detected"; rc=1; else echo "negative test $n detected"; fi
done
exit $rc
