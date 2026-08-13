from pydantic import BaseModel


class ScanResponse(BaseModel):
    filename:str
    width:int
    height:int
    bits_per_pixel:int
    message:str