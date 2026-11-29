"""Single sensor (quarter) RC bridge PSD, with and without positive-feedback linearisation.

Re-simulation in Python of the thesis experiment (the original data/script is not saved).

Bridge, normalised to v_exc = 1 and tau = RC = 1, sampled at t = 1:
    no feedback:  v[n] = exp(-1)              - exp(-1 / (1 + a[n]))
    feedback:     v[n] = exp(-1 / (1 - d[n])) - exp(-1 / (1 + a[n])),  d[n] = -K * y[n-1]
The feedback detunes the reference arm's time constant by the previous output, so the
quarter bridge takes the form of a half bridge and the even-order terms cancel.
K = e/2 makes d ~ a in steady state (loop gain 0.5 < 1, stable).
"""
import numpy as np

from site_style import use, save, plain_log_ticks, INK, MUTED

rng = np.random.default_rng(7)

# ---- stimulus: coherent sine, 0..20 % dR/R --------------------------------
FS = 1000.0                       # sample rate [Hz]
N = 2**15                         # 32768 samples -> 0.0305 Hz bins
CYCLES = 17                       # prime number of cycles -> f ~ 0.52 Hz, lands on a bin
f_in = CYCLES * FS / N
A_MAX = 0.20
n = np.arange(N)
a = A_MAX / 2 * (1 + np.sin(2 * np.pi * CYCLES * n / N))

# ---- noise: bridge kT/C + 11b ADC -----------------------------------------
BITS = 11
V_FS = 0.40                       # ADC span (normalised to v_exc), +-0.2 fits both cases
LSB = V_FS / 2**BITS
SIGMA_KTC = 1.3e-4                 # bridge sampling noise (normalised to v_exc)


def adc(v):
    return np.clip(np.round(v / LSB), -2**(BITS - 1), 2**(BITS - 1) - 1) * LSB


def simulate(feedback):
    K = np.e / 2 if feedback else 0.0
    noise = SIGMA_KTC * rng.standard_normal(N)
    y = np.zeros(N)
    prev = 0.0
    for i in range(N):
        d = -K * prev
        v = np.exp(-1 / (1 - d)) - np.exp(-1 / (1 + a[i])) + noise[i]
        y[i] = adc(v)
        prev = y[i]
    return y


def psd_db(y):
    """One-sided periodogram (boxcar, coherent), normalised to the tone = 0 dB."""
    y = y - y.mean()
    X = np.fft.rfft(y)
    p = np.abs(X) ** 2
    p[1:-1] *= 2
    f = np.fft.rfftfreq(N, 1 / FS)
    sig = p[CYCLES]
    sndr = 10 * np.log10(sig / (p[1:].sum() - sig))
    return f[1:], 10 * np.log10(p[1:] / sig), sndr


cases = [("Without feedback", simulate(False)), ("With positive feedback", simulate(True))]

fig, axes = use(aspect=0.9, nrows=2, sharex=True, sharey=True)
for ax, (label, y) in zip(axes, cases):
    f, p, sndr = psd_db(y)
    ax.semilogx(f, p, color=INK, lw=0.6)
    ax.set_title(f"{label}   ", loc="left")
    for h, name in [(2, "2nd"), (3, "3rd")]:
        k = h * CYCLES - 1                      # index into f (DC dropped)
        ax.annotate(name, (f[k], p[k]), xytext=(4, 2), textcoords="offset points",
                    color=MUTED, fontsize="small")
    ax.set_ylabel("PSD [dB]")
    print(f"{label}: SNDR {sndr:.2f} dB")

ax = axes[-1]
ax.set_xlim(f[0], FS / 2)
ax.set_ylim(-140, 10)
ax.set_yticks([-120, -80, -40, 0])
ax.set_xlabel("Frequency [Hz]")
plain_log_ticks(ax.xaxis)
fig.subplots_adjust(hspace=0.35)

print(save(fig, "qrcb-psd"))
