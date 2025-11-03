import numpy as np
import pandas as pd
import pytest
import requests
import urllib3
from flask import Flask, jsonify
from jinja2 import Template
from sklearn.datasets import load_iris
from sklearn.linear_model import LogisticRegression
from sqlalchemy import create_engine, text


def test_numpy_pandas_roundtrip():
    data = np.arange(6).reshape(3, 2)
    frame = pd.DataFrame(data, columns=["left", "right"])
    frame["total"] = frame.sum(axis=1)
    assert frame["total"].tolist() == [1, 5, 9]


def test_flask_request_cycle():
    app = Flask(__name__)

    @app.get("/ping")
    def ping():
        return jsonify(status="ok")

    with app.test_client() as client:
        response = client.get("/ping")
        assert response.status_code == 200
        assert response.json == {"status": "ok"}


def test_requests_and_urllib3_prepare():
    req = requests.Request("GET", "https://example.com", params={"q": "test"})
    prepared = req.prepare()
    assert prepared.url.endswith("?q=test")

    http = urllib3.PoolManager()
    headers = urllib3.util.make_headers(user_agent="demo-agent")
    assert "demo-agent" in headers["user-agent"]


def test_jinja2_template():
    template = Template("Hello {{ name | upper }}!")
    assert template.render(name="world") == "Hello WORLD!"


def test_sqlalchemy_in_memory():
    engine = create_engine("sqlite+pysqlite:///:memory:")
    with engine.connect() as connection:
        result = connection.execute(text("SELECT 2 + 2"))
        assert result.scalar_one() == 4


def test_scikit_learn_fit_predict():
    iris = load_iris()
    model = LogisticRegression(max_iter=200)
    model.fit(iris.data, iris.target)
    predictions = model.predict(iris.data[:5])
    assert set(predictions).issubset({0, 1, 2})


@pytest.mark.parametrize("shape", [(2, 3), (3, 2)])
def test_numpy_reshaping(shape):
    arr = np.arange(shape[0] * shape[1])
    reshaped = arr.reshape(shape)
    assert reshaped.shape == shape
