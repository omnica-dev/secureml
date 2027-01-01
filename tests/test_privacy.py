from src.security_tests.privacy import add_laplace_noise
import pandas as pd

def test_laplace_noise_shape():
    df = pd.DataFrame({'a':[1,2,3]})
    noisy = add_laplace_noise(df, epsilon=1.0)
    assert noisy.shape == df.shape
