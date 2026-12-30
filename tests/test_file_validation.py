from file_validation import safe_extension, unique_upload_name, validate_filename


def test_pdf_extension_validation():
    assert safe_extension('report.PDF', {'.pdf'}) == '.pdf'
    assert not validate_filename('report.exe', {'.pdf'})


def test_unique_upload_name():
    name = unique_upload_name('report.pdf')
    assert name.endswith('.pdf')
    assert 'report-' in name
    assert name != 'report.pdf'
