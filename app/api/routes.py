import os
import tempfile

from fastapi import APIRouter, UploadFile, File

from app.service.bmp_parser import parse_bmp
from app.utils.validator import validate_upload
from app.models.schemas import ScanResponse

router = APIRouter()


@router.post("/scan", response_model=ScanResponse)
async def scan_document(file: UploadFile = File(...)):
    contents = await file.read()
    validate_upload(file, len(contents))

    # Save to a temp file because our parser reads from a filepath
    with tempfile.NamedTemporaryFile(suffix=".bmp", delete=False) as tmp:
        tmp.write(contents)
        tmp_path = tmp.name

    try:
        result = parse_bmp(tmp_path)
    finally:
        os.remove(tmp_path) 

    return ScanResponse(
        filename=file.filename,
        width=result['width'],
        height=result['height'],
        bits_per_pixel=result['bits_per_pixel'],
        message="Parsed successfully. OCR text extraction not yet implemented ."
    )