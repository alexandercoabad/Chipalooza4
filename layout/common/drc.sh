#!/usr/bin/env bash
# Official sky130A KLayout deck (sky130A_mr.drc) on <cell>.gds, same options as the dsm_adc layouts.  usage: layout/common/drc.sh <cell>
C=$1; cd "$(dirname "$0")/../$C"; : ${PDK_ROOT:=$HOME/openeda/pdk/share/pdk}
klayout -b -r $PDK_ROOT/sky130A/libs.tech/klayout/drc/sky130A_mr.drc -rd input=$C.gds -rd topcell=$C -rd report=klayout_$C.lyrdb -rd feol=true -rd beol=true -rd offgrid=true -rd thr=2 > klayout.log 2>&1
echo "$C KLayout items: $(grep -c '<item>' klayout_$C.lyrdb)"
