"""Production Flask entrypoint with centralized security and migrations."""

from app import app
from security_config import configure_app
from migrations_v2 import migrate

configure_app(app)
migrate()


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
