import pytest
from src.predict import load_model, predict

def test_model_loading():
    model = load_model()
    assert model is not None

def test_prediction_shape():
    model = load_model()

    # пример одного клиента (23 признака)
    features = [20000, 2, 2, 1, 24, -1, -1, 0, 0, 0, 0,
                3913, 3102, 689, 0, 0, 0,
                0, 689, 0, 0, 0, 0]

    pred, prob = predict(model, features)

    assert pred in [0, 1]
    assert 0 <= prob <= 1