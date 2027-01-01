from src.security_tests.adversarial import fgsm_attack, evaluate_adversarial_accuracy
from src.models.example_model import train_example_model, load_model
import pandas as pd

def test_adversarial_accuracy_range():
    train_example_model()
    model = load_model()
    data = pd.read_csv('src/data/synthetic_data.csv')
    X = data.drop('target', axis=1)
    y = data['target']
    acc = evaluate_adversarial_accuracy(model, X, y, fgsm_attack, epsilon=0.1)
    assert 0 <= acc <= 1
