import pytest
import json
from main import app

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
    response = client.get('/unsafe')
    assert response.status_code == 200
    assert response.data == b'Command executed'

def test_trucks(client):
    """Test the /trucks endpoint."""
    response = client.get('/trucks')
    assert response.status_code == 200
    data = json.loads(response.data.decode('utf-8'))
    assert 'truck' in data
    assert data['truck'] in ['Ford F-150', 'Chevrolet Silverado', 'Ram 1500', 'Toyota Tacoma', 'GMC Sierra']
