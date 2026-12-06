#!/usr/bin/env bash
# Build + Magic DRC + Netgen LVS (and fault tests) + KLayout DRC for the listed cells, JOBS in parallel.  usage: layout/common/run_all.sh [cell ...]   (default: all)
# ITERS = router iterations per cell (bigger cells need more; the leaf cells converge at once).
HERE="$(cd "$(dirname "$0")" && pwd)"; cd "$HERE/.."
export PDK=sky130A; : ${PDK_ROOT:=$HOME/openeda/pdk/share/pdk}; export PDK_ROOT; : ${JOBS:=2}
ALL="v2_tg_rin v2_tg_rin2x v2_tg_cc v2_tg_cf v2_inv18 v2_nand2_18 v2_nand3_18 v2_lvlup v2_lvlup_en v2_decoder v2_cf_bank v2_cc_bank v2_cc_sw v2_cc_caps v2_cf_sw v2_cf_caps v2_core_fets v2_rin_sw v2_rin_res v2_rf"
iters() { case $1 in v2_cc_bank) echo 20000;; v2_cc_sw) echo 8000;; v2_cf_sw) echo 6000;; v2_decoder) echo 60000;; v2_core_fets) echo 6000;; v2_cf_bank) echo 8000;; *) echo 4000;; esac; }
cols() { case $1 in v2_cf_caps) echo 3;; *) echo 10;; esac; }       # capacitors per row of the 2-D arrays
one() { c=$1; export ITERS=$(iters $c) COLS=$(cols $c); mkdir -p $c; (cd $c && "$HERE/build.sh" $c > build.log 2>&1; "$HERE/lvs.sh" $c > lvs.log 2>&1; echo "lvs rc=$?" >> lvs.log; "$HERE/drc.sh" $c > klayout.sum 2>&1; { grep -h "DRC_COUNT" build.log | sed "s/DRC_COUNT: *$/DRC_COUNT: 0/;s/^/Magic (flattened) /"; grep -h 'size um' build.log; grep -h "conflicts" build.log | grep -o "conflicts [0-9]* tracks [0-9]* width um [0-9.]*" | head -1; cat klayout.sum; cat lvs.log; cat lvs.out.wcheck; } > summary.txt)
        printf '%-14s %s | %s | %s | %s\n' $c "$(grep -h 'conflicts' $c/build.log | grep -o 'conflicts [0-9]* tracks [0-9]* width um [0-9.]*' | head -1)" "magic $(grep -h DRC_COUNT $c/build.log | sed 's/DRC_COUNT: *//;s/^$/0/')" "$(grep -h ' lvs.out' $c/lvs.log) neg-detected $(grep -c 'negative test .* detected' $c/lvs.log)/$(ls $c/ref | wc -l)" "$(cat $c/klayout.sum)"; }
export -f one iters cols; export HERE
printf '%s\n' ${@:-$ALL} | xargs -P $JOBS -I{} bash -c 'one {}'
