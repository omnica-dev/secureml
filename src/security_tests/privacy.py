"""
privacy.py
----------
Module for simple privacy-preserving mechanisms.
"""

import pandas as pd
import numpy as np

def add_laplace_noise(X: pd.DataFrame, epsilon: float = 1.0) -> pd.DataFrame:
    """
    Add Laplace noise to features for differential privacy simulation.
    """
    X_noisy = X + np.random.laplace(loc=0.0, scale=1/epsilon, size=X.shape)
    return pd.DataFrame(X_noisy, columns=X.columns)
