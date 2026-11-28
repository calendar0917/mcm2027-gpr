"""附件3 geometry: a 16 x 6 MIMO array scanned along x.

Files: <tag>_<k>.dat, k = 0..7.  k<3 -> imager at row 2 (array index 'r0'),
k>=4 -> imager at row 6 ('r1'); inside a file the 8 columns are antennas
0..7 of that imager.  Thus  (k<3, col), (k>=4, col)  -> a 16 x 6 grid
(x = 16 sub-positions, y = 6 rows 50.5, 56.5, 62.5, 68.5, 74.5, 80.5 cm).
k=3 is checked to be a duplicate (see workbench notes).
"""
import numpy as np

ROWS_Y = np.array([50.5, 56.5, 62.5, 68.5, 74.5, 80.5]) / 100.0   # m
DX = 5e-3                                                         # stage step
K_TO_ROW = {0: 4, 1: 3, 2: 2, 4: 0, 5: 1, 6: 2, 7: 3}             # file k -> array row index 0..5
C0 = 2.998e8


def pairs(k):
    """Yield (sub_pos, row, col_in_file, channel_in_file) for file k."""
    for col in range(8):
        if k < 3:
            yield col, K_TO_ROW[k], col, col
        elif k >= 4:
            yield col, K_TO_ROW[k], col, col


def positions():
    """(n_pairs, 4) -> x_tx, y_tx, x_rx, y_rx for one stage position (index 0..15)."""
    P = []
    for k in range(8):
        for sub, row, col, ch in pairs(k):
            xi = 4 * sub + col
            xt = xi * DX; yt = ROWS_Y[row]
            for row2 in range(6):
                for ch2 in range(8):
                    xr = (4 * sub + ch2) * DX; yr = ROWS_Y[row2]
                    P.append((xt, yt, xr, yr))
    return np.array(P)


if __name__ == '__main__':
    P = positions()
    print('pairs per stage position =', len(P))
    print('x range', P[:, 0].min(), P[:, 0].max(), ' y range', P[:, 1].min(), P[:, 1].max())
