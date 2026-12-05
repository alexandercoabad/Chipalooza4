"""Write one clean reference netlist per leaf cell, layout/<cell>/<cell>_sch.spice, from the xschem-generated netlist/schematic/chipalooza_v2_amp.spice.
The xschem lines carry expr() area/perimeter parameters; here they are dropped and only w, l, nf are kept (the LVS reference).
usage: python3 gen_refs.py cell [cell ...]"""
import os, re, sys, math
MAXW = 8.0   # a device wider than this is written as ceil(W/MAXW) equal parallel instances (single-finger cells; the router cannot strap fingers at 0.4 um pitch)
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
NET = os.path.join(ROOT, '..', 'netlist', 'schematic', 'chipalooza_v2_amp.spice')
def subckts():
    txt = open(NET).read().replace('\n+', ' ')
    out = {}
    for m in re.finditer(r'^\.subckt (\S+)(.*?)^\.ends', txt, re.M | re.S):
        out[m.group(1)] = m.group(2)
    return out
def write(cell, body):
    lines = body.strip().split('\n'); hdr = lines[0].split()
    res = [f'* {cell}: reference netlist for LVS, generated from netlist/schematic/chipalooza_v2_amp.spice by layout/common/gen_refs.py (do not edit); wide devices are split into equal parallel instances of w <= 8 um', f'.subckt {cell} ' + ' '.join(hdr)]
    for ln in lines[1:]:
        t = ln.split()
        if not t or t[0].startswith(('*', '.')): continue
        g = lambda k: re.search(r'\b' + k + r'=(\S+)', ln, re.I)
        w = float(g("w").group(1)); k = max(1, math.ceil(w / MAXW - 1e-9)); nm = t[0][1:] if t[0][0] == "X" else t[0]
        for i in range(k):
            res.append(f'X{nm}_{i} {t[1]} {t[2]} {t[3]} {t[4]} {t[5]} w={round(w / k, 4)} l={float(g("l").group(1))} nf=1' if k > 1 else f'X{nm} {t[1]} {t[2]} {t[3]} {t[4]} {t[5]} w={w} l={float(g("l").group(1))} nf=1')
    res.append('.ends')
    d = os.path.join(ROOT, cell); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, f'{cell}_sch.spice'), 'w').write('\n'.join(res) + '\n')
    return len(res) - 3
if __name__ == '__main__':
    S = subckts()
    for c in sys.argv[1:]: print(c, write(c, S[c]), 'devices')
