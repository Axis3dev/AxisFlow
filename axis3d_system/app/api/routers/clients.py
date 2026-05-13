from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models.entities import Client
from app.schemas.common import ClientIn, ClientOut

router = APIRouter()

@router.get('', response_model=list[ClientOut])
def list_clients(db:Session=Depends(get_db)):
    return db.query(Client).order_by(Client.id.desc()).all()

@router.post('', response_model=ClientOut)
def create_client(payload:ClientIn, db:Session=Depends(get_db)):
    obj=Client(**payload.model_dump())
    db.add(obj); db.commit(); db.refresh(obj)
    return obj
