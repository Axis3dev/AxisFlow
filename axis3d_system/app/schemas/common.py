from pydantic import BaseModel

class ClientIn(BaseModel):
    name:str
    email:str|None=None

class ClientOut(ClientIn):
    id:int
    class Config:
        from_attributes=True
