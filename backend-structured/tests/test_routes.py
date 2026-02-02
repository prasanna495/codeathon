import pytest
import json
from app import create_app

@pytest.fixture
def app():
    """Create application for testing"""
    app = create_app('testing')
    return app

@pytest.fixture
def client(app):
    """Create test client"""
    return app.test_client()

def test_health_check(client):
    """Test health check endpoint"""
    response = client.get('/api/health')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['status'] == 'healthy'

def test_get_job_roles(client):
    """Test getting job roles"""
    response = client.get('/api/job-roles')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    assert len(data['roles']) == 8
    assert 'Software Engineer' in data['roles']

def test_score_resume_success(client):
    """Test successful resume scoring"""
    resume_text = "Python, JavaScript, React, Node.js, Git, SQL, API, RESTful, Microservices, Docker"
    payload = {
        'resume_text': resume_text,
        'job_role': 'Software Engineer'
    }
    response = client.post('/api/score-resume', 
                          data=json.dumps(payload),
                          content_type='application/json')
    assert response.status_code == 200
    data = json.loads(response.data)
    assert data['success'] is True
    assert 'score' in data
    assert data['matched_count'] > 0

def test_score_resume_missing_resume(client):
    """Test scoring with missing resume text"""
    payload = {
        'resume_text': '',
        'job_role': 'Software Engineer'
    }
    response = client.post('/api/score-resume',
                          data=json.dumps(payload),
                          content_type='application/json')
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['success'] is False

def test_score_resume_invalid_role(client):
    """Test scoring with invalid job role"""
    payload = {
        'resume_text': 'Some resume text',
        'job_role': 'Invalid Role'
    }
    response = client.post('/api/score-resume',
                          data=json.dumps(payload),
                          content_type='application/json')
    assert response.status_code == 400
    data = json.loads(response.data)
    assert data['success'] is False
