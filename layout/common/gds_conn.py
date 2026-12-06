"""Independent connectivity check on a GDS (no Magic): how many separate nets do the MiM top plates form?  capm (89/44) joins metal4 through via3 cuts inside it, metal4 joins
metal5 through via4.  usage: python3 gds_conn.py <file.gds> [top]   -> prints  top-plate nets: N  (cap plates: M)"""
import sys, klayout.db as db
ly = db.Layout(); ly.read(sys.argv[1]); top = ly.top_cell() if len(sys.argv) < 3 else ly.cell(sys.argv[2]); top.flatten(-1, True)      # flat: shapes of all instances count
l2n = db.LayoutToNetlist(db.RecursiveShapeIterator(ly, top, [])); R = lambda l, d: l2n.make_layer(ly.layer(l, d), f'{l}_{d}')
m3, v3, m4, v4, m5, capm = R(70, 20), R(70, 44), R(71, 20), R(71, 44), R(72, 20), R(89, 44)
l2n.connect(m4); l2n.connect(v3); l2n.connect(capm); l2n.connect(m4, v3); l2n.connect(v3, capm); l2n.connect(m4, v4); l2n.connect(v4, m5); l2n.connect(m5)
l2n.extract_netlist()
caps = db.Region(top.begin_shapes_rec(ly.layer(89, 44))).merged()
n = 0
for net in l2n.netlist().circuit_by_name(top.name).each_net():
    if l2n.shapes_of_net(net, capm, True).count() > 0: n += 1
print('top-plate nets:', n, ' (cap plates: %d)' % caps.count())
