"""Single sensor (quarter) RC bridge intrinsic non-linearity, in LSB of an 11b ADC.

v_out = v_exc * (exp(-t) - exp(-t / (1 + a))), sampled at t = RC (x = 1).
Non-linearity is the deviation from the endpoint line, with v_exc as ADC full scale.
"""
import numpy as np

from site_style import use, save, MUTED

BITS = 11
t = 1.0
a = np.linspace(0, 0.20, 1001)                 # dR/R
v = np.exp(-t) - np.exp(-t / (1 + a))          # normalised to v_exc
endpoint = v[0] + (v[-1] - v[0]) * a / a[-1]
inl_lsb = -(v - endpoint) * 2**BITS            # full scale = v_exc

fig, ax = use(aspect=0.55)
ax.plot(a * 100, inl_lsb)

k = np.argmax(inl_lsb)
ax.plot(a[k] * 100, inl_lsb[k], "o", ms=3.5, color=MUTED, zorder=3)
ax.annotate(f"{inl_lsb[k]:.1f} LSB at {a[k]*100:.0f}%", (a[k] * 100, inl_lsb[k]),
            xytext=(8, 4), textcoords="offset points", fontsize="small", color=MUTED)

ax.set_xlim(0, 20)
ax.set_ylim(0, 4)
ax.set_yticks([0, 1, 2, 3, 4])
ax.set_xticks([0, 5, 10, 15, 20])
ax.set_xlabel("Resistive sensor delta, $\\Delta R/R$ [%]")
ax.set_ylabel("Non-linearity [LSB, 11b]")

print(save(fig, "qrcb-nonlinearity"))
