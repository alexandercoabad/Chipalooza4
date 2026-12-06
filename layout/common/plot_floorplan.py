"""Labelled floorplan diagram (matplotlib) from layout/top/floorplan.json.  usage: python3 plot_floorplan.py [out.png]"""
import json, os, sys
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(os.path.dirname(HERE), 'top')
fp = json.load(open(os.path.join(T, 'floorplan.json'))); W, H = fp['die']
COL = {'v2_decoder': '#d9d9d9', 'v2_lvlup': '#ffd966', 'v2_lvlup_en': '#ffd966', 'v2_core_fets': '#9fc5e8', 'v2_rf': '#ea9999', 'v2_rin_sw': '#b6d7a8', 'v2_rin_res': '#ea9999', 'v2_cf_sw': '#b6d7a8', 'v2_cf_caps': '#b4a7d6', 'v2_cc_sw': '#b6d7a8', 'v2_cc_caps': '#b4a7d6'}
fig, ax = plt.subplots(figsize=(9, 9 * H / W + 0.6)); ax.add_patch(Rectangle((0, 0), W, H, fill=False, ec='black', lw=1.5, ls='--'))
for b in fp['blocks']:
    ax.add_patch(Rectangle((b['x'], b['y']), b['w'], b['h'], fc=COL[b['cell']], ec='black', lw=0.8))
    ax.plot([b['x'], b['x']], [b['y'], b['y'] + b['h']], color='red', lw=2)          # pin edge (left)
    small = b['w'] < 60 or b['h'] < 25
    ax.text(b['x'] + b['w'] / 2, b['y'] + b['h'] / 2, b['inst'][1:] if small else f"{b['inst'][1:]}  ({b['cell']})\n{b['w']:.0f} x {b['h']:.0f} um", ha='center', va='center', fontsize=4.5 if small else 7, rotation=90 if b['h'] > 250 else 0)
ax.set_xlim(-8, W + 8); ax.set_ylim(-8, H + 8); ax.set_aspect('equal'); ax.set_xlabel('um'); ax.set_ylabel('um')
ax.set_title(f'Chipalooza v2 amplifier floorplan: {W:.0f} x {H:.0f} um = {W*H/1e6:.3f} mm2   (red edge = pin side of each block)', fontsize=9)
fig.tight_layout(); fig.savefig(sys.argv[1] if len(sys.argv) > 1 else os.path.join(T, 'floorplan.png'), dpi=200)
