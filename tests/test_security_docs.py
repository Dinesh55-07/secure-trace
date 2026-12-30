from pathlib import Path


def test_deployment_files_exist():
    root = Path(__name__).resolve().parent.parent
    assert (root / 'Dockerfile').is_file()
    assert (root / 'docker-compose.yml').is_file()
    assert (root / 'requirements.txt').is_file()
    assert (root / '.env.example').is_file()
