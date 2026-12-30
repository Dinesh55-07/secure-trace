import os

from security_config import generate_csrf_token, verify_password


def test_verify_password_with_plaintext(monkeypatch):
    monkeypatch.setenv('VALID_USER', 'admin')
    monkeypatch.setenv('VALID_PASS', 'strong-password')
    monkeypatch.delenv('VALID_PASS_HASH', raising=False)

    assert verify_password('admin', 'strong-password')
    assert not verify_password('admin', 'wrong-password')


def test_csrf_token_is_stable():
    session = {}
    first = generate_csrf_token(session)
    second = generate_csrf_token(session)

    assert first == second
    assert len(first) >= 32
