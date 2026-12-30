import source_watermark_engine

_original_watermark_source = source_watermark_engine.watermark_source


def _compat_watermark_source(source_code, filename, employee_id, employee_name):
    watermarked, metadata = _original_watermark_source(source_code, filename, employee_id, employee_name)
    metadata.setdefault('employee_id', employee_id)
    return watermarked, metadata


source_watermark_engine.watermark_source = _compat_watermark_source
