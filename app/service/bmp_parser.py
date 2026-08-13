import struct

def read_file_bytes(filepath: str) -> bytes:
    with open(filepath,'rb') as f:
        return f.read()

def parse_file_header(data:bytes) ->dict:
    header_bytes=data[0:14]
    signature,file_size,reserved1,reserved2,pixel_data_offset= \
      struct.unpack('<2sIHHI',header_bytes)

    if signature !=b'BM':
        raise ValueError(f"Not a Valid BMP File. Got Signature :{signature}")

    return {
        'signature':signature,
        'file_size':file_size,
        'pixel_data_offset':pixel_data_offset
    }

def parse_dib_header(data:bytes)->dict:
    header_bytes=data[14:54]
    (header_size,width,height,planes,bits_per_pixel,compression,image_size,x_res,y_res,
     colors_used,important_colors)=struct.unpack('<IiiHHIIiiII',header_bytes)

    if compression !=0:
        raise ValueError("Only UnCompressed BMP Files are Supported.")

    if bits_per_pixel !=24:
        raise ValueError(f"Only 24 Bit BMP Supported. Got {bits_per_pixel} -bit.")

    return {
        'width':width,
        'height':height,
        'bits_per_pixel':bits_per_pixel,
        'compression':compression
    }

def extract_pixels(data:bytes,file_header:dict,dib_header:dict)->list:
    width=dib_header['width']
    height=dib_header['height']
    offset=file_header['pixel_data_offset']

    row_size_unpadded=width*3
    padding=(4 - (row_size_unpadded % 4 )) % 4
    row_size_padded= row_size_unpadded+padding

    pixel_data=data[offset:]
    rows=[]
    for row_index in range(height):
        start=row_index*row_size_padded
        row_bytes=pixel_data[start:start + row_size_unpadded]
        row=[]
        for i in range(0,len(row_bytes),3):
            b,g,r =row_bytes[i],row_bytes[i+1],row_bytes[i+2]
            row.append((r,g,b))
        rows.append(row)
    rows.reverse()
    return rows

def parse_bmp(filepath:str)->dict:
    """Entry Point used by route layer"""
    data=read_file_bytes(filepath)
    file_header=parse_file_header(data)
    dib_header=parse_dib_header(data)
    pixels=extract_pixels(data,file_header,dib_header)

    return {
        'width':dib_header['width'],
        'height':dib_header['height'],
        'bits_per_pixel':dib_header['bits_per_pixel'],
        'pixels':pixels
    }