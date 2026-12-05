# KLayout batch script: render <cell>.gds to a PNG with the Sky130A layer colours, image aspect = cell aspect.
# usage: klayout -b -r render.py -rd gds=<cell>.gds -rd out=<cell>.png -rd lyp=<sky130A.lyp>
import pya
lv = pya.LayoutView(); lv.load_layout(gds, True); lv.load_layer_props(lyp); lv.max_hier(); lv.set_config("background-color", "#ffffff"); lv.set_config("grid-visible", "false")      # white background, no grid: as in the dsm_adc renders
bb = lv.active_cellview().layout().top_cell().dbbox(); m = 0.03 * max(bb.width(), bb.height())
lv.zoom_box(pya.DBox(bb.left - m, bb.bottom - m, bb.right + m, bb.top + m))
ar = (bb.width() + 2 * m) / (bb.height() + 2 * m); S = 6000 if ar > 6 else 2400; W, H = (S, max(300, int(S / ar))) if ar >= 1 else (max(300, int(S * ar)), S)
lv.save_image(out, W, H)
