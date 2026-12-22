"""Build STEP files of the demo parts from nTop notebook parameters, with CadQuery (OpenCascade kernel).

Called from a Run Command block in each notebook (Manual Run Mode), or by hand:

    python make_cad.py heatsink board_csv=<csv> base_bottom_z=7.5 base_t=8 \
        fin_count=19 fin_t=1.5 fin_h=20 board_l=120 board_w=90 ped_margin=1 tim_t=0.5 \
        hole_d=3.4 hole_x=55.96 hole_y=39

    python make_cad.py bracket width=100 depth=70 plate_t=4 flange_h=60 flange_t=4 \
        fillet_r=4 seat_h=14 standoff_od=9 tap_d=2.5 standoff_pitch_x=40 standoff_y1=28 standoff_y2=56 \
        mount_d=6.5 mount_pitch_x=80 mount_y1=40 mount_y2=62 flange_hole_d=5 flange_hole_pitch_x=60 \
        flange_hole_h=48 gusset_leg=29 gusset_t=3 gusset_inset=2 clip_fillet_r=2 clip_w=18 clip_reach=10 \n        clip_t=5 hook_t=3 hook_h=10 clip_step=1 density=2.67

The STEP file is written next to this script (Machined Heat Sink.step / Consolidated Bracket.step) unless
out=<path> is given. All lengths in mm, density in g/cm3. Prints the solid's volume and mass so the Run Command output can be read in nTop.
The geometry follows the notebook's construction step for step; nTop's smooth (rounded) blends become
constant-radius fillets here, so expect a small volume difference.
"""
import csv
import os
import sys

import cadquery as cq


def args():
    kind = sys.argv[1]
    kv = dict(a.split("=", 1) for a in sys.argv[2:])
    return kind, kv


def num(kv, k, default=None):
    return float(kv[k] if k in kv or default is None else default)


def box(x0, x1, y0, y1, z0, z1):
    return cq.Workplane("XY").box(x1 - x0, y1 - y0, z1 - z0, centered=False).translate((x0, y0, z0))


def cyl_z(x, y, z0, z1, r):
    return cq.Workplane("XY").workplane(offset=z0).center(x, y).circle(r).extrude(z1 - z0)


def cyl_y(x, z, y0, y1, r):
    return cq.Workplane("XZ").workplane(offset=-y0).center(x, z).circle(r).extrude(-(y1 - y0))


def fillet_concave(wp, radius_of, where=lambda e: True):
    """Fillet every concave (inside-corner) edge of the solid that passes `where`, at radius_of(edge)."""
    from OCP.BRepFilletAPI import BRepFilletAPI_MakeFillet
    from OCP.ChFi3d import ChFi3d
    from OCP.ChFiDS import ChFiDS_TypeOfConcavity
    from OCP.TopAbs import TopAbs_EDGE, TopAbs_FACE
    from OCP.TopExp import TopExp
    from OCP.TopTools import TopTools_IndexedDataMapOfShapeListOfShape
    from OCP.TopoDS import TopoDS

    solid = wp.val()
    emap = TopTools_IndexedDataMapOfShapeListOfShape()
    TopExp.MapShapesAndAncestors_s(solid.wrapped, TopAbs_EDGE, TopAbs_FACE, emap)
    picked = []
    for i in range(1, emap.Extent() + 1):
        e = TopoDS.Edge_s(emap.FindKey(i))
        faces = list(emap.FindFromIndex(i))
        if len(faces) != 2:
            continue
        kind = ChFi3d.DefineConnectType_s(e, TopoDS.Face_s(faces[0]), TopoDS.Face_s(faces[1]), 1e-6, True)
        edge = cq.Edge(e)
        if kind == ChFiDS_TypeOfConcavity.ChFiDS_Concave and where(edge):
            picked.append((radius_of(edge), e))

    def build(edges):
        mk = BRepFilletAPI_MakeFillet(solid.wrapped)
        for r, e in edges:
            mk.Add(r, e)
        mk.Build()
        return mk.Shape() if mk.IsDone() else None

    shape = build(picked)
    if shape is None:                      # some edge can't take the radius: keep every edge that can
        kept = []
        for item in picked:
            if build(kept + [item]) is not None:
                kept.append(item)
        print(f"note: filleted {len(kept)} of {len(picked)} inside edges; the rest are too short for the radius")
        shape = build(kept) if kept else solid.wrapped
    return cq.Workplane("XY").add(cq.Shape.cast(shape))


# ---------------------------------------------------------------- machined heat sink
def heatsink(kv):
    L, W = num(kv, "board_l"), num(kv, "board_w")
    zb, tb = num(kv, "base_bottom_z"), num(kv, "base_t")
    n, t, h = int(round(num(kv, "fin_count"))), num(kv, "fin_t"), num(kv, "fin_h")
    m, tim = num(kv, "ped_margin"), num(kv, "tim_t")
    hd, hx, hy = num(kv, "hole_d"), num(kv, "hole_x"), num(kv, "hole_y")

    part = box(-L / 2, L / 2, -W / 2, W / 2, zb, zb + tb)                      # base, trimmed to the board
    root = zb + tb
    pitch = (L - t) / (n - 1)
    x0 = (t - L) / 2
    for i in range(n):                                                        # plate fins, full board width
        xc = x0 + i * pitch
        part = part.union(box(xc - t / 2, xc + t / 2, -W / 2, W / 2, root - 0.5, root + h))
    with open(kv["board_csv"], newline="", encoding="utf-8-sig") as f:        # one pedestal per chip
        for r in list(csv.DictReader(f))[1:]:                                 # the first row is the PCB itself
            cx, cy = float(r["X (mm)"]), float(r["Y (mm)"])
            cl, cw, ch = float(r["Length (mm)"]), float(r["Width (mm)"]), float(r["Height (mm)"])
            part = part.union(box(cx - cl / 2 - m, cx + cl / 2 + m, cy - cw / 2 - m, cy + cw / 2 + m,
                                  tim + ch, zb + 0.5))
    for sx in (-1, 1):                                                        # four mounting holes
        for sy in (-1, 1):
            part = part.cut(cyl_z(sx * hx, sy * hy, zb - 1, root + 1, hd / 2))
    return part, float(kv.get("density", 2.7))


# ---------------------------------------------------------------- consolidated bracket
def bracket(kv):
    Wd, D = num(kv, "width"), num(kv, "depth")
    tp, hf, tf = num(kv, "plate_t"), num(kv, "flange_h"), num(kv, "flange_t")
    rf, seat = num(kv, "fillet_r"), num(kv, "seat_h")
    so_r, tap_r = num(kv, "standoff_od") / 2, num(kv, "tap_d") / 2
    sx, sy1, sy2 = num(kv, "standoff_pitch_x") / 2, num(kv, "standoff_y1"), num(kv, "standoff_y2")
    mr, mx, my1, my2 = num(kv, "mount_d") / 2, num(kv, "mount_pitch_x") / 2, num(kv, "mount_y1"), num(kv, "mount_y2")
    fr, fx, fz = num(kv, "flange_hole_d") / 2, num(kv, "flange_hole_pitch_x") / 2, num(kv, "flange_hole_h")
    leg, tg = num(kv, "gusset_leg"), num(kv, "gusset_t")
    inset = num(kv, "gusset_inset", 2)
    rc = num(kv, "clip_fillet_r")
    cw, reach, ct = num(kv, "clip_w", 18), num(kv, "clip_reach", 10), num(kv, "clip_t", 5)
    ht, hh, step = num(kv, "hook_t", 3), num(kv, "hook_h", 10), num(kv, "clip_step", 1)

    body = box(-Wd / 2, Wd / 2, 0, D, 0, tp).union(box(-Wd / 2, Wd / 2, 0, tf, 0, hf))   # plate + flange

    gx = Wd / 2 - inset - tg / 2
    tri = (cq.Workplane("YZ").workplane(offset=gx - tg / 2)
           .polyline([(tf - 1, tp - 1), (tf + leg, tp - 1), (tf + leg, tp), (tf, tp + leg), (tf - 1, tp + leg)]).close()
           .extrude(tg))
    for s in (-1, 1):                                                         # gussets, mirrored
        body = body.union(tri.mirror("YZ") if s < 0 else tri)
    for s in (-1, 1):                                                         # standoffs, mirrored
        for y in (sy1, sy2):
            body = body.union(cyl_z(s * sx, y, tp - 1, seat, so_r))

    # nTop's rounded union blends every inside corner at Fillet Radius. The gussets' outer faces sit
    # 2 mm from the plate edge, where nTop trims the blend with the outline envelope; here they get the
    # largest fillet that stays on the part.
    edge_gap = Wd / 2 - (gx + tg / 2)
    body = fillet_concave(body, lambda e: min(rf, edge_gap - 0.1)
                          if abs(abs(e.Center().x) - (gx + tg / 2)) < 1e-3 else rf)

    # As in the notebook: the arm's top face sits one clip thickness below the top of the flange, and the
    # hook hangs down from the arm's end, Hook Height below the arm. The hook sits one clip step in from
    # the arm's sides, past its end and below its top, so no two faces meet flush.
    top = hf - ct
    clip = box(-cw / 2, cw / 2, -reach, step, top - ct, top).union(
        box(-(cw - step) / 2, (cw - step) / 2, -(reach + step), -(reach + step) + ht, top - ct - hh, top - step))
    body = body.union(clip)
    body = fillet_concave(body, lambda e: rc,
                          where=lambda e: e.Center().y < step and top - ct - hh - 1 < e.Center().z < top + 1)

    for s in (-1, 1):                                                         # holes
        for y in (my1, my2):
            body = body.cut(cyl_z(s * mx, y, -1, tp + 1, mr))
        body = body.cut(cyl_y(s * fx, fz, -1, tf + 1, fr))
        for y in (sy1, sy2):
            body = body.cut(cyl_z(s * sx, y, 1, seat + 1, tap_r))
    return body, float(kv.get("density", 2.67))


OUT_NAMES = {"heatsink": "Machined Heat Sink.step", "bracket": "Consolidated Bracket.step"}


def main():
    kind, kv = args()
    out = kv.get("out") or os.path.join(os.path.dirname(os.path.abspath(__file__)), OUT_NAMES[kind])
    part, rho = {"heatsink": heatsink, "bracket": bracket}[kind](kv)
    solid = part.val()
    v = solid.Volume()
    cq.exporters.export(part, out)
    print(f"{kind}: wrote {out}")
    print(f"valid={solid.isValid()} solids={len(part.solids().vals())} faces={len(part.faces().vals())}")
    print(f"volume_mm3={v:.1f} mass_g={v * rho / 1000:.1f}")


if __name__ == "__main__":
    main()
