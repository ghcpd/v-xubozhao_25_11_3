import flask
import requests
import pandas as pd
import numpy as np
import sklearn
import jinja2
import urllib3
import sqlalchemy

def test_versions_present():
    assert flask.__version__.startswith("2."), "Flask not upgraded"
    assert requests.__version__ >= "2.31.0"
    assert int(pd.__version__.split('.')[0]) >= 2
    assert np.__version__.startswith("1.26")
    assert sklearn.__version__.startswith("1.4")
    assert jinja2.__version__.startswith("3.1")
    assert urllib3.__version__.startswith("2.2")
    assert sqlalchemy.__version__.startswith("2.0")


def test_basic_numpy():
    arr = np.array([1,2,3])
    assert arr.sum() == 6


def test_pandas_df():
    df = pd.DataFrame({'a':[1,2],'b':[3,4]})
    assert list(df.columns) == ['a','b']
    assert df.shape == (2,2)


def test_sqlalchemy_engine():
    engine = sqlalchemy.create_engine('sqlite:///:memory:')
    with engine.connect() as conn:
        result = conn.execute(sqlalchemy.text('SELECT 1'))
        assert result.scalar() == 1
