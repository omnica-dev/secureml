"""
adversarial.py
--------------
Module for adversarial robustness testing.
"""

import numpy as np
import pandas as pd
from sklearn.base import BaseEstimator

def fgsm_attack(model: BaseEstimator, X: pd.DataFrame, y: pd.Series, epsilon: float = 0.1) -> pd.DataFrame:
    """
    Generate adversarial examples using a simplified FGSM method.
    """
    X_adv = X.copy() + epsilon * np.sign(np.random.randn(*X.shape))
    return pd.DataFrame(X_adv, columns=X.columns)

def evaluate_adversarial_accuracy(model: BaseEstimator, X: pd.DataFrame, y: pd.Series, attack_func, **kwargs) -> float:
    """
    Evaluate model accuracy under adversarial attack.
    """
    X_adv = attack_func(model, X, y, **kwargs)
    return model.score(X_adv, y)
