"""AQI calculation following Table 3 and Eqs. (1)-(2) of Ahmad & Ahmad (2023).

AQI of a day = MAX of the sub-indices of 7 pollutants.
Sub-index (Eq. 1):  Ip = (IHi - ILo) / (BPHi - BPLo) * (Cp - BPLo) + ILo
"""
import numpy as np

# Concentration breakpoints (BP) for the 6 categories: Good ... Severe.
# Each pair is (lower edge, upper edge); the last band has no upper edge.
BREAKPOINTS = {
    "PM10": [(0, 50), (51, 100), (101, 250), (251, 350), (351, 430), (431, None)],
    "PM2.5": [(0, 30), (31, 60), (61, 90), (91, 120), (121, 250), (251, None)],
    "NO2": [(0, 40), (41, 80), (81, 180), (181, 280), (281, 400), (401, None)],
    "O3": [(0, 50), (51, 100), (101, 168), (169, 208), (209, 748), (749, None)],
    "CO": [(0, 1.0), (1.1, 2.0), (2.1, 10), (10.1, 17), (17.1, 34), (34.1, None)],  # mg/m3
    "SO2": [(0, 40), (41, 80), (81, 380), (381, 800), (801, 1600), (1601, None)],
    "NH3": [(0, 200), (201, 400), (401, 800), (801, 1200), (1201, 1800), (1801, None)],
}

# AQI index bands. "paper" = ranges printed in the paper's Table 3 (no cap at 500).
# "cpcb" = official CPCB index bands (capped at 500).
INDEX_BANDS = {
    "paper": [(0, 50), (51, 100), (101, 250), (251, 350), (351, 430), (431, None)],
    "cpcb": [(0, 50), (51, 100), (101, 200), (201, 300), (301, 400), (401, 500)],
}


def sub_index(conc, pollutant, scheme="paper"):
    """Sub-index Ip for one pollutant concentration (Eq. 1)."""
    if conc is None or np.isnan(conc):
        return np.nan
    bps, idx = BREAKPOINTS[pollutant], INDEX_BANDS[scheme]
    for k in range(5):                      # the five bounded bands
        bp_lo, bp_hi = bps[k]
        if conc <= bp_hi or k == 4 and conc <= bps[5][0]:
            i_lo, i_hi = idx[k]
            return (i_hi - i_lo) / (bp_hi - bp_lo) * (conc - bp_lo) + i_lo
    # Above the last breakpoint: continue the slope of the previous band
    # (our assumption - the paper does not say how it handled this).
    bp_lo = bps[5][0]
    slope = (idx[4][1] - idx[4][0]) / (bps[4][1] - bps[4][0])
    value = idx[5][0] + slope * (conc - bp_lo)
    return min(value, 500) if scheme == "cpcb" else value


def daily_aqi(row, scheme="paper"):
    """AQI for one day (Eq. 2). row must have keys PM10, PM2.5, NO2, O3, CO, SO2, NH3."""
    subs = [sub_index(row[p], p, scheme) for p in BREAKPOINTS]
    return np.nan if np.all(np.isnan(subs)) else float(np.nanmax(subs))