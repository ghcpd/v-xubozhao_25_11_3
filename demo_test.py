# Minimal demo test code for upgraded dependencies
import flask
import requests
import pandas as pd
import numpy as np
import sklearn
import jinja2
import urllib3
import sqlalchemy

def main():
    print("Flask version:", flask.__version__)
    print("requests version:", requests.__version__)
    print("pandas version:", pd.__version__)
    print("numpy version:", np.__version__)
    print("scikit-learn version:", sklearn.__version__)
    print("jinja2 version:", jinja2.__version__)
    print("urllib3 version:", urllib3.__version__)
    print("SQLAlchemy version:", sqlalchemy.__version__)
    # Basic usage checks
    print("requests get google.com:", requests.get("https://www.google.com").status_code)
    print("numpy array sum:", np.sum([1,2,3]))
    print("pandas DataFrame:", pd.DataFrame({'a':[1,2],'b':[3,4]}).to_string(index=False))
    print("SQLAlchemy engine:", sqlalchemy.create_engine('sqlite:///:memory:'))

if __name__ == "__main__":
    main()
