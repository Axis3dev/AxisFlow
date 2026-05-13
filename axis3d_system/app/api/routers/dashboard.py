from fastapi import APIRouter, Depends
from sqlalchemy import func
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.db.models.entities import Quote

router=APIRouter()

@router.get('/summary')
def summary(db:Session=Depends(get_db)):
    rows = db.query(Quote.status, func.count(Quote.id)).group_by(Quote.status).all()
    return {k:v for k,v in rows}
