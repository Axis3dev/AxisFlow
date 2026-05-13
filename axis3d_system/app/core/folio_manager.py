def build_folio(prefix:str, number:int, width:int=6)->str:
    return f"{prefix}-{str(number).zfill(width)}"
