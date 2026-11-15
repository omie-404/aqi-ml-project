import numpy as np

def all_metrics(actual, pred):
    y = np.asarray(actual, dtype=float).ravel()
    p = np.asarray(pred, dtype=float).ravel()
    e = y - p
    ybar = y.mean()
    R = np.corrcoef(y, p)[0, 1]
    return {
        "MSE": np.mean(e ** 2),
        "RMSE": np.sqrt(np.mean(e ** 2)),
        "MAE_points": np.mean(np.abs(e)),            # in AQI units
        "MBE_points": np.mean(p - y),                # bias, AQI units
        "ME_relative": np.mean(e / y),               # paper-style relative ME
        "MAE_relative": np.mean(np.abs(e) / y),      # paper-style, 0.156 = 15.6%
        "R": R,
        "R2": R ** 2,
        "VAF_%": (1 - np.var(e) / np.var(y)) * 100,
        "NSE": 1 - np.sum(e ** 2) / np.sum((y - ybar) ** 2),
        "Willmott_d": 1 - np.sum(e ** 2) / np.sum((np.abs(p - ybar) + np.abs(y - ybar)) ** 2),
        "CV_RMSE_%": np.sqrt(np.mean(e ** 2)) / ybar * 100,
    }