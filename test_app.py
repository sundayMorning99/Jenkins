import pytest
from app import app

@pytest.fixture
def client():
    with app.test_client() as client:
        yield client

def test_home(client):
    response = client.get('/')
    assert response.status_code==200
    data = response.get_json()
    assert "message" in data
    assert "environment" in data

def test_status(client):
    response = client.get('/status')
    assert response.status_code==200
    data = response.get_json()
    assert data["status"] == "OK"
    assert "version" in data

def test_add_valid(client):
    response = client.get('add?a=5&b=3')
    assert = response.status_code == 200
    data = response.get_json()
    assert data["result"] == 8.0

def test_add_invalid(client):
    response = client.get('/add?a=launchcode&b=3')
    assert response.status_code == 400
    data = response.get_json()
    assert "error" in data

def test_multiply_valid(client):
    response = client.get('/multiply?a=4&b=2.5')
    assert response.status_code == 200
    data = response.get_json()
    assert data["result"] == 10.0

def test_multiply_invalid(client):
    response = client.get('/multiply?a=launchcode&b=3')
    assert  response.status_code == 400

def test_info(client):
    response = client.get('/info/seongpil')
    assert response.status_code == 200
    data = response.get_json()
    assert "Hello Seongpil!" in data["message"]

