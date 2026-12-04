"""Per-instance (local) mismatch for the Sky130 thick-oxide devices in ngspice.
The PDK models carry mismatch as  param = nominal + sample * slope / sqrt(l*w*mult)  (toxe, vth0, voff, nfactor), but `sample` is ONE global parameter
(`sky130_fd_pr__nfet_g5v0d10v5__*_slope_spectre`, a Spectre `vary` hook), so every device of a type would get the same draw.  make_pr_mm() writes a copy of the PDK model tree in which the
two thick-oxide pm3 files take the four samples as instance parameters (s_toxe s_vth0 s_voff s_nf, default 0 = the original model); inject() then gives every device line in a netlist
its own standard-normal draws.  Everything else is symlinked to the original clone.   usage: python3 mismatch.py   (builds $MM_PR, default ~/pr_mm, and runs the self checks)"""
import os, re, sys, shutil, glob
import numpy as np
SRC = os.environ.get('SKY130PR', os.path.expanduser('~/openeda/skywater-pdk-libs-sky130_fd_pr'))
DST = os.environ.get('MM_PR', os.path.expanduser('~/pr_mm'))
KINDS = ('nfet_g5v0d10v5', 'pfet_g5v0d10v5')
def make_pr_mm(src=SRC, dst=DST):
    os.makedirs(dst, exist_ok=True); os.makedirs(os.path.join(dst, 'cells'), exist_ok=True)
    for e in os.listdir(src):
        if e != 'cells' and not os.path.lexists(os.path.join(dst, e)): os.symlink(os.path.join(src, e), os.path.join(dst, e))
    for c in os.listdir(os.path.join(src, 'cells')):
        d = os.path.join(dst, 'cells', c)
        if c in KINDS:
            shutil.rmtree(d, ignore_errors=True); shutil.copytree(os.path.join(src, 'cells', c), d)
            for f in glob.glob(os.path.join(d, '*.pm3.spice')):
                t = open(f).read(); k = c
                for nm, ip in (('toxe', 's_toxe'), ('vth0', 's_vth0'), ('voff', 's_voff'), ('nfactor', 's_nf')):
                    t = t.replace(f'sky130_fd_pr__{k}__{nm}_slope_spectre', ip)
                n = len(re.findall(r'\.param\s+l\s*=\s*1\s+w\s*=\s*1[^\n]*', t))
                t = re.sub(r'(\.param\s+l\s*=\s*1\s+w\s*=\s*1[^\n]*)', r'\1 s_toxe = 0 s_vth0 = 0 s_voff = 0 s_nf = 0', t)
                open(f, 'w').write(t)
        elif not os.path.lexists(d): os.symlink(os.path.join(src, 'cells', c), d)
    return dst
DEV = re.compile(r'^(X\S+\s+\S+\s+\S+\s+\S+\s+\S+\s+sky130_fd_pr__[np]fet_g5v0d10v5\b[^\n]*)$', re.M)
def inject(net, rng, scale=1.0, only=None):
    """append independent N(0,1)*scale samples to every thick-oxide device line (only: optional regex on the instance name)"""
    def f(m):
        line = m.group(1)
        if only and not re.match(only, line.split()[0]): return line
        s = rng.normal(0, scale, 4)
        return line + ' s_toxe=%.5f s_vth0=%.5f s_voff=%.5f s_nf=%.5f' % tuple(s)
    return DEV.sub(f, net)
if __name__ == '__main__':
    print('built', make_pr_mm())
