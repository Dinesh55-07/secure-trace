# SecureTrace security checklist

- Generate a strong `FLASK_SECRET_KEY` and `SOURCE_WATERMARK_SECRET` using a password manager or cryptographic random generator.
- Prefer `VALID_PASS_HASH` over `VALID_PASS`. Generate it with `werkzeug.security.generate_password_hash`.
- Use HTTPS in production and set `COOKIE_SECURE=true`.
- Keep `.env`, database files, watermarked artifacts, and uploaded evidence outside public web roots.
- Run with Gunicorn or another WSGI server; never enable Flask debug mode in production.
- Restrict CORS with `CORS_ORIGINS` rather than allowing all origins.
- Back up `securetrace.db` and retention directories separately, with encryption at rest.
- Review attribution results manually and treat low-confidence or low-margin OCR detection as inconclusive.
- Retain audit logs and implement periodic cleanup of `temp_images` and old suspects.
