import pytest
import json
from main import app, COOL_CARS

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_hello(client):
    """Test the root endpoint."""
    response = client.get('/')
    assert response.status_code == 200
    assert response.data == b'Hello World'

def test_unsafe(client):
    """Test the /unsafe endpoint."""
    response = client.get('/unsafe?cmd=echo+test')
    assert response.status_code == 200
    assert response.data == b'Command executed'

def test_cool_cars(client):
    """Test the /cool_cars endpoint."""
    response = client.get('/cool_cars')
    assert response.status_code == 200
    
    data = json.loads(response.data)
    assert 'car' in data
    assert data['car'] in COOL_CARS

def test_cool_cars_randomness(client):
    """Test that /cool_cars returns different cars (basic check)."""
    cars_seen = set()
    for _ in range(20):
        response = client.get('/cool_cars')
        data = json.loads(response.data)
        cars_seen.add(data['car'])
    
    # With 10 cars and 20 samples, it's extremely likely to see more than 1
    assert len(cars_seen) > 1
