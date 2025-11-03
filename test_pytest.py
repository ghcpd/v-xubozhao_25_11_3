"""
Pytest-compatible test suite for upgraded dependencies
Tests core functionality of all upgraded packages to verify compatibility
"""

import pytest
import sys
from datetime import datetime


class TestFlask:
    """Test Flask web framework"""
    
    def test_flask_import(self):
        """Test Flask can be imported"""
        from flask import Flask
        assert Flask is not None
    
    def test_flask_app_creation(self):
        """Test Flask app creation and routing"""
        from flask import Flask, jsonify
        
        app = Flask(__name__)
        
        @app.route('/test')
        def test_route():
            return jsonify({"status": "ok", "message": "Flask is working"})
        
        with app.test_client() as client:
            response = client.get('/test')
            assert response.status_code == 200
            assert response.json['status'] == 'ok'
    
    def test_flask_json_handling(self):
        """Test Flask JSON handling"""
        from flask import Flask, jsonify, request
        
        app = Flask(__name__)
        
        @app.route('/data', methods=['POST'])
        def data_route():
            data = request.get_json()
            return jsonify({"received": data})
        
        with app.test_client() as client:
            response = client.post('/data', json={"test": "data"})
            assert response.status_code == 200
            assert response.json['received']['test'] == 'data'


class TestRequests:
    """Test requests HTTP library"""
    
    def test_requests_import(self):
        """Test requests can be imported"""
        import requests
        assert requests is not None
    
    def test_requests_session(self):
        """Test requests session creation"""
        import requests
        
        session = requests.Session()
        session.headers.update({'User-Agent': 'DependencyTest/1.0'})
        assert session.headers['User-Agent'] == 'DependencyTest/1.0'
    
    def test_requests_url_preparation(self):
        """Test requests URL preparation"""
        from requests.models import PreparedRequest
        
        req = PreparedRequest()
        req.prepare_url("https://api.example.com", {'key': 'value'})
        assert 'key=value' in req.url


class TestPandas:
    """Test pandas data processing"""
    
    def test_pandas_import(self):
        """Test pandas can be imported"""
        import pandas as pd
        assert pd is not None
    
    def test_pandas_dataframe_creation(self):
        """Test pandas DataFrame creation"""
        import pandas as pd
        
        df = pd.DataFrame({
            'A': [1, 2, 3, 4, 5],
            'B': ['a', 'b', 'c', 'd', 'e'],
            'C': [1.1, 2.2, 3.3, 4.4, 5.5]
        })
        
        assert len(df) == 5
        assert df['A'].sum() == 15
        assert df['C'].mean() == 3.3
    
    def test_pandas_filtering(self):
        """Test pandas filtering operations"""
        import pandas as pd
        
        df = pd.DataFrame({'A': [1, 2, 3, 4, 5]})
        filtered = df[df['A'] > 2]
        assert len(filtered) == 3
    
    def test_pandas_groupby(self):
        """Test pandas groupby operations"""
        import pandas as pd
        
        df = pd.DataFrame({
            'A': [1, 2, 3, 4, 5],
            'Group': ['X', 'X', 'Y', 'Y', 'Y']
        })
        grouped = df.groupby('Group')['A'].sum()
        assert grouped['X'] == 3
        assert grouped['Y'] == 12
    
    def test_pandas_concat(self):
        """Test pandas concat (new API)"""
        import pandas as pd
        
        df1 = pd.DataFrame({'A': [1, 2], 'B': ['a', 'b']})
        df2 = pd.DataFrame({'A': [3], 'B': ['c']})
        combined = pd.concat([df1, df2], ignore_index=True)
        assert len(combined) == 3
    
    def test_pandas_nullable_types(self):
        """Test pandas nullable types"""
        import pandas as pd
        
        df = pd.DataFrame({
            'integers': pd.array([1, 2, None, 4], dtype='Int64'),
            'strings': pd.array(['a', 'b', None, 'd'], dtype='string')
        })
        assert df['integers'].isna().sum() == 1


class TestNumpy:
    """Test numpy numerical computing"""
    
    def test_numpy_import(self):
        """Test numpy can be imported"""
        import numpy as np
        assert np is not None
    
    def test_numpy_array_creation(self):
        """Test numpy array creation"""
        import numpy as np
        
        arr1 = np.array([1, 2, 3, 4, 5])
        arr2 = np.array([[1, 2], [3, 4]])
        
        assert arr1.sum() == 15
        assert arr1.mean() == 3.0
        assert arr2.shape == (2, 2)
    
    def test_numpy_linear_algebra(self):
        """Test numpy linear algebra"""
        import numpy as np
        
        arr = np.array([[1, 2], [3, 4]])
        result = np.dot(arr, arr)
        assert result.shape == (2, 2)
    
    def test_numpy_random(self):
        """Test numpy random number generation"""
        import numpy as np
        
        np.random.seed(42)
        random_arr = np.random.rand(10)
        assert len(random_arr) == 10
        assert random_arr.min() >= 0 and random_arr.max() <= 1
    
    def test_numpy_indexing(self):
        """Test numpy advanced indexing"""
        import numpy as np
        
        arr = np.array([1, 2, 3, 4, 5])
        mask = arr > 2
        filtered = arr[mask]
        assert len(filtered) == 3


class TestScikitLearn:
    """Test scikit-learn machine learning"""
    
    def test_sklearn_import(self):
        """Test scikit-learn can be imported"""
        import sklearn
        assert sklearn is not None
    
    def test_sklearn_data_generation(self):
        """Test scikit-learn data generation"""
        from sklearn.datasets import make_regression
        
        X, y = make_regression(n_samples=100, n_features=5, noise=0.1, random_state=42)
        assert X.shape == (100, 5)
        assert y.shape == (100,)
    
    def test_sklearn_train_test_split(self):
        """Test scikit-learn train/test split"""
        from sklearn.model_selection import train_test_split
        from sklearn.datasets import make_regression
        
        X, y = make_regression(n_samples=100, n_features=5, random_state=42)
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        assert len(X_train) == 80
        assert len(X_test) == 20
    
    def test_sklearn_preprocessing(self):
        """Test scikit-learn preprocessing"""
        from sklearn.preprocessing import StandardScaler
        from sklearn.datasets import make_regression
        
        X, _ = make_regression(n_samples=100, n_features=5, random_state=42)
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        assert X_scaled.shape == X.shape
    
    def test_sklearn_model_training(self):
        """Test scikit-learn model training"""
        from sklearn.linear_model import LinearRegression
        from sklearn.datasets import make_regression
        from sklearn.metrics import r2_score
        
        X, y = make_regression(n_samples=100, n_features=5, noise=0.1, random_state=42)
        
        model = LinearRegression()
        model.fit(X, y)
        y_pred = model.predict(X)
        score = r2_score(y, y_pred)
        
        assert score > 0.9


class TestJinja2:
    """Test Jinja2 template engine"""
    
    def test_jinja2_import(self):
        """Test Jinja2 can be imported"""
        import jinja2
        assert jinja2 is not None
    
    def test_jinja2_basic_template(self):
        """Test Jinja2 basic templating"""
        from jinja2 import Template
        
        template = Template("Hello {{ name }}!")
        result = template.render(name="World")
        assert result == "Hello World!"
    
    def test_jinja2_autoescape(self):
        """Test Jinja2 autoescape security"""
        from jinja2 import Environment, select_autoescape
        
        env = Environment(autoescape=select_autoescape(['html', 'xml']))
        template = env.from_string("<p>{{ content }}</p>")
        result = template.render(content="<script>alert('xss')</script>")
        assert "&lt;script&gt;" in result
    
    def test_jinja2_filters(self):
        """Test Jinja2 filters"""
        from jinja2 import Template
        
        template = Template("{{ items|join(', ') }}")
        result = template.render(items=['a', 'b', 'c'])
        assert result == "a, b, c"
    
    def test_jinja2_control_structures(self):
        """Test Jinja2 control structures"""
        from jinja2 import Template
        
        template = Template("""
        {% for item in items %}
            {{ item }}
        {% endfor %}
        """)
        result = template.render(items=[1, 2, 3])
        assert '1' in result and '2' in result and '3' in result


class TestUrllib3:
    """Test urllib3 HTTP library"""
    
    def test_urllib3_import(self):
        """Test urllib3 can be imported"""
        import urllib3
        assert urllib3 is not None
    
    def test_urllib3_pool_manager(self):
        """Test urllib3 PoolManager creation"""
        import urllib3
        
        http = urllib3.PoolManager()
        assert http is not None
    
    def test_urllib3_url_parsing(self):
        """Test urllib3 URL parsing"""
        from urllib3.util import parse_url
        
        parsed = parse_url("https://api.example.com/v1/users?page=1")
        assert parsed.scheme == 'https'
        assert parsed.host == 'api.example.com'
        assert parsed.path == '/v1/users'
    
    def test_urllib3_retry_config(self):
        """Test urllib3 retry configuration"""
        import urllib3
        
        retry = urllib3.Retry(
            total=3,
            backoff_factor=0.3,
            status_forcelist=[500, 502, 503, 504]
        )
        assert retry.total == 3


class TestSQLAlchemy:
    """Test SQLAlchemy ORM"""
    
    def test_sqlalchemy_import(self):
        """Test SQLAlchemy can be imported"""
        import sqlalchemy
        assert sqlalchemy is not None
    
    def test_sqlalchemy_engine_creation(self):
        """Test SQLAlchemy engine creation"""
        from sqlalchemy import create_engine
        
        engine = create_engine("sqlite:///:memory:", echo=False)
        assert engine is not None
    
    def test_sqlalchemy_model_definition(self):
        """Test SQLAlchemy model definition"""
        from sqlalchemy import Column, Integer, String, Float
        from sqlalchemy.orm import declarative_base
        
        Base = declarative_base()
        
        class Product(Base):
            __tablename__ = 'products'
            id = Column(Integer, primary_key=True)
            name = Column(String(50))
            price = Column(Float)
        
        assert Product.__tablename__ == 'products'
    
    def test_sqlalchemy_crud_operations(self):
        """Test SQLAlchemy CRUD operations"""
        from sqlalchemy import create_engine, Column, Integer, String, Float
        from sqlalchemy.orm import declarative_base, Session
        from sqlalchemy.sql import select
        
        engine = create_engine("sqlite:///:memory:", echo=False)
        Base = declarative_base()
        
        class Product(Base):
            __tablename__ = 'products'
            id = Column(Integer, primary_key=True)
            name = Column(String(50))
            price = Column(Float)
            quantity = Column(Integer)
        
        Base.metadata.create_all(engine)
        
        with Session(engine) as session:
            # Create
            product = Product(name="Widget", price=9.99, quantity=100)
            session.add(product)
            session.commit()
            
            # Read using select() (new 2.0 API)
            stmt = select(Product).where(Product.name == "Widget")
            result = session.execute(stmt).scalar_one()
            assert result.name == "Widget"
            assert result.price == 9.99
            
            # Update
            result.quantity = 90
            session.commit()
            
            # Verify update
            stmt = select(Product).where(Product.name == "Widget")
            updated = session.execute(stmt).scalar_one()
            assert updated.quantity == 90


class TestIntegration:
    """Test integration between packages"""
    
    def test_numpy_pandas_integration(self):
        """Test NumPy and pandas integration"""
        import pandas as pd
        import numpy as np
        
        # Generate data with numpy
        np.random.seed(42)
        data = np.random.randn(100, 3)
        
        # Process with pandas
        df = pd.DataFrame(data, columns=['A', 'B', 'C'])
        summary = {
            'mean': df.mean().to_dict(),
            'std': df.std().to_dict(),
            'count': len(df)
        }
        
        assert summary['count'] == 100
        assert 'A' in summary['mean']
    
    def test_pandas_flask_integration(self):
        """Test pandas and Flask integration"""
        import pandas as pd
        import numpy as np
        from flask import Flask, jsonify
        
        app = Flask(__name__)
        
        # Generate data
        np.random.seed(42)
        data = np.random.randn(100, 3)
        df = pd.DataFrame(data, columns=['A', 'B', 'C'])
        
        summary = {
            'mean': df.mean().to_dict(),
            'std': df.std().to_dict(),
            'count': len(df)
        }
        
        @app.route('/stats')
        def stats():
            return jsonify(summary)
        
        with app.test_client() as client:
            response = client.get('/stats')
            assert response.status_code == 200
            data = response.json
            assert 'mean' in data
            assert data['count'] == 100


# Summary fixture
@pytest.fixture(scope="session", autouse=True)
def print_summary(request):
    """Print test summary at the end"""
    yield
    # This runs after all tests


if __name__ == '__main__':
    pytest.main([__file__, '-v'])
