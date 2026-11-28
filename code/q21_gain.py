"""Q2.1: range-dependent gain and rear-wall detectability.

Model for the round-trip amplitude of a plane reflector at depth y:
   |E(y)| ~ y^-alpha  (2-D spreading + attenuation through the front wall).
The exponent is measured on the 20 wall records from the Q1.3 ranging results,
using the *front-wall* echo amplitude vs known distance, then the gain
   g(tau) = (tau/tau0)^alpha,  tau0 = 2 * y_ref / c
equalises the expected echo level over the whole section in y in [0, 2.5] m.

Detectability metric (per record, on the 2-D migrated image through one row):
   D = peak of the rear-wall band / median of the clutter band in the same
   y-range but away from the walls, both after the same gain.
"""
import numpy as np

C0 = 2.998e8


def gain_fn(alpha, tau0=2.0e-9):
    def g(tau):
        return (np.maximum(tau, tau0) / tau0) ** alpha
    return g


def band_peaks(I, xs, ys, bands, guard=0.12):
    """I: (ny, nx).  Returns per-band peak/median-clutter in the central x-window."""
    nx = len(xs)
    m = (xs > xs.min() + 0.15 * (xs.max() - xs.min())) & (xs < xs.max() - 0.25 * (xs.max() - xs.min()))
    out = []
    for (y0, y1) in bands:
        b = (ys >= y0) & (ys <= y1)
        pk = I[b][:, m].max()
        out.append(pk)
    return np.array(out)
