from src.models.example_model import train_example_model, load_model

def test_model_training_loading():
    train_example_model()
    model = load_model()
    assert model is not None
