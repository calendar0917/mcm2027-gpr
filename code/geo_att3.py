"""附件3 geometry, rebuilt per the supplemental note (single Tx among 64 antennas).

64 Vivaldi antennas on an 8 x 16 staggered grid, array plane xOz, vertical = z:
  row r (1..8): odd rows on odd schematic columns, even rows on even columns,
                in-row pitch 7 cm, column pitch 3.5 cm,
                z_r = 75.5, 68.5, 61.5, 54.5, 47.5, 40.5, 33.5, 26.5 cm.
  => row r antennas at x = 0,7,...,49 cm (odd r) or 3.5,10.5,...,52.5 cm (even r).
  file _k (k=0..7) = row k+1, its 8 channels = the 8 antennas of that row left to
  right, channel index 8*k+c.
  Tx = "row 4, column 8" = 4th antenna of row 4 -> physical column 8 -> x = 24.5cm,
  z = 54.5cm.  In the *data* this is the dead channel 27 (rms 26.5), as measured.
  With the stage at x_j the Tx moves to (x_j + 0 at its own reference point).

Frame: a stage position j places the whole array at x_j; the problem statement
gives x_j for the metal scene as 5(j-1) cm (j=1..27) and x_j = -20+5(j-1) cm
(j=1..33) for the wall scene.
"""
import numpy as np

C0 = 2.998e8
FS = 4e9
ROW_Z = np.array([75.5, 68.5, 61.5, 54.5, 47.5, 40.5, 33.5, 26.5]) / 100.0
TX_CH = 27
STEP = 0.05
KEEP = np.ones(64, bool); KEEP[TX_CH] = False
NACT = int(KEEP.sum())

# array-local x of every channel (relative to the array's left edge)
LOC_X = np.zeros(64)
for r in range(8):
    cols = np.arange(1 if r % 2 == 0 else 2, 17, 2)     # 1-based schematic columns
    LOC_X[8 * r:8 * r + 8] = (cols - 1) * 0.035
LOC_Z = np.repeat(ROW_Z, 8)


def tx_local():
    """x,z of the Tx in array-local coordinates (row 4, 8th schematic column)."""
    return LOC_X[TX_CH], LOC_Z[TX_CH]


def channel_xy(stage_x):
    """(63,2) x,z of the active receivers for a stage whose left edge is at stage_x."""
    return np.column_stack([LOC_X[KEEP] + stage_x, LOC_Z[KEEP]])


def tx_xy(stage_x):
    return np.array([LOC_X[TX_CH] + stage_x, LOC_Z[TX_CH]])


def stage_x(j, nshot, scene='wall'):
    """j = 0..nshot-1; wall: x_j = -20 + 5(j-1) cm; metal: x_j = 5(j-1) cm."""
    x0 = -0.20 if scene == 'wall' else 0.0
    return x0 + STEP * j


if __name__ == '__main__':
    print('array-local x per row:')
    for r in range(8):
        print(' row', r + 1, np.round(LOC_X[8*r:8*r+8] * 100, 1))
    print('Tx local', np.round(np.array(tx_local()) * 100, 1), 'channel', TX_CH)
