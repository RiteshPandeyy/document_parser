from fastapi import UploadFile,HTTPException

ALLOWED_EXTENSIONS={'.bmp'}
MAX_FILE_SIZE_BYTES = 5 *1024*1024

def validate_upload(file:UploadFile,file_size:int)->None:
    filename=file.filename or ''
    ext=filename[filename.rfind('.'):].lower() if '.' in filename else ''

    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail=f"UnSupported file type '{ext}'. Only .bmp is supported right now"
        )

    if file_size>MAX_FILE_SIZE_BYTES:
        raise HTTPException(
            status_code=400,
            detail=f"File Exceeded set limit.Max Allowed size is 5 MB"
        )