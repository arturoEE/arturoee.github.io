"""Pre-Charge RC Bridge concept schematic, redrawn in the site style.

Coordinates are in arbitrary units with y pointing down (like the original drawing).
The feedback path (G/A placing charge on the capacitors) is drawn in the accent colour.
"""
import numpy as np
from matplotlib.patches import FancyArrowPatch, Polygon, Circle

from site_style import use, save, INK, ACCENT, RED

LW = 1.3          # wire weight
fig, ax = use(aspect=0.50)
ax.set_xlim(0.2, 15.3)
ax.set_ylim(7.45, -0.15)
ax.set_aspect("equal")
ax.axis("off")


def wire(*pts, color=INK, lw=LW):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw, solid_capstyle="butt", solid_joinstyle="miter")


def dot(x, y):
    ax.add_patch(Circle((x, y), 0.08, color=INK, zorder=5))


def resistor(x0, x1, y, arrow=+1):
    """Zig-zag between x0 and x1 at height y with a variable-resistor arrow.
    arrow=+1 points down-right (increasing), -1 points up-right (decreasing), 0 none."""
    lead = 0.18
    n = 4
    xs = np.linspace(x0 + lead, x1 - lead, 2 * n + 1)
    ys = [y] + [y + (0.22 if i % 2 else -0.22) for i in range(1, 2 * n)] + [y]
    wire((x0, y), *zip(xs, ys), (x1, y))
    if arrow:
        ax.add_patch(FancyArrowPatch((x0 + 0.05, y - 0.45 * arrow), (x1 - 0.05, y + 0.45 * arrow),
                                     arrowstyle="-|>", mutation_scale=8, lw=LW * 0.8, color=INK))


def cap_to_ground(x, y, plate_color):
    """Capacitor hanging from node (x, y), then down to ground."""
    w = 0.32
    wire((x, y), (x, y + 0.55))
    wire((x - w, y + 0.55), (x + w, y + 0.55), color=plate_color, lw=LW * 2.2)
    wire((x - w, y + 0.8), (x + w, y + 0.8), lw=LW * 2.2)
    wire((x, y + 0.8), (x, y + 1.35))
    for i, half in enumerate((w, w * 0.62, w * 0.3)):
        yy = y + 1.35 + i * 0.17
        wire((x - half, yy), (x + half, yy))


def amp(tip, back_x, y0, y1, label, label_x):
    ym = (y0 + y1) / 2
    ax.add_patch(Polygon([(back_x, y0), (back_x, y1), (tip, ym)], closed=True,
                         fill=False, ec=INK, lw=LW, joinstyle="miter"))
    ax.text(label_x, ym, label, ha="center", va="center", fontsize="large")


# ---- supply + charge switch ------------------------------------------------
xs = 1.6
wire((xs - 0.35, 0.05), (xs + 0.35, 0.05))           # supply rail
wire((xs, 0.05), (xs, 0.75))
for yy in (0.85, 1.45):
    ax.add_patch(Circle((xs, yy), 0.1, fill=False, ec=INK, lw=LW))
wire((xs - 0.06, 1.36), (xs - 0.42, 0.92))            # open switch blade
ax.text(xs - 0.65, 1.2, "Charge", ha="right", va="center", fontsize="small")
wire((xs, 1.55), (xs, 3.1), (2.3, 3.1))
dot(2.3, 3.1)

# ---- two bridge arms --------------------------------------------------------
y_top, y_bot = 1.3, 4.3
x_node = 4.4
wire((2.3, 3.1), (2.3, y_top), (2.6, y_top))
wire((2.3, 3.1), (2.3, y_bot), (2.6, y_bot))
resistor(2.6, 3.9, y_top, arrow=+1)
resistor(2.6, 3.9, y_bot, arrow=-1)
wire((3.9, y_top), (x_node, y_top))
wire((3.9, y_bot), (x_node, y_bot))
dot(x_node, y_top)
dot(x_node, y_bot)
cap_to_ground(x_node, y_top, RED)       # resistance increasing (arrow down)
cap_to_ground(x_node, y_bot, ACCENT)

# ---- amplifier A and ADC (centred between the two arms) --------------------
AMP_LEN, AMP_H = 2.5, 2.4                      # A and G/A share one size
amp_back, amp_tip = 8.0, 8.0 + AMP_LEN
a_ym = (y_top + y_bot) / 2
a_in_p, a_in_n = a_ym - 0.6, a_ym + 0.6
x_in = 7.4
wire((x_node, y_top), (x_in, y_top), (x_in, a_in_p), (amp_back, a_in_p))
wire((x_node, y_bot), (x_in, y_bot), (x_in, a_in_n), (amp_back, a_in_n))
amp(amp_tip, amp_back, a_ym - AMP_H / 2, a_ym + AMP_H / 2, "A", amp_back + 0.85)

adc_l, adc_r = amp_tip + 0.6, amp_tip + 3.8
adc_y0, adc_y1 = a_ym - 1.15, a_ym + 1.15
ax.add_patch(Polygon([(adc_l + 0.55, adc_y0), (adc_r, adc_y0), (adc_r, adc_y1),
                      (adc_l + 0.55, adc_y1), (adc_l, a_ym)],
                     closed=True, fill=False, ec=INK, lw=LW, joinstyle="miter"))
ax.text((adc_l + adc_r) / 2 + 0.3, a_ym, "ADC", ha="center", va="center", fontsize="large")
wire((amp_tip, a_ym), (adc_l, a_ym))

# ---- feedback: ADC -> G/A -> place charge on the caps ----------------------
x_fb = adc_r + 0.7
ga_ym = a_ym + 3.2
wire((adc_r, a_ym), (x_fb, a_ym), (x_fb, ga_ym), (amp_tip, ga_ym))
amp(amp_back, amp_tip, ga_ym - AMP_H / 2, ga_ym + AMP_H / 2, "G/A", amp_tip - 0.8)



def routed_arrow(*pts, color):
    """Polyline of straight segments; the last segment carries the arrowhead."""
    wire(*pts[:-1], color=color)
    ax.add_patch(FancyArrowPatch(pts[-2], pts[-1], arrowstyle="-|>", mutation_scale=11,
                                 lw=LW, color=color, shrinkA=0, shrinkB=0,
                                 capstyle="butt", joinstyle="miter"))


# G/A output -> junction, then one branch per capacitor
x_split = 6.6
y_plate_top, y_plate_bot = y_top + 0.55, y_bot + 0.55
x_head = x_node + 0.45
wire((amp_back, ga_ym), (x_split, ga_ym))
dot(x_split, ga_ym)
routed_arrow((x_split, ga_ym), (x_split, y_plate_top), (x_head, y_plate_top), color=RED)
routed_arrow((x_split, ga_ym), (5.5, ga_ym), (5.5, y_plate_bot), (x_head, y_plate_bot), color=ACCENT)
ax.text(amp_back - 0.25, ga_ym + 0.6, "Place charge on caps", fontsize="small",
        ha="right", va="center")

print(save(fig, "precharge-concept"))
