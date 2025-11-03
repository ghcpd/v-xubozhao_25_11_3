import math
import flask
from flask import Flask
import pandas as pd
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.datasets import make_classification
from requests import PreparedRequest
from jinja2 import Environment
import urllib3
from sqlalchemy import create_engine, text


def _version_tuple(version_str: str) -> tuple[int, ...]:
    return tuple(int(part) for part in version_str.split(".") if part.isdigit())


def test_flask_app_routes():
    app = Flask(__name__)

    @app.get("/ping")
    def ping() -> str:  # pragma: no cover - Flask handles routing
        return "pong"

    with app.test_client() as client:
        response = client.get("/ping")
        assert response.status_code == 200
        assert response.data == b"pong"
        assert _version_tuple(flask.__version__) >= (3, 0, 0)


def test_pandas_numpy_integration():
    frame = pd.DataFrame({"a": [1, 2, 3], "b": [10, 20, 30]})
    frame["c"] = frame["a"] + frame["b"]
    assert list(frame["c"]) == [11, 22, 33]
    vector = np.array([1, 2, 3])
    assert np.all(vector * 2 == np.array([2, 4, 6]))
    assert _version_tuple(pd.__version__) >= (2, 2, 0)
    assert _version_tuple(np.__version__) >= (1, 26, 0)


def test_scikit_learn_pipeline():
    features, labels = make_classification(n_samples=40, n_features=4, random_state=0)
    model = LogisticRegression(max_iter=200)
    model.fit(features, labels)
    score = model.score(features, labels)
    assert 0.5 <= score <= 1.0
    import sklearn

    assert _version_tuple(sklearn.__version__) >= (1, 4, 0)


def test_requests_and_urllib3_usage():
    prepared = PreparedRequest()
    prepared.prepare(method="GET", url="https://example.com/api", params={"q": "ping"})
    assert prepared.url == "https://example.com/api?q=ping"
    parsed = urllib3.util.parse_url(prepared.url)
    assert parsed.host == "example.com"
    assert parsed.scheme == "https"
    assert _version_tuple(urllib3.__version__) >= (2, 2, 0)


def test_jinja2_and_sqlalchemy_roundtrip():
    env = Environment()
    template = env.from_string("Hello {{ name }}!")
    assert template.render(name="world") == "Hello world!"

    engine = create_engine("sqlite+pysqlite:///:memory:")
    with engine.begin() as conn:
        conn.exec_driver_sql("CREATE TABLE metrics (value INTEGER)")
        conn.execute(text("INSERT INTO metrics (value) VALUES (:value)"), {"value": 10})
        result = conn.execute(text("SELECT value FROM metrics"))
        values = [row[0] for row in result]
    assert values == [10]

    import jinja2
    import sqlalchemy

    assert _version_tuple(jinja2.__version__) >= (3, 1, 0)
    assert _version_tuple(sqlalchemy.__version__) >= (2, 0, 0)


def test_pytest_available():
    # Sanity check to ensure pytest is installed and discoverable.
    import pytest  # noqa: F401

    # Confirm environment math precision remains intact.
    assert math.isclose(math.pi, 3.14159, rel_tol=1e-5)
