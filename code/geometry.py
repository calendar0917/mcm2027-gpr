"""Array geometry from the problem statement (补充说明 1).

64 Vivaldi antennas, 8 rows x 8 antennas per row (= 16 schematic columns of
3.5 cm, odd rows on odd columns, even rows on even columns, 7 cm pitch inside a
row).  Row heights (row 1..8) 75.5, 68.5, 61.5, 54.5, 47.5, 40.5, 33.5, 26.5 cm.
Transmitter: row 4, schematic column 8 -> 4th antenna of row 4.
"""
import numpy as np

C0 = 2.998e8
ROW_H = np.array([75.5, 68.5, 61.5, 54.5, 47.5, 40.5, 33.5, 26.5]) / 100.0  # m
COL_X = (np.arange(16)) * 0.035          # schematic column x (m)
TX = dict(row=3, ant=3)                  # 0-based: row 4, 4th antenna of that row


def antenna_positions():
    """(64, 2) positions (x_m, z_m) with channel index = 8*row + ant."""
    P = np.zeros((64, 2))
    for row in range(8):
        cols = np.arange(0 if row % 2 == 0 else 1, 16, 2)   # odd rows(0-based even)->odd schematic cols
        for ant in range(8):
            P[row * 8 + ant] = (COL_X[cols[ant]], ROW_H[row])
    return P


def tx_position():
    P = antenna_positions()
    return P[TX['row'] * 8 + TX['ant']]


def direct_delay(P=None, tx=None):
    """Predicted direct-wave propagation delay Tx -> each antenna (s)."""
    P = antenna_positions() if P is None else P
    tx = tx_position() if tx is None else tx
    return np.linalg.norm(P - tx[None, :], axis=1) / C0


def roundtrip_delay(target_xy, P=None, tx=None):
    """Tx -> target -> antenna delay for a point target at (x, z)."""
    P = antenna_positions() if P is None else P
    tx = tx_position() if tx is None else tx
    t = np.asarray(target_xy, float)
    return (np.linalg.norm(t - tx) + np.linalg.norm(P - t[None, :], axis=1)) / C0


if __name__ == '__main__':
    P = antenna_positions()
    d = direct_delay()
    print('tx', tx_position())
    print('positions shape', P.shape)
    print('direct delay ns: min %.3f max %.3f' % (d.min() * 1e9, d.max() * 1e9))
    for r in range(8):
        print('row', r + 1, 'x=[%.3f..%.3f]' % (P[r*8, 0], P[r*8+7, 0]),
              'delay ns', np.round(d[r*8:(r+1)*8] * 1e9, 3))
