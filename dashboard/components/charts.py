"""
charts.py
---------
Visualization functions for SecureML
"""

import pandas as pd
import altair as alt

def plot_accuracy_bar(metric_dict: dict) -> alt.Chart:
    """
    Plot a bar chart of accuracy or robustness metrics.
    """
    df = pd.DataFrame(list(metric_dict.items()), columns=['Test', 'Accuracy'])
    chart = (
        alt.Chart(df)
        .mark_bar(color='steelblue')
        .encode(x='Test:N', y='Accuracy:Q')
        .properties(title='Model Accuracy under Different Tests', width=600, height=400)
    )
    return chart
