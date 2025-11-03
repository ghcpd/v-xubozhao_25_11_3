import threading
import time
import socket
import unittest

import numpy as np
import pandas as pd
import requests
from flask import Flask, jsonify
from sklearn.linear_model import LogisticRegression
from sqlalchemy import Column, Integer, String, create_engine, select
from sqlalchemy.orm import DeclarativeBase, Mapped, Session, mapped_column
from werkzeug.serving import make_server


class Base(DeclarativeBase):
    """Declarative base for SQLAlchemy models."""


class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    name: Mapped[str] = mapped_column(String(50))


def _get_free_port() -> int:
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
        sock.bind(("127.0.0.1", 0))
        return sock.getsockname()[1]


def _start_server(app: Flask, port: int):
    server = make_server("127.0.0.1", port, app)
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, thread


class DependencyStackTests(unittest.TestCase):
    def test_flask_and_requests_integration(self):
        app = Flask(__name__)

        @app.route("/health")
        def health():
            return jsonify(status="ok")

        port = _get_free_port()
        server, thread = _start_server(app, port)
        try:
            # Wait briefly for the server to start before issuing the request.
            time.sleep(0.1)
            response = requests.get(f"http://127.0.0.1:{port}/health", timeout=3)
        finally:
            server.shutdown()
            thread.join(timeout=1)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json()["status"], "ok")

    def test_numpy_and_pandas_pipeline(self):
        data = np.linspace(0, 1, num=5)
        df = pd.DataFrame({"value": data})
        df["scaled"] = df["value"] * 10
        self.assertAlmostEqual(df["scaled"].mean(), 5.0)

    def test_scikit_learn_training(self):
        rng = np.random.default_rng(seed=12)
        features = rng.normal(loc=0, scale=1, size=(100, 3))
        labels = (features[:, 0] + features[:, 1] * 0.5 > 0).astype(int)

        model = LogisticRegression(max_iter=200)
        model.fit(features, labels)
        accuracy = model.score(features, labels)
        self.assertGreater(accuracy, 0.8)

    def test_sqlalchemy_inserts_and_queries(self):
        engine = create_engine("sqlite+pysqlite:///:memory:", future=True)
        Base.metadata.create_all(engine)

        with Session(engine) as session:
            session.add_all([User(name="Alice"), User(name="Bob")])
            session.commit()

        with Session(engine) as session:
            rows = session.scalars(select(User).where(User.name == "Alice")).all()

        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0].name, "Alice")


if __name__ == "__main__":
    unittest.main()
