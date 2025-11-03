#!/usr/bin/env python3
"""
Demo Test Suite for Upgraded Dependencies
Tests core functionality of all upgraded packages to verify compatibility
"""

import sys
import traceback
from datetime import datetime


class DependencyTester:
    """Test runner for dependency validation"""
    
    def __init__(self):
        self.results = []
        self.passed = 0
        self.failed = 0
    
    def test(self, name, func):
        """Run a test and record results"""
        print(f"\n{'='*60}")
        print(f"Testing: {name}")
        print('='*60)
        try:
            func()
            self.passed += 1
            self.results.append(("✅ PASS", name))
            print(f"✅ {name} - PASSED")
            return True
        except Exception as e:
            self.failed += 1
            self.results.append(("❌ FAIL", name, str(e)))
            print(f"❌ {name} - FAILED")
            print(f"Error: {e}")
            traceback.print_exc()
            return False
    
    def print_summary(self):
        """Print test summary"""
        print("\n" + "="*60)
        print("TEST SUMMARY")
        print("="*60)
        
        for result in self.results:
            if len(result) == 2:
                status, name = result
                print(f"{status}: {name}")
            else:
                status, name, error = result
                print(f"{status}: {name}")
                print(f"   Error: {error}")
        
        print("\n" + "="*60)
        print(f"Total Tests: {self.passed + self.failed}")
        print(f"Passed: {self.passed}")
        print(f"Failed: {self.failed}")
        print(f"Success Rate: {(self.passed/(self.passed+self.failed)*100):.1f}%")
        print("="*60 + "\n")
        
        return self.failed == 0


def test_flask():
    """Test Flask web framework"""
    from flask import Flask, jsonify, request
    
    app = Flask(__name__)
    
    @app.route('/test')
    def test_route():
        return jsonify({"status": "ok", "message": "Flask is working"})
    
    @app.route('/data', methods=['POST'])
    def data_route():
        data = request.get_json()
        return jsonify({"received": data})
    
    # Test app context
    with app.test_client() as client:
        response = client.get('/test')
        assert response.status_code == 200
        assert response.json['status'] == 'ok'
        
        response = client.post('/data', json={"test": "data"})
        assert response.status_code == 200
        assert response.json['received']['test'] == 'data'
    
    print("✓ Flask app creation and routing working")
    print("✓ Flask JSON handling working")
    print("✓ Flask test client working")


def test_requests():
    """Test requests HTTP library"""
    import requests
    
    # Test basic session
    session = requests.Session()
    session.headers.update({'User-Agent': 'DependencyTest/1.0'})
    
    # Test URL building
    from requests.models import PreparedRequest
    req = PreparedRequest()
    req.prepare_url("https://api.example.com", {'key': 'value'})
    
    print("✓ Requests session creation working")
    print("✓ Requests URL preparation working")
    print(f"✓ Requests version: {requests.__version__}")


def test_pandas():
    """Test pandas data processing"""
    import pandas as pd
    import numpy as np
    
    # Create test dataframe
    df = pd.DataFrame({
        'A': [1, 2, 3, 4, 5],
        'B': ['a', 'b', 'c', 'd', 'e'],
        'C': [1.1, 2.2, 3.3, 4.4, 5.5],
        'D': pd.date_range('2025-01-01', periods=5)
    })
    
    # Test operations
    assert len(df) == 5
    assert df['A'].sum() == 15
    assert df['C'].mean() == 3.3
    
    # Test filtering
    filtered = df[df['A'] > 2]
    assert len(filtered) == 3
    
    # Test groupby
    df['Group'] = ['X', 'X', 'Y', 'Y', 'Y']
    grouped = df.groupby('Group')['A'].sum()
    assert grouped['X'] == 3
    assert grouped['Y'] == 12
    
    # Test concat (replaces deprecated append)
    df2 = pd.DataFrame({'A': [6], 'B': ['f'], 'C': [6.6]})
    combined = pd.concat([df[['A', 'B', 'C']], df2], ignore_index=True)
    assert len(combined) == 6
    
    # Test modern nullable types
    df_nullable = pd.DataFrame({
        'integers': pd.array([1, 2, None, 4], dtype='Int64'),
        'strings': pd.array(['a', 'b', None, 'd'], dtype='string')
    })
    assert df_nullable['integers'].isna().sum() == 1
    
    print("✓ Pandas DataFrame creation working")
    print("✓ Pandas filtering and aggregation working")
    print("✓ Pandas groupby operations working")
    print("✓ Pandas concat (new API) working")
    print("✓ Pandas nullable types working")
    print(f"✓ Pandas version: {pd.__version__}")


def test_numpy():
    """Test numpy numerical computing"""
    import numpy as np
    
    # Create arrays
    arr1 = np.array([1, 2, 3, 4, 5])
    arr2 = np.array([[1, 2], [3, 4]])
    
    # Test operations
    assert arr1.sum() == 15
    assert arr1.mean() == 3.0
    assert arr2.shape == (2, 2)
    
    # Test linear algebra
    result = np.dot(arr2, arr2)
    assert result.shape == (2, 2)
    
    # Test random
    np.random.seed(42)
    random_arr = np.random.rand(10)
    assert len(random_arr) == 10
    assert random_arr.min() >= 0 and random_arr.max() <= 1
    
    # Test advanced indexing
    mask = arr1 > 2
    filtered = arr1[mask]
    assert len(filtered) == 3
    
    print("✓ Numpy array creation working")
    print("✓ Numpy mathematical operations working")
    print("✓ Numpy linear algebra working")
    print("✓ Numpy random number generation working")
    print(f"✓ Numpy version: {np.__version__}")


def test_scikit_learn():
    """Test scikit-learn machine learning"""
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LinearRegression
    from sklearn.preprocessing import StandardScaler
    from sklearn.datasets import make_regression
    from sklearn.metrics import r2_score
    import numpy as np
    
    # Generate test data
    X, y = make_regression(n_samples=100, n_features=5, noise=0.1, random_state=42)
    
    # Split data
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    
    # Scale features
    scaler = StandardScaler()
    X_train_scaled = scaler.fit_transform(X_train)
    X_test_scaled = scaler.transform(X_test)
    
    # Train model
    model = LinearRegression()
    model.fit(X_train_scaled, y_train)
    
    # Predict
    y_pred = model.predict(X_test_scaled)
    score = r2_score(y_test, y_pred)
    
    assert score > 0.9  # Should have high R² score for this simple problem
    assert len(y_pred) == len(y_test)
    
    print("✓ Scikit-learn data generation working")
    print("✓ Scikit-learn train/test split working")
    print("✓ Scikit-learn preprocessing working")
    print("✓ Scikit-learn model training working")
    print(f"✓ Scikit-learn R² score: {score:.4f}")
    print(f"✓ Scikit-learn version: {__import__('sklearn').__version__}")


def test_jinja2():
    """Test Jinja2 template engine"""
    from jinja2 import Environment, Template, select_autoescape
    
    # Test basic template
    template = Template("Hello {{ name }}!")
    result = template.render(name="World")
    assert result == "Hello World!"
    
    # Test environment with autoescape
    env = Environment(autoescape=select_autoescape(['html', 'xml']))
    template = env.from_string("<p>{{ content }}</p>")
    result = template.render(content="<script>alert('xss')</script>")
    assert "&lt;script&gt;" in result  # Should be escaped
    
    # Test filters
    template = Template("{{ items|join(', ') }}")
    result = template.render(items=['a', 'b', 'c'])
    assert result == "a, b, c"
    
    # Test control structures
    template = Template("""
    {% for item in items %}
        {{ item }}
    {% endfor %}
    """)
    result = template.render(items=[1, 2, 3])
    assert '1' in result and '2' in result and '3' in result
    
    print("✓ Jinja2 basic templating working")
    print("✓ Jinja2 autoescape security working")
    print("✓ Jinja2 filters working")
    print("✓ Jinja2 control structures working")
    print(f"✓ Jinja2 version: {__import__('jinja2').__version__}")


def test_urllib3():
    """Test urllib3 HTTP library"""
    import urllib3
    
    # Test pool manager
    http = urllib3.PoolManager()
    
    # Test request building (not making actual request)
    from urllib3.util import parse_url
    parsed = parse_url("https://api.example.com/v1/users?page=1")
    assert parsed.scheme == 'https'
    assert parsed.host == 'api.example.com'
    assert parsed.path == '/v1/users'
    
    # Test retry configuration
    retry = urllib3.Retry(
        total=3,
        backoff_factor=0.3,
        status_forcelist=[500, 502, 503, 504]
    )
    assert retry.total == 3
    
    print("✓ urllib3 PoolManager creation working")
    print("✓ urllib3 URL parsing working")
    print("✓ urllib3 retry configuration working")
    print(f"✓ urllib3 version: {urllib3.__version__}")


def test_sqlalchemy():
    """Test SQLAlchemy ORM"""
    from sqlalchemy import create_engine, Column, Integer, String, Float
    from sqlalchemy.orm import declarative_base, Session
    from sqlalchemy.sql import select
    
    # Create in-memory database
    engine = create_engine("sqlite:///:memory:", echo=False)
    Base = declarative_base()
    
    # Define model
    class Product(Base):
        __tablename__ = 'products'
        
        id = Column(Integer, primary_key=True)
        name = Column(String(50))
        price = Column(Float)
        quantity = Column(Integer)
    
    # Create tables
    Base.metadata.create_all(engine)
    
    # Test CRUD operations with new 2.0 API
    with Session(engine) as session:
        # Create
        product1 = Product(name="Widget", price=9.99, quantity=100)
        product2 = Product(name="Gadget", price=19.99, quantity=50)
        session.add_all([product1, product2])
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
        
        # Query all
        stmt = select(Product)
        all_products = session.execute(stmt).scalars().all()
        assert len(all_products) == 2
    
    print("✓ SQLAlchemy engine creation working")
    print("✓ SQLAlchemy model definition working")
    print("✓ SQLAlchemy table creation working")
    print("✓ SQLAlchemy CRUD operations working")
    print("✓ SQLAlchemy 2.0 select() API working")
    print(f"✓ SQLAlchemy version: {__import__('sqlalchemy').__version__}")


def test_integration():
    """Test integration between packages"""
    import pandas as pd
    import numpy as np
    from flask import Flask, jsonify
    
    # Create a mini data processing pipeline
    app = Flask(__name__)
    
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
    
    @app.route('/stats')
    def stats():
        return jsonify(summary)
    
    # Test endpoint
    with app.test_client() as client:
        response = client.get('/stats')
        assert response.status_code == 200
        data = response.json
        assert 'mean' in data
        assert 'std' in data
        assert data['count'] == 100
    
    print("✓ NumPy + Pandas integration working")
    print("✓ Pandas + Flask integration working")
    print("✓ End-to-end data pipeline working")


def main():
    """Run all tests"""
    print("\n" + "="*60)
    print("DEPENDENCY VALIDATION TEST SUITE")
    print("="*60)
    print(f"Python Version: {sys.version}")
    print(f"Test Date: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("="*60)
    
    tester = DependencyTester()
    
    # Run all tests
    tester.test("Flask Web Framework", test_flask)
    tester.test("Requests HTTP Library", test_requests)
    tester.test("Pandas Data Processing", test_pandas)
    tester.test("NumPy Numerical Computing", test_numpy)
    tester.test("Scikit-learn Machine Learning", test_scikit_learn)
    tester.test("Jinja2 Template Engine", test_jinja2)
    tester.test("urllib3 HTTP Client", test_urllib3)
    tester.test("SQLAlchemy ORM", test_sqlalchemy)
    tester.test("Package Integration", test_integration)
    
    # Print summary
    success = tester.print_summary()
    
    if success:
        print("🎉 All tests passed! Dependencies are properly upgraded and functional.")
        return 0
    else:
        print("⚠️ Some tests failed. Please review the errors above.")
        return 1


if __name__ == '__main__':
    sys.exit(main())
