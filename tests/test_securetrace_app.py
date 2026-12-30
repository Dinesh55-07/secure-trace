import os

os.environ.setdefault('FLASK_SECRET_KEY', 'test-secret-key-that-is-long-enough')
os.environ.setdefault('VALID_USER', 'admin')
os.environ.setdefault('VALID_PASS', 'test-password')
os.environ.setdefault('MAIL_USERNAME', 'test@example.com')
os.environ.setdefault('MAIL_PASSWORD', 'test-password')
os.environ.setdefault('SOURCE_WATERMARK_SECRET', 'test-source-secret')

from securetrace_app import app


def test_secure_entrypoint_disables_debug():
    assert app.config['DEBUG'] is False
    assert app.config['SESSION_COOKIE_HTTPONLY'] is True
