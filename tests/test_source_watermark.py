import os

from source_watermark_engine import detect_language, watermark_source, extract_watermark


def test_detect_language():
    assert detect_language('main.py') == 'python'
    assert detect_language('app.ts') == 'javascript'


def test_source_watermark_round_trip():
    source = "def add(a, b):\n    return a + b\n\nprint(add(1, 2))\n"
    watermarked, metadata = watermark_source(source, 'main.py', 'analyst@example.com', 'Analyst')

    assert watermarked != source
    assert metadata['employee_id'] == 'analyst@example.com'
    assert metadata['ws_signature']
    assert metadata['comment_signature']

    extraction = extract_watermark(watermarked, 'main.py')
    assert extraction['confidence'] > 0
