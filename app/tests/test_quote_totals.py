from app.db.init_db import main as init_db
from app.db.seed import main as seed
from app.db.session import SessionLocal
from app.db.models.models import Client
from app.services.quote_service import QuoteService

def test_create_quote_total():
    init_db(); seed()
    db = SessionLocal(); c = db.query(Client).first(); db.close()
    q = QuoteService().create_quote(client_id=c.id, items=[{'description':'X','quantity':2,'unit_price':50}])
    assert q.subtotal == 100
    assert q.total > 100
