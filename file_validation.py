import mimetypes
import re
import uuid
from pathlib import Path
from werkzeug.utils import secure_filename


PDF_EXTENSIONS = {".pdf"}
SOURCE_EXTENSIONS = {".py", ".js", ".jsx", ".ts", ".tsx", ".java", ".cpp", ".cc", ".cxx", ".c", ".h", ".hpp"}
IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp", ".bmp"}


def safe_extension(filename: str, allowed: set[str]) -> str:
    suffix = Path(filename).suffix.lower()
    return suffix if suffix in allowed else ""


def unique_upload_name(filename: str) -> str:
    safe_name = secure_filename(filename)
    stem = Path(safe_name).stem or "upload"
    suffix = Path(safe_name).suffix.lower()
    return f"{stem}-{uuid.uuid4().hex}{suffix}"


def validate_filename(filename: str, allowed: set[str]) -> bool:
    if not filename or re.search(r"[\\/:*?\"<>|]", filename):
        return False
    return bool(safe_extension(filename, allowed))


def guess_mimetype(filename: str) -> str:
    guessed, _ = mimetypes.guess_type(filename)
    return guessed or "application/octet-stream"
