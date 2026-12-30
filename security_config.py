import hmac
import os
import secrets
from datetime import timedelta


def configure_app(app):
    app.config.update(
        SECRET_KEY=os.environ["FLASK_SECRET_KEY"],
        MAX_CONTENT_LENGTH=50 * 1024 * 1024,
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.getenv("COOKIE_SECURE", "false").lower() == "true",
        PERMANENT_SESSION_LIFETIME=timedelta(minutes=int(os.getenv("SESSION_MINUTES", "30"))),
    )


def verify_password(username: str, password: str) -> bool:
    from werkzeug.security import check_password_hash

    valid_user = os.environ["VALID_USER"]
    if not hmac.compare_digest(username, valid_user):
        return False

    password_hash = os.environ.get("VALID_PASS_HASH")
    if password_hash:
        return check_password_hash(password_hash, password)

    valid_password = os.environ["VALID_PASS"]
    return hmac.compare_digest(password, valid_password)


def generate_csrf_token(session):
    token = session.setdefault("csrf_token", secrets.token_urlsafe(32))
    session.permanent = True
    return token
