"""Pre-Charge RC Bridge plots from the thesis data (time-stepping MATLAB model).

    prech-sine.svg      bridge output for a sinusoidal input        (thesis PRECH_SINE)
    prech-settling.svg  settling curve vs sample time               (thesis PRECH_DIFF)
    prech-fom.svg       noise / signal / energy / FoM vs RCB, DSRCB (thesis Improvement)

Data in plots/data/ was copied from the thesis folder:
    prech_sine.csv      <- sine.txt   (first 3 s)
    prech_settling.csv  <- diff2.txt
    prech_vs_rcb.csv    <- ss_tbl.csv
    prech_vs_dsrcb.csv  <- ds_tbl.txt
Columns 1..5 of the sine/settling data are 100, 80, 60, 40, 20 % charge loss,
i.e. feedback gain g = 0, 0.2, 0.4, 0.6, 0.8.
"""
from pathlib import Path

import numpy as np
from matplotlib.colors import LinearSegmentedColormap

from site_style import use, save, INK, ACCENT, NAVY, MUTED, RULE

DATA = Path(__file__).resolve().parent / "data"
GAINS = [0, 0.2, 0.4, 0.6, 0.8]
ramp = LinearSegmentedColormap.from_list("gain", ["#a9d6e5", ACCENT, NAVY])
COLORS = [ramp(i / (len(GAINS) - 1)) for i in range(len(GAINS))]


def load(name):
    return np.loadtxt(DATA / name, delimiter=",", skiprows=1 if name.startswith("prech_vs") else 0)


def gain_legend(fig, ax):
    handles = ax.get_lines()[:len(GAINS)]
    leg = fig.legend(handles, [f"{g:g}" for g in GAINS], ncol=len(GAINS), loc="lower left",
                     bbox_to_anchor=(ax.get_position().x0, ax.get_position().y1 + 0.02),
                     title="Feedback gain, g", columnspacing=1.2, handlelength=1.4)
    leg._legend_box.align = "left"


# ---- 1. sinusoidal input -----------------------------------------------------
d = load("prech_sine.csv")[1:]          # first row is the all-zero start-up sample
t, v = d[:, 0], d[:, 1:] * 1e3
fig, ax = use(aspect=0.55)
for k, c in enumerate(COLORS):
    ax.plot(t, v[:, k], color=c)
ax.set_xlim(0, 3)
ax.set_ylim(0, 10)
ax.set_yticks([0, 2, 4, 6, 8, 10])
ax.set_xlabel("Time [s]")
ax.set_ylabel("Differential voltage [mV]")
gain_legend(fig, ax)
print(save(fig, "prech-sine"))

# ---- 2. settling vs sample time, optimum marked -------------------------------
d = load("prech_settling.csv")
x, v = d[:, 0], d[:, 1:] * 1e3
fig, ax = use(aspect=0.55)
for k, c in enumerate(COLORS):
    ax.plot(x, v[:, k], color=c)
for k, c in enumerate(COLORS):
    i = np.argmax(v[:, k])
    ax.plot(x[i], v[i, k], "o", ms=4, color=c, mec="white", mew=0.8, zorder=3)
ax.set_xlim(0, 3)
ax.set_ylim(0, 10)
ax.set_yticks([0, 2, 4, 6, 8, 10])
ax.set_xlabel("Sample time, t/RC")
ax.set_ylabel("Differential voltage [mV]")
gain_legend(fig, ax)
print(save(fig, "prech-settling"))

# ---- 3. ratios vs RCB and DS-RCB ----------------------------------------------
rcb, ds = load("prech_vs_rcb.csv"), load("prech_vs_dsrcb.csv")
# columns: G, energy ratio, noise ratio, signal ratio, FoM ratio
panels = [(2, "Noise,  $n^2_{ref}\\,/\\,n^2_{pre}$"),
          (3, "Signal,  $S_{pre}\\,/\\,S_{ref}$"),
          (1, "Energy,  $E_{ref}\\,/\\,E_{pre}$"),
          (4, "FoM,  $FoM_{ref}\\,/\\,FoM_{pre}$")]
fig, axes = use(aspect=0.85, nrows=2, ncols=2, sharex=True)
for ax, (col, title) in zip(axes.flat, panels):
    ax.axhline(1, color=MUTED, lw=0.8, zorder=1)
    ax.plot(rcb[:, 0], rcb[:, col], color=INK, label="vs RCB")
    ax.plot(ds[:, 0], ds[:, col], color=ACCENT, label="vs DS-RCB")
    ax.set_title(title, loc="left", fontsize="small", pad=8)
    ax.set_xlim(0, 0.9)
    ax.set_xticks([0, 0.3, 0.6, 0.9])
for ax in axes[1]:
    ax.set_xlabel("Feedback gain, g")
axes[0, 0].legend(loc="upper right", fontsize="small")
fig.subplots_adjust(hspace=0.45, wspace=0.3)
print(save(fig, "prech-fom"))
