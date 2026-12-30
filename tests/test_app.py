import os

os.environ.setdefault('FLASK_SECRET_KEY', 'test-secret-key-that-is-long-enough')
os.environ.setdefault('VALID_USER', 'admin')
os.environ.setdefault('VALID_PASS', 'test-password')
os.environ.setdefault('MAIL_USERNAME', 'test@example.com')
os.environ.setdefault('MAIL_PASSWORD', 'test-password')
os.environ.setdefault('SOURCE_WATERMARK_SECRET', 'test-source-secret')

from app import app


def test_login_page():
    app.config.update(TESTING=True)
    client = app.test_client()

    response = client.get('/login')
    assert response.status_code == 200
    assert b'Sign In' in response.data


def test_invalid_login():
    app.config.update(TESTING=True)
    client = app.test_client()

    response = client.post('/login', data={'username': 'bad', 'password': 'bad'})
    assert response.status_code == 200
    assert b'Invalid credentials' in response.data
